# Yönetim Kurulu Bilgilendirme Raporu: Kurumsal Blokzincir ve Dijital Varlık Güvenliği

**Hedef Kitle:** Yönetim Kurulu Üyeleri, İcra Kurulu Başkanı (CEO), Baş Risk Yöneticisi (CRO), Baş Bilgi Güvenliği Yöneticisi (CISO) ve Teknik Denetim Komiteleri.  
**Sınıflandırma:** Kurumsal Stratejik Referans Dokümanı  
**Mevzuat ve Standartlar:** AB DORA (2022/2554), AB MiCA (2023/1114), Basel BCBS SCO60, CPMI-IOSCO PFMI, NIST CSF 2.0, ISO/IEC 27001:2022 ve Türkiye Cumhuriyeti Ulusal Uyum Eki (SPK / BDDK / TÜBİTAK BİLGEM / MASAK / KVKK / TCMB).

---

## Yönetici Özeti ve Stratejik Zorunluluk

Kurumsal finansal operasyonların Dağıtık Defter Teknolojisine (DLT) taşınması; eşzamanlı atomik Takas Karşılığı Ödeme (DvP), sıfır karşı taraf kredi riski ve programlanabilir varlık yönetimi gibi devrimsel operasyonel verimlilikler sunar. Ancak dijital varlık güvenliği, geleneksel bankacılık bilişim sistemlerinden temelden farklıdır:
1. **Defter Kayıtlarının Geri Alınamazlığı:** Geleneksel bankacılıkta (TradFi) hatalı veya dolandırıcılık amaçlı bir transfer veritabanı düzeyinde idari kararla veya bankalararası takas iptaliyle geri çevrilebilir. Blokzincirinde ise durum geçişleri kriptografik olarak kesindir; yetkisiz bir özel anahtar imzası doğrudan ve geri döndürülemez bakiye kaybıyla sonuçlanır.
2. **Çevre Güvenliğinden Kriptografik Savunmaya Geçiş:** Konsensüs doğrulaması ve eşik imzaları söz konusu olduğunda, ağ güvenlik duvarları ve Active Directory etki alanları tek başına yeterli koruma sağlayamaz.
3. **İhtiyati Sermaye Cezaları:** Basel Komitesi standartları (**BCBS SCO60**) uyarınca, tokenize menkul kıymetlerde koşulsuz hukuki takas kesinliği (Lahey PRIMA) veya iflastan korunmuş saklama ayrımı sağlanamazsa varlık **Grup 1a** kapsamından çıkarılarak **Grup 2** sınıfına alınır ve **%1250 risk ağırlığına** (bire bir %100 sermaye kesintisi) çarptırılır.

---

## Slayt 1: TradFi vs. Kurumsal DLT Güvenlik Paradigması Değişimi

```mermaid
flowchart LR
    subgraph TradFi ["Geleneksel Bankacılık Güvenliği"]
        T1["Ağ Güvenlik Duvarları & WAF"]
        T2["İlişkisel Veritabanı Yetkileri"]
        T3["Gün Sonu Toplu Mutabakat"]
        T4["Manuel İptal & Hukuki Geri Çevirme"]
    end

    subgraph DLT ["Kurumsal Dijital Varlık Güvenliği"]
        D1["Donanım Korumalı Kriptografi (HSM / MPC)"]
        D2["Sıfır Güven Konsensüs Ağı (Sentry / mTLS)"]
        D3["Gerçek Zamanlı Atomik DvP Kesinliği"]
        D4["Kriptografik Niyet Doğrulama & Devre Kesici"]
    end

    TradFi ==>|"Mimari Paradigma Değişimi"| DLT
```

* **Temel Mesaj:** Güvenlik modeli, çevre erişim denetiminden kriptografik yetkilendirme ispatına ve sürekli sistem değişmezliklerine (invariants) evrilmiştir.

---

## Slayt 2: Hedef Savunma Derinliği Referans Mimarisi

Hedef kurumsal mimari, iç içe geçmiş dört izole savunma katmanını zorunlu kılar:

```mermaid
flowchart TD
    subgraph Layer4 ["Katman 4: Yönetişim & Düzenleyici Sermaye (GRC)"]
        direction TB
        G1["Basel BCBS SCO60 (Grup 1a/1b Sermaye Rezervi)"]
        G2["DORA Md. 26 TLPT / TIBER-EU Kırmızı Takım"]
        G3["GDPR Md. 17 / KVKK Md. 7 Kriptografik İmha"]
    end

    subgraph Layer3 ["Katman 3: SecOps, İzleme ve Otomatik Savunma"]
        M1["4 Katmanlı Birleşik SIEM (eBPF, HSM, RPC, EVM)"]
        M2["İşlem Öncesi KYT ve Seyahat Kuralı (IVMS101)"]
        M3["ERC-7265 Otomatik Hız Sınırlayıcı Devre Kesici"]
    end

    subgraph Layer2 ["Katman 2: Akıllı Sözleşmeler ve Ara Katman"]
        C1["ERC-3643 (T-REX) İzinli Token Motoru"]
        C2["EIP-1153 Geçici Depolama Kilidi"]
        C3["Certora CVL & Halmos Biçimsel Doğrulama"]
        C4["Lahey PRIMA Yargı Alanı Üstverisi"]
    end

    subgraph Layer1 ["Katman 1: Güvenli Altyapı ve Sıfır Güven Düğümler"]
        N1["Sentry Düğüm Topolojisi (Çift Bacaklı DMZ)"]
        N2["Gizli Bilişim (Nitro Enclaves / TDX)"]
        N3["EIP-3076 Monotonik Slashing Koruması"]
    end

    subgraph Layer0 ["Katman 0: Kurumsal Saklama ve Kriptografik Anahtarlar"]
        K1["FIPS 140-3 Seviye 3/4 Donanımsal HSM"]
        K2["MPC-TSS (CGGMP21 / FROST 2/3 Karar Çoğunluğu)"]
        K3["FIDO2 / WebAuthn EIP-712 Niyet Doğrulama"]
    end

    Layer4 --> Layer3 --> Layer2 --> Layer1 --> Layer0
```

