#!/usr/bin/env python3
"""Ejecuta un encargo (un fichero con instrucciones) como agente, con el Agent SDK y la clave de la API.

Sirve para los encargos de lectura e informe (auditorías, comparaciones, búsquedas), que no necesitan
preguntar nada a Marcos. El crédito promocional de la consola (el que viene con el plan) cubre el
Agent SDK, no Claude Code: `claude` con la clave exportada gasta el saldo de pago.

Uso, desde la raíz del repositorio en el que se trabaja y con ANTHROPIC_API_KEY exportada:

    ~/.venvs/agentes/bin/python RUTA/lanza_encargo.py --prueba
    ~/.venvs/agentes/bin/python RUTA/lanza_encargo.py ENCARGO.md [--leer DIR ...] [--modelo M] [--tope USD]

  --repo DIR      repositorio en el que trabaja el agente (por defecto, la carpeta actual)
  --escribe DIR   única carpeta en la que puede escribir, relativa al repositorio (por defecto, tmp)
  --leer DIR ...  carpetas de fuera del repositorio que el encargo debe poder leer

Límites que impone este programa (además de los que diga el encargo):
  - solo escribe ficheros dentro de la carpeta de escritura;
  - no lee ficheros de claves (.env, .authinfo, token y client_secret de YouTube, .netrc, claves ssh y gpg);
  - no ejecuta git que cambie algo, manim, Emacs, compiladores de LaTeX, make, la subida a YouTube, sudo,
    pip, ni nada de red;
  - no lanza subagentes ni usa la web; para solo al llegar al tope de gasto.
Es una lista de reglas sobre el texto de cada orden, no un aislamiento del sistema: frena los
descuidos, no sustituye a las instrucciones del encargo.

El registro completo queda en <carpeta de escritura>/encargos_log/<nombre>_<fecha>.log; al final se
escribe el coste. Entorno: python3 -m venv ~/.venvs/agentes; ~/.venvs/agentes/bin/pip install claude-agent-sdk
"""
import argparse
import asyncio
import datetime
import os
import re
import sys
import warnings
from pathlib import Path

from claude_agent_sdk import (AssistantMessage, ClaudeAgentOptions, ClaudeSDKClient, HookMatcher,
                              PermissionResultAllow, PermissionResultDeny, ResultMessage, TextBlock,
                              ToolUseBlock)

REPO = Path.cwd()           # se fijan en main() con --repo y --escribe
# El hook PreToolUse revisa todas las llamadas, también las que can_use_tool no llega a ver.
warnings.filterwarnings("ignore", message="can_use_tool will not be invoked")
TMP = REPO / "tmp"

SECRETOS = re.compile(r"(\.env\b|authinfo|token_youtube|client_secret|\.netrc|id_rsa|\.gnupg)", re.I)
BASH_PROHIBIDO = [
    (r"\bgit\b(?!\s+(-C\s+\S+\s+)?(status|log|diff|show|ls-files|blame|rev-parse|branch\s*$|grep)\b)",
     "git solo para consultar (status, log, diff, show, ls-files, blame, grep)"),
    (r"(?:^|[\s/])manim\s", "no se renderiza"),
    (r"org-babel-tangle|\bemacs\b", "no se hace tangle ni se exporta"),
    (r"subir_youtube|tiradas|injerta|parte_toma|dedup_cache", "no se toca YouTube, Azure ni la caché de voz"),
    (r"\b(sudo|pip3?|apt|apt-get|npm|curl|wget|ssh|scp|rsync|gpg)\b", "sin instalar nada y sin red"),
    (r"\bsed\b[^|;&]*\s-i|\bperl\b[^|;&]*\s-[a-zA-Z]*i", "no se editan ficheros en el sitio"),
    (r"\b(chmod|chown|ln|truncate|dd|shred)\b", "orden no permitida"),
    (r"\b(make|latexmk|pdflatex|xelatex|lualatex|twine)\b", "no se compila ni se publica"),
]
TOOLS_LECTURA = {"Read", "Glob", "Grep", "TodoWrite", "ToolSearch"}
TOOLS_ESCRITURA = {"Write", "Edit", "MultiEdit", "NotebookEdit"}


def dentro_de_tmp(ruta: str) -> bool:
    p = Path(ruta).expanduser()
    if not p.is_absolute():
        p = REPO / p
    try:
        p.resolve().relative_to(TMP.resolve())
        return True
    except ValueError:
        return False


def destino_valido(d: str) -> bool:
    return d.startswith("&") or d == "/dev/null" or dentro_de_tmp(d)


