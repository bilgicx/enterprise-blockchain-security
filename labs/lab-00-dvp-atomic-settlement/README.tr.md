# Lab 0: DvP Atomik Takas, Likidite Kurtarma (LSM) ve Basel BCBS SCO60 Sermaye Motoru

## 1. Yönetici Özeti ve Kurumsal Bankacılık Senaryosu

Geleneksel finansal piyasalarda (TradFi), menkul kıymet takası (MKK/CSD) ile nakit mutabakatı (Merkez Bankası RTGS / EFT) farklı defterler üzerinde yürütülür. Bu ayrım, bacaklardan birinin gerçekleşip diğerinin başarısız olması durumunda anapara kaybı riskini (**Herstatt Riski**) doğurur. Finansal kurumlar Dağıtık Defter Teknolojisine (DLT) geçerken, hatalı kurgulanan akıllı sözleşmeler veya doğrulanmamış köprüler kritik zafiyetlere yol açar:
- **Bacak Senkronizasyon Kaybı (`TH-01.1`):** Nakit bacağı B Ağı üzerinde kesinleşirken, A Ağı üzerindeki tokenize tahvilin gaz tükenmesi veya ağ bölünmesi nedeniyle kilitli kalması.
- **Takas Öncesi Likidite Kilitleme Saldırısı / Griefing (`TH-01.3`):** Kötü niyetli bir karşı tarafın büyük hacimli bir DvP emri başlatarak bankanın Yüksek Kaliteli Likit Varlıklarını (HQLA) emanet (escrow) sözleşmesinde kilitlemesi ve nakit bacağını göndermeyerek bankayı gün içi likidite krizine sokması.
- **Gün İçi Brüt Takas Kilitlenmesi / Gridlock (`TH-01.6`):** Saf DvP Model 1 (Brüt-Brüt) yapısında bankalar arasındaki döngüsel borçların (Banka A $\to$ Banka B $\to$ Banka C $\to$ Banka A) gün içi nakit tamponlarının yetersizliği nedeniyle tüm piyasayı kilitlemesi.
- **Basel BCBS SCO60 Cezai Sermaye Yükümlülüğü:** Basel Komitesi'nin kripto varlık standartları (**BCBS SCO60**) uyarınca, tokenize edilmiş bir tahvil koşulsuz hukuki takas kesinliğine (PRIMA) veya iflastan korunmuş (bankruptcy-remote) saklama ayrımına sahip değilse **Grup 1a** statüsünü kaybeder ve **Grup 2** kapsamına alınarak **%1250 risk ağırlığına** (bire bir %100 sermaye kesintisi) tabi tutulur.

---

## 2. Adım Adım Mimari İşleyiş

```mermaid
sequenceDiagram
    autonumber
    participant BankA as Banka A (Satıcı)
    participant DvP as DvP Atomik Motoru (2PC & LSM)
    participant RTGS as Merkez Bankası RTGS (TARGET2 / EFT)
    participant BankB as Banka B (Alıcı)

    BankA->>DvP: 1. Tokenize Tahvili (GOVT_BOND_2030) Kriptografik Emanete Kilitle
    BankB->>DvP: 2. DvP Talimatı Gönder ve Nakit / RTGS Tetikleyicisini Bağla
    alt Model 1 Doğrudan Brüt-Brüt Atomik Takas
        DvP->>DvP: 3a. Ön Koşulları Doğrula (Bakiye ve Menkul Kıymet Kontrolü)
        DvP->>BankB: 4a. Eşzamanlı Menkul Kıymet Teslimi
        DvP->>BankA: 4b. Eşzamanlı Nakit Alacak Kaydı (SHA-256 Takas Özeti)
    else Döngüsel Gün İçi Likidite Kilitlenmesi (A -> B -> C -> A)
        DvP->>DvP: 3b. Yönlü Döngü Tespiti Çalıştır (DFS Çok Taraflı Netleştirme)
        DvP->>DvP: 4c. Nakit Bacaklarını Netleştir ve Menkul Kıymetleri Brüt Devret
    else Karşı Taraf Temerrüdü / Zaman Kilidi Dolumu
        DvP->>BankA: 3c. Deterministik Otomatik İade (CPMI-IOSCO PFMI İlke 8)
    end
```

