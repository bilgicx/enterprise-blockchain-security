# Dijital Varlık Olay Müdahalesi: "Altın Saat" (Golden Hour) Kılavuzu ve Operasyon Planı

**Hedef Kitle:** Güvenlik Operasyon Merkezi (SOC) Yöneticisi, Olay Yöneticisi (Incident Commander), Baş Akıllı Sözleşme Mühendisi, CISO ve Hukuk Müşavirliği.  
**Sınıflandırma:** Operasyonel Güvenlik Kılavuzu (Kurumsal Hazırlık Belgesi)  
**Mevzuat ve Standartlar:** AB DORA (Tüzük 2022/2554 Md. 17-20), 5549 Sayılı MASAK Kanunu, 6698 Sayılı KVKK Md. 12, NIST SP 800-61 Rev. 2.

---

## Dijital Varlıklarda "Altın Saat" (Golden Hour) Kavramı

Geleneksel kurumsal siber güvenlikte Ortalama İyileştirme Süresi (MTTR) saatler veya günlerle ölçülür. DLT ortamlarında ise **bir akıllı sözleşme veya köprü istismarı tüm bir likidite havuzunu veya hazineyi 15 ila 45 saniye içinde (1 ila 3 blok süresi) tamamen boşaltabilir**. **Altın Saat (T+0 ila T+60 dakika)**; sistemik yayılmayı durdurmak, uçucu bellek delillerini korumak, ele geçirilmiş kriptografik anahtarları izole etmek ve yasal regülasyon bildirimlerini başlatmak için kurumun sahip olduğu mutlak operasyonel zaman penceresidir.

```mermaid
timeline
    title Dijital Varlık Olay Müdahalesi Altın Saat Zaman Çizelgesi
    T+0 ila T+5 dk : Otomatik Tespit & SIEM Korelasyonu : Katmanlar arası alarm PagerDuty seviyesini tetikler
    T+5 ila T+15 dk : Otomatik Devre Kesici Aktivasyonu : ERC-7265 hız sınırlayıcı devreye girer; çoklu imza ile acil durdurma
    T+15 ila T+30 dk : Anahtar İzolasyonu & Sentry Karantinası : MPC biletleri iptal edilir; şüpheli doğrulayıcı ağı kesilir
    T+30 ila T+45 dk : Canlı Sistem Adli Bilişimi : Uçucu RAM dökümü alınır; Tetragon eBPF izleri dışa aktarılır
    T+45 ila T+60 dk : Yasal Durum Değerlendirmesi & Bildirim : DORA Md. 19 ilk bildirimi; MASAK/KVKK resmi bildirimleri
```

---

## 1. Aşama: T+0 ila T+5 Dakika — Otomatik Tespit ve İnceleme

### Acil Tetikleyiciler (Aşağıdaki durumlardan herhangi biri 1. Seviye PagerDuty alarmını tetikler):
1. **ERC-7265 Kasa Çıkış Anomalisi:** 15 dakikalık kayar pencerede kümülatif kasa çıkışının **Toplam Kilitli Değerin (TVL) %15'ini** aşması.
2. **SIEM Katmanlar Arası Korelasyon:** eBPF sensörünün bir doğrulayıcı düğümde yetkisiz `SYS_PTRACE` çağrısı tespit etmesini takip eden 60 saniye içinde zincir üzerinde olağan dışı flaş kredi veya basım işlemi gerçekleşmesi (`TH-61.1`).
3. **HSM Hata Artışı:** Fiziksel HSM kümesinden art arda 3 kez `CKR_PIN_INCORRECT` veya `CKR_DEVICE_ERROR` alarmı gelmesi (`TH-02.2`).
4. **Mempool Gölge Yürütme Alarmı:** İşlem havuzunda bekleyen bir işlemin kontrat değişmezliğini ($\sum \text{bakiyeler} \neq \text{totalSupply}$) bozduğunun tespit edilmesi.

### Olay Yöneticisi Kontrol Listesi (T+0 ila T+5):
- [ ] Olayın gerçekliğini doğrula; sahte pozitif alarmları ele.
- [ ] Bant dışı güvenli kriz odası köprüsünü kur (Signal veya fiziksel toplantı odası; şirket e-postası veya Slack asla kullanılmaz).
- [ ] Rolleri ata: **Olay Yöneticisi (Incident Commander)**, **Zincir Üstü Baş Araştırmacı**, **HSM/Altyapı Lideri**, **Hukuk ve Uyum Temsilcisi**.

---

## 2. Aşama: T+5 ila T+15 Dakika — Sınırlama ve Devre Kesiciler

