#!/usr/bin/env python3
"""
Enterprise Blockchain Security: Standalone Air-Gapped Intranet Distribution Packager
Compiles all assets, documentation, 8 labs, and portal into a 100% self-contained,
zero-external-network distribution archive (dist/enterprise_blockchain_security_airgap.zip).
"""

import os
import sys
import shutil
import zipfile
import hashlib
import subprocess

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST_DIR = os.path.join(REPO_ROOT, "dist")
AIRGAP_DIR = os.path.join(DIST_DIR, "airgap")


def sha256_file(filepath: str) -> str:
    h = hashlib.sha256()
    with open(filepath, "rb") as fp:
        while chunk := fp.read(65536):
            h.update(chunk)
    return h.hexdigest()


def build_airgap_package():
    print("=" * 80)
    print("PACKAGING AIR-GAPPED INTRANET DISTRIBUTION BUNDLE")
    print("=" * 80)

    # 1. Ensure latest portal data is compiled
    portal_builder = os.path.join(REPO_ROOT, "portal", "build_portal.py")
    res = subprocess.run([sys.executable, portal_builder], cwd=REPO_ROOT, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Portal build failed:\n{res.stderr}")
    print(" -> Pre-compiled knowledge graph (portal_data.js): OK")

    # 2. Clean and prepare dist directory
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(AIRGAP_DIR, exist_ok=True)

    # 3. Copy essential folders
    dirs_to_copy = ["portal", "labs", "docs", "tracking", "executive", "scripts"]
    for d in dirs_to_copy:
        src = os.path.join(REPO_ROOT, d)
        dst = os.path.join(AIRGAP_DIR, d)
        if os.path.exists(src):
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))

    shutil.copy2(os.path.join(REPO_ROOT, "README.md"), os.path.join(AIRGAP_DIR, "README.md"))

    # 4. Create zero-dependency standalone airgap launcher
    launcher_sh = os.path.join(AIRGAP_DIR, "start_airgap_portal.sh")
    with open(launcher_sh, "w", encoding="utf-8") as fp:
        fp.write("""#!/usr/bin/env bash
# Air-Gapped Zero-Dependency Portal Launcher
cd "$(dirname "$0")"
echo "Starting Enterprise DLT Security Portal (Offline Mode)..."
python3 scripts/serve_portal.py --no-build
""")
    os.chmod(launcher_sh, 0o755)

    # 5. Create zip archive
    zip_path = os.path.join(DIST_DIR, "enterprise_blockchain_security_airgap.zip")
    print(f" -> Creating self-contained archive: {zip_path}...")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(AIRGAP_DIR):
            for file in files:
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, DIST_DIR)
                zipf.write(full_path, rel_path)

    zip_size_mb = os.path.getsize(zip_path) / (1024 * 1024)
    zip_sha = sha256_file(zip_path)

    print("=" * 80)
    print("AIR-GAPPED DISTRIBUTION PACKAGE CREATED SUCCESSFULLY")
    print("=" * 80)
    print(f" -> Archive Path:   {zip_path}")
    print(f" -> Archive Size:   {zip_size_mb:.2f} MB")
    print(f" -> SHA-256 Digest: {zip_sha}")
    print("=" * 80)
    return zip_path, zip_sha


if __name__ == "__main__":
    build_airgap_package()
