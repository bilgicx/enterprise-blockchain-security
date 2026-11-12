#!/usr/bin/env python3
"""
Enterprise Blockchain Security Portal: Content Ingestion & Compiler
Compiles all 32 Canonical Units (EN/TR), all Tracking documents (EN/TR),
and all 8 Companion Labs (with pure EN/TR guides and live captured test outputs)
into portal_data.js. Excludes historical Review archives from the portal UI.
"""

import os
import re
import sys
import json
import time
import subprocess

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTAL_DIR = os.path.join(REPO_ROOT, "portal")
sys.path.insert(0, PORTAL_DIR)
from quiz_data import UNIT_QUIZZES, MODULE_EXAMS
from glossary_data import GLOSSARY_TERMS

LAB_METADATA = {
    "lab-00-dvp-atomic-settlement": {
        "code": "Lab 0",
        "module": "0",
        "test_count": 5,
        "runner": "verify_lab_00.py",
        "en_title": "Lab 0: DvP Atomic Settlement, LSM Netting & Basel BCBS SCO60",
        "tr_title": "Lab 0: DvP Atomik Takas, LSM Netleştirme ve Basel BCBS SCO60",
        "en_summary": "Two-Phase Commit (2PC) atomic DvP swaps, CPMI-IOSCO timeout auto-refunds, directed cycle-detection LSM netting, Central Bank RTGS callbacks, and Basel Group 1a/1b/2 (1250% RW) capital engine.",
        "tr_summary": "İki aşamalı taahhüt (2PC) atomik DvP takası, CPMI-IOSCO zaman kilitli otomatik iade, döngüsel likidite kurtarma (LSM) netleştirmesi, Merkez Bankası RTGS geri çağırımı ve Basel BCBS SCO60 (%1250 RW) sermaye motoru."
    },
    "lab-01-consensus-bft-simulation": {
        "code": "Lab 1",
        "module": "1",
        "test_count": 5,
        "runner": "verify_lab_01.py",
        "en_title": "Lab 1: BFT Consensus State Machine, Slashing & Sentry Defense",
        "tr_title": "Lab 1: BFT Konsensüs Durum Makinesi, Slashing ve Sentry Savunması",
        "en_summary": "QBFT/IBFT 3f+1 state machine, 2f+1 Finality Certificates, cryptographic equivocation (double-signing) slashing, Zero-Trust Sentry mTLS firewall, and 33% fault tolerance boundary.",
        "tr_summary": "QBFT/IBFT 3f+1 durum makinesi, 2f+1 Kesinlik Sertifikası, çift imza (equivocation) hile kanıtı ve ihracı, Sıfır Güven Sentry mTLS güvenlik duvarı ve %33 Bizans hata toleransı sınırı."
    },
    "lab-02-mpc-intent-binding": {
        "code": "Lab 2",
        "module": "2",
        "test_count": 4,
        "runner": "test_harness.py",
        "en_title": "Lab 2: Cryptographic Intent Binding & MPC-TSS Policy Engine",
        "tr_title": "Lab 2: Kriptografik Niyet Bağlama ve MPC-TSS Politika Motoru",
        "en_summary": "Pure-Python secp256k1 Schnorr cryptography, FIDO2/WebAuthn EIP-712 structured intent binding, 72h whitelist & 60m velocity policy gates, and 2-of-3 threshold signing.",
        "tr_summary": "Saf Python secp256k1 Schnorr kriptografisi, FIDO2/WebAuthn EIP-712 yapılandırılmış niyet bağlama, 72 saatlik beyaz liste ve saatlik hız limiti kapıları ile 2/3 eşik imzalama."
    },
    "lab-03-besu-sentry-cluster": {
        "code": "Lab 3",
        "module": "3",
        "test_count": 4,
        "runner": "verify_cluster.py",
        "en_title": "Lab 3: Hyperledger Besu Sentry Cluster & EIP-3076 Slashing Protection",
        "tr_title": "Lab 3: Hyperledger Besu Sentry Kümesi ve EIP-3076 Slashing Koruması",
        "en_summary": "4-Validator Besu QBFT Docker microsegmentation (internal validator-net), dual-homed Sentry proxies, static enode permissions, and EIP-3076 monotonic high-water mark database.",
        "tr_summary": "4 doğrulayıcılı Besu QBFT Docker ağ mikrosegmentasyonu (izole validator-net), çift bacaklı Sentry proxy'ler, statik enode izin listesi ve EIP-3076 monotonik sayaç koruması."
    },
    "lab-04-erc3643-verification": {
        "code": "Lab 4",
        "module": "4",
        "test_count": 5,
        "runner": "test_invariants.py",
        "en_title": "Lab 4: ERC-3643 (T-REX) Token, Certora CVL & 10k Invariant Fuzzing",
        "tr_title": "Lab 4: ERC-3643 (T-REX) Token, Certora CVL ve 10k Değişmezlik Fuzzing",
        "en_summary": "Production Solidity ERC-3643 token with ONCHAINID KYC, 50k gas sandboxed compliance hooks, EIP-1153 transient storage mutex, Certora formal spec, and 10,000-run stateful fuzzing.",
        "tr_summary": "ONCHAINID KYC doğrulamalı Solidity ERC-3643 kontratı, 50k gaz korumalı uyum kancası, EIP-1153 geçici depolama kilidi, Certora biçimsel doğrulama ve 10.000 adımlı değişmezlik testi."
    },
    "lab-05-zk-por-crypto-shredding": {
        "code": "Lab 5",
        "module": "5",
        "test_count": 6,
        "runner": "verify_lab_05.py",
        "en_title": "Lab 5: ZK Proof of Reserve (Merkle Sum Tree) & GDPR/KVKK Crypto-Shredding",
        "tr_title": "Lab 5: Sıfır Bilgi Rezerv Kanıtı (ZK-PoR) ve GDPR/KVKK Kriptografik Silme",
        "en_summary": "Blinded Merkle Sum Tree solvency verification blocking negative balance underflows, staggered PoR circuit breakers, DPO+CISO dual-quorum HSM key destruction (C_DestroyObject), and BCBS 20 bps monitor.",
        "tr_summary": "Negatif bakiye hilesini önleyen körlenmiş Merkle Toplam Ağacı rezerv kanıtı, kademeli PoR devre kesicisi, DPO+CISO çift onaylı HSM anahtar imhası (C_DestroyObject) ve Basel 20 bps izleyici."
    },
    "lab-06-siem-circuit-breaker": {
        "code": "Lab 6",
        "module": "6",
        "test_count": 6,
        "runner": "verify_siem_engine.py",
        "en_title": "Lab 6: 4-Layer SIEM Correlation, Pre-Tx KYT & ERC-7265 Circuit Breaker",
        "tr_title": "Lab 6: 4-Katmanlı SIEM Korelasyonu, İşlem Öncesi KYT ve ERC-7265 Devre Kesici",
        "en_summary": "Cross-layer telemetry correlation (eBPF, HSM, RPC, EVM), fail-closed pre-transaction KYT & Travel Rule (IVMS101) gate, ERC-7265 rate-limited circuit breaker, and 2-of-3 regional unpause quorum.",
        "tr_summary": "4 katmanlı telemetri korelasyonu (eBPF, HSM, RPC, EVM), fail-closed işlem öncesi KYT ve Seyahat Kuralı (IVMS101) kapısı, ERC-7265 otomatik devre kesici ve 2/3 bölgesel kurtarma çoğunluğu."
    },
    "lab-bonus-threat-modeling": {
        "code": "Bonus Lab",
        "module": "B",
        "test_count": 7,
        "runner": "verify_threat_model.py",
        "en_title": "Bonus Lab: Threat Modeling as Code (TMaC) & FAIR-CAM Monte Carlo Engine",
        "tr_title": "Bonus Lab: Kod Olarak Tehdit Modelleme (TMaC) ve FAIR-CAM Monte Carlo Motoru",
        "en_summary": "8-Boundary programmatic DFD graph, automated STRIDE-LM & Hague PRIMA rule engine, 10,000-run FAIR-CAM Monte Carlo VaR 99% capital simulator, adversary ROI inversion, and SLSA L3 gate.",
        "tr_summary": "8 güven sınırlı programatik DFD grafiği, otomatik STRIDE-LM ve Lahey PRIMA kural motoru, 10.000 iterasyonlu FAIR-CAM Monte Carlo VaR %99 sermaye simülatörü ve SLSA Seviye 3 CI/CD kapısı."
    }
}


