#!/usr/bin/env python3
"""
Enterprise Blockchain Security Portal: Unit Knowledge Checks & Module End Exams
Contains:
- UNIT_QUIZZES: 2 interactive formative questions per unit across all 32 Canonical Units (64 questions, EN & TR).
- MODULE_EXAMS: 4 summative end-of-module exam questions per module across all 8 Modules (32 questions, EN & TR).
"""

UNIT_QUIZZES = {
    "0.1": [
        {
            "id": "u01_q1",
            "tr_q": "Toptan finansal mutabakatta (DvP Model 1) tek bacaklı işlemin nakit ödendikten sonra menkul kıymet tarafında başarısız olması hangi sistemik riski doğurur?",
            "en_q": "In wholesale financial settlement (DvP Model 1), what systemic risk arises if the cash leg settles but the securities leg fails?",
            "options": [
                {"key": "A", "tr": "Anapara / Herstatt Riski (Principal Risk)", "en": "Principal / Herstatt Risk", "correct": True},
                {"key": "B", "tr": "Likidite Tıkanıklığı (Gridlock) Riski", "en": "Liquidity Gridlock Risk", "correct": False},
                {"key": "C", "tr": "Sadece Operasyonel Gecikme Riski", "en": "Pure Operational Delay Risk", "correct": False}
            ],
            "tr_rationale": "Bir tarafın yükümlülüğünü yerine getirip karşı bacağı alamaması anapara kaybına (Herstatt/Principal Risk) yol açar. Atomik DvP bu riski tek durum geçişiyle sıfırlar.",
            "en_rationale": "When one party fulfills its obligation without receiving the counter-asset, Principal (Herstatt) Risk occurs. Atomic DvP eliminates this via single state transition."
        },
        {
            "id": "u01_q2",
            "tr_q": "Model 1 Brüt Atomik DvP mutabakatında gün içi nakit tamponlarının tıkanmasını (Gridlock) önlemek için zincir üstünde hangi mekanizma kurulmalıdır?",
            "en_q": "Which on-chain mechanism must be implemented to prevent intraday liquidity gridlock in Model 1 Gross Atomic DvP settlement?",
            "options": [
                {"key": "A", "tr": "Genel Mempool Ücret Artırımı", "en": "Public Mempool Fee Escalation", "correct": False},
                {"key": "B", "tr": "Döngüsel Netleştirme Yapan Likidite Tasarruf Mekanizması (LSM)", "en": "Liquidity Saving Mechanism (LSM) with Cycle Detection & Netting", "correct": True},
                {"key": "C", "tr": "24 Saatlik Manuel Onay Kuyruğu", "en": "24-Hour Manual Approval Queue", "correct": False}
            ],
            "tr_rationale": "CPMI-IOSCO PFMI İlke 7 uyarınca çok taraflı döngü tespiti yapan LSM, likidite kilitlenmelerini çözerek brüt mutabakatı verimli kılar.",
            "en_rationale": "Per CPMI-IOSCO PFMI Principle 7, an LSM with multilateral cycle detection resolves gridlock while preserving gross settlement finality."
        }
    ],
    "0.2": [
        {
            "id": "u02_q1",
            "tr_q": "Kurumsal bir dijital varlık cüzdanında işlem onaylarında deterministik olmayan rastgelelik (nonce) zafiyeti hangi imza algoritmasında özel anahtarın ifşasına yol açabilir?",
            "en_q": "In an institutional wallet, a weak or reused nonce (k-value) leads to direct private key recovery in which signature algorithm?",
            "options": [
                {"key": "A", "tr": "ECDSA (secp256k1 / P-256)", "en": "ECDSA (secp256k1 / P-256)", "correct": True},
                {"key": "B", "tr": "SHA-256 Özet Fonksiyonu", "en": "SHA-256 Hash Function", "correct": False},
                {"key": "C", "tr": "AES-256-GCM Simetrik Şifreleme", "en": "AES-256-GCM Symmetric Encryption", "correct": False}
            ],
            "tr_rationale": "ECDSA imzasında aynı rastgele k değerinin iki farklı işlemde kullanılması, özel anahtarın cebirsel olarak doğrudan çözülmesine neden olur. RFC 6979 veya MPC zorunludur.",
            "en_rationale": "Reusing the ephemeral k-nonce across two ECDSA signatures allows algebraic recovery of the private key. RFC 6979 or MPC-TSS is mandatory."
        },
        {
            "id": "u02_q2",
            "tr_q": "Kuantum sonrası kriptografi (PQC) geçişine hazırlanan bir banka, uzun ömürlü tahvil kayıtlarında hangi yaklaşımı benimsemelidir?",
            "en_q": "How should a bank preparing for Post-Quantum Cryptography (PQC) design long-lived tokenized bond registries?",
            "options": [
                {"key": "A", "tr": "Kriptografik Çeviklik (Crypto-Agility) ve Hibrit İmza Mimarisi", "en": "Crypto-Agility & Hybrid Signature Architecture", "correct": True},
                {"key": "B", "tr": "Sadece 1024-bit RSA Kullanımı", "en": "Using 1024-bit RSA Exclusively", "correct": False},
                {"key": "C", "tr": "Özel Anahtarları Düz Metin Olarak Yedekleme", "en": "Backing Up Private Keys in Plaintext", "correct": False}
            ],
            "tr_rationale": "NIST PQC standartlarına (ML-DSA / ML-KEM) sorunsuz geçiş için algoritmaların soyutlandığı kriptografik çeviklik mimarisi şarttır.",
            "en_rationale": "Crypto-agility abstracts cryptographic primitives so institutions can transition smoothly to NIST PQC standards (ML-DSA / ML-KEM)."
        }
    ],
    "0.3": [
        {
            "id": "u03_q1",
            "tr_q": "AB Mutabakat Kesinliği Direktifi (98/26/EC) kapsamında kurumsal bir DLT ağı neden olasılıksal (PoW) yerine deterministik BFT (QBFT/IBFT) konsensüs kullanmalıdır?",
            "en_q": "Why must an enterprise DLT under the EU Settlement Finality Directive (98/26/EC) use deterministic BFT (QBFT/IBFT) instead of probabilistic PoW?",
            "options": [
                {"key": "A", "tr": "İşlem ücretlerini sıfırlamak için", "en": "To eliminate transaction fees", "correct": False},
                {"key": "B", "tr": "Sıfır çatallanma (zero-fork) ile anlık ve geri döndürülemez kesinlik sağladığı için", "en": "Because it guarantees zero-fork instant and irrevocable settlement finality", "correct": True},
                {"key": "C", "tr": "Madencilik donanımı maliyetini artırmak için", "en": "To increase mining hardware costs", "correct": False}
            ],
            "tr_rationale": "Olasılıksal ağlardaki re-org (yeniden düzenleme) riski mutabakat kesinliğini bozar; QBFT tek blokta geri döndürülemez kesinlik verir.",
            "en_rationale": "Probabilistic chains risk re-orgs that violate legal settlement finality; QBFT provides instant, irrevocable single-block finality."
        },
        {
            "id": "u03_q2",
            "tr_q": "N adet doğrulayıcıya sahip bir BFT konsensüs kümesinde en fazla f Bizans (kötü niyetli) düğümü tolere edebilmek için minimum düğüm sayısı (N) ne olmalıdır?",
            "en_q": "In a BFT consensus cluster tolerating up to f Byzantine faults, what is the minimum required number of validators (N)?",
            "options": [
                {"key": "A", "tr": "N >= 2f + 1", "en": "N >= 2f + 1", "correct": False},
                {"key": "B", "tr": "N >= 3f + 1", "en": "N >= 3f + 1", "correct": True},
                {"key": "C", "tr": "N >= f + 1", "en": "N >= f + 1", "correct": False}
            ],
            "tr_rationale": "Bizans hata toleransı için N >= 3f + 1 (örneğin 1 hatalı düğümü tolere etmek için en az 4 doğrulayıcı) matematiksel zorunluluktur.",
            "en_rationale": "Byzantine Fault Tolerance mathematically requires N >= 3f + 1 validators (e.g., at least 4 validators to tolerate 1 Byzantine node)."
        }
    ],
    "0.4": [
        {
            "id": "u04_q1",
            "tr_q": "Basel Komitesi BCBS SCO60 standardına göre teminatsız kripto varlıklar (Grup 2b) için bankaların ayırması gereken risk ağırlığı (Risk Weight) nedir?",
            "en_q": "Under Basel Committee BCBS SCO60, what risk weight applies to unhedged Group 2b cryptoassets?",
            "options": [
                {"key": "A", "tr": "%100 Risk Ağırlığı", "en": "100% Risk Weight", "correct": False},
                {"key": "B", "tr": "%250 Risk Ağırlığı", "en": "250% Risk Weight", "correct": False},
                {"key": "C", "tr": "%1250 Risk Ağırlığı (1:1 Sermaye Karşılığı)", "en": "1250% Risk Weight (1:1 Capital Deduction)", "correct": True}
            ],
            "tr_rationale": "BCBS SCO60, Grup 2b varlıklar için %1250 risk ağırlığı uygular; bu da varlık değerinin %100'ü kadar çekirdek sermaye tutulması anlamına gelir.",
            "en_rationale": "BCBS SCO60 mandates a 1250% risk weight for Group 2b cryptoassets, effectively requiring 1:1 capital deduction."
        },
        {
            "id": "u04_q2",
            "tr_q": "Tokenize edilmiş geleneksel bir devlet tahvilinin Basel SCO60 Grup 1a sınıfına girebilmesi için temel şart nedir?",
            "en_q": "What is a primary requirement for a tokenized sovereign bond to qualify as Basel SCO60 Group 1a?",
            "options": [
                {"key": "A", "tr": "Sadece halka açık izinsiz ağda basılması", "en": "Issuance solely on a public permissionless chain", "correct": False},
                {"key": "B", "tr": "Geleneksel tahvil ile hukuken eşdeğer haklara sahip olması ve ağın izinli/denetlenebilir olması", "en": "Legal equivalence to traditional bonds and issuance on a controlled/governed DLT network", "correct": True},
                {"key": "C", "tr": "Fiyatının algoritmik stabilcoin ile sabitlenmesi", "en": "Pegging its price via an algorithmic stablecoin", "correct": False}
            ],
            "tr_rationale": "Grup 1a varlıklar, geleneksel menkul kıymetlerle birebir aynı yasal hakları taşır ve ağ yönetim riski kontrol altındadır.",
            "en_rationale": "Group 1a assets provide full legal equivalence to traditional securities with controllable network and settlement finality risks."
        }
    ],
    "1.1": [
        {
            "id": "u11_q1",
            "tr_q": "Geleneksel bankacılık (TradFi) ile kurumsal DLT mimarisi arasındaki en kritik güvenlik farkı nedir?",
            "en_q": "What is the most critical security paradigm shift between TradFi and Enterprise DLT architectures?",
            "options": [
                {"key": "A", "tr": "TradFi'de çevresel ağ (perimeter) savunması merkezidir; DLT'de ise kriptografik imza anında ve geri döndürülemez değer transferi sağlar.", "en": "TradFi relies on perimeter & reversible database writes; DLT executes irreversible value transfer upon cryptographic signature.", "correct": True},
                {"key": "B", "tr": "DLT sistemlerinde yedekleme (backup) gerekmez.", "en": "DLT systems do not require backups.", "correct": False},
                {"key": "C", "tr": "TradFi sistemleri şifreleme kullanmaz.", "en": "TradFi systems do not use encryption.", "correct": False}
            ],
            "tr_rationale": "DLT'de ağ sınırı tek başına koruma sağlamaz; yetkisiz bir imza doğrudan geri döndürülemez finansal kayba yol açar.",
            "en_rationale": "In DLT, perimeter defenses alone are insufficient; a compromised signature immediately results in irrevocable asset transfer."
        },
        {
            "id": "u11_q2",
            "tr_q": "Kurumsal bir DLT ağında 'Sıfır Güven' (Zero-Trust) yaklaşımı neden doğrulayıcı düğümler arasında bile zorunludur?",
            "en_q": "Why is Zero-Trust mandatory even among consortium validator nodes in an enterprise DLT?",
            "options": [
                {"key": "A", "tr": "Konsorsiyumdaki tek bir üye bankanın altyapısının ele geçirilmesi diğer bankaları doğrudan tehdit edebileceği için", "en": "Because compromise of a single member bank's node can threaten the entire consortium network", "correct": True},
                {"key": "B", "tr": "Sadece disk alanından tasarruf etmek için", "en": "Solely to save disk space", "correct": False},
                {"key": "C", "tr": "DNS çözümlemesini devre dışı bırakmak için", "en": "To disable DNS resolution", "correct": False}
            ],
            "tr_rationale": "Çok taraflı konsorsiyumlarda bir kurumun iç ağı diğer kurumlar için güvenilmez (untrusted) kabul edilmelidir.",
            "en_rationale": "In multi-party consortia, each member's network perimeter must be treated as untrusted by peer institutions."
        }
    ],
    "1.2": [
        {
            "id": "u12_q1",
            "tr_q": "STRIDE tehdit modellemesinde bir saldırganın akıllı sözleşme yönetici (admin) anahtarını ele geçirerek yetkisiz token basması hangi kategoriye girer?",
            "en_q": "In STRIDE threat modeling, an attacker compromising an admin key to mint unauthorized tokens falls primarily under which category?",
            "options": [
                {"key": "A", "tr": "İnkar Etme (Repudiation)", "en": "Repudiation", "correct": False},
                {"key": "B", "tr": "Yetki Yükseltme (Elevation of Privilege)", "en": "Elevation of Privilege", "correct": True},
                {"key": "C", "tr": "Bilgi İfşası (Information Disclosure)", "en": "Information Disclosure", "correct": False}
            ],
            "tr_rationale": "Yetkisiz yönetici ayrıcalıklarının elde edilmesi ve kritik sistem fonksiyonlarının çalıştırılması Yetki Yükseltme (Elevation of Privilege) sınıfındadır.",
            "en_rationale": "Acquiring unauthorized administrative privileges to invoke privileged minting functions maps to Elevation of Privilege."
        },
        {
            "id": "u12_q2",
            "tr_q": "MITRE ATT&CK çerçevesinin DLT uyarlamasında, bir RPC düğümünün aşırı sorguyla kilitlenmesi hangi taktik başlığında izlenir?",
            "en_q": "In MITRE ATT&CK for DLT, flooding an RPC node to degrade availability maps to which tactic?",
            "options": [
                {"key": "A", "tr": "Etki (Impact - Network Denial of Service)", "en": "Impact (Network Denial of Service)", "correct": True},
                {"key": "B", "tr": "Keşif (Reconnaissance)", "en": "Reconnaissance", "correct": False},
                {"key": "C", "tr": "Kalıcılık (Persistence)", "en": "Persistence", "correct": False}
            ],
            "tr_rationale": "Hizmet kesintisi yaratmaya yönelik RPC flood saldırıları Impact (Etki) taktiği altında modellenir ve DORA Madde 10 ile ilişkilendirilir.",
            "en_rationale": "RPC flooding aimed at service disruption maps to the Impact tactic and requires DORA Article 10 anomaly controls."
        }
    ],
    "1.3": [
        {
            "id": "u13_q1",
            "tr_q": "Bir doğrulayıcı düğümün ağ düzeyinde etrafının tamamen sahte eşlerle (peers) sarılarak ana ağdan izole edilmesi saldırısına ne ad verilir?",
            "en_q": "What is the network-level attack where a validator node is surrounded exclusively by attacker-controlled peers and isolated from the real network?",
            "options": [
                {"key": "A", "tr": "Gölgeleme / Tutulma Saldırısı (Eclipse Attack)", "en": "Eclipse Attack", "correct": True},
                {"key": "B", "tr": "Yeniden Giriş Saldırısı (Reentrancy)", "en": "Reentrancy Attack", "correct": False},
                {"key": "C", "tr": "SQL Enjeksiyonu", "en": "SQL Injection", "correct": False}
            ],
            "tr_rationale": "Eclipse saldırısı düğümün gelen/giden tüm P2P bağlantılarını ele geçirerek konsensüs görüşünü manipüle eder.",
            "en_rationale": "An Eclipse attack monopolizes a node's incoming and outgoing P2P connections to distort its view of consensus."
        },
        {
            "id": "u13_q2",
            "tr_q": "Aynı blok yüksekliğinde iki farklı bloğu imzalayan (Equivocation / Double-Signing) bir doğrulayıcıya karşı protokol ne yapmalıdır?",
            "en_q": "How must a BFT protocol respond when a validator signs two conflicting blocks at the same height (Equivocation)?",
            "options": [
                {"key": "A", "tr": "İki bloğu da onaylamak", "en": "Approve both blocks", "correct": False},
                {"key": "B", "tr": "Kriptografik kanıtla doğrulayıcıyı tespit edip cezalandırmak (Slashing) ve kümeden çıkarmak", "en": "Detect the cryptographic proof, slash the validator, and evict it from the active set", "correct": True},
                {"key": "C", "tr": "Sadece log dosyasına düşük öncelikli uyarı yazmak", "en": "Log a low-priority warning only", "correct": False}
            ],
            "tr_rationale": "Çifte imza kriptografik olarak kanıtlanabilir bir Bizans ihlalidir; otomatik slashing ve ihraç gerektirir.",
            "en_rationale": "Equivocation is cryptographically provable Byzantine misbehavior requiring automatic slashing and validator eviction."
        }
    ],
    "1.4": [
        {
            "id": "u14_q1",
            "tr_q": "BDDK Bilgi Sistemleri Yönetmeliği kapsamında Türkiye'deki bir bankanın DLT düğüm ve müşteri verilerini barındıracağı altyapıda temel kural nedir?",
            "en_q": "Under BDDK Information Systems Regulation (Turkey), what is a core requirement for hosting DLT nodes and customer-linked data?",
            "options": [
                {"key": "A", "tr": "Birincil ve ikincil sistemlerin yurt içinde (Türkiye sınırları içinde) barındırılması", "en": "Primary and secondary systems must be hosted domestically within Turkey", "correct": True},
                {"key": "B", "tr": "Tüm verilerin yurt dışındaki genel buluta taşınması", "en": "Moving all data to offshore public clouds", "correct": False},
                {"key": "C", "tr": "Şifreleme kullanılmaması", "en": "Disabling encryption", "correct": False}
            ],
            "tr_rationale": "BDDK yönetmeliği Madde 9 ve 33 gereği kritik bankacılık bilgi sistemleri ile birincil/ikincil merkezler yurt içinde bulunmalıdır.",
            "en_rationale": "BDDK regulations require primary and secondary banking information systems to reside domestically within Turkey."
        },
        {
            "id": "u14_q2",
            "tr_q": "Savunma Derinliği (Defense-in-Depth) mimarisinde Core Banking ile DLT ağı arasına neden bir API Gateway ve politika motoru yerleştirilir?",
            "en_q": "In a Defense-in-Depth architecture, why is an API Gateway and policy engine placed between Core Banking and the DLT layer?",
            "options": [
                {"key": "A", "tr": "Kimlik doğrulama, hız sınırlama (rate-limiting), şema doğrulama ve idempotent işlem kontrolü sağlamak için", "en": "To enforce authentication, rate-limiting, schema validation, and idempotent transaction control", "correct": True},
                {"key": "B", "tr": "Blok süresini 10 kat uzatmak için", "en": "To increase block time by 10x", "correct": False},
                {"key": "C", "tr": "Akıllı sözleşmeleri devre dışı bırakmak için", "en": "To disable smart contracts", "correct": False}
            ],
            "tr_rationale": "Ara katman kapısı, çekirdek bankacılık sisteminden gelen her talebi doğrular ve olası bir suistimalde hız sınırı/devre kesici uygular.",
            "en_rationale": "The gateway validates every Core Banking request, enforces rate limits, and prevents duplicate or malformed ledger writes."
        }
    ],
    "2.1": [
        {
            "id": "u21_q1",
            "tr_q": "TÜBİTAK BİLGEM ve CCSS Seviye 3 standartlarına göre kurumsal kök anahtar (Root Key) üretim töreninde (Key Ceremony) hangi ilke zorunludur?",
            "en_q": "According to CCSS Level 3 and TÜBİTAK BİLGEM guidelines, which principle is mandatory during an institutional Key Generation Ceremony?",
            "options": [
                {"key": "A", "tr": "Tek bir sistem yöneticisinin anahtarı tek başına üretmesi", "en": "A single sysadmin generating the key alone", "correct": False},
                {"key": "B", "tr": "M-of-N çoklu kişi bölünmüş bilgi (Split Knowledge / Dual Control) ve kamera/tutanak denetimi", "en": "M-of-N Split Knowledge, Dual Control, and audited physical/video attestation", "correct": True},
                {"key": "C", "tr": "Anahtarın e-posta ile yöneticilere gönderilmesi", "en": "Emailing the key to executives", "correct": False}
            ],
            "tr_rationale": "Tek kişinin tüm anahtara erişimini engelleyen M-of-N bölünmüş bilgi (Shamir/HSM payları) kurumsal saklamanın temelidir.",
            "en_rationale": "Split knowledge (M-of-N) and dual control ensure no single individual ever possesses the complete cryptographic key."
        },
        {
            "id": "u21_q2",
            "tr_q": "Bir dijital varlık anahtarının yaşam döngüsünde anahtar sızıntısı şüphesi oluştuğunda ilk uygulanması gereken adım hangisidir?",
            "en_q": "During the key lifecycle, what is the immediate priority if a key compromise is suspected?",
            "options": [
                {"key": "A", "tr": "İlgili anahtarın yetkisini iptal etmek (Revocation), varlıkları güvenli yedek cüzdana süpürmek ve anahtar rotasyonu yapmak", "en": "Revoke the key's authority, sweep assets to a secure recovery address, and execute key rotation", "correct": True},
                {"key": "B", "tr": "Hafta sonu bakım penceresini beklemek", "en": "Wait for the weekend maintenance window", "correct": False},
                {"key": "C", "tr": "Log kayıtlarını silmek", "en": "Delete audit logs", "correct": False}
            ],
            "tr_rationale": "İptal ve acil varlık süpürme (sweep) gecikirse saldırgan zincir üstünde geri döndürülemez transferi tamamlar.",
            "en_rationale": "Immediate revocation and asset sweeping are critical before an attacker executes an irreversible on-chain transfer."
        }
    ],
    "2.2": [
        {
            "id": "u22_q1",
            "tr_q": "FIPS 140-3 Seviye 3 ve Seviye 4 sertifikalı bir HSM cihazını Seviye 1/2 yazılımsal saklamadan ayıran temel fiziksel güvenlik özelliği nedir?",
            "en_q": "What key physical security feature distinguishes a FIPS 140-3 Level 3/4 HSM from Level 1/2 storage?",
            "options": [
                {"key": "A", "tr": "Fiziksel kurcalamaya karşı anında sıfırlama (Tamper-Response & Zeroization)", "en": "Active physical Tamper-Response and automatic key Zeroization", "correct": True},
                {"key": "B", "tr": "Daha büyük LCD ekranı olması", "en": "Having a larger LCD screen", "correct": False},
                {"key": "C", "tr": "Yalnızca USB üzerinden çalışması", "en": "Operating exclusively over USB", "correct": False}
            ],
            "tr_rationale": "Seviye 3 ve 4 HSM'ler kasa açılması, voltaj veya ısı saldırısı algıladığında bellekteki tüm kriptografik anahtarları milisaniyeler içinde sıfırlar.",
            "en_rationale": "Level 3/4 HSMs actively detect physical intrusion, voltage, or thermal attacks and immediately zeroize all cryptographic keys."
        },
        {
            "id": "u22_q2",
            "tr_q": "HSM içinde tutulan bir özel anahtarın dışarıya düz metin olarak çıkarılmasını (export) engellemek için PKCS#11 hangi özniteliği `FALSE` yapmalıdır?",
            "en_q": "In PKCS#11, which attribute must be set to `FALSE` to prevent a private key from ever being exported in plaintext from the HSM?",
            "options": [
                {"key": "A", "tr": "CKA_EXTRACTABLE", "en": "CKA_EXTRACTABLE", "correct": True},
                {"key": "B", "tr": "CKA_SIGN", "en": "CKA_SIGN", "correct": False},
                {"key": "C", "tr": "CKA_VERIFY", "en": "CKA_VERIFY", "correct": False}
            ],
            "tr_rationale": "CKA_EXTRACTABLE=FALSE ve CKA_SENSITIVE=TRUE ayarları anahtarın HSM donanım sınırını asla terk etmemesini garanti eder.",
            "en_rationale": "Setting CKA_EXTRACTABLE=FALSE and CKA_SENSITIVE=TRUE guarantees the key never leaves the HSM hardware boundary."
        }
    ],
    "2.3": [
        {
            "id": "u23_q1",
            "tr_q": "MPC-TSS (Çok Taraflı Hesaplama - Eşik İmza Şeması) mimarisinde imzalama işlemi sırasında tam özel anahtarın durumu nedir?",
            "en_q": "In an MPC-TSS (Threshold Signature Scheme) architecture, what happens to the full private key during transaction signing?",
            "options": [
                {"key": "A", "tr": "Geçici olarak sunucu RAM'inde birleştirilir", "en": "It is temporarily reconstructed in server RAM", "correct": False},
                {"key": "B", "tr": "Hiçbir zaman tek bir noktada birleştirilmez; paylar dağıtık olarak kısmi imza üretir", "en": "It is never reconstructed in one place; shares collaboratively compute the signature", "correct": True},
                {"key": "C", "tr": "Tarayıcı çerezinde saklanır", "en": "It is stored in a browser cookie", "correct": False}
            ],
            "tr_rationale": "MPC'nin temel güvenlik avantajı tek hata noktasını (Single Point of Failure) yok ederek anahtarı hiçbir zaman bir araya getirmemesidir.",
            "en_rationale": "MPC eliminates the single point of failure because key shares never reconstruct the full private key, even during signing."
        },
        {
            "id": "u23_q2",
            "tr_q": "Modern kurumsal ECDSA ve Schnorr eşik imza protokollerinde (CGGMP21, FROST) periyodik anahtar yenileme (Key Refresh) neden yapılır?",
            "en_q": "Why is proactive Key Refresh performed periodically in institutional MPC protocols like CGGMP21 and FROST?",
            "options": [
                {"key": "A", "tr": "Blokzincir adresini değiştirmeden eski/çalınmış olabilecek payları geçersiz kılmak için", "en": "To invalidate potentially compromised old shares without changing the public blockchain address", "correct": True},
                {"key": "B", "tr": "İşlem ücretlerini düşürmek için", "en": "To lower transaction gas fees", "correct": False},
                {"key": "C", "tr": "Kullanıcı şifrelerini sıfırlamak için", "en": "To reset user passwords", "correct": False}
            ],
            "tr_rationale": "Proaktif gizli paylaşım (Proactive Secret Sharing) mevcut ortak anahtarı/adresi koruyarak payları tamamen yeniler.",
            "en_rationale": "Proactive secret sharing rotates underlying key shares while preserving the same public key and on-chain address."
        }
    ],
    "2.4": [
        {
            "id": "u24_q1",
            "tr_q": "Kurumsal saklamada 'Kör İmzalama' (Blind Signing) saldırısını önlemek için hangi teknik kontrol uygulanmalıdır?",
            "en_q": "Which technical control mitigates 'Blind Signing' attacks in institutional custody?",
            "options": [
                {"key": "A", "tr": "Kriptografik Niyet Doğrulama (Intent Binding) ve EIP-712 yapılandırılmış veri ayrıştırma (WYSIWYS)", "en": "Cryptographic Intent Binding & EIP-712 structured payload parsing (What You See Is What You Sign)", "correct": True},
                {"key": "B", "tr": "Tüm işlemleri otomatik onaylamak", "en": "Auto-approving all transactions", "correct": False},
                {"key": "C", "tr": "Ekran parlaklığını azaltmak", "en": "Reducing screen brightness", "correct": False}
            ],
            "tr_rationale": "Onaylayıcı cihaz (TEE/HSM) ham hex verisi yerine hedef adresi, tutarı ve politika özetini ayrıştırıp imzaya bağlamalıdır.",
            "en_rationale": "Signing enclaves must parse structured payloads (EIP-712) and bind human-verified intent to the signature hash."
        },
        {
            "id": "u24_q2",
            "tr_q": "SPK 6362 S.K. (7518 S.K. değişiklikleri) ve kurumsal cüzdan katmanlaması uyarınca müşteri varlıklarının en büyük payı nerede tutulmalıdır?",
            "en_q": "Under wallet tiering best practices and SPK (Turkey) custody rules, where should the vast majority of client digital assets be held?",
            "options": [
                {"key": "A", "tr": "İnternete bağlı Sıcak Cüzdanda (Hot Wallet)", "en": "In internet-connected Hot Wallets", "correct": False},
                {"key": "B", "tr": "Ağdan izole Soğuk / Derin Soğuk Saklama Katmanında (Cold / Air-Gapped Custody)", "en": "In air-gapped Cold / Deep Cold Storage tiers", "correct": True},
                {"key": "C", "tr": "Geliştirici test ağında", "en": "On a developer testnet", "correct": False}
            ],
            "tr_rationale": "Sıcak cüzdan sadece günlük likidite ihtiyacını karşılayacak minimum seviyede (%2-5) tutulur; ana rezerv soğuk katmanda izole edilir.",
            "en_rationale": "Hot wallets hold only minimal operational liquidity (e.g., 2-5%); bulk reserves remain in air-gapped cold storage."
        }
    ],
    "3.1": [
        {
            "id": "u31_q1",
            "tr_q": "Hyperledger Besu gibi kurumsal bir ağda Validator (Doğrulayıcı) düğümlerinin neden doğrudan genel internete açılmaması ve Sentry (Nöbetçi) düğümlerin arkasında gizlenmesi gerekir?",
            "en_q": "Why must enterprise Validator nodes (e.g., Hyperledger Besu) never be exposed to the public internet, sitting behind Sentry nodes instead?",
            "options": [
                {"key": "A", "tr": "Validator IP adresini gizleyerek DDoS ve Eclipse saldırılarını Sentry katmanında absorbe etmek için", "en": "To conceal Validator IPs and absorb DDoS and Eclipse attacks at the Sentry perimeter", "correct": True},
                {"key": "B", "tr": "Blok boyutunu büyütmek için", "en": "To increase block size", "correct": False},
                {"key": "C", "tr": "Konsensüs algoritmasını değiştirmek için", "en": "To change the consensus algorithm", "correct": False}
            ],
            "tr_rationale": "Sentry mimarisi doğrulayıcı düğümün IP'sini gizler ve yalnızca beyaz listeli mTLS tünelleri üzerinden P2P trafiğine izin verir.",
            "en_rationale": "Sentry architecture hides Validator IPs and restricts P2P traffic to allowlisted mTLS tunnels."
        },
        {
            "id": "u31_q2",
            "tr_q": "Bir Sentry kümesinde DDoS saldırısı altında tek bir Sentry düğümü çöktüğünde Validator'ın konsensüste kalmasını sağlayan tasarım nedir?",
            "en_q": "What architectural design keeps a Validator in consensus if one Sentry node fails under a DDoS attack?",
            "options": [
                {"key": "A", "tr": "Çoklu-bölge (Multi-AZ) yedekli en az 2 veya 3 Sentry düğümü ile aktif-aktif bağlantı", "en": "Active-active peering across at least 2-3 geographically/AZ-redundant Sentry nodes", "correct": True},
                {"key": "B", "tr": "Validator'ın güvenlik duvarını kapatmak", "en": "Disabling the Validator firewall", "correct": False},
                {"key": "C", "tr": "Tüm işlemleri durdurmak", "en": "Halting all transactions", "correct": False}
            ],
            "tr_rationale": "Yedekli Sentry kümesi tekil nokta arızasını (SPOF) ortadan kaldırarak DORA Madde 11 iş sürekliliği şartını sağlar.",
            "en_rationale": "Redundant Sentry peering eliminates single points of failure and satisfies DORA Article 11 operational resilience."
        }
    ],
    "3.2": [
        {
            "id": "u32_q1",
            "tr_q": "Kurumsal DLT düğümlerinde eBPF (Extended Berkeley Packet Filter) tabanlı çekirdek izlemenin temel faydası nedir?",
            "en_q": "What is the primary security benefit of eBPF-based kernel telemetry on enterprise DLT nodes?",
            "options": [
                {"key": "A", "tr": "Düğüm performansını düşürmeden yetkisiz sistem çağrılarını (syscalls) ve imzasız süreçlerin anahtar belleğine erişimini anında tespit etmek", "en": "Detecting unauthorized syscalls and rogue memory access at kernel speed with minimal overhead", "correct": True},
                {"key": "B", "tr": "Akıllı sözleşme kodu derlemek", "en": "Compiling smart contract code", "correct": False},
                {"key": "C", "tr": "Kullanıcı arayüzü temalarını değiştirmek", "en": "Changing UI themes", "correct": False}
            ],
            "tr_rationale": "eBPF, kullanıcı alanı (userspace) ajanlarından farklı olarak çekirdek düzeyinde görünürlük sağlar ve manipüle edilmesi çok daha zordur.",
            "en_rationale": "eBPF provides tamper-resistant kernel-level observability into syscalls, network sockets, and process behavior."
        },
        {
            "id": "u32_q2",
            "tr_q": "Sıfır Güven (Zero-Trust) P2P ağ katmanında düğümler arası kimlik doğrulama için standart TLS yerine neden mTLS (Mutual TLS) zorunludur?",
            "en_q": "Why is Mutual TLS (mTLS) mandatory instead of standard one-way TLS for Zero-Trust P2P node communication?",
            "options": [
                {"key": "A", "tr": "Hem sunucunun hem de bağlanan istemci düğümün X.509 sertifikasıyla kriptografik olarak doğrulanması için", "en": "To cryptographically authenticate both the server and the connecting peer node via X.509 certificates", "correct": True},
                {"key": "B", "tr": "Şifrelemeyi tamamen kaldırmak için", "en": "To remove encryption entirely", "correct": False},
                {"key": "C", "tr": "Sadece HTTP/1.0 kullanmak için", "en": "To enforce HTTP/1.0 only", "correct": False}
            ],
            "tr_rationale": "mTLS, yalnızca yetkili konsorsiyum sertifikasına sahip düğümlerin birbirine bağlanabilmesini garanti eder.",
            "en_rationale": "mTLS ensures only nodes holding valid consortium-issued X.509 certificates can establish P2P sessions."
        }
    ],
    "3.3": [
        {
            "id": "u33_q1",
            "tr_q": "Gizli Bilişim (Confidential Computing / TEE - Intel SGX, AMD SEV-SNP) kurumsal DLT düğümlerinde hangi riske karşı ek koruma sağlar?",
            "en_q": "Which threat vector does Confidential Computing (Hardware TEEs like Intel SGX / AMD SEV-SNP) mitigate for DLT nodes?",
            "options": [
                {"key": "A", "tr": "Bulut sağlayıcısı veya kötü niyetli kök yöneticinin (root/hypervisor) RAM'deki şifresiz veriyi ve anahtarları okuması", "en": "Malicious cloud provider or root/hypervisor admins reading unencrypted secrets in system RAM", "correct": True},
                {"key": "B", "tr": "Ağ kablosunun fiziksel olarak kesilmesi", "en": "Physical cutting of network cables", "correct": False},
                {"key": "C", "tr": "Akıllı sözleşmedeki mantık hatası", "en": "Smart contract business logic bugs", "correct": False}
            ],
            "tr_rationale": "Donanımsal TEE'ler bellek sayfalarını CPU içinde şifreleyerek işletim sistemi ve hipervizörü bile güven sınırının dışına çıkarır.",
            "en_rationale": "Hardware TEEs encrypt memory pages in the CPU, excluding the host OS and hypervisor from the trust boundary."
        },
        {
            "id": "u33_q2",
            "tr_q": "Bir TEE güvenli ortamının (Enclave) gerçekten beklenen onaylı kodu çalıştırdığını ve manipüle edilmediğini doğrulama sürecine ne ad verilir?",
            "en_q": "What is the cryptographic process of verifying that a TEE enclave is running the exact approved binary on genuine hardware?",
            "options": [
                {"key": "A", "tr": "Uzaktan Doğrulama (Remote Attestation)", "en": "Remote Attestation", "correct": True},
                {"key": "B", "tr": "Port Tarama (Port Scanning)", "en": "Port Scanning", "correct": False},
                {"key": "C", "tr": "Statik Kod Biçimlendirme", "en": "Static Code Formatting", "correct": False}
            ],
            "tr_rationale": "Remote Attestation, donanım üreticisinin kök anahtarıyla imzalanmış bir ölçüm (MRENCLAVE) kanıtı sunar.",
            "en_rationale": "Remote Attestation produces a hardware-signed measurement quote proving the exact enclave binary integrity."
        }
    ],
    "3.4": [
        {
            "id": "u34_q1",
            "tr_q": "Doğrulayıcı düğümlerde yüksek erişilebilirlik (HA) için aynı anda iki düğümü aynı imzalama anahtarıyla aktif çalıştırmak (Active-Active) neden tehlikelidir?",
            "en_q": "Why is running two Active-Active validator nodes simultaneously with the same signing key extremely dangerous?",
            "options": [
                {"key": "A", "tr": "İki düğümün aynı blok yüksekliğinde çakışan bloklar imzalamasına (Double-Signing / Slashing) yol açacağı için", "en": "It causes both nodes to sign conflicting blocks at the same height, triggering Slashing", "correct": True},
                {"key": "B", "tr": "Elektrik tüketimini azaltacağı için", "en": "Because it reduces power consumption", "correct": False},
                {"key": "C", "tr": "TLS sertifikasını geçersiz kılacağı için", "en": "Because it invalidates TLS certificates", "correct": False}
            ],
            "tr_rationale": "Validator yedekliliği mutlaka EIP-3076 Slashing Koruma Veritabanı ve aktif-pasif (fencing/lease) kilidiyle kurulmalıdır.",
            "en_rationale": "Validator HA must use active-passive fencing locks and EIP-3076 slashing protection databases to prevent double-signing."
        },
        {
            "id": "u34_q2",
            "tr_q": "EIP-3076 standardı bir doğrulayıcı düğümün bir başka sunucuya taşınması sırasında neyi garanti eder?",
            "en_q": "What does the EIP-3076 standard guarantee when migrating a validator key to a backup or new server?",
            "options": [
                {"key": "A", "tr": "Taşınan düğümün daha önce imzalanmış slot/epoch geçmişini bilerek asla geriye dönük çifte imza atmamasını", "en": "That the migrated node imports prior signing history to never double-sign a previously signed slot/epoch", "correct": True},
                {"key": "B", "tr": "İşlem hızının iki katına çıkmasını", "en": "Doubling transaction throughput", "correct": False},
                {"key": "C", "tr": "Özel anahtarın şifresiz kopyalanmasını", "en": "Plaintext copying of the private key", "correct": False}
            ],
            "tr_rationale": "EIP-3076 interchange formatı, imzalama geçmişini (high-watermark) taşıyarak göç sırasındaki slashing riskini ortadan kaldırır.",
            "en_rationale": "EIP-3076 interchange files preserve signing watermarks across migrations to prevent accidental slashing."
        }
    ],
    "4.1": [
        {
            "id": "u41_q1",
            "tr_q": "Kurumsal menkul kıymet tokenizasyonunda ERC-20 yerine neden ERC-3643 (T-REX) standardı tercih edilir?",
            "en_q": "Why is ERC-3643 (T-REX) preferred over plain ERC-20 for institutional security tokenization?",
            "options": [
                {"key": "A", "tr": "ONCHAINID kimlik kaydı ve transfer öncesi zorunlu KYC/AML uyum kontrollerini (Compliance Module) protokole gömdüğü için", "en": "Because it embeds ONCHAINID identity registries and mandatory pre-transfer KYC/AML compliance checks", "correct": True},
                {"key": "B", "tr": "Kimlik doğrulamayı tamamen kaldırdığı için", "en": "Because it eliminates identity verification", "correct": False},
                {"key": "C", "tr": "Sadece NFT'ler için tasarlandığı için", "en": "Because it is designed solely for NFTs", "correct": False}
            ],
            "tr_rationale": "ERC-3643, düzenlenmiş finansal varlıklarda yalnızca doğrulanmış yatırımcılar arasında transfere izin verir ve mahkeme kararıyla dondurma/kurtarma sunar.",
            "en_rationale": "ERC-3643 enforces pre-transfer compliance rules via ONCHAINID and supports regulatory freeze and forced recovery."
        },
        {
            "id": "u41_q2",
            "tr_q": "ERC-3643 tabanlı bir tahvil sözleşmesinde yatırımcı cüzdan anahtarını kaybederse kurum varlığı nasıl kurtarır?",
            "en_q": "If an investor loses their private key in an ERC-3643 tokenized bond, how does the issuer recover the tokens?",
            "options": [
                {"key": "A", "tr": "Ağı sıfırlayarak (Hard Fork)", "en": "By hard-forking the entire network", "correct": False},
                {"key": "B", "tr": "ONCHAINID kimlik doğrulaması sonrası yetkili Recovery Agent fonksiyonu ile yeni cüzdana aktararak", "en": "Using the authorized Recovery function after verifying the investor's ONCHAINID identity", "correct": True},
                {"key": "C", "tr": "Varlık kalıcı olarak kaybolur, kurtarılamaz", "en": "Assets are permanently lost and unrecoverable", "correct": False}
            ],
            "tr_rationale": "İzinli kurumsal token standartları, kimliği kanıtlanan yatırımcı için yasal kurtarma (forcedTransfer/recoveryAddress) mekanizmasına sahiptir.",
            "en_rationale": "Permissioned standards provide regulated recovery mechanisms bound to verified off-chain and ONCHAINID identity."
        }
    ],
    "4.2": [
        {
            "id": "u42_q1",
            "tr_q": "Solidity tabanlı bir emanet sözleşmesinde Yeniden Giriş (Reentrancy) saldırısını önlemenin en temel tasarım deseni nedir?",
            "en_q": "What is the foundational design pattern to prevent Reentrancy vulnerabilities in Solidity escrow contracts?",
            "options": [
                {"key": "A", "tr": "Checks-Effects-Interactions (Kontroller-Etkiler-Etkileşimler) deseni ve ReentrancyGuard", "en": "Checks-Effects-Interactions pattern combined with a ReentrancyGuard mutex", "correct": True},
                {"key": "B", "tr": "Sadece `tx.origin` kullanmak", "en": "Using `tx.origin` exclusively", "correct": False},
                {"key": "C", "tr": "Tüm değişkenleri `public` yapmak", "en": "Making all state variables `public`", "correct": False}
            ],
            "tr_rationale": "Dış çağrı yapılmadan önce durum bakiyesinin güncellenmesi (Effects before Interactions) yeniden giriş sömürüsünü engeller.",
            "en_rationale": "Updating internal state balances before external calls (Checks-Effects-Interactions) prevents reentrant state manipulation."
        },
        {
            "id": "u42_q2",
            "tr_q": "Yükseltilebilir (Upgradeable Proxy) akıllı sözleşmelerde 'Depolama Çakışması' (Storage Collision) neye yol açar?",
            "en_q": "What does a 'Storage Collision' cause in Upgradeable Proxy smart contracts?",
            "options": [
                {"key": "A", "tr": "Uygulama ve proxy katmanlarının aynı bellek slotuna yazarak yönetici adresini veya kritik bakiyeleri bozmasına", "en": "Implementation and proxy overwriting the same storage slots, corrupting admin addresses or balances", "correct": True},
                {"key": "B", "tr": "Ağdaki blok süresinin kısalmasına", "en": "Shortening of network block times", "correct": False},
                {"key": "C", "tr": "Özel anahtarın otomatik uzamasına", "en": "Automatic extension of private keys", "correct": False}
            ],
            "tr_rationale": "EIP-1967 belirlenmiş depolama slotları ve `__gap` değişkenleri kullanılarak depolama çakışması engellenmelidir.",
            "en_rationale": "EIP-1967 unstructured storage slots and `__gap` reservations prevent proxy-implementation storage collisions."
        }
    ],
    "4.3": [
        {
            "id": "u43_q1",
            "tr_q": "Finansal akıllı sözleşmelerde birim testlerin (Unit Tests) aksine Formal Doğrulama (Formal Verification) neyi kanıtlar?",
            "en_q": "Unlike standard unit tests, what does Formal Verification prove for financial smart contracts?",
            "options": [
                {"key": "A", "tr": "Tanımlanan matematiksel değişmezlerin (invariants) tüm olası girdi uzayında ihlal edilemeyeceğini", "en": "That defined mathematical invariants hold across the entire possible state and input space", "correct": True},
                {"key": "B", "tr": "Kullanıcı arayüzünün renk uyumunu", "en": "UI color contrast compliance", "correct": False},
                {"key": "C", "tr": "Sunucunun CPU sıcaklığını", "en": "Server CPU temperature", "correct": False}
            ],
            "tr_rationale": "Birim testler yalnızca seçilen örnekleri sınar; formal doğrulama ise toplam arz korunumu gibi değişmezleri matematiksel olarak ispatlar.",
            "en_rationale": "Unit tests check sample inputs, whereas formal verification mathematically proves invariants (like conservation of supply) for all inputs."
        },
        {
            "id": "u43_q2",
            "tr_q": "Durum tabanlı Fuzzing (Stateful Fuzzing / Invariant Testing) testlerinde temel amaç nedir?",
            "en_q": "What is the primary goal of Stateful Fuzzing (Invariant Testing) in smart contract CI/CD pipelines?",
            "options": [
                {"key": "A", "tr": "Rastgele sıralanmış binlerce fonksiyon çağrısı üreterek beklenmedik durum geçişlerinde değişmezlerin kırılıp kırılmadığını bulmak", "en": "Generating thousands of randomized call sequences to detect edge-case state transitions that break invariants", "correct": True},
                {"key": "B", "tr": "Sadece kaynak kod yorum satırlarını saymak", "en": "Counting code comments only", "correct": False},
                {"key": "C", "tr": "Ağ gecikmesini ölçmek", "en": "Measuring network latency", "correct": False}
            ],
            "tr_rationale": "Stateful fuzzing, çok adımlı karmaşık ekonomik saldırı dizilerini otomatik keşfetmede en güçlü yöntemlerden biridir.",
            "en_rationale": "Stateful fuzzing excels at uncovering multi-step economic exploits across randomized transaction sequences."
        }
    ],
    "4.4": [
        {
            "id": "u44_q1",
            "tr_q": "Zincir üstü bir teminat motorunda tekil bir DEX spot havuzunu fiyat oracle'ı olarak kullanmak neden kritik bir zafiyettir?",
            "en_q": "Why is using a single spot DEX pool as a price oracle a critical vulnerability in on-chain collateral engines?",
            "options": [
                {"key": "A", "tr": "Flash Loan (Flaş Kredi) ile tek blok içinde havuz fiyatı yapay olarak manipüle edilip sistem boşaltılabileceği için", "en": "Because Flash Loans can manipulate the spot pool price within a single block to drain collateral", "correct": True},
                {"key": "B", "tr": "DEX havuzları yalnızca hafta içi çalıştığı için", "en": "Because DEX pools operate only on weekdays", "correct": False},
                {"key": "C", "tr": "Fiyat verisi çok hassas olduğu için", "en": "Because price feeds are too accurate", "correct": False}
            ],
            "tr_rationale": "Merkeziyetsiz medyan oracle ağları, TWAP ve bayat veri (staleness) devre kesicileri zorunludur.",
            "en_rationale": "Institutional systems require medianized multi-source oracles, TWAP, and strict staleness/deviation circuit breakers."
        },
        {
            "id": "u44_q2",
            "tr_q": "ISO 20022 (pacs.008 / camt.053) mesajlarını DLT akıllı sözleşmelerine bağlayan ara katmanda en büyük bütünlük riski nedir?",
            "en_q": "What is the primary integrity risk in middleware translating ISO 20022 messages (e.g., pacs.008) to DLT smart contract calls?",
            "options": [
                {"key": "A", "tr": "Mesaj tekrarlama (Replay), ondalık hassasiyet kaybı (decimal truncation) ve alan eşleme uyumsuzluğu", "en": "Message replay, decimal precision truncation, and schema mapping mismatch", "correct": True},
                {"key": "B", "tr": "XML etiketlerinin büyük harfli olması", "en": "Uppercase XML tags", "correct": False},
                {"key": "C", "tr": "Kablolu ağ bağlantısının hızlı olması", "en": "High-speed wired connectivity", "correct": False}
            ],
            "tr_rationale": "End-to-End ID benzersizliği (idempotency) ve sabit nokta ondalık aritmetik doğrulaması ara katmanda zorunludur.",
            "en_rationale": "Middleware must enforce strict End-to-End ID idempotency and exact fixed-point decimal conversion."
        }
    ],
    "5.1": [
        {
            "id": "u51_q1",
            "tr_q": "AB DORA Madde 26 kapsamında gerçekleştirilen TLPT (Tehdit Odaklı Sızma Testi) tatbikatlarının klasik sızma testlerinden farkı nedir?",
            "en_q": "How does DORA Article 26 Threat-Led Penetration Testing (TLPT / TIBER-EU) differ from traditional penetration testing?",
            "options": [
                {"key": "A", "tr": "Gerçek tehdit istihbaratına dayalı olarak canlı üretim (production) sistemleri üzerinde haberli/habersiz kırmızı takım senaryoları yürütülür.", "en": "It uses live threat intelligence to execute red-team attack paths against critical live production systems.", "correct": True},
                {"key": "B", "tr": "Sadece otomatik zafiyet tarayıcısı çalıştırılır.", "en": "It runs only automated vulnerability scanners.", "correct": False},
                {"key": "C", "tr": "Yalnızca test ortamında (devnet) yapılır.", "en": "It is restricted solely to devnet environments.", "correct": False}
            ],
            "tr_rationale": "DORA TLPT, kuruma özgü Tehdit İstihbaratı (TI) ve Kırmızı Takım (RT) ile gerçek üretim dayanıklılığını test eder.",
            "en_rationale": "DORA TLPT pairs Threat Intelligence with Red Teaming to test real-world resilience of critical live functions."
        },
        {
            "id": "u51_q2",
            "tr_q": "TIBER-EU / TLPT kapsamında DLT tabanlı bir finansal sistemde canlı ağda test yapılırken müşteri varlıklarını korumak için hangi önlem alınır?",
            "en_q": "During a live TLPT exercise on a DLT system, what safeguard protects real client funds?",
            "options": [
                {"key": "A", "tr": "Sıkı kapsam kontrolü (Rules of Engagement), Beyaz Takım (White Team) gözetimi ve kırmızı takımın fon transfer etmesini engelleyen bayrak (flag) hedefleri", "en": "Strict Rules of Engagement, White Team oversight, and non-destructive flag-capture objectives", "correct": True},
                {"key": "B", "tr": "Tüm güvenlik duvarlarını kapatmak", "en": "Disabling all firewalls", "correct": False},
                {"key": "C", "tr": "Yedeklemeleri durdurmak", "en": "Stopping all backups", "correct": False}
            ],
            "tr_rationale": "Beyaz Takım kontrolü altında yıkıcı olmayan kanıt toplama hedefleriyle üretim güvenliği korunur.",
            "en_rationale": "White Team risk controls and non-destructive proof-of-access objectives protect live client assets."
        }
    ],
    "5.2": [
        {
            "id": "u52_q1",
            "tr_q": "Kripto varlık saklama sistemlerine özel güvenlik gereksinimlerini en ayrıntılı tanımlayan endüstri standardı hangisidir?",
            "en_q": "Which industry standard specifically defines granular security controls for cryptocurrency and digital asset custody systems?",
            "options": [
                {"key": "A", "tr": "CCSS (CryptoCurrency Security Standard)", "en": "CCSS (CryptoCurrency Security Standard)", "correct": True},
                {"key": "B", "tr": "PCI-DSS v1.0", "en": "PCI-DSS v1.0", "correct": False},
                {"key": "C", "tr": "HTML5", "en": "HTML5", "correct": False}
            ],
            "tr_rationale": "CCSS, anahtar üretimi, cüzdan mimarisi, yedekleme ve denetim izlerini kapsayan 10 güvenlik alanını 3 olgunluk seviyesinde tanımlar.",
            "en_rationale": "CCSS defines 10 specialized security aspects across 3 maturity levels specifically for digital asset key lifecycle and custody."
        },
        {
            "id": "u52_q2",
            "tr_q": "ISO/IEC 27001:2022 ve NIST CSF 2.0 çerçevelerinin DLT kontrolleriyle eşleştirilmesinde temel amaç nedir?",
            "en_q": "What is the primary purpose of mapping DLT controls to ISO/IEC 27001:2022 and NIST CSF 2.0?",
            "options": [
                {"key": "A", "tr": "İç denetim ve bağımsız dış denetçilerin DLT risklerini kurumun mevcut BT yönetişim dilinde izleyebilmesi", "en": "Enabling internal and external auditors to evaluate DLT controls within existing enterprise IT governance frameworks", "correct": True},
                {"key": "B", "tr": "Akıllı sözleşme dilini Python'a çevirmek", "en": "Translating smart contracts into Python", "correct": False},
                {"key": "C", "tr": "Blok ödüllerini hesaplamak", "en": "Calculating block rewards", "correct": False}
            ],
            "tr_rationale": "Standart eşleştirmesi, DLT kontrollerinin kurumsal bilgi güvenliği yönetim sistemine (BGYS) entegrasyonunu sağlar.",
            "en_rationale": "Standards mapping integrates DLT controls directly into the institution's existing ISMS and audit assurance processes."
        }
    ],
    "5.3": [
        {
            "id": "u53_q1",
            "tr_q": "GDPR Madde 17 (Unutulma Hakkı) ve KVKK 6698 S.K. Madde 7 gereklilikleri değiştirilemez (immutable) bir blokzincirde nasıl karşılanır?",
            "en_q": "How are GDPR Article 17 (Right to Erasure) and KVKK Article 7 satisfied on an immutable distributed ledger?",
            "options": [
                {"key": "A", "tr": "Kişisel veriyi zincir dışı (off-chain) şifreli tutup zincire sadece özet/taahhüt yazarak ve silme talebinde DEK anahtarını imha ederek (Crypto-Shredding)", "en": "Storing PII encrypted off-chain with only commitments on-chain, and destroying the per-user DEK (Crypto-Shredding)", "correct": True},
                {"key": "B", "tr": "Tüm blokzincir geçmişini silip ağı yeniden başlatarak", "en": "Deleting the entire blockchain history and restarting the network", "correct": False},
                {"key": "C", "tr": "Kişisel verileri düz metin olarak akıllı sözleşmeye yazarak", "en": "Writing plaintext PII into smart contract events", "correct": False}
            ],
            "tr_rationale": "Kriptografik imha (Crypto-Shredding), kişisel veriyi asla zincire koymadan kullanıcıya özel veri şifreleme anahtarını yok ederek veriyi kalıcı olarak erişilemez kılar.",
            "en_rationale": "Crypto-shredding keeps PII off-chain encrypted with a per-user DEK; destroying the DEK renders the data permanently irrecoverable."
        },
        {
            "id": "u53_q2",
            "tr_q": "Zincir üzerine kişisel verinin SHA-256 özetini (hash) doğrudan tuzsuz (unsalted) yazmak neden GDPR/KVKK açısından risklidir?",
            "en_q": "Why is writing an unsalted SHA-256 hash of PII directly on-chain risky under GDPR and KVKK?",
            "options": [
                {"key": "A", "tr": "TCKN veya e-posta gibi düşük entropili veriler gökkuşağı tabloları/kaba kuvvetle geri çözülebildiği için hala kişisel veri sayılır", "en": "Low-entropy inputs (like national IDs or emails) can be brute-forced, meaning unsalted hashes still qualify as PII", "correct": True},
                {"key": "B", "tr": "SHA-256 özetleri çok fazla disk alanı kapladığı için", "en": "Because SHA-256 hashes consume excessive disk space", "correct": False},
                {"key": "C", "tr": "Blokzincir SHA-256 desteklemediği için", "en": "Because blockchains do not support SHA-256", "correct": False}
            ],
            "tr_rationale": "Zincir üstü taahhütlerde mutlaka kriptografik tuz (salt) veya körleştirilmiş ZK taahhütleri kullanılmalıdır.",
            "en_rationale": "On-chain commitments must use high-entropy per-record salts or blinded cryptographic commitments."
        }
    ],
    "5.4": [
        {
            "id": "u54_q1",
            "tr_q": "Sıfır Bilgi Rezerv İspatı (ZK Proof of Reserve) sistemlerinde müşteri bakiyelerinin gizliliği korunurken bankanın ödeme gücü nasıl kanıtlanır?",
            "en_q": "How does a Zero-Knowledge Proof of Reserve (ZK-PoR) prove solvency without exposing individual customer balances?",
            "options": [
                {"key": "A", "tr": "Merkle Toplam Ağacı (Merkle Sum Tree) üzerinde toplam yükümlülüklerin zincir üstü rezervlerden küçük eşit olduğunu kanıtlayan ZK devreleriyle", "en": "Using a Merkle Sum Tree and ZK circuits proving total liabilities <= on-chain reserves without revealing leaf data", "correct": True},
                {"key": "B", "tr": "Tüm müşteri listesini ve bakiyelerini halka açık web sitesinde yayınlayarak", "en": "Publishing the entire customer list and balances on a public website", "correct": False},
                {"key": "C", "tr": "Sadece sözlü beyan vererek", "en": "Providing a verbal attestation only", "correct": False}
            ],
            "tr_rationale": "Merkle Sum Tree + ZK-SNARK/STARK, negatif bakiye eklenmesini önler ve müşteri gizliliğini bozmadan tam ödeme gücü ispatlar.",
            "en_rationale": "Merkle Sum Trees paired with ZK proofs prevent negative-balance spoofing while preserving client confidentiality."
        },
        {
            "id": "u54_q2",
            "tr_q": "Kurumsal saklamada 'İflas Yalıtımı' (Insolvency Remoteness) mimari olarak nasıl desteklenir?",
            "en_q": "How is 'Insolvency Remoteness' architecturally supported in institutional digital asset custody?",
            "options": [
                {"key": "A", "tr": "Müşteri varlıklarının kurumun kendi bilanço varlıklarından ayrıştırılmış (segregated) zincir üstü adreslerde tutulmasıyla", "en": "By segregating client assets in distinct on-chain addresses isolated from the custodian's proprietary balances", "correct": True},
                {"key": "B", "tr": "Tüm müşteri ve banka fonlarının tek bir havuz cüzdanında karıştırılmasıyla", "en": "By commingling client and proprietary funds in a single omnibus address", "correct": False},
                {"key": "C", "tr": "Özel anahtarların silinmesiyle", "en": "By deleting private keys", "correct": False}
            ],
            "tr_rationale": "SPK ve MiCA kuralları uyarınca zincir üstü adres ayrımı (segregation) hukuki mülkiyet ayrımını teknik olarak destekler.",
            "en_rationale": "On-chain address segregation provides verifiable technical proof of legal asset separation under MiCA and SPK rules."
        }
    ],
    "6.1": [
        {
            "id": "u61_q1",
            "tr_q": "4 Katmanlı Birleşik SIEM / SOC telemetrisinde yalnızca düğüm CPU/RAM metriklerini izlemek neden yetersizdir?",
            "en_q": "In 4-Layer Unified SIEM / SOC telemetry, why is monitoring only OS-level CPU/RAM metrics insufficient?",
            "options": [
                {"key": "A", "tr": "Büyük tutarlı yetkisiz token transferleri veya akıllı sözleşme yönetici değişimleri OS metriklerinde anomali yaratmadan gerçekleşebileceği için", "en": "Because unauthorized large transfers or admin role changes occur on-chain without spiking OS CPU/RAM metrics", "correct": True},
                {"key": "B", "tr": "CPU metrikleri SIEM'e aktarılamadığı için", "en": "Because CPU metrics cannot be ingested by a SIEM", "correct": False},
                {"key": "C", "tr": "DLT düğümleri RAM kullanmadığı için", "en": "Because DLT nodes do not use RAM", "correct": False}
            ],
            "tr_rationale": "Gerçek görünürlük için Altyapı/eBPF, P2P/Konsensüs, Akıllı Sözleşme Olayları ve MPC Politika logları korele edilmelidir.",
            "en_rationale": "True SOC visibility requires correlating Infrastructure/eBPF, Consensus, Smart Contract events, and MPC policy logs."
        },
        {
            "id": "u61_q2",
            "tr_q": "DORA Madde 10 (Anomali Tespiti) kapsamında SIEM korelasyon kuralı hangi iki olayı birleştirdiğinde kritik (P1) alarm üretmelidir?",
            "en_q": "Under DORA Article 10, which cross-layer correlation should immediately trigger a P1 critical SIEM alert?",
            "options": [
                {"key": "A", "tr": "Çalışma dışı saatte bir MPC düğümünde yetkisiz `execve` süreci + eşzamanlı yüksek tutarlı sıcak cüzdan çıkış talebi", "en": "An unauthorized `execve` syscall on an MPC signer + simultaneous high-value hot wallet outbound request", "correct": True},
                {"key": "B", "tr": "Normal mesai saatinde rutin blok üretimi", "en": "Routine block production during business hours", "correct": False},
                {"key": "C", "tr": "Yedekleme diskinin %40 doluluğa ulaşması", "en": "Backup disk reaching 40% capacity", "correct": False}
            ],
            "tr_rationale": "Sistem çağrısı (eBPF) ile finansal imza talebinin çapraz korelasyonu aktif bir siber saldırıyı erken aşamada yakalar.",
            "en_rationale": "Cross-correlating kernel syscalls with outbound financial signing requests catches active compromises early."
        }
    ],
    "6.2": [
        {
            "id": "u62_q1",
            "tr_q": "MASAK 5549 S.K. ve Seyahat Kuralı (Travel Rule) uyarınca işlem öncesi KYT (Know Your Transaction) taramasının temel amacı nedir?",
            "en_q": "What is the primary objective of Pre-Transaction KYT screening under MASAK regulations and the FATF Travel Rule?",
            "options": [
                {"key": "A", "tr": "İşlem zincirde kesinleşmeden önce yaptırım listelerini (OFAC/BM/MASAK) ve yüksek riskli kaynakları kontrol edip engellemek", "en": "Screening and blocking sanctioned or high-risk counterparties before the transaction settles irrevocably on-chain", "correct": True},
                {"key": "B", "tr": "İşlem kesinleştikten 30 gün sonra adresleri incelemek", "en": "Reviewing addresses 30 days after final settlement", "correct": False},
                {"key": "C", "tr": "Gas ücretlerini tahmin etmek", "en": "Estimating gas fees", "correct": False}
            ],
            "tr_rationale": "Blokzincir işlemleri geri döndürülemez olduğu için KYT ve yaptırım kontrolü mutlaka imzalama/mutabakat öncesinde (Pre-Tx) yapılmalıdır.",
            "en_rationale": "Because on-chain settlement is irrevocable, sanctions and KYT screening must be enforced prior to signing."
        },
        {
            "id": "u62_q2",
            "tr_q": "Bir DvP uyum emanetinde (Compliance Escrow) karşı tarafın yaptırım riski yüksek çıkarsa sistem nasıl davranmalıdır?",
            "en_q": "How should a DvP Compliance Escrow behave if the counterparty triggers a high-risk sanctions alert?",
            "options": [
                {"key": "A", "tr": "Takası otomatik durdurup (Fail-Closed) uyum görevlisi incelemesi için emaneti kilitlemek", "en": "Fail-closed: halt settlement automatically and lock or revert the escrow pending compliance review", "correct": True},
                {"key": "B", "tr": "Takası tamamlayıp sonra e-posta atmak", "en": "Complete the settlement and send an email later", "correct": False},
                {"key": "C", "tr": "Risk puanını sıfırlamak", "en": "Reset the risk score to zero", "correct": False}
            ],
            "tr_rationale": "Finansal uyum mimarileri 'Fail-Closed' prensibiyle çalışarak yaptırımlı varlıkların takasına izin vermez.",
            "en_rationale": "Financial compliance architectures must fail-closed, preventing sanctioned settlement execution."
        }
    ],
    "6.3": [
        {
            "id": "u63_q1",
            "tr_q": "ERC-7265 Devre Kesici (Circuit Breaker) standardının geleneksel `Pausable` (Tümünü Durdur) mekanizmasına göre üstünlüğü nedir?",
            "en_q": "What is the key advantage of the ERC-7265 Circuit Breaker standard over a binary `Pausable` switch?",
            "options": [
                {"key": "A", "tr": "Belirli zaman penceresindeki net varlık çıkışını (rate-limit) sınırlayarak normal küçük işlemleri kesmeden büyük boşaltmaları (drain) durdurması", "en": "Rate-limiting net outflows over a time window, halting mass drains without freezing normal small transactions", "correct": True},
                {"key": "B", "tr": "Tüm ağı kalıcı olarak silmesi", "en": "Permanently deleting the entire network", "correct": False},
                {"key": "C", "tr": "Sadece yönetici cüzdanına sınırsız çekim izni vermesi", "en": "Granting unlimited withdrawals to admin wallets", "correct": False}
            ],
            "tr_rationale": "ERC-7265, eşik aşıldığında otomatik olarak çıkışları kilitler (rate-limit), bu sırada likidite/takas sürekliliğini korur.",
            "en_rationale": "ERC-7265 automatically throttles abnormal net outflows while preserving operational continuity for normal activity."
        },
        {
            "id": "u63_q2",
            "tr_q": "Kurumsal akıllı sözleşmelerde yönetişim parametrelerinin (ör. yeni hazine adresi atama) anında uygulanması yerine neden Zaman Kilidi (Timelock) zorunludur?",
            "en_q": "Why is a Timelock mandatory for critical governance changes (e.g., updating treasury addresses) in enterprise smart contracts?",
            "options": [
                {"key": "A", "tr": "Yönetici anahtarı ele geçirilse bile değişikliğin yürürlüğe girmesinden önce SOC/yönetişime iptal (veto) süresi tanımak için", "en": "To give the SOC and governance a window to detect and veto malicious upgrades before execution", "correct": True},
                {"key": "B", "tr": "Gas ücretini artırmak için", "en": "To increase gas costs", "correct": False},
                {"key": "C", "tr": "İşlemi gizlemek için", "en": "To hide the transaction", "correct": False}
            ],
            "tr_rationale": "24-72 saatlik Timelock, yönetişim ele geçirme saldırılarına karşı kritik bir müdahale tamponu sağlar.",
            "en_rationale": "A 24-72h Timelock creates a vital detection and cancellation buffer against compromised governance keys."
        }
    ],
    "6.4": [
        {
            "id": "u64_q1",
            "tr_q": "Olay Müdahale 'Altın Saat' (Golden Hour) kılavuzunda ele geçirilen bir doğrulayıcı veya MPC düğümünün ağ bağlantısı kesilmeden önce neden canlı bellek (RAM) dökümü alınmalıdır?",
            "en_q": "In the Incident Response 'Golden Hour' playbook, why should volatile RAM acquisition happen before powering off a compromised node?",
            "options": [
                {"key": "A", "tr": "Dosya sistemine hiç yazılmayan (fileless) zararlı yazılımlar ve aktif ağ soketleri güç kesildiğinde kalıcı olarak kaybolacağı için", "en": "Because fileless malware and active network socket artifacts are permanently lost upon power-off", "correct": True},
                {"key": "B", "tr": "RAM'deki veriyi diske göre daha hızlı silmek için", "en": "To wipe RAM faster than disk storage", "correct": False},
                {"key": "C", "tr": "Donanım garantisini yenilemek için", "en": "To renew hardware warranty", "correct": False}
            ],
            "tr_rationale": "Adli bilişim (Volatility / LiME) açısından önce uçucu bellek korunmalı, ardından ağ izolasyonu uygulanmalıdır.",
            "en_rationale": "Forensic order of volatility requires capturing volatile RAM before shutting down the host."
        },
        {
            "id": "u64_q2",
            "tr_q": "DORA Madde 19 kapsamında büyük bir ICT / DLT siber olayında düzenleyici otoriteye İlk Bildirim (Initial Notification) ne zaman yapılmalıdır?",
            "en_q": "Under DORA Article 19, when must the Initial Notification of a major ICT/DLT incident be submitted to regulators?",
            "options": [
                {"key": "A", "tr": "Olayın büyük olay olarak sınıflandırılmasından sonraki ilk 4 saat içinde (ve en geç 24 saat içinde)", "en": "Within 4 hours of classification as a major incident (and no later than 24 hours from detection)", "correct": True},
                {"key": "B", "tr": "Yıl sonu yıllık raporunda", "en": "In the year-end annual report", "correct": False},
                {"key": "C", "tr": "Sadece medya haber yaparsa", "en": "Only if reported by the media", "correct": False}
            ],
            "tr_rationale": "DORA RTS zaman çizelgesi çok sıkı bildirim pencereleri (İlk, Ara ve Nihai rapor) zorunlu kılar.",
            "en_rationale": "DORA RTS enforces strict reporting windows across Initial, Intermediate, and Final incident reports."
        }
    ],
    "B.1": [
        {
            "id": "ub1_q1",
            "tr_q": "Klasik STRIDE modeline eklenen '-LM' (Lateral Movement - Yanal Hareket) uzantısı kurumsal blokzincirlerde neyi modeller?",
            "en_q": "What does the '-LM' (Lateral Movement) extension to STRIDE model in enterprise blockchain architectures?",
            "options": [
                {"key": "A", "tr": "Saldırganın geleneksel IT/CI-CD/Bulut katmanından sıçrayarak MPC veya Validator düğümlerine ilerlemesini", "en": "Attacker pivoting from traditional IT/CI-CD/Cloud layers into MPC signers or Validator nodes", "correct": True},
                {"key": "B", "tr": "Sadece blokların yatay büyümesini", "en": "Horizontal growth of block sizes only", "correct": False},
                {"key": "C", "tr": "Kullanıcı arayüzü kaydırma çubuklarını", "en": "UI horizontal scrollbars", "correct": False}
            ],
            "tr_rationale": "Kurumsal DLT saldırılarının çoğu doğrudan kriptografiyi kırmak yerine klasik IT katmanından yanal hareketle imza katmanına ulaşır.",
            "en_rationale": "Most institutional compromises pivot laterally from traditional IT/DevOps pipelines into the cryptographic signing plane."
        },
        {
            "id": "ub1_q2",
            "tr_q": "Bankacılık DLT saldırı yüzeyi analizinde 'İmzalama Düzlemi' (Signing Plane) neden en yüksek etki derecesine sahiptir?",
            "en_q": "Why does the 'Signing Plane' carry the highest impact severity in banking DLT attack surface analysis?",
            "options": [
                {"key": "A", "tr": "Bu düzlemdeki bir yetki aşımı doğrudan geri döndürülemez bilanço varlığı transferine yol açabildiği için", "en": "Because compromise here enables immediate, irrevocable transfer of balance-sheet assets", "correct": True},
                {"key": "B", "tr": "Sadece statik HTML sayfaları barındırdığı için", "en": "Because it hosts static HTML pages only", "correct": False},
                {"key": "C", "tr": "Yedekleme sunucusu olduğu için", "en": "Because it acts as a backup server", "correct": False}
            ],
            "tr_rationale": "Geri döndürülemezlik nedeniyle imzalama düzlemi çoklu kontrol ve donanımsal yalıtım gerektirir.",
            "en_rationale": "Due to ledger immutability, the signing plane requires strict hardware isolation and multi-party controls."
        }
    ],
    "B.2": [
        {
            "id": "ub2_q1",
            "tr_q": "Veri Akış Diyagramında (DFD) Güven Sınırı (Trust Boundary) neyi temsil eder?",
            "en_q": "What does a Trust Boundary represent in a DLT Data Flow Diagram (DFD)?",
            "options": [
                {"key": "A", "tr": "Verinin veya kontrolün farklı yetki, sahiplik veya ağ güvenlik seviyeleri arasında geçiş yaptığı noktayı", "en": "The line where data or control crosses between distinct privilege, ownership, or security zones", "correct": True},
                {"key": "B", "tr": "Sunucu kabininin fiziksel genişliğini", "en": "The physical width of a server rack", "correct": False},
                {"key": "C", "tr": "Veritabanı tablo sayısını", "en": "The number of database tables", "correct": False}
            ],
            "tr_rationale": "DFD üzerindeki her güven sınırı geçişi, kimlik doğrulama, şifreleme ve girdi doğrulama zorunluluğu olan bir saldırı noktasıdır.",
            "en_rationale": "Every trust boundary crossing marks a mandatory enforcement point for authentication, encryption, and validation."
        },
        {
            "id": "ub2_q2",
            "tr_q": "Hangi geçiş DLT sistemlerinde en kritik Güven Sınırı geçişlerinden biridir?",
            "en_q": "Which transition represents one of the most critical Trust Boundary crossings in a DLT system?",
            "options": [
                {"key": "A", "tr": "Zincir dışı Core Banking / Ara Katman ile Zincir içi Akıllı Sözleşme / Oracle arasındaki geçiş", "en": "The boundary between off-chain Core Banking/Middleware and on-chain Smart Contracts/Oracles", "correct": True},
                {"key": "B", "tr": "Aynı süreç içindeki iki yerel değişken arasındaki atama", "en": "Assignment between two local variables in the same function", "correct": False},
                {"key": "C", "tr": "Yazıcı kağıt tepsisi değişimi", "en": "Printer paper tray replacement", "correct": False}
            ],
            "tr_rationale": "Zincir dışı-içi sınırı (Oracle/Bridge/Relayer) tarih boyunca en büyük finansal istismarların yaşandığı noktadır.",
            "en_rationale": "The off-chain to on-chain boundary (Oracles, Bridges, Relayers) accounts for the largest institutional exploits."
        }
    ],
    "B.3": [
        {
            "id": "ub3_q1",
            "tr_q": "FAIR-CAM sayısal risk modellemesi nitel (Yüksek/Orta/Düşük) matrislerden neden üstündür?",
            "en_q": "Why is quantitative FAIR-CAM risk modeling superior to qualitative (High/Medium/Low) heatmaps for financial boards?",
            "options": [
                {"key": "A", "tr": "Yıllık Beklenen Kayıp (ALE) ve VaR %99 değerlerini finansal para birimi cinsinden hesaplayarak sermaye ve kontrol yatırım getirisini (ROSI) ölçebildiği için", "en": "It quantifies Annualized Loss Expectancy (ALE) and VaR 99% in currency terms, enabling clear ROSI decisions", "correct": True},
                {"key": "B", "tr": "Sadece renkli grafikler çizdiği için", "en": "Because it only draws colorful charts", "correct": False},
                {"key": "C", "tr": "Hiçbir veri veya olasılık gerektirmediği için", "en": "Because it requires no data or probability", "correct": False}
            ],
            "tr_rationale": "Yönetim kurulları ve Basel denetçileri risk iştahını öznel etiketler yerine parasal kayıp dağılımları üzerinden değerlendirir.",
            "en_rationale": "Boards and Basel regulators evaluate risk appetite and capital buffers using monetary loss distributions."
        },
        {
            "id": "ub3_q2",
            "tr_q": "Saldırı Ağaçları (Attack Trees) analizinde bir kök hedefin gerçekleşmesi için tüm alt koşulların sağlanması gerekiyorsa hangi mantıksal kapı kullanılır?",
            "en_q": "In Attack Tree analysis, which logical gate is used when ALL child conditions must be met to achieve a parent attack step?",
            "options": [
                {"key": "A", "tr": "VE (AND) Kapısı", "en": "AND Gate", "correct": True},
                {"key": "B", "tr": "VEYA (OR) Kapısı", "en": "OR Gate", "correct": False},
                {"key": "C", "tr": "DEĞİL (NOT) Kapısı", "en": "NOT Gate", "correct": False}
            ],
            "tr_rationale": "Savunma derinliği kontrolleri, saldırganı tek adımlı OR yolları yerine çok katmanlı AND kapılarını aşmaya zorlar.",
            "en_rationale": "Defense-in-depth forces attackers through multi-layered AND gates rather than single-point OR vulnerabilities."
        }
    ],
    "B.4": [
        {
            "id": "ub4_q1",
            "tr_q": "Kod Olarak Tehdit Modelleme (Threat Modeling as Code - TMaC) yaklaşımının CI/CD hattındaki temel işlevi nedir?",
            "en_q": "What is the primary function of Threat Modeling as Code (TMaC) inside a CI/CD DevSecOps pipeline?",
            "options": [
                {"key": "A", "tr": "Mimari tanım dosyalarındaki değişiklikleri her PR'da otomatik tarayıp eksik kontrollerde (ör. Timelock veya mTLS yoksa) derlemeyi durdurmak", "en": "Automatically validating architecture-as-code on every PR and failing builds if mandatory controls are missing", "correct": True},
                {"key": "B", "tr": "Mimari dokümanları elle Word dosyasına yazmak", "en": "Manually writing architecture docs in Word", "correct": False},
                {"key": "C", "tr": "Üretim veritabanını her commit'te silmek", "en": "Wiping production databases on every commit", "correct": False}
            ],
            "tr_rationale": "TMaC, tehdit modelini statik bir PDF olmaktan çıkarıp sürüm kontrollü, otomatik kapılı (policy-gate) yaşayan bir denetim aracına dönüştürür.",
            "en_rationale": "TMaC turns threat models from static PDFs into version-controlled, automated policy gates in CI/CD."
        },
        {
            "id": "ub4_q2",
            "tr_q": "TMaC grafiğinde bir bileşende kontrol (mitigation) tanımlanmadığında CI/CD hattının 'Fail-Closed' davranması ne anlama gelir?",
            "en_q": "What does 'Fail-Closed' pipeline behavior mean when an unmitigated critical threat is detected in a TMaC graph?",
            "options": [
                {"key": "A", "tr": "Dağıtım (deployment) otomatik engellenir ve güvenlik mimarı onayı olmadan üretime geçilemez", "en": "The deployment is automatically blocked until the control is implemented or formally excepted", "correct": True},
                {"key": "B", "tr": "Kod sessizce üretime alınır", "en": "Code is silently deployed to production", "correct": False},
                {"key": "C", "tr": "Testler atlanır", "en": "Tests are skipped", "correct": False}
            ],
            "tr_rationale": "Fail-closed kapısı güvensiz mimari değişikliklerin canlı finansal ortama sızmasını engeller.",
            "en_rationale": "Fail-closed gates prevent unmitigated architectural changes from reaching live financial production."
        }
    ]
}

