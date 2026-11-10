# Lab 6: Unified SIEM Telemetry & Automated Circuit Breaker Engine

## Objective
Implement and verify an institutional-grade on-chain and off-chain security operations telemetry engine that correlates 4-layer blockchain events (eBPF host kernel, P2P consensus metrics, FIPS HSM audit syslog, on-chain ABI events), executes granular asymmetric pausing, manages two-tiered flash-freezes, and generates automated DORA Article 17 incident notifications.

## Architecture

```text
[Layer 1: Tetragon eBPF]   [Layer 2: QBFT Metrics]   [Layer 3: HSM Syslog]   [Layer 4: ABI Events]
            \                        |                         |                      /
             +-----------------------+-------------------------+---------------------+
                                                 |
                                                 v
                                  +-----------------------------+
                                  |   TelemetryParser (ECS)     |
                                  +--------------+--------------+
                                                 |
                                                 v
                                  +-----------------------------+
                                  |    CircuitBreakerEngine     |
                                  |  - Anomaly Outflow Detector |
                                  |  - Equivocation Defense     |
                                  |  - Asymmetric Pause Matrix  |
                                  +--------------+--------------+
                                                 |
                       +-------------------------+-------------------------+
                       |                                                   |
             [Tier 1: Soft Freeze]                               [Tier 2: Hard Lock]
       - 30-Min Auto-Expiring Timer                         - Requires 3-of-5 Cold Multi-Sig
       - Withdrawals Paused; Deposits Open                  - DORA Article 17 Report Generated (<4h)
```

## Lab Files
- `telemetry_parser.py`: Multi-layer telemetry normalizer converting raw system inputs into Elastic Common Schema (ECS) standard payloads.
- `circuit_breaker_engine.py`: Autonomous correlation engine, two-tiered circuit breaker state machine, and DORA Article 17 JSON generator.
- `verify_siem_engine.py`: Executable 6-stage test harness verifying normal baseline stability, equivocation defense, asymmetric pausing, auto-expiry, multi-sig escalation, and DORA statutory reporting.

## Verification
Execute the test harness:
```bash
python3 verify_siem_engine.py
```

All 6 test stages must pass with `SUCCESS`.