def extract_metadata(content: str, default_id: str, default_title: str) -> dict:
    title = default_title
    m_title = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if m_title:
        title = m_title.group(1).strip()

    threats = re.findall(r'\|\s*\*\*(TH-[A-Z0-9\.\-]+)\*\*', content)
    checklists = re.findall(r'^- \[ \]\s*\*\*(.*?):\*\*\s*(.*)$', content, re.MULTILINE)
    mermaids = re.findall(r'```mermaid\s*\n(.*?)```', content, re.DOTALL)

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


def compile_tracking(lang: str) -> dict:
    tracking_docs = {}
    track_dir = os.path.join(REPO_ROOT, "tracking", lang)
    if not os.path.exists(track_dir):
        return tracking_docs

    for f in sorted(os.listdir(track_dir)):
        if not f.endswith(".md"):
            continue
        doc_key = f[:-3]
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


def compile_executive(lang: str) -> dict:
    exec_docs = {}
    exec_dir = os.path.join(REPO_ROOT, "executive", lang)
    if not os.path.exists(exec_dir):
        return exec_docs

    for f in sorted(os.listdir(exec_dir)):
        if not f.endswith(".md"):
            continue
        doc_key = f[:-3]
        full_path = os.path.join(exec_dir, f)
        with open(full_path, "r", encoding="utf-8") as fp:
            raw = fp.read()

        meta = extract_metadata(raw, doc_key, doc_key.replace("_", " "))
        exec_docs[doc_key] = {
            "key": doc_key,
            "filename": f,
            "path": os.path.relpath(full_path, REPO_ROOT),
            "title": meta["title"],
            "toc": meta["toc"],
            "content": raw
        }
    return exec_docs


