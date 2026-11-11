# Lab 1: BFT Konsensüs Durum Makinesi, Çift İmza Cezalandırma (Slashing) ve Sentry Savunması

## 1. Yönetici Özeti ve Kurumsal Bankacılık Senaryosu

İzinli kurumsal blokzincir ağları (Hyperledger Besu QBFT, Quorum IBFT 2.0 ve Canton BFT), çatallanmasız (zero-fork) mutlak takas kesinliği sağlamak için deterministik Bizans Hata Toleranslı ($N = 3f + 1$) konsensüs protokollerine güvenir. Ancak kurumsal doğrulayıcı kümeleri hem ağ katmanında hem de mutabakat katmanında kritik saldırı vektörleriyle karşı karşıyadır:
- **Doğrulayıcı Çift İmza / Equivocation Saldırısı (`TH-03.1`):** Ele geçirilmiş veya kötü niyetli bir doğrulayıcı düğümün aynı blok yüksekliği ve turda iki farklı blok özetini (hash) imzalayarak iki banka arasında bölünmüş defter (split-brain) yaratmaya çalışması.
- **P2P Eclipse ve Sybil İzolasyonu (`TH-03.2`, `TH-03.4`):** Saldırganın karşılıklı TLS (mTLS) olmadan sahte düğüm kimlikleriyle kurumsal düğümün gelen bağlantılarını tekeline alarak düğümü gerçek konsensüs mesajlarından koparması.
- **%33 Bizans Hata Sınırı İhlali (`> f` Düğüm Çevrimdışı):** Ağdaki doğrulayıcıların $f = \lfloor(N-1)/3\rfloor$ adedinden fazlası erişilemez olduğunda, azınlıkta kalan düğümlerin doğrulanmamış blok üretmek yerine işlemi güvenli şekilde durdurması (`FAIL-CLOSED` Safety) zorunludur.

---

## 2. Adım Adım Mimari İşleyiş

```mermaid
sequenceDiagram
    autonumber
    participant Peer as Dış P2P Düğümü
    participant Sentry as Sıfır Güven Sentry Duvarı (mTLS + İzin Listesi)
    participant Val0 as Doğrulayıcı 0 (Blok Önerici)
    participant Quorum as Doğrulayıcı Kümesi (VAL_1, VAL_2, VAL_3)

    Peer->>Sentry: 1. Gelen TCP/RLPx Bağlantı İsteği
    Sentry->>Sentry: 2. Çift Yönlü mTLS Sertifikasını ve Konsorsiyum İzin Listesini Doğrula
    alt Güvenilmeyen Düğüm / Başarısız mTLS
        Sentry-->>Peer: Bağlantıyı Kes ve SIEM Alarmı Üret (MITRE T1498 / STRIDE-D)
    else Doğrulanmış Konsorsiyum Doğrulayıcısı
        Val0->>Quorum: 3. PRE_PREPARE Yayınla (Blok Sırası 1, Tur 0)
        Quorum->>Quorum: 4. Çift İmza Kontrolü Yap ve PREPARE Yayınla (2f+1 Karar Çoğunluğu)
        Quorum->>Quorum: 5. COMMIT Yayınla ve Kesinlik Sertifikası Üret (2f+1 İmza)
    end
```

### Laboratuvardaki Kod Bileşenleri

1. **`bft_consensus_node.py` (`BFTValidatorNode` Sınıfı):**
   - Tam QBFT durum makinesini (`NEW_ROUND` $\to$ `PRE_PREPARE` $\to$ `PREPARE` $\to$ `COMMIT` $\to$ `FINALIZED`) uygular.
   - Matematiksel süper çoğunluk formülünü ($Q = 2f + 1$, burada $f = \lfloor(N-1)/3\rfloor$) zorunlu kılar. $N=4$ doğrulayıcı için $f=1$ ve karar çoğunluğu $Q=3$'tür.
   - `check_equivocation()`: Bir doğrulayıcının aynı `(sequence, round, msg_type)` için iki farklı blok özeti imzaladığını tespit ettiği anda kriptografik hile kanıtı (`EquivocationProof`) üretir ve saldırgan düğümü `slashed_validators` kara listesine alır.
2. **`network_threat_simulator.py` (`SentryNodeFirewall` ve `BFTConsensusClusterSimulator`):**
   - `evaluate_peer_connection()`: Hem kriptografik `mTLS` el sıkışmasını hem de konsorsiyum statik izin listesini (allowlist) zorunlu kılan çift kademeli DMZ korumasını uygular.
   - **STRIDE-LM** ve **MITRE ATT&CK** teknikleriyle (`T1190`, `T1498`, `T1565`) etiketlenmiş yapılandırılmış SIEM alarmları üretir.

---

## 3. Otomatize Doğrulama Test Senaryoları (`5/5 Test`)

| Test Kodu | Test Fonksiyonu | Önlenen Tehdit | Beklenen Güvenlik Sonucu |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_benign_bft_consensus_round` | Olasılıksal Geri Alma (Re-org) | 4 doğrulayıcılı kümenin PrePrepare/Prepare/Commit aşamalarını tamamlayıp 3/4 imzalı `FinalityCertificate` üretmesi. |
| **TEST 2** | `test_byzantine_equivocation_slashing` | `TH-03.1` (Çift İmza / Double Signing) | Saldırgan `ADV_3` düğümünün çelişkili `0xAAAA` ve `0xBBBB` oylarının yakalanması, hile kanıtı üretilmesi ve ihraç edilmesi. |
| **TEST 3** | `test_sentry_mtls_peer_defense` | `TH-03.2`, `TH-03.4` (Sybil/Eclipse) | Sahte mTLS sertifikalı düğümün ve izin listesinde olmayan Eclipse saldırganının Sentry DMZ sınırında engellenmesi. |
| **TEST 4** | `test_fault_tolerance_threshold_safety` | Bölünmüş Ağ (Split-Brain) | 1 düğüm çevrimdışı iken ($3/4 \ge 2f+1$) ağın blok üretmeye devam etmesi; 2 düğüm çevrimdışı iken ($2/4 < 2f+1$) güvenli duruşa geçmesi. |
| **TEST 5** | `test_stride_mitre_telemetry_alerts` | Kör SOC Operasyonları | `STRIDE-D` ve `MITRE T1498` etiketli `CRITICAL` seviyesinde SIEM alarmının üretilmesi. |

---

## 4. Çalıştırma Komutu

```bash
python3 labs/lab-01-consensus-bft-simulation/verify_lab_01.py
```
