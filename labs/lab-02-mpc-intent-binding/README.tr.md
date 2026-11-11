# Lab 2: Uçtan Uca Kriptografik Niyet Bağlama (Intent Binding) ve MPC-TSS Politika Motoru

## 1. Yönetici Özeti ve Kurumsal Bankacılık Senaryosu

Kurumsal dijital varlık saklama sistemlerindeki en yıkıcı saldırı vektörlerinden biri, saldırganın **Ana Bankacılık Uygulama Sunucusunu veya Ara Katman (Middleware) API'sini** ele geçirerek (`TH-02.4`), işlem verisindeki alıcı adresini kendi cüzdan adresiyle değiştirmesi ve bunu otomatik **MPC-TSS veya HSM İmza Kümesine** göndermesidir. Eğer imza kümesi yalnızca API anahtarını kontrol edip ham işlem özetini imzalarsa (**Kör İmzalama / Blind Signing**), kurumun hazinesi saniyeler içinde boşaltılabilir.

Bu laboratuvar, **Uçtan Uca Kriptografik Niyet Bağlama (Intent Binding)** mimarisini **Katman 1 Politika Motoru** ve **2/3 Eşik İmzası (MPC-TSS)** kümesi ile birlikte uygular:
- **Hazine Yetkilisi Donanım Onayı (FIDO2 / WebAuthn + EIP-712):** Hazine operasyon yetkilileri, işlem parametrelerini (alıcı, tutar, ağ, nonce) fiziksel donanım anahtarları üzerinde insan tarafından okunabilir yapılandırılmış veri (EIP-712) olarak imzalar.
- **Sıfır Güven Politika Motoru Doğrulaması:** Ara katman sunucusuna güvenmeksizin işlem alanlarından kanonik EIP-712 özetini yeniden hesaplar, yetkilinin eliptik eğri (`secp256k1` Schnorr) imzasını doğrular, 72 saatlik beyaz liste (whitelist) soğuma süresini ve 60 dakikalık işlem hacim limitlerini (velocity limit) denetler.
- **Yetkilendirilmiş MPC Karar Çoğunluğu Kapısı:** Katman 0 MPC düğümleri, tam işlem özetine bağlı kriptografik Politika Onay Bileti (Policy Ticket) sunulmadıkça imza törenini başlatmayı reddeder.

---

## 2. Adım Adım Mimari İşleyiş

```mermaid
sequenceDiagram
    autonumber
    actor Officer as Hazine Yetkilisi (FIDO2 Donanım Anahtarı)
    participant API as Bankacılık Ara Katmanı (Güvenilmeyen Bölge)
    participant Policy as Katman 1 Politika Motoru (Enclave)
    participant MPC as Katman 0 MPC-TSS Kümesi (2/3 Karar Çoğunluğu)

    Officer->>API: 1. EIP-712 Yapılandırılmış Niyeti İmzala (Alıcı, Tutar, Nonce)
    API->>Policy: 2. İşlem Verisini + Yetkili FIDO2 İmzasını İlet
    Policy->>Policy: 3. Kanonik Özeti Yeniden Hesapla ve Yetkili İmzasını Doğrula
    Policy->>Policy: 4. 72 Saatlik Beyaz Liste ve 60 Dakikalık Hız Limitini Denetle
    alt API Alıcı Adresini Değiştirmiş veya Limit Aşılmışsa
        Policy-->>API: REDDET ve Kritik SOC Alarmı Üret
    else Kriptografik Niyet ve Politikalar Doğrulandıysa
        Policy->>MPC: 5. İmzalı Politika Onay Bileti (Policy Ticket) Üret
        MPC->>MPC: 6. 2/3 Eşik İmzalama Törenini Yürüt
        MPC-->>Officer: 7. Geçerli 64-Bayt Zincir Üstü İmzayı Döndür
    end
```

### Laboratuvardaki Kod Bileşenleri

1. **`crypto_utils.py`:** Hiçbir harici kütüphane (`pip`) gerektirmeyen saf Python `secp256k1` eliptik eğri nokta aritmetiği ve Schnorr imza üretimi/doğrulaması.
2. **`intent_binding.py`:** Alıcı adresi, tutar, zincir ID ve tekrar oynatma (replay) koruma sayacını (nonce) deterministik EIP-712 yapısında birleştirerek Hazine Yetkilisinin donanım anahtarıyla imzalar.
3. **`policy_engine.py`:** Üç zorunlu güvenlik kapısını uygular:
   - Kapı 1: Kriptografik Niyet İmzası Doğrulaması (API üzerinde yapılan Man-in-the-Middle adres değiştirme saldırılarını yakalar).
   - Kapı 2: 72 Saatlik Karşı Taraf Beyaz Liste (Whitelist) Denetimi.
   - Kapı 3: Kayar 60 Dakikalık Kümülatif Hız Limiti (Velocity Limit) Denetimi.
4. **`mock_mpc_signer.py`:** Parçalı imzaları birleştirmeden önce Politika Motorunun kriptografik onay biletini doğrulayan 2/3 dağıtık anahtar payı kümesi.

---

## 3. Otomatize Doğrulama Test Senaryoları (`4/4 Test`)

| Test Kodu | Test Senaryosu | Önlenen Tehdit | Beklenen Güvenlik Sonucu |
| :--- | :--- | :--- | :--- |
| **TEST 1** | **Meşru Kurumsal Takas İşlemi** | Normal Operasyon | Geçerli FIDO2 niyet imzası + beyaz listedeki alıcı + limit dahilindeki tutar ile 64-baytlık geçerli MPC imzası üretilir. |
| **TEST 2** | **Ele Geçirilmiş API Veri Değiştirme Saldırısı** | `TH-02.4` (API Payload Swap) | Ara katman sunucusu yolda alıcı adresini değiştirir; Politika Motoru imza uyuşmazlığını yakalar ve işlemi iptal eder. |
| **TEST 3** | **Saatlik Hız Limiti (Velocity) Aşımı** | İçeriden Tehdit / Hızlı Boşaltma | Geçerli imzaya sahip olsa dahi saatlik kümülatif limiti aşan işlem Politika Motoru tarafından otomatik engellenir. |
| **TEST 4** | **MPC Kümesine Doğrudan Erişim (Bypass) Girişimi** | Yanal Hareket (Lateral Movement) | Politika Motoru bileti olmadan doğrudan MPC düğümlerine gönderilen imza isteği reddedilir (`FAIL-CLOSED`). |

---

## 4. Çalıştırma Komutu

```bash
python3 labs/lab-02-mpc-intent-binding/test_harness.py
```