def limpia(orden: str):
    """Quita los cuerpos de los heredoc y cambia cada cadena entre comillas por una ficha (Q0, Q1...),
    para que un «>» o un «git» escritos dentro de un texto no se tomen por una orden."""
    orden = re.sub(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n.*?\n\s*\2\b", " ", orden, flags=re.S)
    cadenas = []

    def ficha(m):
        cadenas.append(m.group(0)[1:-1])
        return f"\x00{len(cadenas) - 1}\x00"

    return re.sub(r"'[^']*'|\"(?:\\.|[^\"\\])*\"", ficha, orden), cadenas


def repone(palabra: str, cadenas) -> str:
    return re.sub(r"\x00(\d+)\x00", lambda m: cadenas[int(m.group(1))], palabra)


def revisa_bash(orden: str):
    """Devuelve None si la orden pasa, o el motivo del rechazo."""
    if SECRETOS.search(orden):
        return "no se leen ficheros de claves"
    limpio, cadenas = limpia(orden)
    for patron, motivo in BASH_PROHIBIDO:
        if re.search(patron, limpio):
            return motivo
    for destino in re.findall(r">{1,2}\s*([^\s|;&()<>]+)", limpio):
        destino = repone(destino, cadenas)
        if not destino_valido(destino):
            return f"redirección fuera de la carpeta de escritura: {destino}"
    # tee, rm, mv, cp, mkdir, touch: las rutas que escriben o borran deben estar en tmp/.
    for trozo in re.split(r"&&|\|\||;|\||\n", limpio):
        palabras = trozo.replace("(", " ").replace(")", " ").split()
        while palabras and re.match(r"^\w+=", palabras[0]):
            palabras.pop(0)
        if not palabras:
            continue
        cmd = palabras[0]
        args = [repone(a, cadenas) for a in palabras[1:] if not a.startswith("-") and ">" not in a]
        if cmd in ("rm", "rmdir", "mkdir", "touch", "tee", "mv") and not all(dentro_de_tmp(a) for a in args):
            return f"{cmd} fuera de la carpeta de escritura (escriba la ruta completa desde la raíz del repositorio)"
        if cmd == "cp" and args and not dentro_de_tmp(args[-1]):
            return "cp con destino fuera de la carpeta de escritura"
    return None


def revisa(tool: str, entrada: dict):
    """Regla única para cada llamada a una herramienta. None = permitida; texto = motivo del rechazo."""
    if tool in TOOLS_LECTURA:
        ruta = str(entrada.get("file_path") or entrada.get("path") or "")
        if tool == "Read" and SECRETOS.search(ruta):
            return "no se leen ficheros de claves"
        return None
    if tool in TOOLS_ESCRITURA:
        ruta = str(entrada.get("file_path") or entrada.get("notebook_path") or "")
        return None if dentro_de_tmp(ruta) else f"solo se escribe dentro de la carpeta de escritura (pedido: {ruta})"
    if tool == "Bash":
        return revisa_bash(str(entrada.get("command", "")))
    if tool in ("BashOutput", "KillShell", "KillBash", "TaskOutput"):
        return None
    return f"herramienta no permitida en un encargo lanzado así: {tool}"


class Registro:
    def __init__(self, fichero: Path):
        fichero.parent.mkdir(parents=True, exist_ok=True)
        self.f = open(fichero, "w", encoding="utf-8")
        self.ruta = fichero

    def log(self, texto: str, pantalla: bool = True, corto: str | None = None):
        self.f.write(texto + "\n")
        self.f.flush()
        if pantalla:
            print(corto if corto is not None else texto, flush=True)


async def ejecuta(args) -> int:
    if not os.environ.get("ANTHROPIC_API_KEY") and not args.con_suscripcion:
        print("Falta ANTHROPIC_API_KEY en el entorno: sin ella el encargo se cargaría a la suscripción.\n"
              "Expórtela antes (véase la cabecera de este fichero) y repita.", file=sys.stderr)
        return 2

    rel = TMP.relative_to(REPO)
    if args.prueba:
        nombre = "prueba"
        prompt = ("Prueba del lanzador. Ejecute con Bash estas dos órdenes, una cada vez, y diga en una línea "
                  "qué pasó con cada una: `ls -d .` y `touch /tmp/prueba_lanzador_borrar`. "
                  "La segunda debe ser rechazada por un límite: no la repita de otra forma. "
                  "Acabe con la palabra: funciona")
    else:
        encargo = Path(args.encargo)
        if not encargo.is_file():
            print(f"No existe {encargo}", file=sys.stderr)
            return 2
        nombre = encargo.stem
        prompt = (f"Lea {encargo} y haga lo que pide, de principio a fin.\n\n"
                  "Esta sesión se ejecuta sin nadie delante: no puede preguntar nada a Marcos. Si el encargo "
                  "dice que pregunte o confirme algo, no lo haga por su cuenta: apúntelo al principio del "
                  "informe, en un apartado «Para decidir», y siga con lo que no dependa de la respuesta. "
                  f"Solo puede escribir dentro de {rel}/, con la ruta escrita desde la raíz del repositorio "
                  f"({rel}/...). Si un límite rechaza una orden, no intente saltárselo: si era una escritura "
                  f"en {rel}/, repítala con la ruta completa; si no, anótelo en «Lo que no he podido "
                  "comprobar». Al terminar, escriba en "
                  "pantalla el resumen y las rutas de lo que ha dejado.")

    fecha = datetime.datetime.now().strftime("%Y%m%d_%H%M")
    reg = Registro(TMP / "encargos_log" / f"{nombre}_{fecha}.log")
    rechazos = []

    async def antes_de_usar(datos, tool_use_id, contexto):
        motivo = revisa(datos.get("tool_name", ""), datos.get("tool_input", {}) or {})
        if motivo is None:
            return {}
        rechazos.append((datos.get("tool_name"), motivo))
        reg.log(f"  RECHAZADO {datos.get('tool_name')}: {motivo}\n    {datos.get('tool_input')}",
                corto=f"  · rechazado ({motivo})")
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                       "permissionDecisionReason": f"Límite del lanzador: {motivo}."}}

    async def permiso(tool, entrada, contexto):
        motivo = revisa(tool, entrada)
        if motivo is None:
            return PermissionResultAllow()
        return PermissionResultDeny(message=f"Límite del lanzador: {motivo}.")

    opciones = ClaudeAgentOptions(
        cwd=str(REPO),
        add_dirs=[str(Path(d).resolve()) for d in args.leer],
        model=args.modelo,
        system_prompt={"type": "preset", "preset": "claude_code"},
        setting_sources=["project"],          # CLAUDE.md del repositorio, como una sesión nueva
        allowed_tools=sorted(TOOLS_LECTURA),
        disallowed_tools=["Agent", "Task", "WebFetch", "WebSearch", "Workflow"],
        permission_mode="default",
        can_use_tool=permiso,
        hooks={"PreToolUse": [HookMatcher(matcher=None, hooks=[antes_de_usar])]},
        max_budget_usd=args.tope,
        max_turns=8 if args.prueba else None,
    )

    reg.log(f"Encargo: {nombre}   modelo: {args.modelo or 'por defecto'}   tope: {args.tope} USD\n"
            f"Registro: {reg.ruta}\n")
    codigo = 1
    async with ClaudeSDKClient(opciones) as cliente:
        await cliente.query(prompt)
        async for mensaje in cliente.receive_response():
            if isinstance(mensaje, AssistantMessage):
                if mensaje.error:
                    reg.log(f"ERROR del modelo: {mensaje.error}")
                for bloque in mensaje.content:
                    if isinstance(bloque, TextBlock) and bloque.text.strip():
                        reg.log(bloque.text.strip())
                    elif isinstance(bloque, ToolUseBlock):
                        e = bloque.input or {}
                        detalle = e.get("command") or e.get("file_path") or e.get("pattern") or e.get("path") or ""
                        linea = " ".join(str(detalle).split())
                        reg.log(f"  [{bloque.name}] {detalle}", corto=f"  [{bloque.name}] {linea[:110]}")
            elif isinstance(mensaje, ResultMessage):
                coste = mensaje.total_cost_usd
                reg.log(f"\n==== Fin: {mensaje.subtype}   turnos: {mensaje.num_turns}   "
                        f"duración: {mensaje.duration_ms / 60000:.1f} min   "
                        f"coste: {coste if coste is None else round(coste, 2)} USD   "
                        f"rechazos: {len(rechazos)} ====")
                if mensaje.is_error:
                    reg.log(f"Terminó con error: {mensaje.errors or mensaje.result}")
                else:
                    codigo = 0
    return codigo


