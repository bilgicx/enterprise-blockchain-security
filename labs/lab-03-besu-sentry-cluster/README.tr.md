# Lab 3: Hyperledger Besu 4-Doğrulayıcılı Sentry Kümesi, Mikrosegmentasyon ve EIP-3076 Slashing Koruması

## 1. Yönetici Özeti ve Kurumsal Bankacılık Senaryosu

Blok imzalayan kurumsal bir doğrulayıcı (validator) düğümün doğrudan dış ağlara (WAN) açılması veya üzerinde JSON-RPC arayüzlerinin aktif bırakılması, **AB DORA Madde 9**, **BDDK Bilgi Sistemleri Yönetmeliği** ve **NIST CSF 2.0 (PR.AC)** ilkelerini doğrudan ihlal eder. Bu durum uzaktan kod yürütme (RCE), DDoS ile konsensüs durdurma (`TH-31.1`) ve özel anahtar sızıntısı risklerini doğurur. Ayrıca Yüksek Erişilebilirlik (HA) aktif-pasif yedeklilik geçişlerinde (failover), yedek düğüm eski bir blok sayacı (watermark) ile ayağa kalkarsa birincil düğümün zaten imzaladığı bir bloğu tekrar imzalayarak geri döndürülemez **Çift İmza Cezasına / Slashing (`TH-34.1`)** yol açabilir.

Bu laboratuvar; çift bacaklı **Sentry Düğümleri** arkasına izole edilmiş **4 Doğrulayıcılı Hyperledger Besu QBFT Kümesi** ve **EIP-3076 Monotonik Slashing Koruma Motoru** için tam kapsamlı Kod Olarak Altyapı (IaC) yapılandırmasını ve doğrulama test paketini sunar.

---

## 2. Adım Adım Mimari İşleyiş

```mermaid
flowchart TB
    subgraph WAN ["Konsorsiyum WAN / Dış Eş Düğümler"]
        ExtPeer["Karşı Banka Düğümü"]
    end

    subgraph DMZ ["sentry-dmz Ağı (Çift Bacaklı Sınır Bölgesi)"]
        S1["sentry-1 (P2P: 30303)"]
        S2["sentry-2 (P2P: 30304)"]
        RPC["rpc-gateway (Salt-Okunur ETH,NET,WEB3)"]
    end

    subgraph Core ["validator-net (internal: true / Sıfır Dış Erişim)"]
        V1["validator-1 (QBFT İmzacı)"]
        V2["validator-2 (QBFT İmzacı)"]
        V3["validator-3 (QBFT İmzacı)"]
        V4["validator-4 (QBFT İmzacı)"]
        EIP["EIP-3076 Donanımsal Monotonik Sayaç (High-Water Mark)"]
    end

    ExtPeer <-->|"Statik Enode İzin Listesi"| S1 & S2
    S1 & S2 <-->|"İç RLPx Örgü Ağı"| V1 & V2 & V3 & V4
    RPC -->|"Salt-Okunur Durum Senkronu"| S1 & S2
    V1 & V2 & V3 & V4 -->|"İmza Öncesi Sayaç Denetimi"| EIP
```

### Laboratuvardaki Altyapı ve Kod Bileşenleri

1. **`docker-compose.yml`:** Üç izole Docker ağını (`sentry-dmz`, `client-net` ve `internal: true` olarak kilitlenmiş `validator-net`) tanımlar. Doğrulayıcı düğümlerde `--rpc-http-enabled=false` ve `--discovery-enabled=false` zorunludur; dış dünyaya hiçbir port açılmaz.
2. **`genesis.json`:** Deterministik **QBFT** konsensüs parametrelerini (`chainId: 1337`, `blockperiodseconds: 2`, `epochlength: 30000`, `requesttimeoutseconds: 4`) ve `extraData` içindeki 4 başlangıç doğrulayıcı adresini yapılandırır.
3. **`permissions_config.toml`:** Düğüm ve hesap bazlı statik izin listesini (`nodes-allowlist`) uygular; listede olmayan `enode://` kimlikleri TCP/RLPx katmanında reddedilir.
4. **`verify_cluster.py`:** Ağ topolojisini, QBFT genesis parametrelerini, statik P2P izin listesini ve **EIP-3076 Monotonik Slashing Koruma Durum Makinesini** çift imza ve geçmişe dönük (rewind) imzalama saldırılarına karşı otomatik denetler.

---

## 3. Otomatize Doğrulama Test Senaryoları (`4/4 Test`)

| Test Kodu | Doğrulama Aşaması | Önlenen Tehdit | Beklenen Güvenlik Sonucu |
| :--- | :--- | :--- | :--- |
| **AŞAMA 1** | **Docker Ağ Mikrosegmentasyon Denetimi** | `TH-31.1`, `TH-31.2` | `validator-net` ağının `internal: true` olduğu ve 4 doğrulayıcıda RPC ile port yönlendirmenin kapalı olduğu doğrulanır. |
| **AŞAMA 2** | **QBFT Genesis ve Kesinlik Denetimi** | Çatallanma / Gecikme | Deterministik QBFT parametreleri (`blockperiodseconds: 2`) ve 4 doğrulayıcı kimliği teyit edilir. |
| **AŞAMA 3** | **Sıfır Güven P2P İzin Listesi Denetimi** | `TH-32.1` (Yetkisiz Enode) | `permissions_config.toml` içinde tüm 7 düğümün açık `enode://` beyaz listesiyle korunduğu doğrulanır. |
| **AŞAMA 4** | **EIP-3076 Monotonik Slashing Motoru** | `TH-34.1` (HA Failover Çift İmza) | Blok 105'te aynı yüksekliğe farklı özetle çift imza atılması ve Blok 102'ye geri dönük (rewind) imza atılması engellenir (`FAIL-CLOSED`). |

---

## 4. Çalıştırma Komutu

```bash
python3 labs/lab-03-besu-sentry-cluster/verify_cluster.py
```
