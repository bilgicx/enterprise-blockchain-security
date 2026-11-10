#!/usr/bin/env python3
"""
Bonus Lab: Programmatic Threat Modeling as Code (TMaC) Engine
Builds institutional DLT topology graphs, evaluates trust boundary crossings,
and executes automated STRIDE-LM security rule evaluations.
"""

from typing import Dict, List, Set, Any, Optional
import json
import time

class TrustBoundary:
    def __init__(self, name: str, trust_level: int):
        self.name = name
        self.trust_level = trust_level

class Component:
    def __init__(self, name: str, boundary: TrustBoundary, is_hardened: bool = False):
        self.name = name
        self.boundary = boundary
        self.is_hardened = is_hardened

class DataFlow:
    def __init__(
        self,
        name: str,
        source: Component,
        destination: Component,
        protocol: str,
        is_outbound_only: bool = False,
        is_encrypted: bool = True
    ):
        self.name = name
        self.source = source
        self.destination = destination
        self.protocol = protocol
        self.is_outbound_only = is_outbound_only
        self.is_encrypted = is_encrypted

    @property
    def crosses_boundary(self) -> bool:
        return self.source.boundary.name != self.destination.boundary.name

class DLTThreatModel:
    def __init__(self, name: str):
        self.name = name
        self.boundaries: Dict[str, TrustBoundary] = {}
        self.components: Dict[str, Component] = {}
        self.flows: List[DataFlow] = []

    def add_boundary(self, name: str, trust_level: int) -> TrustBoundary:
        b = TrustBoundary(name, trust_level)
        self.boundaries[name] = b
        return b

    def add_component(self, name: str, boundary_name: str, is_hardened: bool = False) -> Component:
        b = self.boundaries[boundary_name]
        c = Component(name, b, is_hardened)
        self.components[name] = c
        return c

    def add_dataflow(
        self,
        name: str,
        src_name: str,
        dst_name: str,
        protocol: str,
        is_outbound_only: bool = False,
        is_encrypted: bool = True
    ) -> DataFlow:
        src = self.components[src_name]
        dst = self.components[dst_name]
        f = DataFlow(name, src, dst, protocol, is_outbound_only, is_encrypted)
        self.flows.append(f)
        return f

    def evaluate_stride_lm(self) -> List[Dict[str, Any]]:
        """Evaluates STRIDE-LM rules across all components and flows."""
        findings = []

        # Rule 1: Boundary Crossing Encryption Check (Tampering / Info Disclosure)
        for flow in self.flows:
            if flow.crosses_boundary:
                if not flow.is_encrypted or flow.protocol not in ["mTLS 1.3", "WireGuard / mTLS", "PKCS#11 / Vsock", "mTLS gRPC"]:
                    findings.append({
                        "id": "SEC-T-01",
                        "threat_category": "Tampering / Information Disclosure",
                        "severity": "CRITICAL",
                        "target": flow.name,
                        "description": f"Flow '{flow.name}' crosses boundary '{flow.source.boundary.name}' -> '{flow.destination.boundary.name}' without approved mTLS 1.3 encryption!"
                    })

        # Rule 2: Inbound Traffic to Air-Gapped Subnets (Denial of Service / Elevation)
        for flow in self.flows:
            if flow.destination.boundary.name == "Air-Gapped Validator VPC":
                if not flow.is_outbound_only and flow.source.boundary.name != "Air-Gapped Validator VPC":
                    findings.append({
                        "id": "SEC-D-02",
                        "threat_category": "Denial of Service / Lateral Ingress",
                        "severity": "CRITICAL",
                        "target": flow.destination.name,
                        "description": f"Component '{flow.destination.name}' in air-gapped subnet accepts direct inbound connection from '{flow.source.name}' in '{flow.source.boundary.name}'!"
                    })

        # Rule 3: Key Custody Protection (Spoofing / Elevation)
        for name, comp in self.components.items():
            if "HSM" in name or "Signer" in name:
                if not comp.is_hardened:
                    findings.append({
                        "id": "SEC-E-03",
                        "threat_category": "Elevation of Privilege / Key Theft",
                        "severity": "HIGH",
                        "target": comp.name,
                        "description": f"Cryptographic signing component '{comp.name}' is not marked as FIPS hardened!"
                    })

        return findings

    def export_dora_dossier(self, commit_sha: str = "7a0b25042e88a") -> Dict[str, Any]:
        """Generates DORA Article 8 verifiable ICT risk assessment export."""
        findings = self.evaluate_stride_lm()
        return {
            "dora_article_8_dossier": {
                "system_name": self.name,
                "commit_lineage_sha": commit_sha,
                "timestamp": int(time.time()),
                "total_components": len(self.components),
                "total_trust_boundaries": len(self.boundaries),
                "total_data_flows": len(self.flows),
                "active_threat_findings_count": len(findings),
                "compliance_status": "COMPLIANT" if len(findings) == 0 else "NON_COMPLIANT",
                "findings": findings
            }
        }
