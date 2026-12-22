# Changelog

Bu dosya, v1.4'ten bu yana yapılan tüm değişiklikleri tek bir yerde özetler.
This file summarizes every change made since v1.4 in one place.

---

## 🇹🇷 Türkçe

### 🆕 v2.10.0 — Yeni taban modeller ve dosya taşıma düzeltmesi
- **Önemli hata:** `X.safetensors` taşınırken/yeniden adlandırılırken aynı klasördeki `X.v2.safetensors` ve onun önizleme/bilgi dosyaları da birlikte sürükleniyordu. Artık her model yalnızca kendi dosyalarını alır.
- **Çakışmada "atla":** hedefte model zaten varsa yan dosyalar da yerinde kalır; set bölünmez.
- **Yeni/ayrılan taban klasörleri:** Fibo, Ideogram, Ming Image, Hunyuan3D, Hunyuan 1, Wan Image, HappyWan, Pony V7, Qwen Image 2 / 2.1 / 3. `LTXV*` adları artık `LTX Video` altında toplanır. Sonraki taramada bu modellere ait dosyalar yeni klasörlerine taşınabilir.
- Büyük harfli uzantılar (`.SAFETENSORS`) artık taranır.

### 🧩 v2.9.3 — Paralel sürümler artık "eski sürüm" sayılmıyor
- **Asıl hata:** "Eski sürümleri ayıkla" aynı modelin tüm sürümlerini tek bir zincir sayıyordu. Aynı modelin Illustrious (ILL) ve Pony gibi **farklı taban modelli** sürümleri paralel varyanttır, eski/yeni değil; yine de yalnızca en yüksek sürüm numaralısı tutulup diğerleri "Eski Sürümler"e atılıyordu. Artık karşılaştırma **aynı model + aynı taban model** içinde yapılır; taban bilinmiyorsa dosyaya dokunulmaz.
- **Dosya adından taban çıkarımı:** Civitai/yan dosya taban vermediğinde, dosya adındaki açık etiket kullanılır (`Ad_ILL`, `Ad-IL`, `Ad [Pony]`, `pdxl_Ad`, `NameIllustrious`, `SDXL`...). Yalnızca yedektir, Civitai verisini asla ezmez; belirsizse (`Pony + ILL` birlikte) tahmin yapılmaz; `ill health` gibi sıradan kelimeler sayılmaz (kısa biçimler yalnızca BÜYÜK harfle). Yeniden adlandırmada da taban eki için aynı yedek kullanılır.

