# Proje Yol Haritası ve Teslimat Takip Çizelgesi

Bu doküman, tüm müfredat üniteleri ve eşlik eden doğrulama laboratuvarlarının teslimat durumunu Türkçe olarak takip eder.

**Durum Göstergeleri:**
- ⚪ `Başlanmadı`
- 🟡 `Devam Ediyor`
- 🔵 `Danışma Kurulu İncelemesinde`
- 🟢 `Tamamlandı`

---

## Müfredat Üniteleri

### Modül 0: Finansal Kurumlar İçin DLT ve Dijital Varlık Temelleri

| Ünite Kodu | Başlık | Durum | Kurul İncelemesi | Hedef Aşama |
| :--- | :--- | :---: | :---: | :--- |
| **Ünite 0.1** | Geleneksel Altyapıdan Dağıtık Deftere (DLT) Geçiş | 🟢 | 🟢 | Sprint 1 |
| **Ünite 0.2** | Finansal Kurumlar İçin Kriptografik Yapı Taşları | 🟢 | 🟢 | Sprint 1 |
| **Ünite 0.3** | Kurumsal Blokzincir Topolojileri, Mutabakat ve Kesinlik | 🟢 | 🟢 | Sprint 1 |
| **Ünite 0.4** | Finansal Varlık Taksonomisi ve Basel Standartları (BCBS SCO60) | 🟢 | 🟢 | Sprint 1 |

*Not: Modül 0 mimari inceleme geliştirmeleri (LSM, RTGS Tetikleyicileri, Mahremiyet Şahit İzolasyonu, Kanunlar İhtilafı/PRIMA) doğrudan Ünite 0.1–0.4 metinlerine entegre edilmiştir. Tarihsel denetim arşivi `docs/archive/reviews/tr/0.R-module-0-review-argon-comparison.mdx` konumundadır.*

---

### Modül 1: Tehdit Ortamı ve Güvenlik Mimarisi İlkeleri

| Ünite Kodu | Başlık | Durum | Kurul İncelemesi | Hedef Aşama |
| :--- | :--- | :---: | :---: | :--- |
| **Ünite 1.1** | Geleneksel Bankacılık (TradFi) vs. Kurumsal DLT Tehdit Ortamı | 🟢 | 🟢 | Sprint 2 |
| **Ünite 1.2** | DLT Mimarilerinde STRIDE ve MITRE ATT&CK Eşleştirmesi | 🟢 | 🟢 | Sprint 2 |
| **Ünite 1.3** | Konsensüs ve Ağ Seviyesi Saldırı Vektörleri | 🟢 | 🟢 | Sprint 2 |
| **Ünite 1.4** | Savunma Derinliği ve Hedef Güvenlik Mimarisi | 🟢 | 🟢 | Sprint 2 |

*Not: Modül 1 mimari inceleme geliştirmeleri (Otonom Yapay Zeka Fuzzing, SLSA Seviye 3 Tedarik Zinciri, NTS Zaman Senkronizasyonu, RAM Şifreleme) doğrudan Ünite 1.1–1.4 metinlerine entegre edilmiştir. Tarihsel denetim arşivi `docs/archive/reviews/tr/1.R-module-1-review-argon-comparison.mdx` konumundadır.*

---

### Modül 2: Kurumsal Saklama ve Kriptografik Anahtar Yönetimi

