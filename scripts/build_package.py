#!/usr/bin/env python3
"""Build the platform-native application bundle from main.spec."""

from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def run(*args: str) -> None:
    print("+", " ".join(args))
    subprocess.run(args, cwd=ROOT, check=True)


def run_optional(*args: str) -> bool:
    try:
        run(*args)
        return True
    except subprocess.CalledProcessError as exc:
        print(
            f"Warning: {' '.join(args)} failed with exit code {exc.returncode}; "
            "continuing without macOS code signing."
        )
        return False


def remove_signature_if_present(path: Path) -> None:
    print("+", "codesign", "--remove-signature", str(path))
    subprocess.run(
        ("codesign", "--remove-signature", str(path)),
        cwd=ROOT,
        check=False,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def build(target: str) -> None:
    if target not in {"macos", "windows"}:
        raise SystemExit("target must be 'macos' or 'windows'")

    expected_platform = "darwin" if target == "macos" else "win32"
    if target == "macos" and sys.platform != expected_platform:
        raise SystemExit("macOS builds must run on macOS")
    if target == "windows" and sys.platform != expected_platform:
        raise SystemExit("Windows artifacts require a Windows runner; use the checked-in CI workflow.")

    run(sys.executable, "-m", "PyInstaller", "--clean", "--noconfirm", "main.spec")

    if target == "macos":
        app_path = DIST / "Novel Generator.app"
        dmg_path = DIST / "NovelGenerator-macOS.dmg"
        if not app_path.exists():
            raise FileNotFoundError(app_path)
        # Generated image assets may retain Finder metadata that prevents even
        # local ad-hoc signing. Clear bundle metadata, then verify the finished
        # bundle before placing it in the disk image when possible.
        run("xattr", "-cr", str(app_path))
        signed = run_optional("codesign", "--force", "--deep", "--sign", "-", str(app_path))
        if signed:
            run("codesign", "--verify", "--deep", str(app_path))
        else:
            executable_path = app_path / "Contents" / "MacOS" / "NovelGenerator"
            remove_signature_if_present(executable_path)
            print("Warning: removed incomplete macOS signature left by the failed signing pass.")
            print("Warning: skipping code-sign verification because signing could not complete.")
        # macOS 26 attaches protected provenance metadata to locally produced
        # files; normal deep verification validates the ad-hoc signature while
        # strict verification rejects that system-owned metadata.
        run(
            "hdiutil",
            "create",
            "-volname",
            "Novel Generator",
            "-fs",
            "HFS+",
            "-srcfolder",
            str(app_path),
            "-ov",
            "-format",
            "UDZO",
            str(dmg_path),
        )
        print(f"Created {dmg_path}")
    else:
        print(f"Created {DIST / 'NovelGenerator'}; run packaging/windows/NovelGenerator.iss with Inno Setup for the installer.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", choices=("macos", "windows"), required=True)
    build(parser.parse_args().target)
