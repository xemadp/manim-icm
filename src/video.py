"""Small local production commands. Run python src/video.py -h from the repo."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
TEMPLATE = SRC / "_templates/video"


def read(path):
    return path.read_text(encoding="utf-8").strip() if path.is_file() else ""


def status(folder):
    """Report evidence only. Never grant approval or write a verdict."""
    revision = None
    for stage, name in (("01", "brief.md"), ("02", "script.md"),
                        ("03", "storyboard.md"), ("04", "scenes.py"), ("05", "draft.mp4")):
        path = folder / name
        if stage in ("02", "03"):
            decision = next((line for line in read(path).splitlines()
                             if line.startswith("Revision ")), "missing revision")
            print(name, decision)
            match = re.fullmatch(r"Revision (\d+) \| (?:Script revision (\d+) \| )?Approved by .+", decision)
            if not match:
                break
            if stage == "03" and match[2] != revision:
                print("Storyboard needs the current script revision")
                break
            revision = match[1]
        else:
            check = folder / "checks" / stage / "check.md"
            verdict = (read(check) or "unchecked").splitlines()[0]
            if not path.is_file() or verdict != "pass":
                print(name, verdict if path.is_file() else "missing")
                break
            inputs = [path]
            if stage == "04":
                inputs += [folder / "script.md", folder / "storyboard.md"]
            if stage == "05":
                inputs += list(sources(folder))
                if (folder / "draft-portrait.mp4").exists():
                    inputs.append(folder / "draft-portrait.mp4")
            if any(p.stat().st_mtime_ns > check.stat().st_mtime_ns for p in inputs):
                print(name, "changed since check")
                break
    else:
        stage = "06"
        print(next((s for s in read(folder / "feedback.md").splitlines()
                    if s.startswith("Verdict")), "Review pending"))
    contract = next((SRC / "workflow").glob(stage + "_*/CONTEXT.md"))
    print("Read", contract.relative_to(ROOT))


def sources(folder):
    yield SRC / "identity/theme.py"
    yield from (ROOT / ".venv/fonts").glob("*.ttf")
    if folder is None:
        yield SRC / "identity/preview.py"
    else:
        yield from (SRC / "library").rglob("*.py")
        for path in folder.rglob("*"):
            if path.is_file() and path.suffix.lower() not in {".md", ".pyc", ".log"}:
                if path.parent != folder or not re.fullmatch(
                    r"(draft|final|clip)(-portrait)?\.mp4", path.name
                ):
                    yield path


def stamp(path):
    s = path.stat()
    return str(path), s.st_size, s.st_mtime_ns


def snapshot(folder):
    return sorted(stamp(p) for p in sources(folder))


def render(args, folder, portrait, inputs):
    key = "preview" if folder is None else "projects-" + folder.name
    cache = ROOT / "media" / key / ("portrait" if portrait else "wide")
    cache.mkdir(parents=True, exist_ok=True)
    name = ("clip" if args.span else args.action) + ("-portrait" if portrait else "")
    target = (folder or ROOT / "media") / (name + ".mp4")
    marker = cache / (name + ".stamp")
    final = args.action == "final"
    signature = repr((inputs, args.span, stamp(SRC / "video.py"), sys.executable))
    if not final and not args.force and target.exists() and read(marker) == signature + repr(stamp(target)):
        print("Unchanged", target.relative_to(ROOT), flush=True)
        return True

    # Render to a temporary output. A failed edit leaves the last playable movie intact.
    temp = cache / (name + "-building.mp4")
    temp.unlink(missing_ok=True)
    cmd = [sys.executable, "-m", "manim", "-qh" if final else "-ql",
           "--media_dir", str(cache), "--progress_bar", "none", "-v", "WARNING",
           "-o", str(temp)]
    if final or args.force:
        cmd.append("--disable_caching")
    if portrait:
        cmd.extend(["-r", "1080,1920" if final else "540,960"])
    if args.span:
        cmd.extend(["-n", args.span])
    if folder is None:
        cmd.extend(["src/identity/preview.py", "Preview"])
    else:
        cmd.extend([str(folder / "scenes.py"), "Video"])
    log = cache / "render.log"
    with log.open("w", encoding="utf-8") as stream:
        result = subprocess.run(cmd, stdout=stream, stderr=subprocess.STDOUT)
    if result.returncode or not temp.is_file() or not temp.stat().st_size:
        print(*read(log).splitlines()[-6:], sep="\n", file=sys.stderr)
        print("Render failed. See", log.relative_to(ROOT), file=sys.stderr)
        return False
    temp.replace(target)
    marker.write_text(signature + repr(stamp(target)), encoding="utf-8")
    print("Rendered", target.relative_to(ROOT), flush=True)
    return True


def main():
    os.chdir(ROOT)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["new", "status", "preview", "draft", "final"])
    parser.add_argument("name", nargs="?", help="video slug, omitted for identity preview")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--portrait", action="store_true")
    mode.add_argument("--both", action="store_true")
    parser.add_argument("--span", help="draft only, inclusive animation numbers e.g. 2,4")
    parser.add_argument("--watch", action="store_true", help="rerender saved changes until Ctrl+C")
    parser.add_argument("--force", action="store_true", help="bypass render caches")
    args = parser.parse_args()
    folder = None
    if args.action == "preview":
        if args.name:
            parser.error("preview takes no project name")
    else:
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.name or ""):
            parser.error("supply a lowercase kebab-case video name")
        folder = ROOT / "videos" / args.name
        if args.action == "new":
            if folder.exists():
                parser.error("project exists, use status to resume")
            shutil.copytree(TEMPLATE, folder, ignore=shutil.ignore_patterns("__pycache__"))
        if not folder.is_dir():
            parser.error("unknown project, use new first")
        if args.action in ("new", "status"):
            status(folder)
            return
    if args.span is not None and (args.action != "draft" or
            not re.fullmatch(r"\d+,\d+", args.span) or
            int(args.span.split(",")[0]) > int(args.span.split(",")[1])):
        parser.error("use draft NAME --span START,END with START <= END")
    if args.action == "final" and args.watch:
        parser.error("watch a draft before exporting")
    if args.action == "final" and not (folder / "voice.wav").is_file():
        parser.error("missing voice.wav, use draft for silent previews")
    previous = None
    while True:
        current = snapshot(folder)
        if current != previous:
            ok = all(render(args, folder, p, current)
                     for p in ([False, True] if args.both else [args.portrait]))
            if not args.watch:
                return 0 if ok else 1
            previous = current
        time.sleep(0.6)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        pass
    except OSError as error:
        sys.exit(str(error))