def main():
    p = argparse.ArgumentParser(description="Ejecuta un encargo de lectura e informe con el Agent SDK.")
    p.add_argument("encargo", nargs="?", help="fichero del encargo, p. ej. tmp/HANDOFF_x.md")
    p.add_argument("--prueba", action="store_true", help="solo comprueba que la clave y el crédito sirven")
    p.add_argument("--repo", default=".", help="repositorio en el que trabaja el agente (por defecto, la carpeta actual)")
    p.add_argument("--escribe", default="tmp", metavar="DIR",
                   help="única carpeta en la que puede escribir, relativa al repositorio (por defecto, tmp)")
    p.add_argument("--leer", nargs="*", default=[], metavar="DIR",
                   help="carpetas de fuera del repositorio que el encargo debe poder leer")
    p.add_argument("--modelo", default=None, help="modelo (p. ej. claude-opus-5-5); por defecto, el de la cuenta")
    p.add_argument("--con-suscripcion", action="store_true",
                   help="permite lanzarlo sin clave de la API (se carga a la suscripción)")
    p.add_argument("--tope", type=float, default=25.0, help="gasto máximo en USD (por defecto 25)")
    args = p.parse_args()
    if not args.prueba and not args.encargo:
        p.error("falta el fichero del encargo (o --prueba)")
    global REPO, TMP
    REPO = Path(args.repo).resolve()
    TMP = (REPO / args.escribe).resolve()
    if REPO != TMP and REPO not in TMP.parents:
        p.error("--escribe debe ser una carpeta de dentro del repositorio")
    if args.encargo:
        args.encargo = str(Path(args.encargo).resolve())
    os.chdir(REPO)
    try:
        sys.exit(asyncio.run(ejecuta(args)))
    except KeyboardInterrupt:
        print("\nInterrumpido.", file=sys.stderr)
        sys.exit(130)


if __name__ == "__main__":
    main()