### 🧭 v2.9.2 — "Taban bulunamadı" dosyalarının ana klasöre taşınması düzeltildi
- **Asıl neden:** Modelin yanında yalnızca `activation text`/not içeren bir `.json` (Forge ya da bu uygulama yazmış) varsa, uygulama "bilgi zaten var" sanıp Civitai'ye hiç sormuyordu; taban model boş kalıyor ve dosya **ana klasöre** taşınıyordu. Artık `.json` ve `.civitai.info` birlikte okunur, taban model yoksa API sorulur.
- **Yanlış sürüm kimliği:** `.civitai.info` içindeki *model* kimliği (`modelId`), `/model-versions/` adresine sürüm kimliği gibi gönderiliyordu; bu, hiç ilgisi olmayan başka bir modelin bilgisini (yanlış taban/isim) getirebiliyordu. Artık gerçek sürüm kimliği (`id`) kullanılır; yoksa hash ile aranır. Yeniden adlandırma modunda da aynı düzeltme yapıldı.
- **Hız sınırı / geçici hatalar:** Civitai 429/5xx döndürdüğünde bu "veri yok" sayılıyordu. Artık bekleyip (Retry-After'a uyarak) 3 kereye kadar yeniden denenir ve log'da durum kodu görünür.
- **Taban bilinmiyorsa dosya yerinde kalır:** Taban model belirlenemeyen dosya artık ana klasöre taşınıp düzleştirilmez; olduğu yerde bırakılır ve log'a yazılır.

### 🩹 v2.9.1 — Trigger çıkarımı gerilemesi düzeltildi
- **Kıyafet LoRA'larında eksik trigger:** v2.6.0'daki "başlıkla ilişki" filtresi, başlıkla bağı olmayan kıyafet parçalarını atıyordu ("Maid Outfit" başlığında yalnızca `maid headdress` kalıyordu). Artık ilişki yalnızca **sıralamayı** etkiler; sık tekrarlanan hiçbir kıyafet parçası elenmez (eski davranış).
- **Açıklamadaki kalın/kod yazı gürültüsü:** v2.8.0'daki "vurgulanan kelimeler" okuması, açıklamada rastgele kalın yazılmış ifadeleri (`Tag`, `detailed backgrounds`, `soft lighting`, `Illustrious`) trigger sanıp örnek görsellerden gelen doğru sonucun önüne geçebiliyordu. Artık yalnızca "trigger / activation / keyword" cümlesindeki `<code>`/kalın ifadeler okunur; ayar, taban model ve sahne/kalite sözcükleri elenir.

### 🖼️ v2.9.0 — Çift önizleme sorunu
- **Kapak artık tek biçimde iner:** `xxx.preview.png` / `.jpg` / `.webp` / `.gif` / `.mp4` / `.webm`. Daha önce `xxx.preview.png` zaten varken (Civitai Helper vb.) ikinci bir `xxx.jpg` iniyordu; önizleme kontrolü artık `.preview.` adlarını ve videoları da kapsıyor.
- Önizleme dosya türü uzantıya/Content-Type'a değil, **dosyanın gerçek imzasına** göre belirlenir. Önce gerçek görsel tercih edilir; modelde yalnızca video varsa `.preview.mp4` olarak indirilir.
- **Kopya Bulucu çift önizlemeleri de temizler:** modelin `xxx.preview.*` dosyası varsa aynı isimli düz `xxx.png/.jpg/...` kopyaları `Kopyalar/Önizleme Kopyaları` klasörüne taşınır (silinmez). Yalnızca düz görseli olan modelde en büyük görsel `xxx.preview.*` adına çevrilir, diğerleri taşınır. Ayrı `.preview.mp4` + `.preview.webp` gibi çiftlere dokunulmaz.

### 🧠 v2.8.0 — Daha akıllı adlandırma ve açıklama okuma
- **Temiz isimler:** Civitai başlığındaki emoji, `[Illustrious]` / `| Pony` gibi taban model etiketleri ve gereksiz "LoRA" kelimesi dosya adından ayıklanır (taban model zaten sona ayrıca eklenir).
- **Sürüm adı dosya adına eklenir** (`Maid Outfit v2.0 - Illustrious`, `... (Lite) - ...`). Aynı modelin farklı sürümleri artık çakışmaz. Ayrı bir anahtarla kapatılabilir. Not: "Civitai Adından Farklı Olan Tümü" modunda eski adlandırmaya sahip dosyalar yeni biçime yeniden adlandırılır.
- **Dosyanın kendi içinden çıkarım:** Civitai'de kaydı olmayan dosyalarda `.safetensors` başlığındaki eğitim bilgisi (başlık/çıktı adı, taban model, en sık eğitim etiketleri) okunur; anlamsız dosya adı ve eksik trigger buradan doldurulur. Ağırlıklar okunmaz, yalnızca başlık.
- **Açıklamadan daha iyi trigger:** Yazarın `<code>` / kalın yazdığı trigger kelimeleri en güvenilir kaynak olarak ilk sırada okunur. Sürüm açıklaması da model açıklamasıyla birlikte değerlendirilir.
- **Uzun açıklama → örnek prompt:** Açıklama + örnek görseller tek bir kullanıma hazır örneğe çevrilir ve LoRA kartının `notes` alanına yazılır: `<lora:ad:ağırlık>, trigger, ...`, Negative ve Settings (CFG/sampler/steps/clip skip). Önerilen ağırlık açıklamadan okunup `preferred weight` alanına yazılır. Dolu notlara dokunulmaz; poz/konsept LoRA'larında örnekteki tesadüfi kıyafetler ayıklanır.

### ⏹ v2.7.0 — Durdur düğmesi
- Log kartına **Durdur** düğmesi eklendi. İşlem sırasında aktif olur; basınca geçerli dosya bitince işlem durur, o ana kadar yapılanlar korunur ve butonlar tekrar açılır. Artık programı kapatıp açmak gerekmez.
- Tüm modlarda çalışır (Checkpoint/LoRA düzenleme, Akıllı Temizlik, İsim & Trigger, Kopya Bulucu). Kopya Bulucu'da tarama aşamasında durdurulursa hiçbir dosya taşınmaz.
- Dört dilde (TR/EN/JA/ZH) arayüz metni eklendi.

### 🔗 v2.6.0 — Model başlığı ve açıklamasıyla ilişkili trigger çıkarımı
- Trigger kelimeleri artık **model başlığı ve açıklamasıyla ilişkilendirilerek** seçiliyor. Örnek prompt'lardan gelen bir ifade başlıkla (güçlü) veya açıklamayla (zayıf) ortak anlamlı bir kelime paylaşıyorsa öne çıkar; renk, sürüm, taban model adı gibi dolgu kelimeler ilişki sayılmaz.
- **Poz ve konsept LoRA'larına artık kıyafet trigger'ı eklenmiyor.** Bu modellerde örnek görsellerdeki kıyafet tesadüfidir; kıyafet ifadesi yalnızca model başlığında geçiyorsa tutulur ("Pantyhose Pose" gibi). Açıklamadan gelen listelerde de aynı eleme yapılır.
- Poz/konsept modellerinde başlıkla ilişkili ifadeler ("arched back pose" gibi) artık "poz/sahne" filtresine takılıp elenmiyor.
- Kıyafet LoRA'larında, başlık/açıklamayla ilişkili kıyafet ifadeleri varsa ilgisiz (tesadüfi) olanlar elenir; hiçbiri ilişkili değilse eski davranış korunur.

### ⏱️ v2.5.0 — En yeniden eskiye işleme
- Tüm işlem modları (sınıflandırma ve isim/trigger doldurma) artık dosyaları **değişiklik tarihine göre en yeniden en eskiye** işler. Yeni indirdiklerin ilk sırada olur; büyük kütüphanede tamamını beklemeden durdurabilirsin.

### 🖼️ v2.4.1 — Uygulama ikonu ve sürüm bilgisi
- LoRA Librarian için özel **uygulama ikonu** tasarlandı (pencere, görev çubuğu, masaüstü/Dock). Windows için `.ico`, macOS için `.icns`, Linux için `.png`; `assets/` klasöründe. İkon ayrıca koda gömülü olduğu için pencere ikonu her platformda ek dosya gerektirmeden görünür.
- Windows'ta görev çubuğunda artık "python" yerine uygulamanın kendi ikonu ve adı görünür (özel AppUserModelID).
- Windows `.exe` dosyasına **sürüm bilgisi** eklendi (ürün adı, yayıncı, sürüm, lisans): Dosya Özellikleri ve Görev Yöneticisi'nde "bilinmeyen program" gibi görünmez.
- İkonlar `tools/make_icons.py` ile yeniden üretilebilir.

### 🧩 v2.4.0 — Yeni taban modeller
- Taban model tanıma genişletildi: **MOSS Image**, **Z-Image** (Turbo/Base), **Flux 2** ve **Flux 3** (Klein dahil), **Lumina**, **Ernie Image**, **Hunyuan Image**, **PixArt**, **Mochi**, **CogVideoX** artık kendi klasörlerine ayrılıyor.
- **Flux 1 / Flux 2 / Flux 3 artık ayrı klasörler:** nesiller birbiriyle uyumlu olmadığı için. Daha önce `Flux` klasöründe duran Flux 2 LoRA'ları bir sonraki çalıştırmada `Flux 2` klasörüne taşınır.
- Tanınmayan yeni bir taban model çıkarsa, Civitai'nin verdiği adla kendi klasörü açılmaya devam eder (kayıp olmaz).

### 🧍 v2.3.0 — Poz kategorisi + tema ayarları
- **Yeni kategori: Poz.** "Kategoriye Göre" seçeneği artık Konsept ve Arkaplan'ın yanında Civitai'de `poses`/`pose` etiketli modelleri de ayrı bir **Poz** klasörüne ayırıyor. Poz LoRA'ları çoğunlukla `concept` etiketini de taşıdığı için Poz kontrolü Konsept'ten önce yapılıyor.
- Koyu tema zemin rengi `#181826` yapıldı; vurgu (buton) rengi daha koyu ve kırmızıya yakın bir tona çekildi (karanlıkta göz almasın diye). Açık tema vurgusu da aynı tona getirildi.

### 🎨 v2.2.0 — KDE Breeze Dark esinli yeni tasarım + klasör geçmişi açılır liste
- Arayüz, paylaşılan görsel (KDE "Application Style" ekranı) ölçülerek yeniden tasarlandı: arduvaz zemin `#2c3746`, kontrol yüzeyi `#323e4f`, ince çerçeve `#606974`, mercan vurgu `#f77067`; düz ve sakin görünüm, gradient şerit kaldırıldı.
- Kenar çubuğunda tam genişlikte düz mercan "seçili" satır; renkli emoji'ler menüden kaldırıldı (tek renkli, sade görünüm).
- iOS tarzı anahtarlar yerine **Breeze tarzı onay kutuları**; ince kaydırıcı (yuvarlak tutamaç), ince ilerleme çubuğu (mercan çerçeveli), ince oklu açılır menüler, ana işlem düğmeleri tek renk (mercan). Açık tema da aynı tasarımın açık karşılığı.
- **Klasör geçmişi artık ayrı pencere değil, açılır liste:** klasör alanının içindeki ▾ oka tıklayınca son klasörler listelenir; tek tıkla seçilir, ✕ ile kaldırılır. İşlem başlatılırken elle yazılan geçerli klasör de geçmişe eklenir.
- Tema ve bileşenler `breeze.py` içinde toplandı (iki uygulamada aynı).

### 🖥️ v2.1.0 — Arayüz PySide6'ya (Qt 6) taşındı: Windows + macOS + Linux
- customtkinter yerine **PySide6** kullanılıyor; üç işletim sisteminde aynı modern görünüm (siyah/mavi tema, kenar çubuğu, iOS tarzı anahtarlar, koyu/açık tema, 4 dil, klasör geçmişi, log kaydı — hepsi korundu).
- Kod ikiye ayrıldı: `engine.py` (arayüzden bağımsız tüm iş mantığı: isim tespiti, trigger çıkarımı, Civitai API, taşıma/yeniden adlandırma, kopya bulucu, ayarlar) ve `main.py` (yalnızca arayüz). İş mantığı davranışı değişmedi.
- Ayar dosyası: Windows'ta eskisi gibi uygulamanın yanında; macOS/Linux'ta kullanıcı yapılandırma klasöründe (yazma izni sorunlarını önlemek için). Mevcut `LL-Settings.json` yanında duruyorsa o kullanılmaya devam eder.
- GitHub Actions artık üç platform için derliyor ve release'e `LoRALibrarian-windows.zip`, `LoRALibrarian-macos.zip`, `LoRALibrarian-linux.zip` ekliyor.
- `requirements.txt`: `customtkinter` yerine `PySide6`.

### 👗 Trigger word çıkarımı kostüm odaklı hâle getirildi
- `dim light`, `dark room`, `neon lights`, `night`, `bedroom`, `window` gibi **ışık/ortam/sahne** ifadeleri artık trigger word sayılmıyor (baş isme göre genel kalıp).
- Örnek komutlardaki **kıyafet kelimeleri** (dress, bodysuit, boots, gloves, qipao, lingerie…) önceliklendiriliyor; iç içe adaylar (`latex bodysuit` / `black latex bodysuit`) tek bırakılıyor.
- Modelin Civitai etiketleri (`clothing`, `costume`, `outfit`, `cosplay`…) kategori olarak kullanılıyor: etiket kostüm modeli diyorsa ve komutlarda hiç kıyafet kelimesi yoksa çıkarım boş dönüyor, açıklamadaki trigger'a geçiliyor.
- Jenerik render-kalitesi ifadeleri (`vibrant colors`, `dramatic lighting`, `high detail`…) genel bir "sıfat + kalite ismi" kalıbıyla filtreleniyor.

### 🧹 Jenerik "render kalitesi" kelimelerinin trigger word'e sızması düzeltildi
- Örnek görsellerin komutlarında geçen `vibrant colors`, `dramatic lighting`, `ambient particles`, `high detail`, `high saturation`, `perfect image` gibi genel görsel-kalite ifadeleri artık trigger word olarak algılanmıyor. Bu tür ifadeler önceden sadece sabit bir listeyle değil, **"sıfat + render-kalitesi ismi" kalıbıyla** (ör. *vivid/soft/dramatic/high* + *colors/lighting/detail/saturation/image* vb.) genel olarak yakalanıyor — yani listede birebir olmayan benzer kombinasyonlar da otomatik filtreleniyor.
- Bu sayede, örnek görsellerde gerçek bir kostüm kelimesi tekrar etmiyorsa (sadece bu tür jenerik ifadeler tekrarlanıyorsa) çıkarım artık boş dönüyor ve program otomatik olarak model açıklamasındaki gerçek trigger word'e (ör. `Ladd3r_T0p, jersey t-shirt`) düşüyor — önceden bu jenerik ifadeler "bulundu" sayıldığı için açıklama hiç kontrol edilmiyordu.
- Zaten yeterli (2+ kelimelik) trigger word'ü olan LoRA'lara hâlâ hiç dokunulmuyor; bu değişiklik sadece eksik/tek kelimelik olanları etkiliyor.

### 🔎 İsim tespiti ve trigger word iyileştirmeleri
- `IL-vs-HMS2025SPK01_frockpt1_th-3.5` gibi ürün/parti kodu içeren isimler artık "anlamsız" sayılıyor (tek bir kod-benzeri parça tüm ismi işaretler).
- `Ilus`, `IL`, `pony`, `v10`, `final` gibi taban model/sürüm/eğitim etiketleri bir ismi tek başına "anlamlı" yapmıyor; gerçek bir kelime yoksa isim anlamsız sayılıyor.
- `Apollo11` gibi normal kelime + sondaki sayı isimleri yanlışlıkla leetspeak sayılmıyor (rakam yoğunluğuna bakılıyor).
- **Tek kelimelik trigger word'ler artık akıllıca tamamlanıyor:** Civitai'nin verdiği trigger tek, birleşik bir kelimeyse (ör. `pinkcamisoledress`), örnek görsellerin komutlarında ya da modelin etiketlerinde bunun boşluklu hâli (`pink camisole dress`) aranıp trigger word'e ekleniyor — çünkü modeller genelde ikisine de tepki verecek şekilde eğitiliyor, sadece birleşik hâli prompt'a yazmak LoRA'yı zayıf çalıştırabiliyor.
- Zaten 2 kelime veya daha uzun bir trigger word'ü olan LoRA'lara artık hiç dokunulmuyor (ne API isteği ne de dosya değişikliği) — sadece eksik ya da tek kelimelik olanlar işleniyor.

### 📦 Derleme / Yanlış virüs uyarısı düzeltmesi
- GitHub Actions derleme ayarı `--onefile`'dan `--onedir` + `--noupx`'e çevrildi — Windows Defender'ın PyInstaller `.exe` dosyalarını yanlışlıkla "Trojan:Win32/Wacatac.B!ml" olarak işaretlemesine (bilinen, çok yaygın bir yanlış pozitif) neden olan iki ana etken buydu. Artık release'ler tek `.exe` yerine bir `.zip` klasörü olarak yayınlanıyor.

### 🖼️ Kapak görseli ve NSFW modeller
- Civitai API'ye artık `nsfw`/`browsingLevel` parametreleri gönderiliyor — daha önce NSFW işaretli modellerin örnek görselleri Civitai tarafından varsayılan olarak filtreleniyordu, bu yüzden trigger word/kapak çıkarımı bu modellerde sessizce başarısız oluyordu.
- Kapak görseli indirirken artık dosyanın gerçek imzası (PNG/JPEG/WEBP başlığı) kontrol ediliyor; ağ engellemesi "200 başarılı" ama sahte içerik döndürürse artık bozuk dosya diske yazılmıyor.
- Görsel indirme önce `civitai.red` üzerinden deneniyor (görsel CDN'i ayrı bir alan adında olduğu için), başarısız olursa orijinal adrese düşüyor.

### 🏷️ "Anlamsız isim" tespiti önemli ölçüde genişletildi
- UUID (`000f06d1-...TA_trained` gibi eklentili olsa bile)
- ULID / rastgele uzun ID'ler (`030FY8RE0VGZ181DJSS8QX93R0` gibi)
- Çok parçalı tarih/numara kombinasyonları (`20260605-1780688763120-000006` gibi)
- Leetspeak ile gizlenmiş kelimeler (`3mb3ll1sh3d`, `4d41`, `M1n1` gibi — harflerin rakamla değiştirildiği isimler)
- Rakam oranı çok yüksek isimler (`2434_6_soci24` gibi)
- Sadece Japonca/Çince karakterlerden oluşan isimler
- **Yeni mod:** "Hiçbiri" seçeneği eklendi — isimlere hiç dokunmadan sadece trigger word doldurma.
- **Yeni:** Yeniden adlandırılan dosyaların sonuna taban model adı ekleniyor (ör. `Lingerie V1 - Illustrious`, `White Garter - Krea`).

### 🔑 Trigger word çıkarımı daha isabetli
- Jenerik kalite/vücut tipi/saç/çerçeveleme kelimeleri (full body, petite, çekim açısı vb.) artık filtreleniyor, yalnızca kostüme özgü kelimeler kalıyor.
- Modelin kendi Civitai etiketleriyle örtüşen kelimeler, az tekrarlansa da güçlü sinyal sayılıp korunuyor.
- Model açıklamasındaki "Trigger words:" gibi açık ifadeler artık okunuyor.
- "Clothing:" / "Accessories:" gibi başlıklı liste bölümleri (numaralı ya da virgüllü) artık ayrıştırılıyor.
- Hiçbir başlık yoksa bile, açıklamadaki en "etiket listesi gibi" görünen virgüllü paragraf son çare olarak kullanılıyor (teşekkür/Patreon gibi düzyazı metinlerle karıştırılmadan).
- Bir önceki çalıştırmadan etiketler zaten yerel dosyada kayıtlıysa açıklama metninin hiç çekilmediği bir hata düzeltildi.

### 🩺 Tanılama
- API istekleri başarısız olduğunda artık HTTP durum kodu (404, bağlantı hatası vb.) log'a yazılıyor.

### 📁 Klasör ve ayar yönetimi
- Ayar dosyası `LL-Settings.json` olarak yeniden adlandırıldı (Preview Smith ile aynı klasörde çakışmasın diye); eski `ayarlar.json` varsa ilk açılışta otomatik taşınıyor.
- Her klasör alanı artık bir **geçmiş listesi** tutuyor; klasör simgesine tıklayınca son kullanılan klasörler listeleniyor, her birinin yanında kaldırma (🗑) seçeneği var.

### 🧬 Yeni: Kopya Bulucu sekmesi
- Dosya içeriğine (hash) göre birebir aynı LoRA'ları buluyor — isimler farklı olsa bile.
- Her kopya grubunda hangi dosyanın tutulacağına şu sırayla karar veriyor: yanında Civitai bilgisi (`.civitai.info`) olan, ismi anlamlı olan, en sığ klasördeki.
- Diğer kopyalar **ilişkili tüm dosyalarıyla birlikte** (`.civitai.info`, önizleme görselleri, `.json` vb.) çöp klasörüne taşınıyor — sıradan kopya bulucuların atladığı "yancı dosya" sorununu çözüyor. Kalıcı silme yapmıyor.

### 🖥️ Arayüz
- Sekmeler arası geçişte önceki sekmenin butonlarının "ghosting" gibi ekranda kalması hatası düzeltildi.
- Log paneli inceltildi (daha küçük font, daha ince ilerleme çubuğu, daha az boşluk) ve varsayılan pencere yüksekliği küçültüldü — daha küçük ekranlara sığması için.
- **Yeni:** "💾 Logu Kaydet" butonu eklendi — işlem kaydını `.txt` dosyası olarak diske kaydedebilirsiniz. (Not: log zaten işlem bitiminde ekranda kalıyor; kaybolmuyor.)

---

## 🇬🇧 English

### 🆕 v2.10.0 — New base models and a file-moving fix
- **Important bug:** moving/renaming `X.safetensors` also dragged along `X.v2.safetensors` in the same folder, with its previews and sidecars. Each model now takes only its own files.
- **"Skip" on conflict:** if the model already exists at the destination, its companion files stay too, so the set is not split.
- **New/split base folders:** Fibo, Ideogram, Ming Image, Hunyuan3D, Hunyuan 1, Wan Image, HappyWan, Pony V7, Qwen Image 2 / 2.1 / 3. `LTXV*` names are now grouped under `LTX Video`. The next scan may move those files to their new folders.
- Uppercase extensions (`.SAFETENSORS`) are now scanned.

### 🧩 v2.9.3 — Parallel versions are no longer treated as "old versions"
- **Root cause:** "Remove old versions" treated all versions of a model as one chain. An Illustrious (ILL) build and a Pony build of the same model are parallel variants, not old/new, yet only the highest version number was kept and the rest went to "Old Versions". The comparison is now made **within the same model and the same base model**; when the base is unknown the file is left alone.
- **Base model from the file name:** when Civitai/sidecar files give no base, an explicit tag in the file name is used (`Name_ILL`, `Name-IL`, `Name [Pony]`, `pdxl_Name`, `NameIllustrious`, `SDXL`...). It is only a fallback and never overrides Civitai data; ambiguous names (`Pony + ILL`) give no guess; ordinary words such as `ill health` don't count (short forms need UPPERCASE). Rename mode uses the same fallback for the base suffix.

### 🧭 v2.9.2 — Files with "base not found" no longer moved to the root
- **Root cause:** when a model only had a `.json` holding `activation text`/notes next to it (written by Forge or by this app), the app assumed "data already present" and never asked Civitai; the base model stayed empty and the file was moved to the **root folder**. `.json` and `.civitai.info` are now read together, and the API is asked whenever the base model is missing.
- **Wrong version id:** the *model* id (`modelId`) from `.civitai.info` was sent to `/model-versions/` as if it were a version id, which could return an unrelated model's data (wrong base/name). The real version id (`id`) is used now; otherwise lookup is by hash. Same fix in rename mode.
- **Rate limits / transient errors:** a 429/5xx from Civitai used to be treated as "no data". It now waits (honouring Retry-After), retries up to 3 times and the status code is logged.
- **Unknown base keeps the file in place:** a model whose base can't be determined is no longer flattened into the root; it is left where it is and logged.

### 🩹 v2.9.1 — Trigger extraction regression fixed
- **Missing triggers on outfit LoRAs:** the "title relation" filter from v2.6.0 dropped outfit parts unrelated to the title (a "Maid Outfit" model kept only `maid headdress`). Relation now only affects **ranking**; no frequently repeated outfit part is dropped (the old behaviour).
- **Bold/code noise in descriptions:** the "highlighted words" reading from v2.8.0 could treat randomly bolded phrases (`Tag`, `detailed backgrounds`, `soft lighting`, `Illustrious`) as triggers and override the correct sample-image result. Now only `<code>`/bold words inside a sentence about "trigger / activation / keyword" are read; settings, base-model names and scene/quality words are rejected.

### 🖼️ v2.9.0 — Duplicate preview fix
- **Covers now download in one format only:** `xxx.preview.png` / `.jpg` / `.webp` / `.gif` / `.mp4` / `.webm`. Previously a second `xxx.jpg` was downloaded even when `xxx.preview.png` already existed (Civitai Helper etc.); the existence check now covers `.preview.` names and videos.
- The preview file type comes from the **file's real signature**, not the extension/Content-Type. A real image is preferred; if the model only has a video it is saved as `.preview.mp4`.
- **Duplicate Finder also cleans duplicate previews:** if a model has an `xxx.preview.*` file, plain `xxx.png/.jpg/...` copies are moved to `Duplicates/Preview Duplicates` (never deleted). For a model with only plain images, the biggest becomes `xxx.preview.*` and the rest are moved. Separate pairs such as `.preview.mp4` + `.preview.webp` are left alone.

### 🧠 v2.8.0 — Smarter renaming and description reading
- **Clean names:** emoji, `[Illustrious]` / `| Pony` base-model tags and stray "LoRA" words are stripped from the Civitai title before it becomes a file name (the base model is appended separately).
- **Version name in the file name** (`Maid Outfit v2.0 - Illustrious`, `... (Lite) - ...`), so versions of one model no longer collide. Can be switched off. Note: in "All That Differ From Civitai Title" mode, files with the old naming are renamed to the new format.
- **Inference from the file itself:** for files Civitai doesn't know, the `.safetensors` header is read (title/output name, base model, most frequent training tags) to fix meaningless names and fill missing triggers. Weights are never read, only the header.
- **Better triggers from descriptions:** words the author put in `<code>` / bold are read first as the most reliable source. The version description is evaluated together with the model description.
- **Long description → example prompt:** description + sample images are condensed into one ready-to-use example written to the LoRA card's `notes`: `<lora:name:weight>, trigger, ...`, Negative and Settings (CFG/sampler/steps/clip skip). The recommended weight is parsed into `preferred weight`. Existing notes are never overwritten; incidental clothing is stripped from pose/concept examples.

### ⏹ v2.7.0 — Stop button
- A **Stop** button was added to the log card. It is enabled while a job runs; pressing it stops after the current file, keeps everything done so far and re-enables the action buttons. No need to close and reopen the app.
- Works in every mode (Checkpoint/LoRA organizing, Smart Clean, Rename & Trigger, Duplicate Finder). In Duplicate Finder, stopping during the scan moves nothing.
- UI strings added in TR/EN/JA/ZH.

### 🔗 v2.6.0 — Trigger extraction tied to model title & description
- Trigger words are now chosen **in relation to the model title and description**. A phrase from the sample prompts ranks higher if it shares a meaningful word with the title (strong) or description (weak); filler such as colours, version tags and base-model names never counts as a relation.
- **Pose and concept LoRAs no longer get clothing triggers.** In those models the clothes in sample images are incidental; a clothing phrase is kept only if the title itself names it (e.g. "Pantyhose Pose"). The same filter applies to lists parsed from the description.
- Title-related phrases on pose/concept models (e.g. "arched back pose") are no longer discarded by the pose/scene filter.
- On outfit LoRAs, if some clothing phrases relate to the title/description the unrelated (incidental) ones are dropped; if none relate, the old behaviour is kept.

### ⏱️ v2.5.0 — Newest-first processing
- Organizing and rename/trigger filling now process files **by modification date, newest to oldest**. Fresh downloads come first, so on a large library you can stop early without scanning everything.

### 🖼️ v2.4.1 — App icon and version info
- A custom **app icon** was designed for LoRA Librarian (window, taskbar, desktop/Dock): `.ico` for Windows, `.icns` for macOS, `.png` for Linux, in `assets/`. The icon is also embedded in the code, so the window icon shows on every platform without extra files.
- On Windows the taskbar now shows the app's own icon and name instead of "python" (dedicated AppUserModelID).
- Windows `.exe` now carries **version info** (product name, publisher, version, licence), so it no longer looks like an "unknown program" in File Properties and Task Manager.
- Icons can be regenerated with `tools/make_icons.py`.

### 🧩 v2.4.0 — New base models
- Base-model detection extended: **MOSS Image**, **Z-Image** (Turbo/Base), **Flux 2** and **Flux 3** (incl. Klein), **Lumina**, **Ernie Image**, **Hunyuan Image**, **PixArt**, **Mochi**, **CogVideoX** now get their own folders.
- **Flux 1 / Flux 2 / Flux 3 are now separate folders**, since the generations aren't cross-compatible. Flux 2 LoRAs previously sitting in `Flux` move to `Flux 2` on the next run.
- If an unrecognised new base model appears, it still gets its own folder named as Civitai reports it (nothing is lost).

### 🧍 v2.3.0 — Poses category + theme tweaks
- **New category: Poses.** "By Category" now also moves models tagged `poses`/`pose` on Civitai into a separate **Poses** folder, next to Concept and Background. Pose LoRAs are often tagged `concept` too, so Poses is checked before Concept.
- Dark theme background is now `#181826`; the accent (button) colour is darker and redder so it isn't glaring in the dark. The light theme accent matches.

### 🎨 v2.2.0 — KDE Breeze Dark-inspired redesign + folder history dropdown
- The UI was redesigned from a shared reference screenshot (KDE "Application Style" page) using measured colours: slate background `#2c3746`, control surface `#323e4f`, thin border `#606974`, coral accent `#f77067`; a flat, calm look, gradient strip removed.
- Full-width flat coral "selected" row in the sidebar; colourful emoji removed from the menu (monochrome, clean look).
- **Breeze-style checkboxes** instead of iOS toggles; thin slider with round handle, thin progress bar (coral outline), thin-chevron dropdowns, single-colour primary action buttons. The light theme is the matching light variant.
- **Folder history is now a dropdown, not a separate window:** click the ▾ arrow inside the folder field to list recent folders; pick with one click, remove with ✕. A valid folder you typed by hand is added to the history when you start a run.
- Theme and widgets live in `breeze.py` (identical in both apps).

### 🖥️ v2.1.0 — UI moved to PySide6 (Qt 6): Windows + macOS + Linux
- **PySide6** replaces customtkinter; the same modern look on all three OSes (black/blue theme, sidebar, iOS-style toggles, dark/light theme, 4 languages, folder history, log saving — all kept).
- The code is now split in two: `engine.py` (all UI-independent logic: name detection, trigger extraction, Civitai API, moving/renaming, duplicate finder, settings) and `main.py` (UI only). Logic behaviour is unchanged.
- Settings file: next to the app on Windows as before; in the per-user config folder on macOS/Linux (avoids read-only app folders). An existing `LL-Settings.json` next to the app keeps being used.
- GitHub Actions now builds for all three platforms and attaches `LoRALibrarian-windows.zip`, `LoRALibrarian-macos.zip`, `LoRALibrarian-linux.zip` to the release.
- `requirements.txt`: `PySide6` instead of `customtkinter`.

### 👗 Trigger-word extraction is now costume-focused
- **Lighting/setting/scene** phrases such as `dim light`, `dark room`, `neon lights`, `night`, `bedroom`, `window` are no longer treated as trigger words (head-noun pattern).
- **Clothing vocabulary** in sample prompts (dress, bodysuit, boots, gloves, qipao, lingerie…) is ranked first; nested candidates (`latex bodysuit` / `black latex bodysuit`) are collapsed.
- The model's Civitai tags (`clothing`, `costume`, `outfit`, `cosplay`…) act as a category signal: if tags say costume model and the prompts have no clothing words, extraction returns nothing and the description-based fallback takes over.
- Generic render-quality phrases (`vibrant colors`, `dramatic lighting`, `high detail`…) are filtered by a general "adjective + quality noun" pattern.

### 🧹 Fixed generic "render-quality" words leaking into trigger words
- Generic visual-quality phrases found in sample-image prompts, such as `vibrant colors`, `dramatic lighting`, `ambient particles`, `high detail`, `high saturation`, `perfect image`, are no longer picked up as trigger words. These are now caught not just by a fixed phrase list but by a general **"adjective + render-quality noun" pattern** (e.g. *vivid/soft/dramatic/high* + *colors/lighting/detail/saturation/image*, etc.), so similar combinations not explicitly listed are filtered automatically too.
- As a result, when a LoRA's sample images have no real costume term repeating (only this kind of generic boilerplate), extraction now correctly returns nothing and the app falls through to the real trigger word in the model description (e.g. `Ladd3r_T0p, jersey t-shirt`) instead - previously these generic phrases counted as a "found" result, so the description was never even checked.
- LoRAs that already have a sufficient (2+ word) trigger are still left completely untouched; this only affects missing/single-word cases.

### 🔎 Name detection and trigger-word improvements
- Names containing an internal product/batch code such as `IL-vs-HMS2025SPK01_frockpt1_th-3.5` are now treated as meaningless (a single code-like token flags the whole name).
- Base-model/version/training tags like `Ilus`, `IL`, `pony`, `v10`, `final` no longer make a name "meaningful" on their own; without a real word the name counts as meaningless.
- Ordinary word + trailing number names like `Apollo11` are no longer mistaken for leetspeak (digit density is used).
- **Single-word trigger words are now smartly expanded:** if Civitai's trigger is a single run-together word (e.g. `pinkcamisoledress`), the spaced-out form (`pink camisole dress`) is searched for in sample-image prompts or the model's own tags and added alongside it - since LoRAs are usually trained to respond to both, and prompting with only the compact form can under-activate it.
- LoRAs that already have a trigger word of 2+ words are now left completely untouched (no API call, no file change) - only missing or single-word triggers are processed.

### 📦 Build / False-positive virus warning fix
- GitHub Actions build switched from `--onefile` to `--onedir` + `--noupx` - the two biggest contributors to Windows Defender falsely flagging PyInstaller `.exe` files as "Trojan:Win32/Wacatac.B!ml" (a well-known, very common false positive). Releases now ship as a `.zip` folder instead of a single `.exe`.

### 🖼️ Cover images and NSFW models
- Civitai API calls now include `nsfw`/`browsingLevel` parameters — previously, NSFW-flagged models' sample images were filtered out by Civitai by default, so trigger-word/cover extraction silently failed for them.
- Cover image downloads now verify the actual file signature (PNG/JPEG/WEBP header); if network filtering returns a fake "200 OK" with bogus content, a broken file is no longer written to disk.
- Image downloads now try the `civitai.red` mirror first (since the image CDN is a separate domain from the main API), falling back to the original host if that fails.

### 🏷️ "Meaningless name" detection significantly expanded
- UUIDs (even with a suffix like `000f06d1-...TA_trained`)
- ULIDs / long random IDs (e.g. `030FY8RE0VGZ181DJSS8QX93R0`)
- Multi-segment date/number combinations (e.g. `20260605-1780688763120-000006`)
- Leetspeak-obfuscated words (`3mb3ll1sh3d`, `4d41`, `M1n1` - letters swapped for digits)
- Names that are mostly digits by ratio (e.g. `2434_6_soci24`)
- Names made up entirely of Japanese/Chinese characters
- **New mode:** "None" - don't touch filenames at all, only fill in trigger words.
- **New:** Renamed files now get the base model name appended (e.g. `Lingerie V1 - Illustrious`, `White Garter - Krea`).

### 🔑 More accurate trigger-word extraction
- Generic quality/body-type/hair/framing terms (full body, petite, camera angle, etc.) are now filtered out, leaving only costume-specific keywords.
- Candidates that also match the model's own Civitai tags are kept even if they don't repeat often - a strong extra signal.
- Explicit "Trigger words:" declarations in the model description are now read.
- "Clothing:" / "Accessories:" style itemized sections (numbered or comma-separated) in the description are now parsed.
- Even with no header at all, the most "tag-list-like" comma-separated paragraph in the description is used as a last resort (without being confused by prose like thank-you/Patreon notes).
- Fixed a bug where the description text was never fetched at all if tags happened to already be cached locally from a previous run.

### 🩺 Diagnostics
- Failed API requests now log the HTTP status code (404, connection error, etc.) instead of a generic message.

### 📁 Folder and settings management
- The settings file was renamed to `LL-Settings.json` (so it doesn't collide with Preview Smith in the same folder); an existing `ayarlar.json` is migrated automatically on first launch.
- Every folder field now keeps a **history list**; clicking the folder icon shows recently used folders, each with a remove (🗑) option.

### 🧬 New: Duplicate Finder tab
- Finds byte-identical LoRAs by file content hash - even when the filenames are completely different.
- In each duplicate group, decides which file to keep in this order: the one with Civitai metadata (`.civitai.info`) next to it, the one with a meaningful name, the one in the shallowest folder.
- The other copies are moved to the trash folder **along with all their related files** (`.civitai.info`, preview images, `.json`, etc.) - solving the "orphaned companion file" problem that ordinary duplicate finders leave behind. Never permanently deletes.

### 🖥️ Interface
- Fixed a "ghosting" bug where the previous tab's buttons remained visible on screen after switching tabs.
- Slimmed down the log panel (smaller font, thinner progress bar, tighter spacing) and reduced the default window height to better fit smaller screens.
- **New:** Added a "💾 Save Log" button to export the process log as a `.txt` file. (Note: the log already stays on screen after a run completes - it isn't cleared.)
