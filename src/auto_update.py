"""Shared zero-touch auto-update helper for 24/7 CPU and GPU workers."""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

import requests

GENERATED_TRACKED_PATHS = (
    "docs/",
    "state/gpu_md_results.json",
    "state/audited.json",
    "state/finalist_enrichment.json",
)


def has_real_git(root_dir: Path) -> bool:
    """Return True only inside a .git clone with a working git binary (no macOS CLT popup)."""
    if not (root_dir / ".git").exists() or not shutil.which("git"):
        return False
    if sys.platform == "darwin":
        return subprocess.run(["xcode-select", "-p"], capture_output=True).returncode == 0
    return True


def has_remote_update(
    root_dir: Path,
    state_dir: Path,
    repo_slug: str = "MrZaow/open-aging-dock",
) -> bool:
    """Return True if origin/main has new commits compared to local HEAD (git or tarball)."""
    if not has_real_git(root_dir):
        try:
            resp = requests.get(
                f"https://api.github.com/repos/{repo_slug}/commits/main",
                headers={"Accept": "application/vnd.github+json"},
                timeout=8,
            )
            if resp.status_code != 200:
                return False
            remote_sha = str(resp.json().get("sha", "")).strip()
            if not remote_sha:
                return False
            sha_file = state_dir / "main_sha.txt"
            if not sha_file.exists():
                state_dir.mkdir(parents=True, exist_ok=True)
                sha_file.write_text(remote_sha, encoding="utf-8")
                return False
            local_sha = sha_file.read_text(encoding="utf-8", errors="replace").strip()
            if local_sha != remote_sha:
                sha_file.write_text(remote_sha, encoding="utf-8")
                return True
            return False
        except Exception:
            return False
    try:
        subprocess.run(
            ["git", "fetch", "origin", "main", "--quiet"],
            cwd=root_dir,
            capture_output=True,
            text=True,
            timeout=20,
            check=True,
        )
        local_sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=root_dir,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        remote_sha = subprocess.run(
            ["git", "rev-parse", "origin/main"],
            cwd=root_dir,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        return bool(remote_sha and local_sha != remote_sha)
    except Exception:
        return False


def pull_latest_main(
    root_dir: Path,
    repo_slug: str = "MrZaow/open-aging-dock",
) -> bool:
    """Fast-forward local repo (or refresh tarball) to origin/main safely."""
    if has_real_git(root_dir):
        try:
            for rel in GENERATED_TRACKED_PATHS:
                subprocess.run(
                    ["git", "checkout", "--", rel],
                    cwd=root_dir,
                    capture_output=True,
                    text=True,
                    timeout=15,
                    check=False,
                )
            res = subprocess.run(
                ["git", "pull", "--ff-only", "origin", "main"],
                cwd=root_dir,
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            return res.returncode == 0
        except Exception:
            return False

    try:
        url = f"https://github.com/{repo_slug}/archive/refs/heads/main.tar.gz"
        resp = requests.get(url, timeout=45)
        resp.raise_for_status()
        with tempfile.NamedTemporaryFile(suffix=".tar.gz", delete=False) as tf:
            tf.write(resp.content)
            tgz_path = Path(tf.name)
        try:
            with tarfile.open(tgz_path, "r:gz") as tar:
                members = tar.getmembers()
                if not members:
                    return False
                top_prefix = members[0].name.split("/")[0] + "/"
                for m in members:
                    if not m.name.startswith(top_prefix) or m.name == top_prefix:
                        continue
                    rel = m.name[len(top_prefix):]
                    if not rel or rel.startswith("/") or ".." in Path(rel).parts:
                        continue
                    dest = root_dir / rel
                    if m.isdir():
                        dest.mkdir(parents=True, exist_ok=True)
                    elif m.isfile():
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        src = tar.extractfile(m)
                        if src is not None:
                            dest.write_bytes(src.read())
            return True
        finally:
            tgz_path.unlink(missing_ok=True)
    except Exception:
        return False


def trigger_auto_update(root_dir: Path, reason: str = "") -> None:
    """Exit with code 42 under a wrapper, or pull & execv in-place for direct CLI runs."""
    tag = f" ({reason})" if reason else ""
    print(f"[auto-update] New commit detected on origin/main{tag} — restarting with latest code...", flush=True)
    if os.environ.get("OAD_WRAPPER", "").strip() == "1":
        sys.exit(42)

    if pull_latest_main(root_dir):
        sys.stdout.flush()
        sys.stderr.flush()
        os.execv(sys.executable, [sys.executable, *sys.argv])
    print("[auto-update] Warning: self-pull failed, continuing current process.", flush=True)