```mermaid
sequenceDiagram
    autonumber
    participant Mon as SIEM İzleyici
    participant MultiSig as 2/3 Bölgesel Durdurma Heyeti
    participant Contract as ERC-7265 Devre Kesici
    participant Relayer as Köprü / RPC İletici

    Mon->>MultiSig: 1. Kritik Seviye Güvenlik Alarmı Gönder
    MultiSig->>Contract: 2. İmzalı pause() İşlemini Yayınla
    Contract->>Contract: 3. Durumu PAUSED_RATE_LIMIT Olarak Değiştir
    Contract-->>Relayer: 4. EmergencyPaused Olayını Tetikle
    Relayer->>Relayer: 5. Takas Köprüsü İşlemlerini Durdur (Fail-Closed)
```

### Aksiyon Maddeleri:
- [ ] **Akıllı Sözleşme Devre Kesicilerini Çalıştır:** Çok bölgeli 2/3 acil durum anahtarlarıyla (`EU_FRANKFURT`, `US_NEW_YORK`, `APAC_SINGAPORE`) token veya kasa sözleşmesine `pause()` işlemini gönder.
- [ ] **Köprü İleticilerini Kapat:** Tüm zincir dışı köprü ileticilerine acil kapatma sinyali göndererek zincirler arası para çıkışlarını dondur (`TH-44.1`).
- [ ] **MPC İmza Biletlerini İptal Et:** Politika Motoru üzerindeki tüm aktif biletleri geçersiz kıl; MPC imza kümesini ret moduna (`FAIL-CLOSED`) geçir.

---

## 3. Aşama: T+15 ila T+30 Dakika — Anahtar İzolasyonu ve Sentry Karantinası

- [ ] **Şüpheli Doğrulayıcı Düğümleri Karantinaya Al:** Sentry DMZ düğümlerindeki `permissions_config.toml` dosyasından şüpheli doğrulayıcı kimliğini çıkar ve izinleri Besu üzerinde JSON-RPC ile yeniden yükle.
- [ ] **EIP-3076 Sayaç Kilidini Doğrula:** Yedek doğrulayıcıların eski blok yükseklikleriyle ayağa kalkmadığını kontrol ederek failover sırasında çift imza atılmasını (slashing) engelle.
- [ ] **HSM Sıfırlama Değerlendirmesi:** Fiziksel kurcalama veya bellek çıkarma şüphesi varsa, DPO + CISO çift onayıyla anahtar imha törenini (`C_DestroyObject`) hazırla.

---

## 4. Aşama: T+30 ila T+45 Dakika — Yeniden Başlatmasız Canlı Sistem Adli Bilişimi

Ele geçirilmiş bir doğrulayıcı veya MPC sunucusu asla kapatılmamalı veya yeniden başlatılmamalıdır; uçucu RAM belleği çözülmüş anahtar paylarını, işlem kayıtlarını ve saldırgan bağlantılarını barındırır.

### Adli Bilişim Prosedürleri:
1. **Uçucu Belleğin (RAM) Korunması:** Sunucuyu yeniden başlatmadan, canlı bellek dökümünü izole edilmiş adli bilişim diskine aktar.
2. **eBPF Güvenlik İzlerinin Dışa Aktarımı:** Çekirdek sistem çağrılarını ve ptrace olaylarını kaydeden Tetragon güvenlik loglarını topla.
3. **Mempool Anlık Görüntüsü Alımı:** Doğrulayıcı JSON-RPC arayüzü (`txpool_besuTransactions`) üzerinden bekleyen işlemleri dondur ve saldırganın işlem adreslerini belgele.

---

## 5. Aşama: T+45 ila T+60 Dakika — Yasal Değerlendirme ve Zorunlu Bildirimler

| Düzenleyici Otorite | Mevzuat Dayanağı | Yasal Bildirim Süresi | Bildirim Kanalı / Ekranı |
| :--- | :--- | :--- | :--- |
| **AB Yetkili Otoritesi (DORA)** | Tüzük 2022/2554 Madde 19 | Büyük BİT olaylarında **en geç 4 saat içinde ilk bildirim** | Standart DORA Olay Bildirim Portalı (ESMA/EBA şablonu) |
| **SPK (Sermaye Piyasası Kurulu)** | 6362 S.K. Madde 35/B (7518 S.K.) | Müşteri varlıklarını etkileyen durumlarda **derhal / aynı gün** | SPK Kurumsal İletişim ve Denetim Portalı |
| **BDDK (Bankacılık Düzenleme)** | Bankalar BS Yönetmeliği Madde 33 | Kritik bilgi sistemi ihlallerinde **en geç 24 saat içinde** | BDDK BİS Bilgi Güvenliği Bildirim Ekranı |
| **MASAK (Mali Suçları Araştırma)** | 5549 Sayılı Kanun Madde 4 | Hırsızlık veya aklama şüphesinde **Şüpheli İşlem Bildirimi (ŞİB/SAR)** | MASAK Online ŞİB Bildirim Sistemi |
| **KVKK (Kişisel Verileri Koruma)** | 6698 Sayılı Kanun Madde 12 | Kişisel verilerin ifşası durumunda **en geç 72 saat içinde** | KVKK Veri İhlali Bildirim Ekranı |
