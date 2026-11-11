# Bonus Lab: Kod Olarak Tehdit Modelleme (TMaC) ve FAIR-CAM Sayısal Monte Carlo Risk Motoru

## 1. Yönetici Özeti ve Kurumsal Bankacılık Senaryosu

Geleneksel niteliksel risk matrisleri (Kırmızı / Sarı / Yeşil ısı haritaları) ve standart Web2 STRIDE modelleri kurumsal blokzincir (DLT) ortamlarında üç temel nedenden dolayı yetersiz kalır:
1. **Eksik Kurumsal Vektörler (Hukuki Kesinlik ve Piyasa Manipülasyonu):** Standart STRIDE modeli, tokenize menkul kıymetlerdeki **Hukuki ve Düzenleyici Kesinlik Riskini (`L`)** (örneğin Lahey PRIMA üstverisi eksikliği nedeniyle Basel Grup 2 %1250 sermaye cezası doğması) ve **Piyasa / Ekonomik Manipülasyon (`M`)** vektörlerini (MEV sandviç saldırıları, Oracle TWAP sapmaları) kapsamaz.
2. **İhtiyati Sermaye Rezervi Hesaplayamama:** Banka Risk Komiteleri ve düzenleyiciler (**DORA Madde 8**, **BDDK İç Sistemler** ve **Basel BCBS SCO60**), öznel "Orta/Yüksek" etiketleri yerine para birimi cinsinden **Yıllık Beklenen Kayıp ($\text{ALE}$)** ve **%99 Riske Maruz Değer ($\text{VaR}_{99\%}$)** hesaplaması talep eder.
3. **Mimari Kayma (Architecture Drift):** Statik PDF tehdit modelleri, geliştiriciler CI/CD hattında akıllı sözleşmeleri, köprüleri veya HSM enclave yapılandırmalarını değiştirdiği anda güncelliğini yitirir.

Bu laboratuvar; programatik **8 Güven Sınırlı STRIDE-LM Kod Olarak Tehdit Modelleme (TMaC) Motorunu** ve **10.000 İterasyonlu FAIR-CAM Monte Carlo Finansal Risk Simülatörünü** uygular.

---

## 2. Adım Adım Mimari İşleyiş

```mermaid
flowchart LR
    subgraph TMaC ["1. Programatik 8-Sınırlı DFD Grafiği (threat_model_dlt.py)"]
        TB1_8["Güven Sınırları TB-1..TB-8 (HSM, MPC, Sentry, EVM, Köprü)"]
        Rules["Otomatik STRIDE-LM ve PRIMA Kural Motoru"]
        TB1_8 --> Rules
    end

    subgraph FAIR ["2. 10.000 Koşulu FAIR-CAM Monte Carlo (risk_engine_fair.py)"]
        TEF["PERT Tehdit Olay Sıklığı (TEF) + Dinamik Gaz/MEV Ek Maliyeti"]
        LM["Log-Normal Kayıp Büyüklüğü (Birincil Kayıp + Regülasyon Cezaları)"]
        VaR["ALE ve %99 Kuyruk Sermaye Rezervi (VaR 99%) Hesapla"]
        TEF & LM --> VaR
    end

    Rules -->|"Açık Kalan Kontrol Boşlukları"| FAIR
```

### Laboratuvardaki Kod Bileşenleri

1. **`threat_model_dlt.py` (`EnterpriseDLTThreatModel`):**
   - 8 kurumsal güven sınırının tamamını (`TB-1` İstemci Sınırından `TB-8` Çapraz Zincir Köprü Emanetine kadar) yönlü graf olarak modeller.
   - **STRIDE-LM** ihlallerini otomatik yakalar: eksik FIDO2 niyet bağlama (`S/T`), körlenmemiş ZK-PoR (`I`), eksik EIP-3076 sayaç koruması (`D`), eksik Lahey PRIMA hukuki üstverisi (`L`) ve şifrelenmemiş mempool MEV açıklığı (`M`).
   - CI/CD dağıtımı öncesinde **SLSA Seviye 3 / Sigstore SBOM Kapısını** zorunlu tutar.
2. **`risk_engine_fair.py` (`FAIRMonteCarloEngine`):**
   - Tehdit Olay Sıklığı ($\text{TEF}$) için Beta-PERT ve Kayıp Büyüklüğü ($\text{LM}$) için Log-Normal dağılımlarını kullanarak **10.000 deterministik Monte Carlo simülasyonu** koşturur.
   - **Ekonomik Saldırgan Getiri Tersine Çevrimi** ($\mathbb{E}[\text{Kazanç}] < C_{\text{saldırı}} + \text{SlashedBond}$) denklemini hesaplayarak, teminat kesintisinin saldırıyı ekonomik olarak mantıksız hale getirdiğini kanıtlar.

---

## 3. Otomatize Doğrulama Test Senaryoları (`7/7 Test`)

| Test Kodu | Doğrulama Testi | Önlenen Tehdit | Beklenen Güvenlik Sonucu |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_8_boundary_dfd_graph_completeness` | `TH-B2.1` (Eksik Haritalama) | 8 kurumsal güven sınırının (`TB-1` – `TB-8`) ve sınırlar arası veri akışlarının eksiksiz olduğu doğrulanır. |
| **TEST 2** | `test_stride_lm_automated_threat_generation` | `TH-B1.1`, `TH-B1.2` | Güvenlik kontrolleri kapatıldığında 8 STRIDE-LM kategorisinin tamamının otomatik üretildiği teyit edilir. |
| **TEST 3** | `test_prima_choice_of_law_metadata_check` | `TH-B1.1` (Grup 2 Cezası) | Lahey PRIMA uygulanacak hukuk üstverisi eksik olan menkul kıymet akışlarının yakalandığı doğrulanır. |
| **TEST 4** | `test_cross_chain_tb8_escrow_timelock_check` | `TH-B2.3` (Köprü Kilitlenmesi) | Zaman kilitli otomatik iade mekanizması olmayan çapraz zincir köprülerinin işaretlendiği doğrulanır. |
| **TEST 5** | `test_fair_cam_10000_monte_carlo_var99` | Öznel Tahmin Riski | 10.000 iterasyonla $\text{ALE}$ ve $\text{VaR}_{99\%}$ hesaplanır; kontroller uygulandığında sermaye riskinin $>\%85$ düştüğü kanıtlanır. |
| **TEST 6** | `test_economic_adversary_payoff_inversion` | `TH-B3.2` (Karlı Saldırı) | Zorunlu doğrulayıcı teminat kesintisinin (slashing bond) saldırgan net getirisini negatife çevirdiği kanıtlanır. |
| **TEST 7** | `test_slsa_level3_sbom_cicd_gate` | `TH-B4.2` (Tedarik Zinciri) | Derleme kanıtı `SLSA_LEVEL_3` altında olan paketlerin CI/CD kapısında reddedildiği doğrulanır. |

---

## 4. Çalıştırma Komutu

```bash
python3 labs/lab-bonus-threat-modeling/verify_threat_model.py
```
