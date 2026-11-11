# Kurumsal DLT Mimari Karar Ağaçları ve Referans Çerçeveleri

**Sınıflandırma:** Teknik Mimari Referans Dokümanı  
**Hedef Kitle:** Sistem Mimarları, Baş Mühendisler, Risk Komiteleri ve Teknik Denetçiler.

---

## Karar Ağacı 1: Kurumsal Anahtar Saklama ve Saklama Mimarisi

```mermaid
flowchart TD
    Start["Yeni Saklama / İmza İş Yükü"] --> Q1{"İşlem hacmi saniyede 500'den fazla mı veya tam otomatize mikro ödeme mi?"}
    
    Q1 -- "Evet" --> Q2{"Varlıklar bankanın özvarlığı mı yoksa müşteri havuzu mu?"}
    Q1 -- "Hayır (Yüksek Değerli Toptan)" --> Q3{"İşlem tutarı 1.000.000 € üzerinde mi veya hazine dengelemesi mi?"}
    
    Q2 -- "Özvarlık / Yüksek Frekans" --> Arch_MPC["MİMARİ-A: Katman 1 Operasyonel MPC-TSS Kümesi\n(Çoklu Bulut Enklavlarında 2/3 CGGMP21)\n60 Dakikalık Kümülatif Hız Limitleri ile"]
    Q2 -- "Müşteri Havuzu" --> Arch_Hybrid["MİMARİ-B: Katman 0/1 Hibrit HSM Korumalı MPC\n(Ana Tohum Payları FIPS 140-3 L3 HSM İçinde)\nİşlem Öncesi KYT Taraması ile"]
    
    Q3 -- "Evet (> 1M € Toptan)" --> Arch_ColdHSM["MİMARİ-C: Katman 0 Hava Boşluklu Soğuk HSM\n(FIPS 140-3 Seviye 4 / CC EAL4+)\nFaraday Kafesi Parçalı Anahtar Törenleri\n& FIDO2 Fiziksel Niyet Doğrulama ile"]
    Q3 -- "Hayır (Standart Takas)" --> Arch_Hybrid
```

### Mimari Karşılaştırma Matrisi

| Nitelik | Saf Bulut KMS / SaaS | Saf Fiziksel HSM (Katman 0) | Dağıtık MPC-TSS (Katman 1) | Hibrit HSM Korumalı MPC |
| :--- | :--- | :--- | :--- | :--- |
| **Sertifikasyon Seviyesi** | FIPS 140-2 Seviye 2/3 | FIPS 140-3 Seviye 3 veya 4 | Yazılım / Enclave (TEE) | Donanım Kökü + Enclave Payı |
| **İmza Gecikmesi** | $< 100\text{ ms}$ | $500\text{ ms} - 2\text{ s}$ | $200 - 450\text{ ms}$ (ağ turları) | $300 - 600\text{ ms}$ |
| **Tek Arıza Noktası** | Bulut kök yöneticisine açık | Uzaktan saldırılara kapalı | Yoktur ($t\text{-of-}n$ uzlaşması şart) | Yoktur (Donanım korumalı) |
| **Regülasyon Uyumu** | Büyük bankalar için yetersiz | **SPK / TÜBİTAK / MiCA Uyumlu** | **DORA / MiCA Uyumlu** | **Küresel Bankacılık Altın Standardı** |

---

## Karar Ağacı 2: Kurumsal Blokzincir Defter Topolojisi ve Konsensüs Seçimi

```mermaid
flowchart TD
    LedgerStart["Konsorsiyum Defter Topolojisi Değerlendirmesi"] --> LQ1{"İş modeli halka açık DeFi likiditesi veya genel birlikte çalışabilirlik gerektiriyor mu?"}
    
    LQ1 -- "Evet" --> LQ2{"Halka açık EVM yürütmesi bankacılık ve müşteri sırrı kanunlarına uygun mu?"}
    LQ1 -- "Hayır (Özel Bankalararası)" --> LQ3{"Konsorsiyum mempool'suz noktadan noktaya gizlilik talep ediyor mu?"}
    
    LQ2 -- "Evet (L2/L3 ile)" --> Topo_Rollup["TOPOLOJİ-A: Kurumsal Validium / Rollup\n(Durum kökleri L1'e, durum farkları egemen DA katmanına)"]
    LQ2 -- "Hayır (Veri Yerelliği Şartı)" --> Topo_Besu["TOPOLOJİ-B: İzinli Hyperledger Besu QBFT\n(İzole Sentry DMZ + ONCHAINID + BDDK Egemen Veri Merkezi)"]
    
    LQ3 -- "Evet (İki Taraflı Tam Gizlilik)" --> Topo_Canton["TOPOLOJİ-C: DAML Canton / R3 Corda\n(Sıfır Mempool, Senkron Alt İşlem Gizliliği)"]
    LQ3 -- "Hayır (Çok Taraflı Yayın)" --> Topo_Besu
```