MODULE_EXAMS = {
    "0": {
        "tr_title": "Modül 0 Bitirme Sınavı: DLT & Dijital Varlık Temelleri",
        "en_title": "Module 0 End Exam: DLT & Digital Asset Fundamentals",
        "questions": [
            {
                "id": "m0_q1",
                "tr_q": "İki banka arası toptan tahvil-nakit takasında (DvP), nakit bacağı geleneksel RTGS (TARGET2) üzerinden geçerken tahvil DLT üzerindedir. Merkez bankası dönüş mesajı ağ kesintisiyle kaybolursa varlığın sonsuza dek kilitlenmemesi için ne gerekir?",
                "en_q": "In cross-ledger DvP where cash settles via RTGS (TARGET2) and bonds on DLT, what prevents permanent asset lockup if the central bank callback drops?",
                "options": [
                    {"key": "A", "tr": "Deterministik zaman aşımı iadesi (Timeout Auto-Refund) ve noter çoğunluk imzalı durum kanıtı", "en": "Deterministic timeout auto-refund and quorum-signed state proof", "correct": True},
                    {"key": "B", "tr": "Tahvil sözleşmesinin imha edilmesi", "en": "Self-destructing the bond contract", "correct": False},
                    {"key": "C", "tr": "Genel blokzincir madencilerine mesaj atılması", "en": "Messaging public miners", "correct": False}
                ],
                "tr_rationale": "Lab 0'da da doğrulandığı üzere zaman kilitli deterministik iade ve noter durum kanıtı bacak asenkronizasyon riskini ortadan kaldırır.",
                "en_rationale": "As verified in Lab 0, deterministic timeout auto-refunds and notary quorum proofs eliminate leg desynchronization risk."
            },
            {
                "id": "m0_q2",
                "tr_q": "Banka bilançosunda tutulan izinsiz bir kripto varlık (Grup 2b) için Basel BCBS SCO60 uyarınca ne kadar sermaye ayrılmalıdır?",
                "en_q": "Under Basel BCBS SCO60, how much capital must a bank hold against an unhedged Group 2b cryptoasset?",
                "options": [
                    {"key": "A", "tr": "%1250 Risk Ağırlığı (Varlık değerinin %100'ü kadar sermaye)", "en": "1250% Risk Weight (100% capital deduction)", "correct": True},
                    {"key": "B", "tr": "%20 Risk Ağırlığı", "en": "20% Risk Weight", "correct": False},
                    {"key": "C", "tr": "%0 Risk Ağırlığı", "en": "0% Risk Weight", "correct": False}
                ],
                "tr_rationale": "BCBS SCO60, yüksek volatilite ve kontrolsüz ağ riski nedeniyle Grup 2b varlıklara %1250 risk ağırlığı uygular.",
                "en_rationale": "BCBS SCO60 assigns a punitive 1250% risk weight to Group 2b cryptoassets due to volatility and permissionless network risks."
            },
            {
                "id": "m0_q3",
                "tr_q": "6 doğrulayıcılı bir QBFT konsensüs kümesi en fazla kaç Bizans (hatalı/kötü niyetli) düğüme rağmen kesinlik üretmeye devam edebilir?",
                "en_q": "A 6-validator QBFT consensus cluster can tolerate at most how many Byzantine (faulty/malicious) nodes?",
                "options": [
                    {"key": "A", "tr": "1 doğrulayıcı (N >= 3f + 1 => 6 >= 4)", "en": "1 validator (N >= 3f + 1 => 6 >= 4)", "correct": True},
                    {"key": "B", "tr": "3 doğrulayıcı", "en": "3 validators", "correct": False},
                    {"key": "C", "tr": "4 doğrulayıcı", "en": "4 validators", "correct": False}
                ],
                "tr_rationale": "3f+1 kuralına göre f=2 için 7 doğrulayıcı gerekir; 6 doğrulayıcı yalnızca f=1 Bizans hatasını tolere eder.",
                "en_rationale": "By N >= 3f + 1, tolerating f=2 requires 7 validators; 6 validators only tolerate f=1 Byzantine fault."
            },
            {
                "id": "m0_q4",
                "tr_q": "Toptan ödemelerde brüt atomik DvP sırasında 3 banka birbirine dairesel borçlu hale gelip likidite tıkandığında (Gridlock) hangi mekanizma devreyi açar?",
                "en_q": "During wholesale gross DvP, if 3 banks form a circular payment dependency causing liquidity gridlock, what resolves it?",
                "options": [
                    {"key": "A", "tr": "Döngü tespitli Likidite Tasarruf Mekanizması (LSM) ile eşzamanlı çok taraflı netleştirme", "en": "Cycle-detecting Liquidity Saving Mechanism (LSM) executing multilateral netting", "correct": True},
                    {"key": "B", "tr": "Düğümlerin yeniden başlatılması", "en": "Rebooting all nodes", "correct": False},
                    {"key": "C", "tr": "İşlem ücretlerinin 100 kat artırılması", "en": "Increasing fees by 100x", "correct": False}
                ],
                "tr_rationale": "LSM yönlendirilmiş döngüleri (A->B->C->A) tespit ederek net pozisyonları atomik olarak takas eder.",
                "en_rationale": "LSM detects directed cycles (A->B->C->A) and settles net balances atomically."
            }
        ]
    },
    "1": {
        "tr_title": "Modül 1 Bitirme Sınavı: Tehdit Ortamı & Güvenlik Mimarisi",
        "en_title": "Module 1 End Exam: Threat Landscape & Security Architecture",
        "questions": [
            {
                "id": "m1_q1",
                "tr_q": "Bir bankanın DLT düğümüne yönelik P2P gölgeleme (Eclipse) saldırısı gerçekleştirildiğinde saldırgan konsensüs üzerinde ne yapabilir?",
                "en_q": "If an attacker successfully executes an Eclipse attack against a bank's DLT node, what can they manipulate?",
                "options": [
                    {"key": "A", "tr": "Düğümün ağ görüşünü izole edip sahte/bayat zincir durumu göstererek mutabakatı bozabilir", "en": "Isolate the node's network view and feed stale or manipulated ledger state", "correct": True},
                    {"key": "B", "tr": "Doğrudan bankanın fiziksel HSM'ini eritebilir", "en": "Physically melt the bank's HSM", "correct": False},
                    {"key": "C", "tr": "SHA-256 matematiksel çakışma üretebilir", "en": "Break SHA-256 collision resistance", "correct": False}
                ],
                "tr_rationale": "Eclipse saldırısı düğümü dürüst eşlerden kopararak konsensüs katılımını ve işlem görünürlüğünü manipüle eder.",
                "en_rationale": "An Eclipse attack severs the node from honest peers, distorting its view of transactions and consensus."
            },
            {
                "id": "m1_q2",
                "tr_q": "Core Banking ile DLT ağı arasındaki entegrasyonda ağ kesintisi sonrası aynı ödeme emrinin iki kez token basmasını engellemek için ne kullanılır?",
                "en_q": "In Core Banking-to-DLT integration, what prevents a network retry from minting tokens twice for the same payment order?",
                "options": [
                    {"key": "A", "tr": "İşlem özeti/UUID tabanlı Idempotent Transactional Outbox deseni", "en": "Idempotent Transactional Outbox pattern with unique correlation IDs", "correct": True},
                    {"key": "B", "tr": "Olay dinleyicisinin kapatılması", "en": "Disabling the event listener", "correct": False},
                    {"key": "C", "tr": "UDP protokolüne geçilmesi", "en": "Switching to UDP", "correct": False}
                ],
                "tr_rationale": "Idempotency ve Outbox kayıtları ağ tekrarlarında mükerrer mutabakatı önler.",
                "en_rationale": "Idempotent deduplication and transactional outboxes prevent duplicate state mutations on retries."
            },
            {
                "id": "m1_q3",
                "tr_q": "STRIDE metodolojisinde bir doğrulayıcının konsensüs mesajını imzaladığını sonradan inkar edememesi hangi güvenlik özelliğidir?",
                "en_q": "In STRIDE, which property prevents a validator from denying it signed a consensus message?",
                "options": [
                    {"key": "A", "tr": "İnkar Edememe (Non-Repudiation)", "en": "Non-Repudiation", "correct": True},
                    {"key": "B", "tr": "Hizmet Aksatma (DoS)", "en": "Denial of Service", "correct": False},
                    {"key": "C", "tr": "Kimliğe Bürünme (Spoofing)", "en": "Spoofing", "correct": False}
                ],
                "tr_rationale": "Dijital imzalar ve değiştirilemez denetim izleri İnkar Edememe (Non-Repudiation) sağlar.",
                "en_rationale": "Digital signatures and immutable audit trails enforce Non-Repudiation."
            },
            {
                "id": "m1_q4",
                "tr_q": "Türkiye'de faaliyet gösteren bir bankanın kurumsal blokzincir projesinde BDDK mevzuatına göre düğümlerin konumu ne olmalıdır?",
                "en_q": "For a bank operating in Turkey under BDDK rules, where must primary and secondary DLT nodes be hosted?",
                "options": [
                    {"key": "A", "tr": "Birincil ve ikincil veri merkezleri Türkiye sınırları içinde olmalıdır", "en": "Both primary and secondary systems must reside domestically within Turkey", "correct": True},
                    {"key": "B", "tr": "Yurt dışı genel bulut bölgelerinde", "en": "In offshore public cloud regions", "correct": False},
                    {"key": "C", "tr": "Konum sınırı yoktur", "en": "No geographic restriction applies", "correct": False}
                ],
                "tr_rationale": "BDDK Bilgi Sistemleri Yönetmeliği Madde 9 ve 33 veri yerelliği zorunluluğu getirir.",
                "en_rationale": "BDDK Information Systems Regulation Articles 9 & 33 mandate domestic hosting."
            }
        ]
    },
    "2": {
        "tr_title": "Modül 2 Bitirme Sınavı: Kurumsal Saklama & Anahtar Yönetimi",
        "en_title": "Module 2 End Exam: Institutional Custody & Key Management",
        "questions": [
            {
                "id": "m2_q1",
                "tr_q": "Bir saldırgan MPC imza sunucularından sadece 1 tanesinin belleğini ele geçirdiğinde (2-of-3 eşik şemasında) müşteri fonlarını çalabilir mi?",
                "en_q": "In a 2-of-3 MPC-TSS custody setup, can an attacker steal funds by compromising the memory of a single signer node?",
                "options": [
                    {"key": "A", "tr": "Hayır; tek bir pay tam özel anahtarı oluşturmaz ve imza eşiği (2) sağlanmadıkça geçerli imza üretilemez", "en": "No; a single share reveals nothing about the full key and cannot meet the 2-of-3 signing threshold", "correct": True},
                    {"key": "B", "tr": "Evet, 1 pay tüm anahtarı içerir", "en": "Yes, 1 share contains the full key", "correct": False},
                    {"key": "C", "tr": "Evet, adres değiştirerek çekebilir", "en": "Yes, by changing the address", "correct": False}
                ],
                "tr_rationale": "Eşik şeması (t-of-n) en az t taraf işbirliği yapmadan imza üretilmesini matematiksel olarak imkansız kılar.",
                "en_rationale": "Threshold signatures mathematically prevent key reconstruction or signing without at least t cooperating parties."
            },
            {
                "id": "m2_q2",
                "tr_q": "Saldırgan bir web tarayıcısı arayüzünü manipüle ederek onaylayıcıya '100 USDC gönder' gösterip gerçekte 'Tüm varlıkları saldırgana yetki ver (approve)' işlemini imzalatmaya çalışıyor. Bunu ne durdurur?",
                "en_q": "An attacker manipulates a web UI to display 'Send 100 USDC' while submitting an unlimited `approve()` payload. What stops this?",
                "options": [
                    {"key": "A", "tr": "Donanımsal TEE/HSM içinde çalışan Kriptografik Niyet Doğrulama (Intent Binding) ve politika motoru", "en": "Cryptographic Intent Binding (WYSIWYS) and policy engine verification inside a TEE/HSM", "correct": True},
                    {"key": "B", "tr": "Daha karmaşık bir kullanıcı şifresi", "en": "A more complex user password", "correct": False},
                    {"key": "C", "tr": "Tarayıcı önbelleğini temizlemek", "en": "Clearing browser cache", "correct": False}
                ],
                "tr_rationale": "Lab 2'de gösterildiği gibi niyet doğrulama, imzalanan işlem özeti ile onaylanan insan-okunabilir niyetin birebir eşleşmesini zorunlu kılar.",
                "en_rationale": "As shown in Lab 2, intent binding enforces exact cryptographic parity between approved intent and the signed payload."
            },
            {
                "id": "m2_q3",
                "tr_q": "FIPS 140-3 Seviye 3 HSM cihazının fiziksel kasası izinsiz açılmaya çalışıldığında cihaz nasıl tepki verir?",
                "en_q": "How does a FIPS 140-3 Level 3 HSM respond when an attacker attempts physical intrusion into its enclosure?",
                "options": [
                    {"key": "A", "tr": "Kurcalama algılama devresi tetiklenir ve tüm dahili anahtarları anında sıfırlar (Zeroization)", "en": "Tamper-response circuits immediately zeroize all internal cryptographic keys", "correct": True},
                    {"key": "B", "tr": "Güvenli modda anahtarları USB'ye kopyalar", "en": "Copies keys to USB in safe mode", "correct": False},
                    {"key": "C", "tr": "Sadece sesli alarm çalar ve anahtarları korur", "en": "Sounds an alarm only while keeping keys in memory", "correct": False}
                ],
                "tr_rationale": "Zeroization, fiziksel saldırıda anahtar materyalinin asla ele geçirilmemesini garanti eder.",
                "en_rationale": "Active zeroization ensures physical intrusion never yields cryptographic key material."
            },
            {
                "id": "m2_q4",
                "tr_q": "SPK ve TÜBİTAK BİLGEM kriterleri doğrultusunda kurumsal anahtar töreninde (Key Ceremony) neden tek bir yöneticiye tam yetki verilmez?",
                "en_q": "Under SPK and TÜBİTAK BİLGEM criteria, why is no single administrator allowed full authority during a Key Ceremony?",
                "options": [
                    {"key": "A", "tr": "İçeriden tehdit (Insider Threat) riskini önlemek için Bölünmüş Bilgi (Split Knowledge) ve İkili Kontrol zorunlu olduğundan", "en": "Split Knowledge and Dual Control are mandatory to eliminate single-actor insider threat", "correct": True},
                    {"key": "B", "tr": "Donanım performansını artırmak için", "en": "To boost hardware throughput", "correct": False},
                    {"key": "C", "tr": "Elektrik faturasını düşürmek için", "en": "To reduce electricity bills", "correct": False}
                ],
                "tr_rationale": "M-of-N pay sahipleri görev ayrılığı (Separation of Duties) ilkesini kriptografik olarak uygular.",
                "en_rationale": "M-of-N custodians cryptographically enforce Separation of Duties."
            }
        ]
    },
    "3": {
        "tr_title": "Modül 3 Bitirme Sınavı: Güvenli Altyapı & Sıfır Güven Düğümler",
        "en_title": "Module 3 End Exam: Secure Infrastructure & Zero-Trust Nodes",
        "questions": [
            {
                "id": "m3_q1",
                "tr_q": "Hyperledger Besu kümesinde bir Validator düğümünün genel ağa açık portları olmamalıdır. Dış eşlerle iletişim nasıl kurulur?",
                "en_q": "A Hyperledger Besu Validator must have zero public-facing ports. How does it communicate with external peers?",
                "options": [
                    {"key": "A", "tr": "DMZ'deki çoklu Sentry düğümleri üzerinden mTLS ve IP beyaz listeli tünellerle", "en": "Via redundant DMZ Sentry nodes over mTLS and strict IP allowlisted tunnels", "correct": True},
                    {"key": "B", "tr": "HTTP üzerinden şifresiz REST API ile", "en": "Over unencrypted HTTP REST API", "correct": False},
                    {"key": "C", "tr": "Doğrudan SSH portunu dünyaya açarak", "en": "By exposing SSH publicly", "correct": False}
                ],
                "tr_rationale": "Sentry mimarisi doğrulayıcı katmanını izole ederek DDoS ve ağ taramalarından korur.",
                "en_rationale": "Sentry node topology isolates the validator tier from direct DDoS and network scanning."
            },
            {
                "id": "m3_q2",
                "tr_q": "Doğrulayıcı anahtarının bir başka veri merkezine taşınması sırasında çift imzalama (Slashing) cezası almamak için hangi dosya mutlaka aktarılmalıdır?",
                "en_q": "When migrating a validator to a backup data center, which file must be exported and imported to prevent Slashing?",
                "options": [
                    {"key": "A", "tr": "EIP-3076 Slashing Koruma Değişim Veritabanı (signing high-watermark)", "en": "EIP-3076 Slashing Protection Interchange Database (signing high-watermark)", "correct": True},
                    {"key": "B", "tr": "Tarayıcı geçmişi dosyası", "en": "Browser history file", "correct": False},
                    {"key": "C", "tr": "README.md dosyası", "en": "README.md file", "correct": False}
                ],
                "tr_rationale": "EIP-3076 dosyası doğrulayıcının geçmişte imzaladığı blok/epoch sınırlarını yeni düğüme bildirir.",
                "en_rationale": "EIP-3076 conveys prior signed slots/epochs so the migrated validator never double-signs."
            },
            {
                "id": "m3_q3",
                "tr_q": "Bir DLT düğümü halka açık bulut üzerinde çalışırken bulut yöneticisinin RAM'deki işlem gizliliğini görmesini ne engeller?",
                "en_q": "When running a DLT node on cloud infrastructure, what prevents the cloud provider admin from inspecting plaintext secrets in RAM?",
                "options": [
                    {"key": "A", "tr": "Donanımsal TEE (Intel SGX / AMD SEV-SNP) bellek şifrelemesi ve Uzaktan Doğrulama", "en": "Hardware TEE memory encryption (Intel SGX / AMD SEV-SNP) with Remote Attestation", "correct": True},
                    {"key": "B", "tr": "Sadece disk şifrelemesi (BitLocker/LUKS)", "en": "Disk encryption alone (LUKS)", "correct": False},
                    {"key": "C", "tr": "VLAN etiketleme", "en": "VLAN tagging", "correct": False}
                ],
                "tr_rationale": "Disk şifrelemesi RAM'i korumaz; yalnızca CPU tabanlı donanımsal TEE bellek sayfalarını şifreler.",
                "en_rationale": "Disk encryption does not protect runtime RAM; only hardware TEEs encrypt active memory pages."
            },
            {
                "id": "m3_q4",
                "tr_q": "Düğüm işletim sisteminde çalışan bir eBPF sensörü neyi tespit etmek için kullanılır?",
                "en_q": "What is an eBPF sensor on a DLT node primarily used to detect?",
                "options": [
                    {"key": "A", "tr": "Çekirdek düzeyinde yetkisiz süreç çalıştırma (`execve`), dosya erişimi ve anomali ağ soketlerini", "en": "Kernel-level unauthorized `execve` calls, sensitive file reads, and rogue network sockets", "correct": True},
                    {"key": "B", "tr": "Solidity derleyici uyarılarını", "en": "Solidity compiler warnings", "correct": False},
                    {"key": "C", "tr": "Müşteri KYC belgelerindeki yazım hatalarını", "en": "Typos in customer KYC documents", "correct": False}
                ],
                "tr_rationale": "eBPF çekirdek seviyesinde düşük gecikmeli güvenlik telemetrisi sağlar.",
                "en_rationale": "eBPF delivers low-overhead, tamper-resistant kernel telemetry."
            }
        ]
    },
    "4": {
        "tr_title": "Modül 4 Bitirme Sınavı: Akıllı Sözleşmeler, Oracle & Ara Katman",
        "en_title": "Module 4 End Exam: Smart Contracts, Oracles & Middleware",
        "questions": [
            {
                "id": "m4_q1",
                "tr_q": "ERC-3643 tabanlı bir tokenize hisse senedi transferinde alıcı adresin ONCHAINID kimliği doğrulanmamışsa veya ülke kısıtlamasına takılıyorsa sözleşme ne yapar?",
                "en_q": "In an ERC-3643 tokenized equity transfer, what happens if the recipient lacks a valid ONCHAINID claim or violates country rules?",
                "options": [
                    {"key": "A", "tr": "Transfer `canTransfer` kontrolünden geçemez ve atomik olarak reddedilir (revert)", "en": "The `canTransfer` compliance check fails and the transaction atomically reverts", "correct": True},
                    {"key": "B", "tr": "Transfer gerçekleşir ve 1 hafta sonra geri alınır", "en": "The transfer settles and is reversed 1 week later", "correct": False},
                    {"key": "C", "tr": "Tokenlar yakılır", "en": "The tokens are burned", "correct": False}
                ],
                "tr_rationale": "ERC-3643 uyum modülü ihlalleri işlem anında engelleyerek düzenleyici ihlalin zincire yazılmasını önler.",
                "en_rationale": "ERC-3643 compliance modules enforce regulatory rules pre-settlement, reverting non-compliant transfers."
            },
            {
                "id": "m4_q2",
                "tr_q": "Bir fiyat oracle'ı ağ kesintisi nedeniyle 4 saattir güncellenmemiş bayat (stale) fiyat dönüyorsa teminatlı kredi sözleşmesi nasıl davranmalıdır?",
                "en_q": "If a price oracle returns stale data (e.g., 4 hours old due to outage), how must a collateralized lending contract respond?",
                "options": [
                    {"key": "A", "tr": "Bayat veri devre kesicisini (Staleness Check) tetikleyip riskli likidasyon/borçlanma işlemlerini durdurmak", "en": "Trigger the Staleness Circuit Breaker and halt borrowing/liquidations", "correct": True},
                    {"key": "B", "tr": "Eski fiyatla sınırsız kredi vermeye devam etmek", "en": "Continue issuing loans at the stale price", "correct": False},
                    {"key": "C", "tr": "Fiyatı 1 USD varsaymak", "en": "Assume price equals 1 USD", "correct": False}
                ],
                "tr_rationale": "`updatedAt` zaman damgası kontrolü bayat oracle fiyatlarıyla sistemin boşaltılmasını engeller.",
                "en_rationale": "Enforcing `updatedAt` staleness bounds prevents exploitation during oracle downtime."
            },
            {
                "id": "m4_q3",
                "tr_q": "Formal Doğrulama (Formal Verification) araçları (Certora, Halmos vb.) bir akıllı sözleşmede neyi garanti altına alır?",
                "en_q": "What do Formal Verification tools (e.g., Certora, Halmos) guarantee for an institutional smart contract?",
                "options": [
                    {"key": "A", "tr": "Toplam arzın rezervlerle eşitliği gibi kritik değişmezlerin tüm olası yürütme yollarında matematiksel olarak korunduğunu", "en": "Mathematical proof that critical invariants (like supply conservation) hold across all execution paths", "correct": True},
                    {"key": "B", "tr": "Web sunucusunun SSL sertifikasının geçerliliğini", "en": "Web server SSL certificate validity", "correct": False},
                    {"key": "C", "tr": "Personel eğitim katılımını", "en": "Staff training attendance", "correct": False}
                ],
                "tr_rationale": "Formal doğrulama, örnek testlerin göremediği tüm uç durumları matematiksel olarak ispatlar.",
                "en_rationale": "Formal verification exhaustively proves mathematical invariants beyond sample-based unit tests."
            },
            {
                "id": "m4_q4",
                "tr_q": "ISO 20022 `pacs.008` ödeme mesajındaki `100.50` tutarının 18 ondalıklı EVM sözleşmesine aktarılırken floating-point (kayan noktalı) sayı kullanılması neye yol açar?",
                "en_q": "What risk arises if middleware uses floating-point arithmetic when converting an ISO 20022 `100.50` amount to 18-decimal EVM uint256?",
                "options": [
                    {"key": "A", "tr": "Yuvarlama/kesme hatası (Precision Loss) nedeniyle mutabakat farkları ve toz (dust) açıkları oluşmasına", "en": "Precision loss and rounding errors causing ledger reconciliation discrepancies", "correct": True},
                    {"key": "B", "tr": "Ağın hızlanmasına", "en": "Faster network throughput", "correct": False},
                    {"key": "C", "tr": "Daha güçlü şifrelemeye", "en": "Stronger encryption", "correct": False}
                ],
                "tr_rationale": "Finansal ara katmanlarda daima kesin `Decimal` veya tamsayı (integer scaled) aritmetik kullanılmalıdır.",
                "en_rationale": "Financial middleware must strictly use exact fixed-point `Decimal` or scaled integer arithmetic."
            }
        ]
    },
    "5": {
        "tr_title": "Modül 5 Bitirme Sınavı: Yönetişim, Risk & Düzenleyici Uyum (GRC)",
        "en_title": "Module 5 End Exam: Governance, Risk & Compliance (GRC)",
        "questions": [
            {
                "id": "m5_q1",
                "tr_q": "KVKK Madde 7 ve GDPR Madde 17 uyarınca bir müşteri verisinin silinmesini talep ettiğinde blokzincir mimarisi nasıl uyum sağlar?",
                "en_q": "How does an enterprise blockchain comply when a customer requests erasure under GDPR Art. 17 or KVKK Art. 7?",
                "options": [
                    {"key": "A", "tr": "Zincir dışı şifreli verinin kullanıcıya özel anahtarını (DEK) kalıcı olarak imha ederek (Crypto-Shredding)", "en": "Permanently destroying the per-user Data Encryption Key (DEK) for off-chain encrypted PII (Crypto-Shredding)", "correct": True},
                    {"key": "B", "tr": "Tüm konsorsiyum veritabanını formatlayarak", "en": "Formatting the entire consortium ledger", "correct": False},
                    {"key": "C", "tr": "Veriyi başka bir akıllı sözleşmeye kopyalayarak", "en": "Copying the data to another smart contract", "correct": False}
                ],
                "tr_rationale": "Crypto-Shredding, zincir bütünlüğünü bozmadan veriyi kriptografik olarak geri döndürülemez şekilde imha eder.",
                "en_rationale": "Crypto-shredding renders off-chain PII permanently unrecoverable without breaking ledger immutability."
            },
            {
                "id": "m5_q2",
                "tr_q": "Zero-Knowledge Proof of Reserve (ZK-PoR) sisteminde kötü niyetli bir saklayıcı yükümlülük toplamını düşürmek için negatif bakiye eklemeye çalışırsa bunu ne engeller?",
                "en_q": "In a ZK Proof of Reserve system, what prevents a malicious custodian from inserting negative user balances to deflate total liabilities?",
                "options": [
                    {"key": "A", "tr": "ZK devresindeki Aralık Kanıtı (Range Proof: bakiye >= 0) kısıtı", "en": "Non-negativity Range Proof constraints (balance >= 0) inside the ZK circuit", "correct": True},
                    {"key": "B", "tr": "Kullanıcı arayüzü uyarısı", "en": "A UI warning message", "correct": False},
                    {"key": "C", "tr": "E-posta onayı", "en": "Email confirmation", "correct": False}
                ],
                "tr_rationale": "Lab 5'te de test edildiği üzere aralık kanıtı olmadan toplam ağaç manipüle edilebilir; ZK devresi her yaprağın >= 0 olduğunu ispatlar.",
                "en_rationale": "As tested in Lab 5, range-proof constraints inside the ZK circuit mathematically forbid negative-balance spoofing."
            },
            {
                "id": "m5_q3",
                "tr_q": "AB DORA Madde 26 TLPT tatbikatları kritik finansal kurumlar için en az kaç yılda bir zorunludur?",
                "en_q": "Under EU DORA Article 26, how frequently are Threat-Led Penetration Tests (TLPT) mandated for significant financial entities?",
                "options": [
                    {"key": "A", "tr": "En az 3 yılda bir", "en": "At least every 3 years", "correct": True},
                    {"key": "B", "tr": "20 yılda bir", "en": "Once every 20 years", "correct": False},
                    {"key": "C", "tr": "Sadece kuruluş aşamasında bir kez", "en": "Only once at incorporation", "correct": False}
                ],
                "tr_rationale": "DORA Madde 26 uyarınca kritik kurumlar her 3 yılda bir tehdit odaklı kırmızı takım tatbikatı yürütmelidir.",
                "en_rationale": "DORA Article 26 requires significant institutions to conduct TLPT at least once every 3 years."
            },
            {
                "id": "m5_q4",
                "tr_q": "CCSS (CryptoCurrency Security Standard) kaç olgunluk seviyesinden oluşur?",
                "en_q": "How many certification maturity levels are defined in the CryptoCurrency Security Standard (CCSS)?",
                "options": [
                    {"key": "A", "tr": "3 Seviye (Seviye 1, Seviye 2 ve en sıkı kurumsal Seviye 3)", "en": "3 Levels (Level 1, Level 2, and strict institutional Level 3)", "correct": True},
                    {"key": "B", "tr": "10 Seviye", "en": "10 Levels", "correct": False},
                    {"key": "C", "tr": "Tek seviye", "en": "Single level", "correct": False}
                ],
                "tr_rationale": "Kurumsal bankalar ve nitelikli saklayıcılar çoklu imzalı/bölünmüş kontrollü CCSS Level 3 hedefler.",
                "en_rationale": "Institutional custodians target CCSS Level 3 with enforced multi-actor controls across key generation and custody."
            }
        ]
    },
    "6": {
        "tr_title": "Modül 6 Bitirme Sınavı: SecOps, İzleme & Olay Müdahalesi",
        "en_title": "Module 6 End Exam: SecOps, Monitoring & Incident Response",
        "questions": [
            {
                "id": "m6_q1",
                "tr_q": "Akıllı sözleşme hazinesinden anormal hızda fon çekimi başladığında saniyeler içinde akışı otomatik kesen standart hangisidir?",
                "en_q": "Which standard automatically throttles abnormal treasury outflows within seconds during an active exploit?",
                "options": [
                    {"key": "A", "tr": "ERC-7265 Devre Kesici (Circuit Breaker)", "en": "ERC-7265 Circuit Breaker", "correct": True},
                    {"key": "B", "tr": "ERC-20", "en": "ERC-20", "correct": False},
                    {"key": "C", "tr": "DNSSEC", "en": "DNSSEC", "correct": False}
                ],
                "tr_rationale": "ERC-7265 önceden tanımlı zaman penceresi çıkış limitini aşan transferleri atomik olarak durdurur.",
                "en_rationale": "ERC-7265 enforces rate-limited outflow caps, automatically halting anomalous mass drains."
            },
            {
                "id": "m6_q2",
                "tr_q": "Bir dijital varlık transferinde alıcı adresin Tornado Cash / yaptırımlı havuzlarla 2 sıçrama (2-hop) ilişkisi saptandı. KYT motoru ne yapmalıdır?",
                "en_q": "A Pre-Tx KYT engine detects a 2-hop exposure to a sanctioned mixer on a pending outbound transfer. What is the required action?",
                "options": [
                    {"key": "A", "tr": "İşlemi imzalamadan önce otomatik bloklamak (Fail-Closed) ve MASAK/uyum incelemesine düşürmek", "en": "Fail-closed: block signing automatically and escalate for MASAK/compliance review", "correct": True},
                    {"key": "B", "tr": "İşlemi onaylayıp 1 ay sonra raporlamak", "en": "Approve now and report 1 month later", "correct": False},
                    {"key": "C", "tr": "Sadece log seviyesini DEBUG yapmak", "en": "Set log level to DEBUG", "correct": False}
                ],
                "tr_rationale": "MASAK ve Seyahat Kuralı uyumu gereği işlem öncesi yüksek riskli transferlerin imzalanması durdurulur.",
                "en_rationale": "Pre-Tx KYT must block high-risk transfers prior to cryptographic signing."
            },
            {
                "id": "m6_q3",
                "tr_q": "Altın Saat (Golden Hour) kriz müdahalesinde T+15. dakikada ele geçirilen bir MPC düğümünün fişini hemen çekmek neden hatalıdır?",
                "en_q": "In the Golden Hour IR playbook, why is immediately pulling the power plug on a compromised MPC node at T+15m a mistake?",
                "options": [
                    {"key": "A", "tr": "RAM'deki geçici adli bilişim kanıtları (bellek içi zararlılar, aktif bağlantılar) silineceği için önce canlı bellek edinimi yapılmalıdır", "en": "Volatile forensic evidence in RAM (fileless payloads, active sockets) will be destroyed; acquire RAM first", "correct": True},
                    {"key": "B", "tr": "MPC düğümleri elektrik kesilince otomatik formatlanır", "en": "MPC nodes auto-format on power loss", "correct": False},
                    {"key": "C", "tr": "Blokzincir durur", "en": "The blockchain halts", "correct": False}
                ],
                "tr_rationale": "Kök neden analizi ve adli delil zinciri için önce uçucu bellek dökümü alınır, ardından ağ izolasyonu yapılır.",
                "en_rationale": "Preserving volatile memory before isolation ensures root-cause artifacts are captured for forensic analysis."
            },
            {
                "id": "m6_q4",
                "tr_q": "Birleşik SIEM korelasyonunda hangi 4 katman bir arada izlenir?",
                "en_q": "Which 4 telemetry layers are correlated in a Unified Institutional DLT SIEM?",
                "options": [
                    {"key": "A", "tr": "Altyapı/eBPF, P2P/Konsensüs, Akıllı Sözleşme Olayları ve MPC/HSM Politika Kayıtları", "en": "Infrastructure/eBPF, P2P/Consensus, Smart Contract Events, and MPC/HSM Policy Logs", "correct": True},
                    {"key": "B", "tr": "Sadece Web sunucusu ve yazıcı logları", "en": "Web server and printer logs only", "correct": False},
                    {"key": "C", "tr": "Yalnızca CPU fan hızı", "en": "CPU fan speed only", "correct": False}
                ],
                "tr_rationale": "4 katmanlı telemetri kör noktaları kapatarak zincir içi ve dışı saldırıları tek ekranda birleştirir.",
                "en_rationale": "4-layer correlation eliminates blind spots across off-chain infrastructure and on-chain execution."
            }
        ]
    },
    "B": {
        "tr_title": "Bonus Modül Bitirme Sınavı: Kurumsal Tehdit Modellemesi (STRIDE-LM)",
        "en_title": "Bonus Module End Exam: Enterprise Threat Modeling (STRIDE-LM)",
        "questions": [
            {
                "id": "mb_q1",
                "tr_q": "Geliştirici GitHub reposundan sızan bir API anahtarıyla CI/CD sunucusuna giren saldırganın MPC onay politikasını değiştirmesi STRIDE-LM'de hangi yolu izler?",
                "en_q": "An attacker uses a leaked API key to pivot from CI/CD into the MPC policy engine. Which STRIDE-LM concept does this illustrate?",
                "options": [
                    {"key": "A", "tr": "Yanal Hareket (Lateral Movement - LM) ve Güven Sınırı İhlali", "en": "Lateral Movement (LM) across Trust Boundaries", "correct": True},
                    {"key": "B", "tr": "Sadece Donanım Eskimesi", "en": "Hardware Obsolescence only", "correct": False},
                    {"key": "C", "tr": "Veri Sıkıştırma", "en": "Data Compression", "correct": False}
                ],
                "tr_rationale": "STRIDE-LM, geleneksel geliştirme/IT düzleminden kriptografik imzalama düzlemine sıçrayan saldırı zincirlerini modeller.",
                "en_rationale": "STRIDE-LM models multi-hop lateral movement from DevOps planes into cryptographic signing planes."
            },
            {
                "id": "mb_q2",
                "tr_q": "FAIR-CAM Monte Carlo simülasyonunun yönetim kuruluna sunduğu en kritik çıktı nedir?",
                "en_q": "What is the key output that FAIR-CAM Monte Carlo simulations deliver to the Board of Directors?",
                "options": [
                    {"key": "A", "tr": "Yıllık Beklenen Kayıp (ALE), %99 Riske Maruz Değer (VaR) ve kontrol yatırımlarının net risk azaltma getirisi", "en": "Annualized Loss Expectancy (ALE), 99% VaR, and net risk reduction ROI of security controls", "correct": True},
                    {"key": "B", "tr": "Kod satır sayısı", "en": "Lines of code count", "correct": False},
                    {"key": "C", "tr": "Sunucu IP listesi", "en": "Server IP list", "correct": False}
                ],
                "tr_rationale": "Sayısal risk modellemesi güvenlik bütçesini tahmine değil istatistiksel kayıp dağılımına dayandırır.",
                "en_rationale": "Quantitative risk modeling grounds security budgets in statistical loss distributions."
            },
            {
                "id": "mb_q3",
                "tr_q": "Kod Olarak Tehdit Modelleme (TMaC) içinde bir yeni Oracle bileşeni eklendiğinde `StalenessCheck` kontrolü eksikse pipeline ne yapmalıdır?",
                "en_q": "In Threat Modeling as Code (TMaC), if a new Oracle component lacks a `StalenessCheck` mitigation, what should the CI/CD pipeline do?",
                "options": [
                    {"key": "A", "tr": "Derlemeyi başarısız sayıp (Fail-Closed) birleştirmeyi engellemek", "en": "Fail-closed and block the PR merge", "correct": True},
                    {"key": "B", "tr": "Kontrolü otomatik olarak eklenmiş gibi işaretlemek", "en": "Mark it as mitigated automatically", "correct": False},
                    {"key": "C", "tr": "Sessizce üretime almak", "en": "Deploy silently to production", "correct": False}
                ],
                "tr_rationale": "Lab Bonus'ta doğrulandığı gibi TMaC, eksik kritik kontrollerde PR'ı otomatik engeller.",
                "en_rationale": "As verified in Bonus Lab, TMaC automatically blocks deployments missing critical mitigations."
            },
            {
                "id": "mb_q4",
                "tr_q": "Saldırı Ağacı (Attack Tree) analizinde bir hedefin gerçekleşme olasılığını en hızlı düşürmek için müdahale edilecek düğüm hangisidir?",
                "en_q": "In Attack Tree analysis, which node structure yields the strongest systemic risk reduction when mitigated?",
                "options": [
                    {"key": "A", "tr": "Birden fazla saldırı dalının birleştiği ortak darboğaz (chokepoint) veya zorunlu AND kapısı kolu", "en": "A shared chokepoint node or mandatory AND-gate branch", "correct": True},
                    {"key": "B", "tr": "Hiçbir saldırı yoluna bağlı olmayan izole yaprak", "en": "An isolated leaf disconnected from attack paths", "correct": False},
                    {"key": "C", "tr": "Dokümantasyon başlığı", "en": "Documentation title", "correct": False}
                ],
                "tr_rationale": "Ortak darboğazlara ve AND kapılarına konulan kontroller aynı anda birden çok saldırı senaryosunu etkisizleştirir.",
                "en_rationale": "Mitigating shared chokepoints or AND-gate branches neutralizes multiple attack paths simultaneously."
            }
        ]
    }
}