---

## Slayt 3: Anahtar Yönetimi Stratejisi: Donanımsal HSM vs. MPC-TSS

Finansal kurumlar Donanımsal Güvenlik Modülü (HSM) ile Çok Taraflı Hesaplama (MPC) arasında sahte bir tercihe zorlanmamalıdır; modern bankacılık **hibrit bir savunma** gerektirir:
* **Katman 0 Soğuk Ana Kökler (Fiziksel HSM):** FIPS 140-3 Seviye 3/4 veya Ortak Kriterler (CC) EAL4+ donanımları; ana tohum üretimi, hava boşluklu parçalı anahtar törenleri ve felaket kurtarma için kullanılır.
* **Katman 1 Ilık Operasyonel İmzalar (Dağıtık MPC-TSS):** Çoklu bulut enklavları (AWS Nitro, Azure Confidential) ve kurum içi egemen veri merkezlerine dağıtılmış 2/3 CGGMP21 eşik imzalama kümesi tek bir arıza noktasını ortadan kaldırır.
* **Operatör Niyet Bağlama (Intent Binding):** Hazine yetkilileri işlem verilerini FIDO2 donanım anahtarları üzerinde EIP-712 formatında imzalar; böylece ele geçirilmiş ara katman API'lerinin (`TH-02.4`) imza kümesine sahte işlem imzalatması engellenir.

---

## Slayt 4: İzinli Tokenizasyon ve Biçimsel Doğrulama

Standart perakende tokenlar (`ERC-20`), transfer kısıtlamalarını ve yasal yaptırımları zincir üstünde uygulayamaz. Kurumsal borçlanma araçları ve menkul kıymetlerde **ERC-3643 (T-REX)** zorunludur:
1. **Zincir Üstü Kimlik Kaydı (`ONCHAINID`):** Transferler yalnızca gönderici ve alıcının yetkili AML/KYC sağlayıcılarından geçerli kimlik onayına sahip olması durumunda gerçekleşir.
2. **Gaz Sınırlandırmalı Modüler Uyum Kancaları:** Dış uyum çağrıları 50.000 gaz ile sınırlandırılır; böylece kötü niyetli veya hatalı bir uyum sözleşmesinin takas defterini kilitlemesi (`TH-41.4`) önlenir.
3. **Biçimsel Doğrulama (Certora CVL & Halmos):** Token toplam arzının kullanıcı bakiyeleri ve emanet kasaları toplamına her zaman eşit olduğu ($\sum \text{bakiyeler} == \text{totalSupply}$) matematiksel olarak ispatlanır.

---

## Slayt 5: Sayısal Risk ve İhtiyati Sermaye (FAIR-CAM Motoru)

Düzenleyici otoriteler (**DORA Madde 8** ve **Basel SCO60**), öznel Kırmızı/Sarı/Yeşil ısı haritalarını reddetmektedir. Kurumumuz 10.000 Monte Carlo koşumu gerçekleştiren **FAIR-CAM** motorunu devreye alır:
* **Yıllık Beklenen Kayıp ($\text{ALE}$):** Tehdit Olay Sıklığı ile doğrudan varlık kaybı ve ikincil regülasyon cezalarını modeller.
* **%99 Riske Maruz Değer ($\text{VaR}_{99\%}$):** Kuyruk risklerini karşılamak için bankanın tutması gereken para birimi cinsinden kesin ihtiyati sermaye rezervini hesaplar.
* **Kontrollerin Yatırım Getirisi (ROI):** FIDO2 niyet bağlama, Sentry izolasyonu ve ERC-7265 devre kesicilerin devreye alınmasının sermaye rezervi yükünü **>%85 oranında azalttığını** kanıtlar.

---

## Slayt 6: Mevzuat ve Düzenleyici Uyum Matrisi