### Topoloji Karşılaştırma Matrisi

| Boyut | Hyperledger Besu (QBFT) | DAML Canton / R3 Corda | Kurumsal Validium (L2) |
| :--- | :--- | :--- | :--- |
| **Konsensüs Mekanizması** | Bizans Hata Toleranslı ($3f+1$) | Noter / Katılımcı Sıralayıcı | Takas L1'i Üzerinde İspat Doğrulama |
| **Veri Gizlilik Modeli** | Ağ ve Doğrulayıcı Seviyesinde Şifreleme | İki Taraflı Noktadan Noktaya (Bilmesi Gereken Kadar) | Sıfır Bilgi Durum Taahhütleri |
| **Mempool Açıklığı** | Özel P2P Mempool (Gizli İşlem Yöneticisi) | **Sıfır Mempool (Önden Koşma / MEV İmkansız)** | Sıralayıcı kontrollü işlem dizilimi |
| **Hedef Kullanım Alanı** | Tokenize Tahviller, Bankalararası Toptan Takas | Bankalararası Türevler, Teminat Yönetimi | Perakende Sınır Ötesi Havale |

---

## Karar Ağacı 3: Atomik DvP Takas ve Likidite Mimarisi

```mermaid
flowchart TD
    DvPStart["Takas Karşılığı Ödeme (DvP) Tasarımı"] --> DQ1{"Nakit bacağı Merkez Bankası Parası (CeBM) mı yoksa Ticari Banka Parası (CoBM) ile mi takas edilecek?"}
    
    DQ1 -- "Merkez Bankası Parası (CeBM)" --> DQ2{"Merkez Bankası doğrudan zincir üstü toptan CBDC veya tetikleyici token destekliyor mu?"}
    DQ1 -- "Ticari Banka Parası (CoBM)" --> DQ3{"Takas bağımlılıkları döngüsel mi (Banka A -> B -> C -> A)?"}
    
    DQ2 -- "Evet" --> DvP_Model1["DvP Model 1: Gerçek Zamanlı Brüt-Brüt Atomik Takas\n(Eşzamanlı İki Aşamalı Taahhüt / 2PC)"]
    DQ2 -- "Hayır (Klasik TARGET2/EFT)" --> DvP_RTGS["DvP RTGS Tetikleyici Köprüsü\n(Zincir Üstü Varlık Kilidi + Merkez Bankası İmzalı Callback)"]
    
    DQ3 -- "Evet (Döngüsel Kilitlenme)" --> DvP_LSM["DvP Model 2 + LSM Döngü Netleştirmesi\n(Yönlü Döngü Tespiti + Çok Taraflı Takas)"]
    DQ3 -- "Hayır (İki Taraflı Toptan)" --> DvP_Model1
```

---

## Karar Ağacı 4: Varlık Tokenizasyon Mimarisi ve Standartlar

```mermaid
flowchart TD
    TokStart["Finansal Menkul Kıymeti Tokenize Et"] --> TQ1{"Varlık SPK / SEC / ESMA tarafından düzenlenen bir borçlanma aracı, fon veya hisse mi?"}
    
    TQ1 -- "Evet (Düzenlenen Menkul Kıymet)" --> TQ2{"Ulusal hukuk Lahey PRIMA uygulanacak hukuk üstverisini şart koşuyor mu?"}
    TQ1 -- "Hayır (Hizmet / Yönetişim)" --> Tok_ERC20["Standart ERC-20 / Yerel Varlık\n(Kısıtlamasız Transferler - Yüksek Hukuki Risk)"]
    
    TQ2 -- "Evet" --> Tok_ERC3643["ERC-3643 (T-REX) İzinli Token Standardı\n(ONCHAINID Kimlik Kaydı + 50k Gaz Korumalı Kancalar\n+ EIP-1153 Geçici Kilit + Lahey PRIMA Üstverisi)"]
    TQ2 -- "Hayır" --> Tok_ERC1400["ERC-1400 Güvenlik Token Standardı\n(Bölümlendirilmiş Defter Durumu)"]
```
