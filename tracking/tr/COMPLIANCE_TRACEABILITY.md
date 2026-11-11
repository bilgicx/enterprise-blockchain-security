# Kurumsal Uyum ve Standartlar İzlenebilirlik Matrisi

Bu matris, tüm müfredat üniteleri ve laboratuvarlar genelindeki teknik mimari gereksinimlerini uluslararası finansal regülasyonlar, siber güvenlik çerçeveleri ve ulusal uyum standartları ile eşleştirmektedir.

| Standart / Düzenleyici Çerçeve | Alan / Madde Gereksinimi | Eşleşen Üniteler ve Lablar | Teknik Uygulama |
| :--- | :--- | :--- | :--- |
| **DORA (AB Tüzüğü 2022/2554)** | Madde 9: Koruma ve Önleme (BİT Sistemleri) | Ünite 1.4, Ünite 3.1, Lab 3 | Sentry düğüm izolasyonu, DMZ ağ segmentasyonu ve mTLS eş düğüm filtrelemesi. |
| **DORA (AB Tüzüğü 2022/2554)** | Madde 10: Tespit (Anormallikler ve İhlaller) | Ünite 6.1, Lab 6 | Zincir üstü (Mempool/Loglar) ve zincir dışı (RPC/Sunucu) birleşik SIEM korelasyonu. |
| **DORA (AB Tüzüğü 2022/2554)** | Madde 11: Müdahale ve Kurtarma | Ünite 6.3, Ünite 6.4, Lab 6 | Akıllı sözleşme otomatik devre kesicileri ve yapılandırılmış olay müdahale (IR) kılavuzları. |
| **DORA (AB Tüzüğü 2022/2554)** | Madde 26: Tehdit Odaklı Sızma Testleri (TLPT) | Ünite 5.1 | İzinli doğrulayıcı kümelerine yönelik TIBER-EU uyumlu kırmızı takım tatbikatları. |
| **DORA (AB Tüzüğü 2022/2554)** | Madde 28-30: BİT Üçüncü Taraf Riski | Ünite 2.3, Ünite 4.4 | SaaS MPC saklama sağlayıcıları, köprü röleleri ve bulut HSM bağımlılıklarının denetimi. |
| **MiCA (AB Tüzüğü 2023/1114)** | Başlık III/IV: Saklama ve Varlık Ayrımı | Ünite 2.1, Ünite 2.4, Lab 2 | Kriptografik anahtar ayrımı, çoklu imzacı karar çoğunluğu ve niyet bağlama politikaları. |
| **MiCA (AB Tüzüğü 2023/1114)** | İzahname ve Operasyonel BT Şartları | Ünite 5.1, Ünite 5.4 | Matematiksel rezerv kanıtları (Proof of Reserve) ve doğrulanabilir denetim izleri. |
| **BCBS SCO60 (Basel Komitesi)** | Grup 1a (Tokenize Varlıklar) ve Grup 1b (Stablecoinler) | Ünite 0.4 | İhtiyati sermaye kriterleri, likidasyon ufukları ve hukuki takas kesinliği (finality). |
| **GDPR (AB Tüzüğü 2016/679)** | Madde 17: Unutulma Hakkı vs. Değişmezlik | Ünite 5.3, Lab 5 | Zincir üzerinde sıfır PII, zincir dışı şifreli kasalar ve kriptografik silme (crypto-shredding). |
| **NIST CSF 2.0** | Protect (PR.AC, PR.DS), Detect (DE.CM), Respond (RS.MA) | Modül 1, 2, 3, 6 | Sıfır güven düğüm kimliği, politika denetimli imzalama ve otomatik savunma. |
| **ISO/IEC 27001:2022** | A.8.24 (Kriptografi), A.8.20 (Ağ Güvenliği) | Ünite 2.2, Ünite 3.2 | FIPS 140-3 HSM donanımsal güven çıpası ve güvenli P2P örgü ağı iletişimi. |
| **CCSS (Kripto Para Güvenlik Standardı)** | Seviye 1, 2 ve 3 Anahtar Saklama ve Karar Çoğunluğu | Ünite 2.1, Ünite 2.4, Lab 2 | Hava boşluklu anahtar üretim törenleri, n-of-m eşik onay iş akışları. |
| **DORA (AB Tüzüğü 2022/2554)** | Madde 8: BİT Risk Tespiti ve Varlık Haritalama | Ünite B.1, Ünite B.4, Bonus Lab | Python ile Kod Olarak Tehdit Modelleme (TMaC) ve Git soykütüğüne bağlı otomatik risk dosyaları. |
| **BCBS SCO60 (Basel Komitesi)** | Operasyonel Risk İhtiyati Sermaye Rezervi (%99 VaR) | Ünite B.3, Bonus Lab | Para birimi cinsinden sermaye şartını hesaplayan FAIR-CAM 10.000 iterasyonlu Monte Carlo simülasyonu. |
| **CPMI-IOSCO İlkeleri** | İlke 1 (Hukuki Dayanak) ve İlke 17 (Operasyonel Risk) | Ünite B.1, Ünite B.2, Ünite B.3 | PRIMA uygulanacak hukuk token üstverisi gömme ve ekonomik saldırgan getiri tersine çevrimi. |