| Düzenleme | Yasal Referans | Temel Zorunluluk | Mimari Uygulama |
| :--- | :--- | :--- | :--- |
| **AB DORA** | Tüzük 2022/2554 Md. 9, 10, 11, 26 | BİT Risk Yönetimi, TLPT & Devre Kesiciler | Sentry düğüm DMZ, 4 katmanlı SIEM, ERC-7265 otomatik durdurma ve TIBER-EU tatbikatı. |
| **AB MiCA** | Tüzük 2023/1114 Başlık III/IV | Saklama Varlık Ayrımı ve Rezerv İspatları | MPC-TSS anahtar ayrımı, kasa rezerv mutabakatı ve ZK Merkle Toplam Ağacı Rezerv Kanıtı. |
| **Basel Komitesi** | BCBS SCO60 | Grup 1a/1b İhtiyati Sermaye vs Grup 2 (%1250 RW) | Lahey PRIMA takas kesinliği üstverisi, saklama ayrımı ve $\le 20\text{ bps}$ baz riski takibi. |
| **GDPR / KVKK** | GDPR Md. 17 / KVKK 6698 S.K. Md. 7 | Blokzincirinde Unutulma Hakkı | Zincir üzerinde sıfır açık PII; HSM içinde DPO+CISO çift onaylı anahtar imhası (`C_DestroyObject`). |
| **SPK (Türkiye)** | 6362 S.K. (7518 S.K. Değişiklikleri) | Müşteri Varlık Ayrımı & Soğuk Cüzdan Şartı | Müşteri nakitlerinin mevduat bankalarında tutulması, operasyonel olmayan varlıkların soğuk cüzdanda saklanması. *(Özel Ulusal Ek)* |
| **BDDK (Türkiye)** | Bankalar BS Yönetmeliği Md. 9, 10, 33 | Veri Yerelliği ve Müşteri Sırrının Korunması | Birincil ve ikincil sistemlerin Türkiye sınırları içinde olması; 256-bit tuzlanmış sıfır bilgi taahhütleri. *(Özel Ulusal Ek)* |
| **MASAK (Türkiye)** | 5549 S.K. & 21 Nolu Genel Tebliğ | İşlem Öncesi Yaptırım Taraması & Seyahat Kuralı | İmzalamayı durduran fail-closed KYT kapısı ve şifreli TRISA/IVMS101 veri aktarımı. *(Özel Ulusal Ek)* |

---

## Slayt 7: Kurumsal 90 / 180 / 360 Günlük Geçiş Yol Haritası

```mermaid
gantt
    title Kurumsal DLT Güvenlik Mühendisliği ve Geçiş Yol Haritası
    dateFormat  YYYY-MM-DD
    section 1. Aşama: 90 Gün
    Anahtar Yönetimi & HSM Mimarisi (Lab 2)         :done, p1, 2026-01-01, 2026-03-31
    Sentry Düğüm DMZ & QBFT Kümesi (Lab 3)          :done, p2, 2026-01-15, 2026-03-31
    section 2. Aşama: 180 Gün
    ERC-3643 Token & Certora Doğrulaması (Lab 4)    :active, p3, 2026-04-01, 2026-06-30
    ZK-PoR Rezerv İspatı & Kriptografik İmha (Lab 5):p4, 2026-04-15, 2026-06-30
    section 3. Aşama: 360 Gün
    4 Katmanlı SIEM & ERC-7265 Devre Kesici (Lab 6) :p5, 2026-07-01, 2026-09-30
    TMaC FAIR-CAM Sermaye Modeli ve Onay (Bonus Lab):p6, 2026-10-01, 2026-12-31
```

* **1–90 Gün (Temel Altyapı):** FIPS 140-3 L3 HSM kurulumu, 2/3 MPC-TSS imza kümeleri ve hava boşluklu Sentry DMZ ağlarının kurulması.
* **91–180 Gün (Akıllı Sözleşmeler ve Mahremiyet):** Biçimsel olarak doğrulanmış ERC-3643 menkul kıymet kontratlarının dağıtımı, ONCHAINID kimlik entegrasyonu ve KVKK kriptografik imha kasasının devreye alınması.
* **181–360 Gün (SecOps ve Tam Yönetişim):** 4 katmanlı SIEM'in banka SOC merkezine bağlanması, ERC-7265 devre kesicilerinin kalibrasyonu, FAIR-CAM sermaye modellemesi ve DORA Madde 26 kırmızı takım tatbikatlarının icrası.

---

## Slayt 8: Yönetim Kurulu Karar ve Onay Maddeleri

1. **Kriptografik Niyet Doğrulama Politikası:** Kör imzalamanın (blind signing) yasaklanması; 1 Milyon € üzerindeki tüm hazine transferlerinde FIDO2 donanım onayının zorunlu tutulması.
2. **Egemen Sentry Güvenlik Sınırı Onayı:** Tüm doğrulayıcı düğümlerin yalnızca çift bacaklı Sentry proxy'leri arkasındaki izole mikrosegmentlerde (`internal: true`) çalışmasının karara bağlanması.
3. **Basel SCO60 / SPK Rezerv Politikası:** 25 bps sapmada uyarı, 100 bps sapmada acil durum durdurması tetikleyen otomatize Rezerv Kanıtı izleyicisinin onaylanması.
4. **Çift Onaylı Kriptografik Silme Kuralı:** Müşteri anahtarı imhasında Veri Koruma Görevlisi (DPO) ve CISO'nun ortak imzasının aranması.
