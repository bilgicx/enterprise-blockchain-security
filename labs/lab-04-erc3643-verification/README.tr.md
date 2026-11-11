# Lab 4: ERC-3643 (T-REX) İzinli Kurumsal Token Mimarisi, Biçimsel Doğrulama (Certora) ve 10.000 Adımlı Değişmezlik (Invariant) Fuzzing Testi

## 1. Yönetici Özeti ve Kurumsal Bankacılık Senaryosu

Tokenize devlet tahvili, para piyasası fonu veya toptan takas (wholesale settlement) varlığı ihraç eden regüle finansal kuruluşlar, yaptırım listesindeki veya KYC doğrulaması olmayan cüzdanlara serbestçe transfer yapılmasına izin veren standart perakende `ERC-20` kontratlarını kullanamazlar. **ERC-3643 (T-REX)** standardı, her transfer, ihraç (mint) ve zorunlu kurtarma (forced recovery) işleminde zincir üstü kimlik kayıt defteri (`ONCHAINID`) ve modüler uyum kapılarını zorunlu kılarak bu sorunu çözer. Ancak kurumsal akıllı sözleşmeler ileri düzey saldırı vektörlerine maruz kalır:
- **Uyum Kayıt Defteri Atlatma (`TH-41.1`):** KYC/AML onayı sona ermiş veya iptal edilmiş bir yatırımcının tokenlarını eşler arası (P2P) veya ikincil bir havuz üzerinden devretmeye çalışması.
- **Dış Uyum Kancası Gaz Tüketimi / Gas Griefing (`TH-41.4`):** Hatalı veya kötü niyetli bir modüler uyum sözleşmesinin `canTransfer()` çağrısı sırasında tüm işlem gazını tüketerek takas defterinde sistemik Hizmet Reddine (DoS) yol açması.
- **Fonksiyonlar Arası Yeniden Giriş / Cross-Function Reentrancy (`TH-42.1`):** Karmaşık takas veya kurtarma adımları sırasında durum güncellenmeden önce yeniden giriş yapılarak bakiyelerin manipüle edilmesi.
- **Zorunlu Kurtarma (Forced Transfer) Arz Şişmesi (`TH-41.2`):** Saklama kuruluşunun mahkeme kararı veya anahtar kaybı nedeniyle yaptığı `forcedTransfer` işlemi sırasında toplam arzın (`totalSupply`) bozulması.

---

## 2. Adım Adım Mimari İşleyiş

```mermaid
sequenceDiagram
    autonumber
    actor Investor as Kurumsal Yatırımcı
    participant Token as InstitutionalERC3643.sol (EIP-1153 Mutex)
    participant IDReg as IIdentityRegistry (ONCHAINID / KYC)
    participant Comp as IModularCompliance (50k Gaz Korumalı Sandbox)

    Investor->>Token: 1. transfer(to, amount) Çağrısı
    Token->>Token: 2. EIP-1153 Geçici Depolama Kilidini Al (TSTORE / TLOAD)
    Token->>Token: 3. Lahey PRIMA Yargı Alanı Üstverisini Doğrula (!= "")
    Token->>IDReg: 4. isVerified(from) && isVerified(to) && !frozen Kontrolü
    Token->>Comp: 5. Staticcall canTransfer{gas: 50_000}(from, to, amount)
    alt Gaz Sınırı Aşıldı (>50k) veya Uyum / KYC Başarısız
        Comp-->>Token: İşlemi Geri Al / Revert (Fail-Closed)
    else Tüm Kurumsal Uyum Kapıları Geçildi
        Token->>Token: 6. Bakiyeleri Güncelle ve Arz Değişmezliğini Koru (Toplam == TotalSupply)
        Token->>Token: 7. EIP-1153 Geçici Kilidi Serbest Bırak
    end
```

### Laboratuvardaki Kod Bileşenleri

1. **`contracts/InstitutionalERC3643.sol` ve `contracts/EIP1153TransientMutex.sol`:**
   - Fonksiyonlar arası yeniden giriş (reentrancy) saldırılarını gaz maliyeti yaratmadan engelleyen **EIP-1153 Geçici Depolama** (`tload` / `tstore` assembly komutları) kilidine sahip üretim düzeyi Solidity (`^0.8.24`) kontratları.
   - Dış uyum çağrılarını **50.000 gaz** (`COMPLIANCE_GAS_LIMIT`) ile sınırlandırır ve **Lahey PRIMA** uygulanacak hukuk üstverisini zorunlu tutar.
2. **`certora/solvency.spec`:**
   - Certora Doğrulama Dili (CVL) ile yazılmış; `ghostSumOfBalances() == totalSupply()` değişmezliğini, KYC'siz transfer imkansızlığını ve zorunlu kurtarma arz korunumunu matematiksel olarak kanıtlayan biçimsel doğrulama şartnamesi.
3. **`test/BondTokenInvariant.t.sol` ve `erc3643_model.py` / `test_invariants.py`:**
   - Foundry değişmezlik test paketi ve `mint`, `burn`, `transfer`, `forcedTransfer`, `freeze`, `revoke_kyc` fonksiyonları üzerinde **10.000 rastgele durum geçişi (stateful fuzzing)** koşturan doğrulama motoru.

---

## 3. Otomatize Doğrulama Test Senaryoları (`5/5 Test`)

| Test Kodu | Doğrulama Testi | Önlenen Tehdit | Beklenen Güvenlik Sonucu |
| :--- | :--- | :--- | :--- |
| **TEST 1** | `test_10000_stateful_fuzzing_invariants` | `TH-41.2` (Muhasebe Hatası) | 10.000 rastgele işlem boyunca $\sum \text{bakiyeler} + \text{emanet} == \text{totalSupply}$ eşitliğinin %100 korunduğu kanıtlanır. |
| **TEST 2** | `test_kyc_revocation_blocks_transfer` | `TH-41.1` (KYC Atlatma) | Gönderici veya alıcının `ONCHAINID` kaydı iptal edildiği anda transferin engellendiği doğrulanır. |
| **TEST 3** | `test_compliance_hook_gas_sandboxing` | `TH-41.4` (Gaz Tüketimi / DoS) | Dış uyum kancasının 50.000 gaz sınırında izole edildiği ve sınırı aşan çağrıların güvenle reddedildiği teyit edilir. |
| **TEST 4** | `test_eip1153_transient_mutex_reentrancy` | `TH-42.1` (Reentrancy) | Aynı işlem çerçevesinde yapılan yeniden giriş saldırılarının `TSTORE`/`TLOAD` kilidiyle engellendiği doğrulanır. |
| **TEST 5** | `test_prima_jurisdiction_metadata_enforcement` | Hukuki Geçersizlik | Lahey PRIMA yargı alanı üstverisi eksik olan token ihraç ve transferlerinin reddedildiği doğrulanır. |

---

## 4. Çalıştırma Komutu

```bash
python3 labs/lab-04-erc3643-verification/test_invariants.py
```
