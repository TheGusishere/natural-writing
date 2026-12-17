#!/usr/bin/env python3
"""Install the portable Natural Writing skill into an explicit local project."""

import argparse
import shutil
import stat
import sys
from pathlib import Path


SKILL = "natural-writing"
HOSTS = {
    "codex": ".agents",
    "claude": ".claude",
    "gemini": ".gemini",
    "copilot": ".github",
    "cursor": ".cursor",
    "generic": ".agents",
}
RUNTIME_FILES = frozenset(
    Path(name)
    for name in (
        "SKILL.md",
        "agents/openai.yaml",
        "references/choices.md",
        "references/claim-diff.md",
        "references/editorial-assessment.md",
        "references/meaning.md",
        "references/passport.md",
        "references/post-edit-checklist.md",
        "references/preservation.md",
        "references/purposes/academic.md",
        "references/purposes/professional.md",
        "references/purposes/technical.md",
        "references/reader.md",
        "references/rules/content.md",
        "references/rules/language.md",
        "references/rules/structure.md",
        "references/social-content.md",
        "references/workflows.md",
        "scripts/meaning.py",
        "scripts/delivery.py",
        "scripts/delivery_stdio.py",
        "scripts/passport.py",
        "scripts/patch.py",
    )
)
NOTICE_FILES = frozenset(Path(n) for n in (
    "PRIVACY.md", "TERMS.md", "THIRD_PARTY_NOTICES.md",
    "LICENSES/humanizer.txt", "LICENSES/no-ai-slop.txt", "LICENSES/slopbuster.txt",
    "LICENSES/sloptrim-NOTICE.txt", "LICENSES/sloptrim.txt",
))
ALLOWED_FILES = RUNTIME_FILES | NOTICE_FILES
RUNTIME_DIRS = frozenset(parent for path in ALLOWED_FILES for parent in path.parents)
MAX_FILE_BYTES = 2_000_000


class InstallError(ValueError):
    pass


def path_mode(path):
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return None
    if stat.S_ISLNK(mode) or getattr(path, "is_junction", lambda: False)():
        raise InstallError(f"Symlink or junction rejected: {path}")
    return mode


def check_directories(path, *, required):
    """Check each path component before following it."""
    for directory in [*reversed(path.parents), path]:
        mode = path_mode(directory)
        if mode is None:
            if required:
                raise InstallError(f"Directory does not exist: {directory}")
        elif not stat.S_ISDIR(mode):
            raise InstallError(f"Expected a directory: {directory}")


def source_directory():
    installer = Path(__file__).absolute()
    check_directories(installer.parent, required=True)
    path_mode(installer)
    adjacent = installer.parent / SKILL
    if path_mode(adjacent) is not None or installer.parent.name != "scripts":
        return adjacent
    return installer.parent.parent / "skills" / SKILL


def read_runtime(root):
    check_directories(root, required=True)
    files = {}

    def read_folder(folder):
        for entry in sorted(folder.iterdir()):
            name = entry.relative_to(root)
            mode = path_mode(entry)
            if name in RUNTIME_DIRS and mode is not None and stat.S_ISDIR(mode):
                read_folder(entry)
            elif name in ALLOWED_FILES and mode is not None and stat.S_ISREG(mode):
                with entry.open("rb") as stream:
                    data = stream.read(MAX_FILE_BYTES + 1)
                if len(data) > MAX_FILE_BYTES:
                    raise InstallError(f"Oversized runtime file: {name}")
                files[name] = data
            else:
                raise InstallError(f"Unexpected runtime entry: {name}")

    read_folder(root)
    expected = ALLOWED_FILES if NOTICE_FILES.intersection(files) or (root / "LICENSES").is_dir() else RUNTIME_FILES
    missing = expected - files.keys()
    if missing:
        names = ", ".join(str(name) for name in sorted(missing))
        raise InstallError(f"Missing runtime files: {names}")
    return files


def install(project, host, apply):
    project = project.expanduser().absolute()
    if ".." in project.parts:
        raise InstallError("Use a project path without '..' components.")
    check_directories(project, required=True)
    if project == Path(project.anchor) or project.samefile(Path.home()):
        raise InstallError("Choose a project directory for a project-local installation.")

    destination = project / HOSTS[host] / "skills" / SKILL
    check_directories(destination, required=False)
    source_files = read_runtime(source_directory())
    print(f"Project skill path: {destination}")
    if path_mode(destination) is not None:
        try:
            identical = read_runtime(destination) == source_files
        except InstallError as error:
            raise InstallError(f"Existing installation differs: {error}") from error
        if not identical:
            raise InstallError("Existing installation differs from the source skill.")
        print(f"Verified identical installation ({len(source_files)} files).")
        return

    if not apply:
        print(f"Verified {len(source_files)} source files. Use --apply to install.")
        return

    destination.parent.mkdir(parents=True, exist_ok=True)
    check_directories(destination.parent, required=True)
    # The exclusive mkdir prevents overwriting another installation.
    destination.mkdir()
    try:
        for name, data in source_files.items():
            output = destination / name
            output.parent.mkdir(parents=True, exist_ok=True)
            with output.open("xb") as stream:
                stream.write(data)
        if read_runtime(destination) != source_files:
            raise InstallError("Installed files failed byte-for-byte verification.")
    except (Exception, KeyboardInterrupt):
        check_directories(destination, required=True)
        shutil.rmtree(destination)
        raise
    print(f"Installed and verified {len(source_files)} files.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True, help="existing project directory")
    parser.add_argument("--host", choices=HOSTS, required=True, help="project skill convention")
    parser.add_argument("--apply", action="store_true", help="install after validation")
    args = parser.parse_args(argv)
    try:
        install(args.project, args.host, args.apply)
    except (InstallError, OSError) as error:
        print(f"Install refused: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