def compile_labs() -> dict:
    labs = {}
    labs_dir = os.path.join(REPO_ROOT, "labs")
    if not os.path.exists(labs_dir):
        return labs

    for d in sorted(os.listdir(labs_dir)):
        full_d = os.path.join(labs_dir, d)
        if not os.path.isdir(full_d):
            continue

        meta_info = LAB_METADATA.get(d, {})
        readme_en_path = os.path.join(full_d, "README.en.md")
        readme_tr_path = os.path.join(full_d, "README.tr.md")
        readme_fallback = os.path.join(full_d, "README.md")

        readme_en = ""
        readme_tr = ""
        if os.path.exists(readme_en_path):
            with open(readme_en_path, "r", encoding="utf-8") as fp:
                readme_en = fp.read()
        elif os.path.exists(readme_fallback):
            with open(readme_fallback, "r", encoding="utf-8") as fp:
                readme_en = fp.read()

        if os.path.exists(readme_tr_path):
            with open(readme_tr_path, "r", encoding="utf-8") as fp:
                readme_tr = fp.read()
        else:
            readme_tr = readme_en

        # Execute verification runner to capture live stdout for the interactive console tab
        runner_script = meta_info.get("runner", "")
        test_output = ""
        if runner_script and os.path.exists(os.path.join(full_d, runner_script)):
            try:
                res = subprocess.run(
                    [sys.executable, runner_script],
                    cwd=full_d,
                    capture_output=True,
                    text=True,
                    timeout=15
                )
                test_output = (res.stdout + ("\n" + res.stderr if res.stderr else "")).strip()
            except Exception as exc:
                test_output = f"Error capturing output: {exc}"

        files_dict = {}
        for root, _, fnames in os.walk(full_d):
            for fn in sorted(fnames):
                if fn in ("README.md", "README.en.md", "README.tr.md"):
                    continue
                if fn.endswith((".py", ".sol", ".spec", ".toml", ".yml", ".json")):
                    f_full = os.path.join(root, fn)
                    rel_to_lab = os.path.relpath(f_full, full_d)
                    try:
                        with open(f_full, "r", encoding="utf-8") as sfp:
                            files_dict[rel_to_lab] = sfp.read()
                    except Exception:
                        pass

        labs[d] = {
            "id": d,
            "code": meta_info.get("code", d),
            "module": meta_info.get("module", "0"),
            "test_count": meta_info.get("test_count", 4),
            "runner": runner_script,
            "title": {
                "en": meta_info.get("en_title", d),
                "tr": meta_info.get("tr_title", d)
            },
            "summary": {
                "en": meta_info.get("en_summary", ""),
                "tr": meta_info.get("tr_summary", "")
            },
            "readme": {
                "en": readme_en,
                "tr": readme_tr
            },
            "toc": {
                "en": extract_metadata(readme_en, d, d)["toc"],
                "tr": extract_metadata(readme_tr, d, d)["toc"]
            },
            "test_output": test_output,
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
            "total_labs": 8,
            "total_lab_tests": 42,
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
        "tracking": {
            "en": compile_tracking("en"),
            "tr": compile_tracking("tr")
        },
        "executive": {
            "en": compile_executive("en"),
            "tr": compile_executive("tr")
        },
        "labs": compile_labs(),
        "unit_quizzes": UNIT_QUIZZES,
        "module_exams": MODULE_EXAMS,
        "glossary": GLOSSARY_TERMS
    }

    out_file = os.path.join(PORTAL_DIR, "portal_data.js")
    with open(out_file, "w", encoding="utf-8") as fp:
        fp.write("window.PORTAL_DATA = ")
        json.dump(data, fp, ensure_ascii=False)
        fp.write(";\n")

    print(f" -> Successfully compiled portal data: {out_file} ({os.path.getsize(out_file) // 1024} KB)")


if __name__ == "__main__":
    build()
