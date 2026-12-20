"""Preparar las carpetas del curso con Python 3.9 o posterior."""
import argparse
from pathlib import Path


def preparar(root, referencias=None, bruto=None, resultados=None):
    root = Path(root).expanduser().resolve()
    project = root / "proyectos" / "primer-video"
    paths = [Path(p).expanduser().resolve() for p in (
        referencias or root / "biblioteca/referencias",
        bruto or project / "bruto",
        resultados or project / "final",
    )]
    if any(a == b or a in b.parents or b in a.parents
           for i, a in enumerate(paths) for b in paths[i+1:]):
        raise ValueError("Elige rutas independientes para referencias, originales y resultados.")
    if any(p == root or p in root.parents for p in paths):
        raise ValueError("Elige subcarpetas concretas para los archivos.")
    for folder in [*paths, project / "trabajo", project / "graficos",
                   *(root / "biblioteca" / s for s in (
                       "apoyos/propias/capturas", "apoyos/pixabay", "apoyos/pexels",
                       "estilos", "sonidos", "musica"))]:
        folder.mkdir(parents=True, exist_ok=True)
    rules = f"""# Edición de video
Estas son las ubicaciones elegidas para el primer video.
- Referencias de estilo: {paths[0]}
- Tomas originales: {paths[1]}
- Resultados versionados: {paths[2]}

Conserva los originales. Usa las referencias solo para analizar estilos. Guarda archivos intermedios en proyectos/primer-video/trabajo y animaciones en graficos. Para cada video nuevo crea su propio proyecto y confirma sus rutas. Busca primero los apoyos y sonidos en los índices de biblioteca. Registra los nuevos recursos con su procedencia. Antes de exportar muestra una prueba. Exporta en SDR y confirma nombres propios dudosos. Protege las claves locales de .env.
"""
    files = {"AGENTS.md": rules, "CLAUDE.md": rules, ".env": "PIXABAY_API_KEY=\nPEXELS_API_KEY=\n",
             ".gitignore": ".env\n", "biblioteca/apoyos/indice.md": "# Índice de tomas de apoyo\n",
             "biblioteca/sonidos/indice.md": "# Índice de sonidos\n"}
    for name, content in files.items():
        path = root / name
        try:
            with path.open("x", encoding="utf-8") as out:
                out.write(content)
        except FileExistsError:
            print(f"Se conserva {name}.")
            if name in ("AGENTS.md", "CLAUDE.md", ".gitignore"):
                print("Comprueba que sus reglas incluyan las rutas elegidas o la exclusión de .env.")
    for name, path in zip(("Referencias", "Bruto", "Resultados"), paths):
        print(f"{name}: {path}")
    return paths


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True)
    for opt in ["referencias", "bruto", "resultados"]:
        parser.add_argument("--" + opt)
    preparar(**vars(parser.parse_args()))
