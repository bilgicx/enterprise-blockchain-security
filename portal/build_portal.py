#!/usr/bin/env python3
"""
Enterprise Blockchain Security Portal: Content Ingestion & Compiler
Compiles all 32 Canonical Units (EN/TR), 8 Review Units (EN/TR),
all Tracking documents (EN/TR), and 8 Companion Labs into portal_data.js.
"""

import os
import re
import json
import time

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTAL_DIR = os.path.join(REPO_ROOT, "portal")


def extract_metadata(content: str, default_id: str, default_title: str) -> dict:
    title = default_title
    m_title = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if m_title:
        title = m_title.group(1).strip()

    threats = re.findall(r'\|\s*\*\*(TH-[A-Z0-9\.\-]+)\*\*', content)
    checklists = re.findall(r'^- \[ \]\s*\*\*(.*?):\*\*\s*(.*)$', content, re.MULTILINE)
    mermaids = re.findall(r'```mermaid\s*\n(.*?)```', content, re.DOTALL)

    # Extract headings for Table of Contents
    toc = []
    for h in re.finditer(r'^(#{2,3})\s+(.+)$', content, re.MULTILINE):
        level = len(h.group(1))
        h_text = h.group(2).strip()
        h_slug = re.sub(r'[^a-zA-Z0-9\-_]+', '-', h_text).strip('-').lower()
        toc.append({
            "level": level,
            "text": h_text,
            "slug": h_slug
        })

    return {
        "title": title,
        "threat_count": len(threats),
        "threat_ids": threats,
        "checklist_count": len(checklists),
        "checklists": [{"title": c[0].strip(), "question": c[1].strip()} for c in checklists],
        "mermaid_count": len(mermaids),
        "toc": toc
    }


def compile_units(lang: str) -> dict:
    units = {}
    base_dir = os.path.join(REPO_ROOT, "docs", "pages", lang)
    if not os.path.exists(base_dir):
        return units

    for root, _, files in sorted(os.walk(base_dir)):
        for f in sorted(files):
            if not f.endswith(".mdx"):
                continue
            unit_id = f.split("-")[0]
            full_path = os.path.join(root, f)
            with open(full_path, "r", encoding="utf-8") as fp:
                raw = fp.read()

            mod_key = "B" if unit_id.startswith("B.") else unit_id.split(".")[0]
            meta = extract_metadata(raw, unit_id, f"Unit {unit_id}")
            units[unit_id] = {
                "id": unit_id,
                "module": mod_key,
                "filename": f,
                "path": os.path.relpath(full_path, REPO_ROOT),
                "title": meta["title"],
                "threat_ids": meta["threat_ids"],
                "checklist_count": meta["checklist_count"],
                "checklists": meta["checklists"],
                "mermaid_count": meta["mermaid_count"],
                "toc": meta["toc"],
                "content": raw
            }
    return units


def compile_reviews(lang: str) -> dict:
    reviews = {}
    base_dir = os.path.join(REPO_ROOT, "docs", "archive", "reviews", lang)
    if not os.path.exists(base_dir):
        return reviews

    for root, _, files in sorted(os.walk(base_dir)):
        for f in sorted(files):
            if not f.endswith(".mdx"):
                continue
            rev_id = f.split("-")[0]
            full_path = os.path.join(root, f)
            with open(full_path, "r", encoding="utf-8") as fp:
                raw = fp.read()

            meta = extract_metadata(raw, rev_id, f"Review {rev_id}")
            reviews[rev_id] = {
                "id": rev_id,
                "filename": f,
                "path": os.path.relpath(full_path, REPO_ROOT),
                "title": meta["title"],
                "threat_ids": meta["threat_ids"],
                "checklist_count": meta["checklist_count"],
                "checklists": meta["checklists"],
                "mermaid_count": meta["mermaid_count"],
                "toc": meta["toc"],
                "content": raw
            }
    return reviews


