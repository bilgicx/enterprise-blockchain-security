# Lab 5: Sıfır Bilgi Rezerv Kanıtı (ZK-PoR) ve GDPR Madde 17 / KVKK Madde 7 Kriptografik Silme (Crypto-Shredding)

## 1. Yönetici Özeti ve Kurumsal Bankacılık Senaryosu

Dijital varlık saklama hizmeti sunan veya tokenize mevduat ihraç eden finansal kurumlar, birbiriyle çelişiyor gibi görünen iki katı yasal zorunluluğu aynı anda karşılamak zorundadır:
1. **Müşteri Sırrını İفşa Etmeden Doğrulanabilir Ödeme Gücü (MiCA Başlık III/IV, SPK Md. 35/B-C ve BDDK Md. 73):** Saklama kuruluşu, zincir üstü kasa rezervlerinin toplam müşteri yükümlülüklerinden büyük veya eşit olduğunu ($\text{Varlıklar}_{\text{Kasa}} \ge \sum \text{Yükümlülükler}_i$) bireysel müşteri bakiyelerini ifşa etmeden kanıtlamalı ve kötü niyetli bir operatörün toplam borcu düşük göstermek için negatif bakiyeli sahte hesap eklemesini (**Negatif Bakiye Taşma Saldırısı / `TH-54.1`**) matematiksel olarak engellemelidir.
2. **Unutulma Hakkı vs. Blokzincir Değişmezliği (GDPR Madde 17 ve 6698 Sayılı KVKK Madde 7):** Değiştirilemez (immutable) bir blokzincirinden geçmiş bloklar silinemeyeceği için, kişisel verilerin (PII) açık metin veya tuzsuz özet (hash) olarak zincire yazılması doğrudan yasa ihlalidir (`TH-53.1`).

Bu laboratuvar; **Sıfır Bilgi Merkle Toplam Ağacı (Merkle Sum Tree) Rezerv Kanıtı Motoru**, **Çift Onaylı Kriptografik İmha Kasası** (`PKCS#11 C_DestroyObject`) ve **Basel BCBS SCO60 20 bps Baz Riski İzleyicisini** uygular.

---

## 2. Adım Adım Mimari İşleyiş

```mermaid
flowchart LR
    subgraph PoR ["1. ZK Merkle Toplam Ağacı (Rezerv Kanıtı)"]
        L1["Müşteri A: $5M (256-bit Tuz)"]
        L2["Müşteri B: $12M (256-bit Tuz)"]
        Root["Merkle Kök Toplamı: $17M <= Kasa Rezervi ($20M)"]
        L1 & L2 -->|"Negatif Olmama Menzil Kontrolü (>= 0)"| Root
    end

    subgraph Shred ["2. GDPR Md. 17 / KVKK Md. 7 Kriptografik Silme"]
        OnChain["Zincir Üstü Taahhüt: H(MüşteriID || Tuz)"]
        OffChain["Zincir Dışı AES-256-GCM Şifreli Veri"]
        HSM["HSM Müşteri Özel Anahtarı (DPO + CISO Onayı)"]
        HSM -.->|"C_DestroyObject Anahtar İmhası"| OffChain
    end
```

### Laboratuvardaki Kod Bileşenleri

1. **`zk_por_engine.py` (`MerkleSumTreeEngine` ve `BaselBasisRiskMonitor`):**
   - Her yaprak ve ara düğüm toplamasında 64-bit işaretsiz tam sayı menzil kontrolü ($0 \le v_i < 2^{64}$) uygulayarak negatif bakiye enjeksiyonunu (`TH-54.1`) engeller.
   - Her müşteri yaprağında 256-bit kriptografik körleme tuzu (blinding salt) kullanarak kardeş düğümlerin bakiyesini sızdırmadan kapsama kanıtı (inclusion proof) üretir.
   - **İki Kademeli PoR Devre Kesici:** Rezerv sapması **25 bps** (`%0.25`) sınırını aşarsa `TIER_1_WARNING` uyarısı, **100 bps** (`%1.00`) sınırını aşarsa `TIER_2_HARD_PAUSE` acil durdurma tetikler.
2. **`crypto_shredding_vault.py` (`CryptoShreddingVault`):**
   - Zincir üzerine hiçbir kişisel veri (PII) yazmaz; zincir dışı KYC kayıtlarını ise HSM içindeki müşteri bazlı tekil `HKDF-SHA256` anahtarlarıyla şifreler.
   - Anahtar sıfırlama (`C_DestroyObject`) işlemi için **Veri Koruma Görevlisi (DPO) + CISO** çift imzasını zorunlu tutarak içeriden yapılabilecek sabotaj amaçlı toplu anahtar silme saldırılarını (`TH-53.2`) önler.

---

## 3. Otomatize Doğrulama Test Senaryoları (`6/6 Test`)

| Test Kodu | Doğrulama Testi | Önlenen Tehdit | Beklenen Güvenlik Sonucu |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_merkle_sum_tree_solvency_and_inclusion` | İflas / Müşteri Sırrı İfşası | Kök yükümlülük toplamının kasa rezerviyle uyumu ve körlenmiş müşteri kapsama kanıtı doğrulanır. |
| **TEST 2** | `test_negative_balance_injection_blocked` | `TH-54.1` (Negatif Bakiye Hilesi) | `-5.000.000` değerli sahte yaprak ekleme girişimi negatif olmama kısıtıyla reddedilir. |
| **TEST 3** | `test_staggered_por_circuit_breaker` | Rezerv Erimesi / Oracle Sapması | 50 bps sapmada `TIER_1_WARNING`, 150 bps açıkta `TIER_2_HARD_PAUSE` tetiklenir. |
| **TEST 4** | `test_gdpr_crypto_shredding_right_to_erasure` | `TH-53.1` (KVKK Md. 7 İhlali) | Müşteriye ait HSM anahtarı imha edilerek (`C_DestroyObject`) zincir bütünlüğü bozulmadan veri kalıcı olarak okunamaz hale getirilir. |
| **TEST 5** | `test_unauthorized_shredding_blocked` | `TH-53.2` (İçeriden Sabotaj) | `DPO + CISO` ortak imzası olmadan yapılan tek taraflı anahtar silme girişimi reddedilir. |
| **TEST 6** | `test_basel_bcbs_sco60_basis_risk_monitor` | BCBS SCO60 Grup 2 Cezası | $\le 20\text{ bps}$ sapmada Grup 1b uyumu, $> 20\text{ bps}$ sapmada Grup 2 yeniden sınıflandırma uyarısı doğrulanır. |

---

## 4. Çalıştırma Komutu

```bash
python3 labs/lab-05-zk-por-crypto-shredding/verify_lab_05.py
```