| Ünite Kodu | Başlık | Durum | Kurul İncelemesi | Hedef Aşama |
| :--- | :--- | :---: | :---: | :--- |
| **Ünite 2.1** | Kurumsal Anahtar Yaşam Döngüsü Yönetimi ve Törenler | 🟢 | 🟢 | Sprint 3 |
| **Ünite 2.2** | Donanımsal Güvenlik Modülleri (FIPS 140-3 L3/L4 ve PKCS#11) | 🟢 | 🟢 | Sprint 3 |
| **Ünite 2.3** | Çok Taraflı Hesaplama (MPC-TSS: CGGMP21, FROST) | 🟢 | 🟢 | Sprint 3 |
| **Ünite 2.4** | Cüzdan Katmanlaması ve Kriptografik Niyet Doğrulama | 🟢 | 🟢 | Sprint 3 |

*Not: Modül 2 mimari inceleme geliştirmeleri (Kuantum Sonrası Tohum Ağaçları, Ön İmza Sıfırlama, Yedieminlik/Bailment Standartları, Zorlama Karşıtı İş Akışları) doğrudan Ünite 2.1–2.4 metinlerine entegre edilmiştir. Tarihsel denetim arşivi `docs/archive/reviews/tr/2.R-module-2-review-argon-comparison.mdx` konumundadır.*

---

### Modül 3: Güvenli Altyapı ve Sıfır Güven Düğüm Operasyonları

| Ünite Kodu | Başlık | Durum | Kurul İncelemesi | Hedef Aşama |
| :--- | :--- | :---: | :---: | :--- |
| **Ünite 3.1** | Düğüm İzolasyonu ve Sentry Düğüm Topolojileri | 🟢 | 🟢 | Sprint 4 |
| **Ünite 3.2** | Sıfır Güven P2P İletişimi, mTLS ve eBPF Telemetrisi | 🟢 | 🟢 | Sprint 4 |
| **Ünite 3.3** | Gizli Bilişim (TEE: Nitro, SGX, SEV) | 🟢 | 🟢 | Sprint 4 |
| **Ünite 3.4** | Yüksek Erişilebilirlik, Felaket Kurtarma ve Slashing Koruması | 🟢 | 🟢 | Sprint 4 |

*Not: Modül 3 mimari inceleme geliştirmeleri (Rust Sentry Proxy, BGP RPKI Doğrulaması, Saatlik Enclave Yeniden Kanıtlama, Donanım Monotonik Sayaç Üstünlüğü) doğrudan Ünite 3.1–3.4 metinlerine entegre edilmiştir. Tarihsel denetim arşivi `docs/archive/reviews/tr/3.R-module-3-review-argon-comparison.mdx` konumundadır.*

---

### Modül 4: Akıllı Sözleşmeler, Oracle'lar ve Katman Güvenliği

| Ünite Kodu | Başlık | Durum | Kurul İncelemesi | Hedef Aşama |
| :--- | :--- | :---: | :---: | :--- |
| **Ünite 4.1** | İzinli Kurumsal Token Standartları (ERC-3643) | 🟢 | 🟢 | Sprint 5 |
| **Ünite 4.2** | Çoklu Paradigma Güvenlik Açıkları (EVM, UTXO, DAML) | 🟢 | 🟢 | Sprint 5 |
| **Ünite 4.3** | Otomatize Testler ve Biçimsel Doğrulama (Certora, Halmos) | 🟢 | 🟢 | Sprint 5 |
| **Ünite 4.4** | Oracle'lar, Köprüler ve ISO 20022 Entegrasyon Güvenliği | 🟢 | 🟢 | Sprint 5 |

*Not: Modül 4 mimari inceleme geliştirmeleri (ERC-3643 Gaz İzolasyonu, EIP-1153 Geçici Mutex, Çapraz Zincir Geri Alma, Volatiliteye Dayalı Köprü Hız Sınırları) doğrudan Ünite 4.1–4.4 metinlerine entegre edilmiştir. Tarihsel denetim arşivi `docs/archive/reviews/tr/4.R-module-4-review-argon-comparison.mdx` konumundadır.*

---

### Modül 5: Yönetişim, Risk ve Düzenleyici Uyum (GRC)

| Ünite Kodu | Başlık | Durum | Kurul İncelemesi | Hedef Aşama |
| :--- | :--- | :---: | :---: | :--- |
| **Ünite 5.1** | Küresel Düzenlemeler (DORA, MiCA, TLPT/TIBER-EU) | 🟢 | 🟢 | Sprint 6 |
| **Ünite 5.2** | Güvenlik Standartları Eşleştirmesi (ISO 27001, NIST, CCSS) | 🟢 | 🟢 | Sprint 6 |
| **Ünite 5.3** | GDPR vs. Değişmezlik ve Kriptografik Silme (Crypto-Shredding) | 🟢 | 🟢 | Sprint 6 |
| **Ünite 5.4** | Konsorsiyum Yönetişimi ve Rezerv Kanıtları (Proof of Reserve) | 🟢 | 🟢 | Sprint 6 |

*Not: Modül 5 mimari inceleme geliştirmeleri (Sözleşmesel SLA Kesintileri, Sürekli Uyum Sapma Motoru, Çift Onaylı Kriptografik Silme, Kademeli PoR Devre Kesicileri) doğrudan Ünite 5.1–5.4 metinlerine entegre edilmiştir. Tarihsel denetim arşivi `docs/archive/reviews/tr/5.R-module-5-review-argon-comparison.mdx` konumundadır.*

---

### Modül 6: Güvenlik Operasyonları (SecOps), İzleme ve Olay Müdahalesi

| Ünite Kodu | Başlık | Durum | Kurul İncelemesi | Hedef Aşama |
| :--- | :--- | :---: | :---: | :--- |
| **Ünite 6.1** | Birleşik Zincir Üstü ve Zincir Dışı SIEM Korelasyonu | 🟢 | 🟢 | Sprint 7 |
| **Ünite 6.2** | KYT, Yaptırım Taraması ve Uyumlu Emanet Kontratları | 🟢 | 🟢 | Sprint 7 |
| **Ünite 6.3** | Otomatik Devre Kesiciler ve Acil Durum Durdurma | 🟢 | 🟢 | Sprint 7 |
| **Ünite 6.4** | Olay Müdahale Kılavuzları, Masaüstü Tatbikatları ve Adli Bilişim | 🟢 | 🟢 | Sprint 7 |

*Not: Modül 6 mimari inceleme geliştirmeleri (İşlem Havuzu Öncesi Gölge Yürütme, Gerçek Zamanlı VASP Sertifika İptali, Bölgesel 2/3 Mikro Karar Çoğunlukları, Matematiksel Temizlenme İspatı) doğrudan Ünite 6.1–6.4 metinlerine entegre edilmiştir. Tarihsel denetim arşivi `docs/archive/reviews/tr/6.R-module-6-review-argon-comparison.mdx` konumundadır.*

---

### Bonus Modül: Finansal Kurumlar İçin Tehdit Modellemesi

| Ünite Kodu | Başlık | Durum | Kurul İncelemesi | Hedef Aşama |
| :--- | :--- | :---: | :---: | :--- |
| **Ünite B.1** | DLT Tehdit Modellemesinin Temelleri (STRIDE-LM) | 🟢 | 🟢 | Bonus Aşama |
| **Ünite B.2** | Veri Akış Diyagramları (DFD) ve Güven Sınırları | 🟢 | 🟢 | Bonus Aşama |
| **Ünite B.3** | Sayısal Risk Puanlama ve Saldırı Ağaçları | 🟢 | 🟢 | Bonus Aşama |
| **Ünite B.4** | Kod Olarak Tehdit Modelleme (TMaC) | 🟢 | 🟢 | Bonus Aşama |

*Not: Bonus Modül mimari inceleme geliştirmeleri (PRIMA Hukuki Üstveri, Çapraz Zincir Güven Sınırı 8, Dinamik Gaz/MEV Ek Ücretleri, SLSA Seviye 3 SBOM Kapısı) doğrudan Ünite B.1–B.4 metinlerine entegre edilmiştir. Tarihsel denetim arşivi `docs/archive/reviews/tr/B.R-bonus-module-review-argon-comparison.mdx` konumundadır.*

---

## Eşlik Eden Doğrulama Laboratuvarları

| Lab Kodu | İsim | Odak Alanı | Teknoloji Yığını | Durum |
| :--- | :--- | :--- | :--- | :---: |
| **Lab 0** | `lab-00-dvp-atomic-settlement` | DvP Model 1 Atomik Takas, LSM Netleştirme ve Basel BCBS SCO60 | Python / 2PC / Kriptografik Emanet | 🟢 |
| **Lab 1** | `lab-01-consensus-bft-simulation` | BFT Konsensüs Durum Makinesi, Çift İmza Cezalandırma ve Sentry Koruması | Python / QBFT / mTLS Güvenlik Duvarı | 🟢 |
| **Lab 2** | `lab-02-mpc-intent-binding` | Kriptografik Niyet Bağlama ve MPC İmza Politikası | Python / WebAuthn / MPC Mock | 🟢 |
| **Lab 3** | `lab-03-besu-sentry-cluster` | Sentry Düğümlü ve mTLS Korumalı 4 Düğümlü Besu Kümesi | Docker Compose / Hyperledger Besu | 🟢 |
| **Lab 4** | `lab-04-erc3643-verification` | ERC-3643 Uyumlu Token Değişmezlik Testleri ve Biçimsel İspat | Foundry / Solidity / Halmos / Certora | 🟢 |
| **Lab 5** | `lab-05-zk-por-crypto-shredding` | Sıfır Bilgi Rezerv Kanıtı ve GDPR Madde 17 Kriptografik Silme | Python / ZK Merkle / KMS | 🟢 |
| **Lab 6** | `lab-06-siem-circuit-breaker` | Mempool Anomali Tespiti ve Otomatik Devre Kesici | Python / OpenSearch / Web3.py | 🟢 |
| **Bonus Lab** | `lab-bonus-threat-modeling` | Programatik TMaC Grafiği ve FAIR-CAM Monte Carlo Risk Motoru | Python / pytm / Monte Carlo | 🟢 |

---

## Tarihsel İnceleme ve Boşluk Analizi Arşivi

Müfredatın temel gereksinimlere göre denetlendiği mimari inceleme modülleri `docs/archive/reviews/tr/` altında arşivlenmiştir:
* `0.R-module-0-review-argon-comparison.mdx`
* `1.R-module-1-review-argon-comparison.mdx`
* `2.R-module-2-review-argon-comparison.mdx`
* `3.R-module-3-review-argon-comparison.mdx`
* `4.R-module-4-review-argon-comparison.mdx`
* `5.R-module-5-review-argon-comparison.mdx`
* `6.R-module-6-review-argon-comparison.mdx`
* `B.R-bonus-module-review-argon-comparison.mdx`