---

## Ulusal Uyum Eki: Türkiye Cumhuriyeti (Özel Yargı Alanı Eşleştirmesi)

> **ÖZEL YARGI ALANI EKİ (KÜRESEL DEĞİL, TÜRKİYE'YE ÖZEL MEVZUAT):**  
> Aşağıdaki maddeler, yukarıdaki küresel/uluslararası standartların yanı sıra, **münhasıran Türkiye Cumhuriyeti yargı alanı altındaki finansal kurumlar ve Kripto Varlık Hizmet Sağlayıcılar (KVHS) için geçerli ulusal uyum eşleştirmesini** temsil etmektedir. Bu eşleştirme, Türkiye'de faaliyet gösteren kurumlar için özel olarak hazırlanmıştır. Madde bazında ayrıntılı mevzuat ve denetim analizi için [`tracking/tr/TR_REGULATORY_CROSSWALK.md`](TR_REGULATORY_CROSSWALK.md) dokümanını inceleyiniz.

| Düzenleyici Kurum (Türkiye) | Temel Yasa ve Yönetmelik | Alan / Şart Gereksinimi | Eşleşen Üniteler ve Lablar | Teknik Uygulama |
| :--- | :--- | :--- | :--- | :--- |
| **SPK (Sermaye Piyasası Kurulu)** | 6362 S.K. Md. 35/B ve 35/C (7518 S.K.) | Müşteri Varlık Ayrımı ve Soğuk Cüzdan Zorunluluğu | Ünite 0.4, Ünite 2.1, Ünite 2.4, Ünite 5.4, Lab 2, Lab 5 | Zorunlu soğuk cüzdan karar çoğunlukları, mevduat bankalarında nakit ayrımı ve ZK rezerv kanıtı doğrulaması. |
| **TÜBİTAK BİLGEM** | KVHS Kriptografik Anahtar Güvenlik Kriterleri | FIPS 140-3 L3 / CC EAL4+ HSM ve Faraday Anahtar Törenleri | Ünite 2.1, Ünite 2.2, Ünite 2.3, Ünite 3.3, Lab 2, Lab 3 | Donanım korumalı HSM anahtar yaşam döngüsü, AWS Nitro / Enclave ortamları ve parçalı anahtar törenleri. |
| **BDDK (Bankacılık Düzenleme ve Denetleme Kurumu)** | Bankalar BS Yönetmeliği Md. 9, 10 ve 33 | Veri Yerelliği ve Ülke İçi Birincil/İkincil Sistemler | Ünite 1.4, Ünite 3.1, Ünite 3.2, Lab 3 | İstanbul/Ankara egemen veri merkezlerinde çift bacaklı sentry proxy sınırında dağıtım. |
| **BDDK** | 5411 Sayılı Bankacılık Kanunu Madde 73 | Müşteri Sırrının Korunması | Ünite 4.1, Ünite 5.3, Lab 4, Lab 5 | Blokzincir üzerinde sıfır açık kimlik (PII), 256-bit tuzlanmış Poseidon taahhütleri ve zk-SNARK doğrulaması. |
| **MASAK (Mali Suçları Araştırma Kurulu)** | 5549 Sayılı Kanun ve 21 Nolu Genel Tebliğ | İşlem Öncesi KYT, Yaptırım Taraması ve Seyahat Kuralı | Ünite 6.2, Lab 6 | MPC imzalaması öncesinde işlem engelleme API kapısı, fail-closed kuralı ve şifreli TRISA/IVMS101 aktarımı. |
| **KVKK (Kişisel Verileri Koruma Kurumu)** | 6698 Sayılı Kanun Madde 7 ve 9 | Unutulma Hakkı (Kriptografik Silme) ve Sınır Ötesi Yasaklar | Ünite 4.1, Ünite 5.3, Lab 4, Lab 5 | Veri sahibi başına HSM içinde tekil şifre çözme anahtarının imhası (`C_DestroyObject`) ve yurt içi egemen depolama. |
| **TCMB (Merkez Bankası)** | Kripto Varlıkların Ödemelerde Kullanılmaması Yön. | Toptan Takas Ayrımı (Perakende Ödeme Yasağı) | Ünite 0.1, Ünite 4.1, Ünite 4.4, Lab 4 | Mimari sınırın bankalararası toptan takas (DvP/PvP) ve tokenize borçlanma araçları (ERC-3643) ile sınırlandırılması. |
