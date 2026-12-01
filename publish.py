"""Publish a new Rigify For UE version: Blender users who added this repository get the update.

    python publish.py "C:/path/to/rigify_for_ue" --notes "What changed"

Steps: bump nothing by itself (set `version` in the add-on's blender_manifest.toml first), build the
extension zip with Blender, regenerate index.json, create the GitHub release with the zip, push index.json.
Needs Blender (BLENDER env var or the default install path), git and the GitHub CLI (gh) logged in.
"""
import argparse
import json
import os
import shutil
import subprocess
import tempfile
import tomllib
from pathlib import Path

REPO = "ThomasDM40-dev/rigify-for-ue-releases"
HERE = Path(__file__).resolve().parent
BLENDER = os.environ.get("BLENDER", r"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe")


def run(*cmd, cwd=None):
    print(">", " ".join(map(str, cmd)))
    subprocess.run(list(map(str, cmd)), cwd=cwd, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path, help="add-on folder (contains blender_manifest.toml)")
    parser.add_argument("--notes", default="", help="release notes")
    args = parser.parse_args()

    manifest = tomllib.loads((args.source / "blender_manifest.toml").read_text(encoding="utf-8"))
    version, ext_id = manifest["version"], manifest["id"]
    tag = f"v{version}"
    if subprocess.run(["gh", "release", "view", tag, "-R", REPO], capture_output=True).returncode == 0:
        raise SystemExit(f"{tag} is already published: raise `version` in blender_manifest.toml first")

    with tempfile.TemporaryDirectory() as out:
        run(BLENDER, "--factory-startup", "--command", "extension", "validate", args.source)
        run(BLENDER, "--factory-startup", "--command", "extension", "build",
            "--source-dir", args.source, "--output-dir", out)
        run(BLENDER, "--factory-startup", "--command", "extension", "server-generate", f"--repo-dir={out}")
        zip_name = f"{ext_id}-{version}.zip"
        index = json.loads((Path(out) / "index.json").read_text(encoding="utf-8"))
        for package in index["data"]:
            package["archive_url"] = f"https://github.com/{REPO}/releases/download/{tag}/{zip_name}"
        (HERE / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        zip_path = HERE / zip_name
        shutil.copy(Path(out) / zip_name, zip_path)

    try:
        # Release first: index.json must never point at a zip that is not downloadable yet.
        run("gh", "release", "create", tag, zip_path, "-R", REPO, "--title", f"Rigify For UE {version}",
            "--notes", args.notes or f"Rigify For UE {version}")
    finally:
        zip_path.unlink(missing_ok=True)
    run("git", "add", "index.json", cwd=HERE)
    run("git", "commit", "-m", f"Release {version}", cwd=HERE)
    run("git", "push", cwd=HERE)
    print(f"Published {version}: Blender offers the update at next startup (or Get Extensions > Check for Updates).")


if __name__ == "__main__":
    main()
