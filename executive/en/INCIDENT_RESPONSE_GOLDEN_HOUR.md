# Digital Asset Incident Response: The "Golden Hour" Playbook & Runbook

**Audience:** Security Operations Center (SOC) Lead, Incident Commander, Lead Smart Contract Engineer, CISO, and Legal Counsel.  
**Classification:** Operational Security Runbook (Strict Institutional Readiness)  
**Applicable Frameworks:** EU DORA (Regulation 2022/2554 Art. 17-20), MASAK Law No. 5549, KVKK Art. 12, NIST SP 800-61 Rev. 2.

---

## The Concept of the "Golden Hour" in Digital Assets

In traditional enterprise security, Mean Time to Remediate (MTTR) is measured in hours or days. In DLT environments, **an exploit drains an entire liquidity pool or treasury within 15 to 45 seconds** (the duration of 1 to 3 block times). The **Golden Hour (T+0 to T+60 minutes)** represents the absolute operational window to halt systemic contagion, preserve volatile memory evidence, isolate compromised cryptographic keys, and initiate mandatory regulatory reporting.

```mermaid
timeline
    title Digital Asset Incident Response Golden Hour Timeline
    T+0 to T+5 min : Automated Detection & SIEM Correlation : Cross-layer alerts trigger PagerDuty
    T+5 to T+15 min : Automated Circuit Breaker Trip : ERC-7265 rate limiter trips; multi-sig emergency pause
    T+15 to T+30 min : Key Isolation & Sentry Quarantine : MPC signing tickets revoked; rogue validator egress severed
    T+30 to T+45 min : Zero-Reboot Volatile Forensics : Memory acquisition agent dump; Tetragon eBPF trace export
    T+45 to T+60 min : Regulatory Triage & Legal Reporting : DORA Art. 19 initial notification; MASAK/KVKK reporting
```

---

## Phase 1: T+0 to T+5 Minutes — Automated Detection & Ingestion

### Immediate Triggers (Any single condition activates PagerDuty Level 1):
1. **ERC-7265 Outflow Anomaly:** Cumulative 15-minute vault outflow breaches **15% of Total Value Locked (TVL)**.
2. **SIEM Cross-Layer Correlation:** eBPF detects unexpected ptrace attach on validator node (`SYS_PTRACE`) within 60 seconds of an on-chain flash loan or mint event (`TH-61.1`).
3. **HSM Failure Spike:** Three consecutive `CKR_PIN_INCORRECT` or `CKR_DEVICE_ERROR` alerts from physical HSM cluster (`TH-02.2`).
4. **Mempool Pre-Execution Alert:** Shadow execution detects a pending transaction that inverts contract solvency invariants ($\sum \text{balances} \neq \text{totalSupply}$).

### Incident Commander Checklist (T+0 to T+5):
- [ ] Confirm incident authenticity; discard false positive telemetry.
- [ ] Establish war-room bridge (Signal / Out-of-Band Voice Bridge; never Slack or standard corporate email).
- [ ] Designate roles: **Incident Commander**, **Lead On-Chain Investigator**, **HSM/Infrastructure Lead**, **Regulatory Liaison**.

---

## Phase 2: T+5 to T+15 Minutes — Containment & Circuit Breakers

```mermaid
sequenceDiagram
    autonumber
    participant Mon as SIEM Monitor
    participant MultiSig as 2-of-3 Regional Pause Quorum
    participant Contract as ERC-7265 Circuit Breaker
    participant Relayer as Bridge / RPC Relayer

    Mon->>MultiSig: 1. Dispatch Automated Critical Severity Alert
    MultiSig->>Contract: 2. Broadcast signed pause() transaction
    Contract->>Contract: 3. Transition state to PAUSED_RATE_LIMIT
    Contract-->>Relayer: 4. Emit EmergencyPaused(timestamp, reason)
    Relayer->>Relayer: 5. Sever settlement bridge execution (Fail-Closed)
```

### Action Items:
- [ ] **Trip Smart Contract Circuit Breakers:** Broadcast `pause()` to the token contract or vault via the multi-region 2-of-3 emergency pause keys (`EU_FRANKFURT`, `US_NEW_YORK`, `APAC_SINGAPORE`).
- [ ] **Sever Bridge Relayers:** Trigger API kill-switch on all off-chain relayer nodes, freezing cross-chain bridge withdrawals (`TH-44.1`).
- [ ] **Revoke MPC Signing Tickets:** Invalidate all active Policy Engine tickets; set `mock_mpc_signer` / MPC cluster to rejection mode (`FAIL-CLOSED`).

---

## Phase 3: T+15 to T+30 Minutes — Key Isolation & Sentry Quarantine

- [ ] **Quarantine Compromised Validator Enodes:** Remove compromised node IDs from `permissions_config.toml` across all Sentry DMZ nodes; reload Besu permissions via JSON-RPC.
- [ ] **Enforce EIP-3076 High-Water Mark Freeze:** Verify that standby active-passive validators do NOT reboot with historical sequence heights, preventing double-signing slashing during failover.
- [ ] **HSM Zeroization Assessment:** If physical tamper sensors or hardware enclave memory extraction is suspected, prepare dual-authorization key zeroization (`C_DestroyObject`).

---

## Phase 4: T+30 to T+45 Minutes — Zero-Reboot Volatile Memory Forensics

Never power off or reboot a compromised validator or MPC node; volatile RAM contains decrypted key shares, transient assembly mutex states, and adversary network connections.

### Forensic Procedures:
1. **Volatile Memory Preservation:** Execute live memory acquisition into an isolated forensic storage volume without rebooting the host.
2. **eBPF Security Audit Trace Export:** Collect Tetragon security telemetry logs capturing kernel system calls and ptrace events.
3. **Mempool Snapshot Capture:** Query validator JSON-RPC (`txpool_besuTransactions`) to freeze unconfirmed pending transactions and identify attacker origin addresses.

---

## Phase 5: T+45 to T+60 Minutes — Regulatory Triage & Mandatory Reporting

| Regulatory Authority | Statutory Requirement | Statutory Deadline | Designated Form / Portal |
| :--- | :--- | :--- | :--- |
| **EU Competent Authority (DORA)** | Regulation 2022/2554 Art. 19 | **Initial Notification within 4 hours** of major ICT incident classification | Standardized DORA Incident Reporting Portal (ESMA/EBA/EIOPA template) |
| **SPK (Capital Markets Board)** | 6362 S.K. Art. 35/B (Law 7518) | **Immediate / Same-Day Notification** of client asset disruption | SPK Kurumsal İletişim & Denetim Portalı |
| **BDDK (Banking Regulation)** | Banks IS Regulation Art. 33 | **Within 24 hours** of critical information system breach | BDDK BİS Bilgi Güvenliği Bildirim Ekranı |
| **MASAK (Financial Crimes)** | Law No. 5549 Art. 4 | **Suspicious Transaction Report (ŞİB/SAR)** if theft/money laundering is suspected | MASAK Online ŞİB Bildirim Sistemi |
| **KVKK (Personal Data Protection)** | Law No. 6698 Art. 12 | **Within 72 hours** if customer PII or encrypted identifiers are accessed | KVKK Veri İhlali Bildirim Formu |
