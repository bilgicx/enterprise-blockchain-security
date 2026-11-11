# Lab 6: 4-Katmanlı Birleşik SIEM Korelasyonu, İşlem Öncesi KYT Kapısı ve ERC-7265 Otomatik Devre Kesici

## 1. Yönetici Özeti ve Kurumsal Bankacılık Senaryosu

Geleneksel banka Güvenlik Operasyon Merkezleri (SOC), yalnızca güvenlik duvarı ve sunucu loglarını izledikleri için zincir üstü akıllı sözleşme istismarlarına, mempool önden koşma (front-running) saldırılarına veya karşılıksız token basımına (unbacked minting) karşı kör kalırlar. Tersine, yalnızca blokzinciri izleyen araçlar ise HSM üzerindeki `PKCS#11` kaba kuvvet denemelerini veya konteyner kaçışlarını (`TH-61.1`) göremezler. Ayrıca acil durum devre kesicisi (`pause()`) tek bir yönetici anahtarına bağlıysa, saldırgan bu anahtarı ele geçirerek bankanın takas sistemini kasıtlı olarak kilitleyebilir (`TH-63.1`).

Bu laboratuvar; **4 Katmanlı Birleşik SIEM Korelasyon Motorunu**, **İşlem Öncesi KYT / FATF Seyahat Kuralı (MASAK Tebliğ No. 21 / IVMS101) Kapısını** ve **ERC-7265 Otomatik Çıkış Sınırlayıcı Devre Kesiciyi** uygular:
- **4 Katmanlı Telemetri Korelasyonu:** Katman 1 (Çekirdek/eBPF Tetragon), Katman 2 (HSM/MPC Enclave), Katman 3 (P2P/JSON-RPC) ve Katman 4 (EVM Mempool ve Olay Logları) verilerini OpenSearch ECS şemasında birleştirir.
- **İşlem Öncesi (Pre-Tx) KYT ve Yaptırım Kapısı:** İşlem MPC kümesinde imzalanmadan önce alıcıyı yaptırım listelerine karşı tarar; KYT servisi yanıt vermezse işlemi otomatik reddeder (`FAIL-CLOSED`).
- **ERC-7265 Çıkış Hızı Sınırlayıcı ve Bölgesel 2/3 Kurtarma Karar Çoğunluğu:** Kasa çıkışları belirlenen eşiği aştığında kontratı otomatik durdurur; yeniden açmak için 3 küresel bölgeden (`EU_FRANKFURT`, `US_NEW_YORK`, `APAC_SINGAPORE`) en az 2'sinin onayı ve **Matematiksel Temizlenme İspatı** gerekir.

---

## 2. Adım Adım Mimari İşleyiş

```mermaid
sequenceDiagram
    autonumber
    participant L1_4 as 4 Katmanlı Telemetri (eBPF, HSM, RPC, EVM)
    participant SIEM as Birleşik SIEM Korelasyon Motoru
    participant KYT as İşlem Öncesi KYT ve IVMS101 Seyahat Kuralı Kapısı
    participant CB as ERC-7265 Akıllı Sözleşme Devre Kesicisi

    L1_4->>SIEM: 1. Sunucu eBPF, HSM PKCS#11 ve EVM Loglarını Akıt
    SIEM->>SIEM: 2. Katmanlar Arası Saldırı Korelasyonu (HSM Hatası + Büyük İhraç)
    SIEM->>CB: 3. Doğrulanmış Acil Durdurma (Pause) Tetikleyicisi Gönder
    CB->>CB: 4. ERC-7265 Çıkış Kesicisini Aç ve Takası Kilitle
    KYT->>KYT: 5. İmza Öncesi Yaptırım ve Seyahat Kuralı Taraması Yap
    Note over CB: Yeniden Açılış İçin 2/3 Bölgesel Karar Çoğunluğu + Matematiksel Temizlenme İspatı Zorunlu
```

### Laboratuvardaki Kod Bileşenleri

1. **`telemetry_parser.py` (`UnifiedSIEMCorrelator`):**
   - Tetragon eBPF (`SYS_PTRACE`), HSM denetim izleri (`CKR_PIN_INCORRECT`), Besu JSON-RPC ve EVM `UnbackedMint` / `FlashLoan` izlerini okuyarak 60 saniyelik kayar pencerede çok aşamalı saldırıları ilişkilendirir.
2. **`circuit_breaker_engine.py` (`ERC7265CircuitBreaker` ve `PreTransactionKYTGate`):**
   - Kurumsal kasa çıkışlarını anlık izler ve kümülatif çıkış belirlenen oranı (örn. TVL'nin %15'i) aştığında sözleşmeyi otomatik olarak `PAUSED_RATE_LIMIT` durumuna geçirir.
   - **Fail-Closed KYT Taraması (`TH-62.1`):** Dış KYT API'si zaman aşımına uğrarsa veya yaptırımlı cüzdan tespit ederse işlemi imzalanmadan durdurur.
   - **2/3 Bölgesel Mikro-Karar Çoğunluğu** ve **Matematiksel Temizlenme İspatı** olmadan devre kesicinin kapatılmasına izin vermez.

---

## 3. Otomatize Doğrulama Test Senaryoları (`6/6 Test`)

| Test Kodu | Doğrulama Testi | Önlenen Tehdit | Beklenen Güvenlik Sonucu |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_4_layer_siem_telemetry_normalization` | `TH-61.1` (İzole Loglar) | eBPF, HSM, RPC ve EVM loglarının standart ECS şemasına dönüştürüldüğü doğrulanır. |
| **TEST 2** | `test_cross_layer_attack_correlation` | Çok Aşamalı Sızma | Zincir dışı HSM PIN hatası ile zincir üstü anormal basım girişiminin tek bir `CRITICAL` alarmda birleştirildiği teyit edilir. |
| **TEST 3** | `test_erc7265_automatic_outflow_circuit_breaker` | Hızlı Kasa Boşaltma | Kümülatif çıkış %15 sınırını aştığında devre kesicinin otomatik tetiklendiği doğrulanır. |
| **TEST 4** | `test_pre_tx_kyt_sanctions_and_fail_closed` | `TH-62.1` (Yaptırım İhlali) | Yaptırımlı cüzdanın engellendiği ve KYT API kesintisinde sistemin `FAIL-CLOSED` kapandığı doğrulanır. |
| **TEST 5** | `test_regional_2_of_3_quorum_unpause` | `TH-63.1` (Tek Anahtar İstismarı) | Tek bölgeden gelen açma isteğinin reddedildiği, yalnızca 2/3 bölgesel onayla açıldığı doğrulanır. |
| **TEST 6** | `test_mathematical_proof_of_eradication_gate` | Erken Yeniden Açılış | Olay sonrası değişmezlik kontrolü (`Varlıklar >= Yükümlülükler`) başarısızsa sistemin açılmasının engellendiği doğrulanır. |

---

## 4. Çalıştırma Komutu

```bash
python3 labs/lab-06-siem-circuit-breaker/verify_siem_engine.py
```
