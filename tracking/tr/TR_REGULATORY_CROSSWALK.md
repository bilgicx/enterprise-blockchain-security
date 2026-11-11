# Türkiye Cumhuriyeti: Ulusal Regülasyon Eşleştirmesi ve Uyum Eki

> **ÖZEL YARGI ALANI EKİ (KÜRESEL DEĞİL, TÜRKİYE'YE ÖZEL MEVZUAT):**  
> Bu deponun ana müfredatı ve teknik mimari standartları küresel ve uluslararası çerçevelere (AB DORA, AB MiCA, Basel Komitesi BCBS SCO60, CPMI-IOSCO PFMI, NIST CSF 2.0, ISO/IEC 27001:2022 ve CCSS Seviye 3) göre tasarlanmıştır. Bu doküman ise **küresel bir standart olmayıp, münhasıran Türkiye Cumhuriyeti yargı alanı altında faaliyet gösteren veya Türkiye'de yerleşik kullanıcılara hizmet veren finansal kuruluşlar ve Kripto Varlık Hizmet Sağlayıcılar (KVHS) için hazırlanmış ulusal bir uyum ekidir**. Bu dokümanda, müfredatın mimari savunma katmanları ile **Sermaye Piyasası Kurulu (SPK)**, **Bankacılık Düzenleme ve Denetleme Kurumu (BDDK)**, **Mali Suçları Araştırma Kurulu (MASAK)**, **TÜBİTAK BİLGEM**, **Kişisel Verileri Koruma Kurumu (KVKK)** ve **Türkiye Cumhuriyet Merkez Bankası (TCMB)** mevzuat ve rehberleri arasındaki doğrudan teknik eşleştirmeler sunulmaktadır.

---

## Yasal Dayanaklar ve Teknik İzlenebilirlik
### 1. Düzenleyici Kurumlar ve Temel Yasal Çerçeve

1. **SPK (Sermaye Piyasası Kurulu):**
   * **6362 Sayılı Sermaye Piyasası Kanunu (7518 Sayılı Kanun Değişiklikleri):** 2 Temmuz 2024 tarihinde yürürlüğe giren ve Kripto Varlık Hizmet Sağlayıcıların (KVHS) lisanslama, asgari sermaye, kurumsal yönetim ve teknik altyapı standartlarını belirleyen yasal temel.
   * **SPK İlke Kararları:** Müşteri nakitlerinin münhasıran mevduat bankalarında tutulması, müşteri kripto varlıklarının müşterilerin kendi cüzdanlarında veya SPK yetkili saklama lisanslı kurumlarda (Borsa İstanbul / Takasbank gözetiminde) tutulması, operasyonel olmayan varlıkların soğuk cüzdanda bulundurulması zorunluluğu.
2. **TÜBİTAK BİLGEM:**
   * **KVHS Kriptografik Anahtar ve Bilgi Güvenliği Kriterleri:** Kriptografik anahtar yönetiminde Donanımsal Güvenlik Modüllerinin (HSM) FIPS 140-2 / 140-3 Seviye 3+ veya Ortak Kriterler (CC) EAL4+ sertifikasyonunu, Çok Taraflı Hesaplama (MPC-TSS) eşik kurallarını, hava boşluklu soğuk cüzdan törenlerini ve çoklu onay protokollerini düzenler.
3. **BDDK (Bankacılık Düzenleme ve Denetleme Kurumu):**
   * **Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik:**
     * **Madde 9 ve 10 (Veri Yerelliği ve Birincil/İkincil Sistemler):** Bankaların birincil ve ikincil sistemlerinin, müşteri verilerinin, muhasebe kayıtlarının ve dağıtık defter durum makinelerinin Türkiye sınırları içerisinde konumlandırılması zorunluluğu.
     * **Madde 33:** Kriptografik anahtarların donanımsal yaşam döngüsü kontrolleri.
     * **5411 Sayılı Bankacılık Kanunu Madde 73:** Müşteri sırrının korunması ve halka açık/ortak defterlere sızmasının engellenmesi.
4. **MASAK (Mali Suçları Araştırma Kurulu):**
   * **5549 Sayılı Suç Gelirlerinin Aklanmasının Önlenmesi Hakkında Kanun ve Genel Tebliğler (Sıra No: 5, 19, 21):**
     * Müşterinin Tanınması (KYC/AML) süreçlerinin kimlik belgesi ve biyometrik doğrulama ile yürütülmesi.
     * Şüpheli İşlem Bildirimi (ŞİB/SAR) mekanizmalarının 7/24 esasıyla işletilmesi.
     * **FATF 16 Nolu Tavsiye Kararı (Seyahat Kuralı / Travel Rule):** KVHS'ler arası kripto varlık transferlerinde gönderici ve alıcı kimlik verilerinin eşzamanlı aktarımı.
5. **KVKK (Kişisel Verilerin Korunması Kurumu):**
   * **6698 Sayılı Kişisel Verilerin Korunması Kanunu:**
     * **Madde 7:** Verilerin silinmesi, yok edilmesi veya anonim hale getirilmesi (Blokzincirde Kriptografik İmha / Crypto-Shredding).
     * **Madde 9:** Kişisel verilerin açık rıza veya yeterlilik kararı olmaksızın yurt dışına aktarımı yasağı.
6. **TCMB (Türkiye Cumhuriyet Merkez Bankası):**
   * **Ödemelerde Kripto Varlıkların Kullanılmamasına Dair Yönetmelik (2021):** Kripto varlıkların mal ve hizmet alımlarında doğrudan ödeme aracı olarak kullanılmasını yasaklarken; varlık tokenizasyonu, teminat takası ve toptan bankalararası mutabakat süreçlerini kapsam dışı tutar.

---

### 2. Kapsamlı Eşleştirme Tablosu: Türkiye Mevzuatı ve Müfredat Karşılıkları

| Düzenleyici Otorite | Mevzuat Maddesi ve Dayanak | Temel Yasal Yükümlülük | İlgili Müfredat Üniteleri ve Laboratuvarlar | Teknik Mimari Uygulama ve Doğrulama Mekanizması |
| :--- | :--- | :--- | :--- | :--- |
| **SPK** | 6362 S.K. Madde 35/B & 35/C (7518 S.K.) | **Müşteri Varlıklarının Ayrıştırılması ve Saklama:** Müşteri nakitleri bankalarda, kripto varlıklar müşteri cüzdanlarında veya yetkili saklamacıda tutulmalıdır; atıl varlıklar soğuk cüzdanda kilitlenmelidir. | Ünite 0.4, Ünite 2.1, Ünite 2.4, Ünite 5.4, **Lab 2** | Katmanlı cüzdan mimarisi (Sıcak/Ilık/Soğuk), M-of-N çoklu operatör quorum'ları, iflastan muaf yasal saklama tröstleri ve Merkle Toplam Ağacı rezerv ispatı. |
| **TÜBİTAK BİLGEM** | KVHS Kriptografik Anahtar Kriterleri Bölüm 3 | **FIPS 140-3 L3 / CC EAL4+ Donanımsal HSM Şartı:** İmzacı anahtarları ve MPC payları açık metin olarak diske çıkmayan, fiziksel müdahale korumalı sertifikalı donanımda saklanmalıdır. | Ünite 2.2, Ünite 2.3, Ünite 3.3, **Lab 2**, **Lab 3** | Thales/Utimaco FIPS 140-3 Seviye 3/4 HSM'ler, AWS Nitro Enclave donanım izolasyonu ve Feldman Doğrulanabilir Gizli Paylaşım (VSS) protokolü. |
| **TÜBİTAK BİLGEM** | KVHS Kriptografik Anahtar Kriterleri Bölüm 4 | **Anahtar Üretim ve Kurtarma Törenleri:** Kök anahtarlar Faraday kafesli temiz odalarda, çoklu görevli eşliğinde ve video kaydı altında üretilmelidir. | Ünite 2.1, Ünite 3.4, **Lab 2** | Belgelenmiş CCSS Seviye 3 / TÜBİTAK tören senaryoları, donanımsal monoton sayaç kilitleri ve bölünmüş anahtar emanet protokolleri. |
| **BDDK** | Bankalar Bilgi Sistemleri Yön. Madde 9 & 10 | **Veri Yerelliği ve Birincil/İkincil Sistem Zorunluluğu:** Blokzincir doğrulayıcıları, RPC geçitleri ve işlem günlükleri Türkiye Cumhuriyeti sınırları içindeki veri merkezlerinde olmalıdır. | Ünite 1.4, Ünite 3.1, Ünite 3.2, **Lab 3** | İstanbul/Ankara veri merkezlerinde konumlandırılmış çift bacaklı sentry vekilleri; yurt dışı konsorsiyum eşleriyle mTLS 1.3 üzerinden güvenli P2P iletişimi. |
| **BDDK** | 5411 S.K. Madde 73 ve Bilgi Sis. Yön. Madde 33 | **Müşteri Sırrı ve Kriptografik Koruma:** Müşteriye ait finansal işlem ve bakiye verilerinin ortak defterlerde veya üçüncü taraflarda açıkça görünmesi engellenmelidir. | Ünite 4.1, Ünite 4.2, Ünite 5.3, **Lab 4**, **Lab 5** | Sıfır PII ilkesi, 256-bit tuzlanmış Poseidon taahhütleri, zk-SNARK sıfır bilgi uyumluluk ispatları ve DAML/Canton alt-işlem gizlilik mimarisi. |
| **MASAK** | 5549 S.K. ve 21 Sıra No'lu Genel Tebliğ | **İşlem Öncesi KYT ve Yaptırım Taraması:** Blokzincir işlemi imzalanmadan önce alıcı cüzdan taranmalı; terör finansmanı veya yaptırım eşleşmesinde imza derhal durdurulmalıdır. | Ünite 6.2, Ünite B.1, **Lab 6**, **Bonus Lab** | MPC imzalama öncesi zorunlu KYT API sorgusu; risk puanı > 6 olduğunda transferi engelleyen ve otomatik ŞİB/SAR hazırlayan "Fail-Closed" mimarisi. |
| **MASAK** | FATF 16 Nolu Tavsiye Kılavuzu | **Seyahat Kuralı (Travel Rule) Entegrasyonu:** KVHS'ler arası transferlerde gönderici ve alıcı kimlik verilerinin (IVMS101) kriptografik olarak karşı kuruma iletilmesi. | Ünite 6.2, **Lab 6** | Uçtan uca şifreli TRISA / Notabene protokolleri üzerinden IVMS101 veri iletişimi ve iki aşamalı akıllı sözleşme uyum emanetleri. |
| **KVKK** | 6698 S.K. Madde 7 (Unutulma Hakkı) | **Kişisel Verilerin Silinmesi ve Yok Edilmesi:** Değiştirilemez blokzincir kayıtlarında ilgili kişinin silme talebini karşılayacak kriptografik imha yöntemleri uygulanmalıdır. | Ünite 4.1, Ünite 5.3, **Lab 4**, **Lab 5** | HSM içinde kişi başına bağımsız geçici AES-256 anahtarları; Madde 7 talebinde anahtarın silikonda sıfırlanması (`C_DestroyObject`) ile verinin beyaz gürültüye dönüşmesi. |
| **KVKK** | 6698 S.K. Madde 9 | **Kişisel Verilerin Yurt Dışına Aktarımı Yasağı:** Kimlik verilerinin açık rıza veya yeterlilik kararı olmaksızın sınır ötesi doğrulayıcılara gitmesi engellenmelidir. | Ünite 3.1, Ünite 5.3, **Lab 3**, **Lab 5** | Kimlik verilerinin yurt içi şifreli veritabanlarında saklanması; konsorsiyum defterine yalnızca matematiksel sıfır bilgi kanıtlarının (ZKP) iletilmesi. |
| **TCMB** | Ödemelerde Kripto Varlıkların Kullanılmaması Yön. | **Ödeme Aracı Olmama Kısıtı:** Akıllı sözleşmeler doğrudan perakende mal ve hizmet ödemelerine değil, toptan sermaye piyasası takasına hizmet etmelidir. | Ünite 0.1, Ünite 4.1, Ünite 4.4, **Lab 4** | Toptan bankalararası mutabakat (DvP/PvP), düzenlenmiş menkul kıymet tokenizasyonu (ERC-3643 tahvilleri) ve tokenize teminat takası odaklı kullanım. |
| **SPK / BDDK** | Bilgi Sistemleri Bağımsız Denetim Tebliği | **Sürekli Denetlenebilirlik ve Olay Bildirimi:** Büyük siber olayların düzenleyici otoriteye yasal sürelerde bildirilmesi ve yıllık bağımsız teknik denetim. | Ünite 5.1, Ünite 6.4, Ünite B.4, **Lab 6**, **Bonus Lab** | Otomatik BDDK/DORA Madde 17 büyük olay bildirim raporlayıcısı (< 4 saat SLA), TIBER-EU/TLPT kırmızı takım tatbikatları ve Kod Olarak Tehdit Modelleme (TMaC). |

---

## 3. Regulatory Architecture Verification: How This Platform Satisfies Audits

Financial institutions preparing for an **SPK CASP License Audit** or a **BDDK Information Systems Inspection** can utilize this platform's automated verification suites as empirical proof of compliance:

1. **Cryptographic Key Security (SPK & TÜBİTAK BİLGEM):**
   * Execute `python3 labs/lab-02-mpc-intent-binding/test_harness.py` to prove end-to-end intent binding, velocity limiting, and policy ticket enforcement.
2. **Data Localization & Sentry Isolation (BDDK Art. 9 & 10):**
   * Execute `python3 labs/lab-03-besu-sentry-cluster/verify_cluster.py` to prove private validator air-gapping (`internal: true`) and zero public ingress.
3. **Asset Segregation & Solvency (SPK 6362 S.K. & MiCA):**
   * Execute `python3 labs/lab-04-erc3643-verification/test_invariants.py` to prove 10,000-run solvency conservation and `forcedTransfer` judicial asset recovery.
4. **GDPR / KVKK Article 7 Cryptographic Shredding & Proof of Reserve:**
   * Execute `python3 labs/lab-05-zk-por-crypto-shredding/verify_lab_05.py` to prove hardware key zeroization (NIST SP 800-88) and non-negative ZK Merkle Sum Tree solvency.
5. **Real-Time Incident Reporting & Pre-Transaction KYT (MASAK & BDDK):**
   * Execute `python3 labs/lab-06-siem-circuit-breaker/verify_siem_engine.py` to prove sub-block circuit breaker execution and automated 4-hour statutory incident dossier generation.
6. **Threat Modeling as Code & Capital Allocation (DORA Art. 8 & Basel BCBS SCO60):**
   * Execute `python3 labs/lab-bonus-threat-modeling/verify_threat_model.py` to prove programmatic CI/CD boundary assertion gates and FAIR-CAM Monte Carlo 99% Value-at-Risk modeling.
