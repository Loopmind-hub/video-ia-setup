"""Preparar las carpetas del curso con Python 3.9 o posterior."""
import argparse
from pathlib import Path


SKILL_SOURCE = Path(__file__).resolve().parent / "skills/destilar-estilo"


def instalar_estilo(root):
    if not (SKILL_SOURCE / "SKILL.md").is_file():
        raise FileNotFoundError("Descarga el repositorio completo con skills/destilar-estilo.")
    targets = [root / d / "skills/destilar-estilo" for d in (".agents", ".claude")]
    pending = []
    # Comprueba ambos destinos antes de escribir en cualquiera de ellos.
    for src in sorted(SKILL_SOURCE.rglob("*")):
        if src.is_symlink() or src.resolve() != src:
            raise ValueError(f"Enlace inesperado en el paquete {src}")
        if not src.is_file():
            continue
        for target in targets:
            dest = target / src.relative_to(SKILL_SOURCE)
            if dest.is_symlink() or dest.resolve() != dest:
                raise ValueError(f"Revisa el enlace en la ruta {dest}")
            if not dest.exists():
                pending.append((src, dest))
            elif not dest.is_file() or dest.read_bytes() != src.read_bytes():
                raise FileExistsError(f"Se conserva la versión diferente en {dest}. Revisa ambas antes de actualizar.")
    for src, dest in pending:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as out:
            out.write(src.read_bytes())
    for target in targets:
        print(f"Skill disponible: {target / 'SKILL.md'}")


def preparar(root, referencias=None, bruto=None, resultados=None, solo_estilo=False):
    root = Path(root).expanduser().resolve()
    if solo_estilo:
        if not root.is_dir() or any((referencias, bruto, resultados)):
            raise ValueError("Usa --solo-estilo con la raíz de un proyecto existente y sin otras rutas.")
        instalar_estilo(root)
        return []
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
    instalar_estilo(root)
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

Para copiar un estilo de edición y guardarlo como preset, usa destilar-estilo. Si la aplicación no detecta la skill, lee y sigue .agents/skills/destilar-estilo/SKILL.md desde la raíz del proyecto.

Para abrir Video Studio ejecuta node ~/.claude/skills/editar-video/studio.mjs open y muestra la dirección que imprime. Para editar ahí, lee y sigue ~/.claude/skills/editar-video/SKILL.md.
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
    parser.add_argument("--solo-estilo", action="store_true", help="Añadir solo destilar-estilo a un proyecto existente.")
    for opt in ["referencias", "bruto", "resultados"]:
        parser.add_argument("--" + opt)
    try:
        preparar(**vars(parser.parse_args()))
    except (OSError, ValueError) as error:
        parser.error(str(error))