def compile_tracking(lang: str) -> dict:
    tracking_docs = {}
    track_dir = os.path.join(REPO_ROOT, "tracking", lang)
    if not os.path.exists(track_dir):
        return tracking_docs

    for f in sorted(os.listdir(track_dir)):
        if not f.endswith(".md"):
            continue
        doc_key = f[:-3]  # e.g. MASTER_THREAT_CATALOG
        full_path = os.path.join(track_dir, f)
        with open(full_path, "r", encoding="utf-8") as fp:
            raw = fp.read()

        meta = extract_metadata(raw, doc_key, doc_key.replace("_", " "))
        tracking_docs[doc_key] = {
            "key": doc_key,
            "filename": f,
            "path": os.path.relpath(full_path, REPO_ROOT),
            "title": meta["title"],
            "toc": meta["toc"],
            "content": raw
        }
    return tracking_docs


def compile_labs() -> dict:
    labs = {}
    labs_dir = os.path.join(REPO_ROOT, "labs")
    if not os.path.exists(labs_dir):
        return labs

    for d in sorted(os.listdir(labs_dir)):
        full_d = os.path.join(labs_dir, d)
        if not os.path.isdir(full_d):
            continue

        readme_path = os.path.join(full_d, "README.md")
        readme_content = ""
        if os.path.exists(readme_path):
            with open(readme_path, "r", encoding="utf-8") as fp:
                readme_content = fp.read()

        # Collect source files
        files_dict = {}
        for root, _, fnames in os.walk(full_d):
            for fn in sorted(fnames):
                if fn.endswith((".py", ".sol", ".spec", ".toml", ".yml", ".json", ".md")):
                    f_full = os.path.join(root, fn)
                    rel_to_lab = os.path.relpath(f_full, full_d)
                    try:
                        with open(f_full, "r", encoding="utf-8") as sfp:
                            files_dict[rel_to_lab] = sfp.read()
                    except Exception:
                        pass

        labs[d] = {
            "id": d,
            "title": d.replace("lab-", "Lab ").replace("-", " ").title(),
            "readme": readme_content,
            "files": files_dict
        }
    return labs


def build():
    os.makedirs(PORTAL_DIR, exist_ok=True)
    print("Compiling Enterprise Blockchain Security Web Portal Data...")

    data = {
        "build_timestamp": int(time.time()),
        "meta": {
            "total_canonical_units": 32,
            "total_review_units": 8,
            "total_labs": 8,
            "total_threat_vectors": 221,
            "total_controls": 206
        },
        "modules": {
            "0": {"en": "Module 0: DLT & Digital Asset Fundamentals", "tr": "Modül 0: Finansal Kurumlar İçin DLT Temelleri"},
            "1": {"en": "Module 1: Threat Landscape & Security Architecture", "tr": "Modül 1: Tehdit Ortamı ve Güvenlik Mimarisi"},
            "2": {"en": "Module 2: Institutional Custody & Key Management", "tr": "Modül 2: Kurumsal Saklama ve Anahtar Yönetimi"},
            "3": {"en": "Module 3: Secure Infrastructure & Zero-Trust Nodes", "tr": "Modül 3: Güvenli Altyapı ve Sıfır Güven Düğümler"},
            "4": {"en": "Module 4: Smart Contracts, Oracles & Middleware", "tr": "Modül 4: Akıllı Sözleşmeler, Oracle ve Ara Katman"},
            "5": {"en": "Module 5: Governance, Risk & Compliance (GRC)", "tr": "Modül 5: Yönetişim, Risk ve Düzenleyici Uyum (GRC)"},
            "6": {"en": "Module 6: SecOps, Monitoring & Incident Response", "tr": "Modül 6: SecOps, İzleme ve Olay Müdahalesi"},
            "B": {"en": "Bonus Module: Enterprise Threat Modeling (STRIDE-LM)", "tr": "Bonus Modül: Kurumsal Tehdit Modellemesi (STRIDE-LM)"}
        },
        "units": {
            "en": compile_units("en"),
            "tr": compile_units("tr")
        },
        "reviews": {
            "en": compile_reviews("en"),
            "tr": compile_reviews("tr")
        },
        "tracking": {
            "en": compile_tracking("en"),
            "tr": compile_tracking("tr")
        },
        "labs": compile_labs()
    }

    out_file = os.path.join(PORTAL_DIR, "portal_data.js")
    with open(out_file, "w", encoding="utf-8") as fp:
        fp.write("window.PORTAL_DATA = ")
        json.dump(data, fp, ensure_ascii=False)
        fp.write(";\n")

    print(f" -> Successfully compiled portal data: {out_file} ({os.path.getsize(out_file) // 1024} KB)")


if __name__ == "__main__":
    build()