### Laboratuvardaki Kod Bileşenleri

1. **`dvp_engine.py` (`DvPEngine` Sınıfı):**
   - `execute_model_1_atomic_settlement()`: İki Aşamalı Taahhüt (2PC) durum geçişini uygular. 1. Aşamada hem satıcının menkul kıymet bakiyesini hem de alıcının nakit bakiyesini doğrular; 2. Aşamada her iki bacağı aynı anda atomik olarak devreder ve `SHA-256` tabanlı takas kesinlik sertifikası üretir.
   - `process_timeout_refund()`: **CPMI-IOSCO PFMI İlke 8** uyarınca deterministik zaman kilitlerini denetler; karşı taraf süresi içinde fonlama yapmazsa emanetteki menkul kıymetleri otomatik olarak satıcıya iade eder.
   - `solve_liquidity_gridlock_lsm()`: Bekleyen takas talimatlarından yönlü bir graf (directed graph) oluşturur ve Derinlik Öncelikli Arama (DFS) ile döngüsel borçları tespit ederek dışarıdan nakit enjeksiyonuna gerek kalmadan atomik olarak netleştirir.
   - `verify_rtgs_central_bank_callback()`: Merkez Bankası RTGS sistemlerinden (TARGET2, Fedwire, TCMB EFT) gelen geri çağırım (callback) mesajlarının `HMAC-SHA256` imzasını doğrular; sahte mesajlarda işlemi derhal reddeder (`FAIL-CLOSED`).
2. **`basel_capital_verifier.py` (`BaselBCBS60Verifier` Sınıfı):**
   - `evaluate_asset()`: Tokenize geleneksel varlıkları (`GROUP_1A`), stablecoin'leri (`GROUP_1B`) ve teminatsız/uyumsuz varlıkları (`GROUP_2`) değerlendirir. Hukuki takas kesinliği, saklama ayrımı ve **20 baz puan (bps)** fiyat sapması testini uygular.

---

## 3. Otomatize Doğrulama Test Senaryoları (`5/5 Test`)

| Test Kodu | Test Fonksiyonu | Önlenen Tehdit | Beklenen Güvenlik Sonucu |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_dvp_model_1_atomic_settlement` | `TH-01.1`, `TH-01.2` | 50 adet `GOVT_BOND_2030` tahvili ve 5.000.000 € nakdin bacak kayması olmadan eşzamanlı el değiştirmesi. |
| **TEST 2** | `test_dvp_model_1_timeout_refund` | `TH-01.3` (Likidite Griefing) | Fonlanmayan emrin reddedilmesi ve 60 saniyelik zaman aşımı sonunda varlığın otomatik iadesi. |
| **TEST 3** | `test_liquidity_saving_mechanism_netting` | `TH-01.6` (Gün İçi Kilitlenme) | Banka A, B ve C arasındaki 10 Milyon €'luk döngüsel kilitlenmenin yalnızca 500 bin € nakit tamponuyla LSM üzerinden çözülmesi. |
| **TEST 4** | `test_rtgs_central_bank_trigger_and_rollback` | `TH-01.7` (RTGS Desenkronizasyonu) | Sahte Merkez Bankası imzasının (`deadbeef...`) reddedilmesi ve geçerli HMAC imzasıyla takasın tamamlanması. |
| **TEST 5** | `test_basel_bcbs60_capital_adequacy` | BCBS SCO60 İhlali | Uyumlu tahvilde %20 risk ağırlığı (160 bin € sermaye); hukuki kesinliği olmayan tahvilde **%1250 risk ağırlığı** (10 Milyon € cezai sermaye). |

---

## 4. Çalıştırma Komutu

Test paketini depo kök dizininden doğrudan çalıştırabilirsiniz:

```bash
python3 labs/lab-00-dvp-atomic-settlement/verify_lab_00.py
```
