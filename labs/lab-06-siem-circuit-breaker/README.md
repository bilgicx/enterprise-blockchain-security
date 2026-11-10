# Lab 6: Mempool Anomaly Ingestion & Automated Circuit Breaker

## Objective
Simulate a high-frequency on-chain telemetry pipeline that monitors mempool and mined block events, detects anomalous asset velocity or contract state tampering, and triggers an automated multi-signature circuit breaker pause within milliseconds.

## Architecture
- **Web3 Event Ingestion Worker:** Streams block headers, logs, and mempool transactions.
- **Anomaly Detection Engine:** Evaluates velocity spikes and unauthorized admin call patterns.
- **Circuit Breaker Sentinel:** Submits a high-priority gas transaction to trigger smart contract emergency pausing.
