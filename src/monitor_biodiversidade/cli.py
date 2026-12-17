"""ARA 1030 Biodiversity Monitor — CLI."""
import json
import sys

from . import __version__
from .core import entrada_demo, grafico_svg, monitorar
from .server import serve

RESUMOS = {
    "en": "Biodiversity Monitor demo (fictional counts, fixed reference): overall canopy health",
    "pt": "Demo do Monitor de Biodiversidade (contagens fictícias, referência fixa): saúde geral do dossel",
    "es": "Demo del Monitor de Biodiversidad (conteos ficticios, referencia fija): salud general del dosel",
}
USO = "usage: ara1030 demo|monitorar <file.json>|grafico [path]|serve [--version] [--lang en|pt|es]"


def _imprimir(res, lang):
    print(f"{RESUMOS.get(lang, RESUMOS['en'])} {res['overallScore']}/100")
    print(json.dumps(res, indent=2, ensure_ascii=False))


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang, rest = "en", []
    i = 0
    while i < len(args):
        if args[i] == "--lang" and i + 1 < len(args):
            lang = args[i + 1]
            i += 2
        else:
            rest.append(args[i])
            i += 1
    if not rest:
        print(USO, file=sys.stderr)
        return 2
    cmd = rest[0]
    try:
        if cmd in ("--version", "version"):
            print(f"ara1030 {__version__}")
        elif cmd == "demo":
            _imprimir(monitorar(entrada_demo()), lang)
        elif cmd == "monitorar":
            if len(rest) < 2:
                print(USO, file=sys.stderr)
                return 2
            with open(rest[1], encoding="utf-8") as fh:
                _imprimir(monitorar(json.load(fh)), lang)
        elif cmd == "grafico":
            out = rest[1] if len(rest) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(grafico_svg())
            print(f"grafico: {out}")
        elif cmd == "serve":
            serve()
        else:
            print(USO, file=sys.stderr)
            return 2
    except (OSError, ValueError) as err:
        print(str(err), file=sys.stderr)
        return 1
    return 0
