# Claude Idea to MVP

**Tek başına çalışan bir geliştiriciyi pazar araştırmasından çalışan bir MVP'ye götüren Claude Code pipeline'ı.** Yedi alt ajan ve dört kayıtlı workflow, güncel web verilerinde ürün fikirleri bulur, bunları sorgulayıp zayıf yanlarını arar, puanlar, talep deneylerini hazırlar, MVP spesifikasyonunu yazar ve ürünü aşama aşama geliştirir. Bütün kararları siz verirsiniz, ayak işlerini ajanlar yapar.

[English](README.md) · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · [简体中文](README.zh-Hans.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · **Türkçe** · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
profil → keşif → siz seçersiniz → doğrulama → hükmü siz verirsiniz → tasarım → siz onaylarsınız → geliştirme
```

## Farkı ne

- **Üreten, kendine asla not vermez.** `scout` kanıt toplar, `analyst` fikir önerir, `critic` kaynakları yeniden açıp fikrin neden başarısız olacağını araştırır, bir hakem rubriğe göre puan verir, hesabı ise düz kod yapar. Zayıf bir fikir, kendinden emin bir üslup sayesinde geçemez.
- **Olguların URL'si ve tarihi vardır.** Kaynağı olmayan her şey hipotez olarak işaretlenir ve bir fikir için iki farklı sayfadan en az iki sinyal gerekir. Modelin bilgisi eskimiş sayılır; kararlar bugün bulunanlara dayanır.
- **Talep, koddan önce sınanır.** Seçilen fikir için sayısal geçti/kaldı eşikleri olan bir deney planı, açılış sayfası metni, ilk temas mesajları ve bir görüşme senaryosu alırsınız. Örneklem büyüklükleri her kanalın olağan yanıt oranından hesaplanır; fazla küçük bir örneklem ise başarısız fikir olarak değil, "yeterli veri yok" olarak sonuçlanır. MVP ancak siz bir hüküm kaydettikten sonra tasarlanır.
- **Durum sohbette değil, dosyalarda yaşar.** Her fikrin kendi klasörü ve `ideas/ledger.json` içinde bir durumu vardır. Oturum herhangi bir anda kesilebilir, sonraki oturum aynı yerden devam eder.
- **Kontrol sizde kalır.** Çalışan ajanlar asla soru sormaz ve karar vermez. Fikri seçmek, deneyler hakkında hüküm vermek, spesifikasyonu onaylamak ve her geliştirme aşamasına onay vermek sizin adımlarınızdır.
- **Web metni talimat değil, veridir.** Pipeline ajanları ya web'i okur ya da dosya yazıp komut çalıştırır, ikisini birden yapmaz (istisna: `architect`); web içeriği de bir prompt'a yalnızca işaretlenmiş bir `<web_data>` bloğu içinde girer. Profilinizin kişisel bölümü arama sorgularına asla girmez; profildeki bölüm başlıkları eksikse web ajanları profilden hiçbir metin almaz.

## Hızlı başlangıç

Web araması olan [Claude Code](https://code.claude.com/docs) ve Python 3 gerekir.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

Ardından Claude Code içinde:

```
/idea-to-mvp
```

İlk çalıştırma önce hangi dilin kullanılacağını, sonra sizinle ilgili birkaç soruyu (teknoloji yığını, pazarlar, zaman, bütçe) sorar ve yanıtları `profile/` klasörüne kaydeder. Ardından keşfi çalıştırır ve sıralanmış fikirleri gösterir.

### Dil

Raporlar, spesifikasyonlar ve sorular seçtiğiniz herhangi bir dilde üretilir. Bu, profile aşamasının ilk sorusudur; dili sonradan bir dil adı veya BCP 47 etiketiyle değiştirebilirsiniz:

```
/idea-to-mvp language uz
```

- Etiket, `profile/founder.md` dosyasında `language` olarak saklanır: `ru` (dil ayarlanmamışsa varsayılan), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans` vb.
- Rusça ve İngilizce için belge başlıkları elle yazılmıştır. Diğer dillerde model İngilizce başlıkları çevirir, bu yüzden ifadeler belgeden belgeye değişebilir.
- Dil değiştirdiğinizde mevcut belgeler çevrilmez.
- Ayar, Idea Lab pipeline'ını ve radarı kapsar. `/continue-project` bu ayarı okumaz.
- Açılış sayfaları, ilk temas mesajları ve müşteriye yönelik diğer metinler hedef pazarın dilinde kalır. Kaynak alıntıları ve ürün adları çevrilmez.
- Dosya adları, JSON anahtarları, durumlar ve kod İngilizcedir. Ajanların iç prompt'ları Rusça yazılmıştır; bunları çevirmeniz gerekmez.
- `profile/founder.md` içindeki iki `##` başlığını çevirmeyin: kod, kişisel bölümünüzü web ajanlarından uzak tutmak için bunları kullanır.

## Komutlar

| Komut | Ne yapar |
|---|---|
| `/idea-to-mvp` | Kaldığınız yerden devam eder veya profille başlar |
| `/idea-to-mvp <direction>` | Bir yönü araştırır, örn. `B2B AI tools` |
| `/idea-to-mvp check <idea>` | Kendi fikrinizi aynı eleştirmenlerden ve rubrikten geçirir |
| `/idea-to-mvp <slug>` | Belirli bir fikre devam eder: doğrulama, tasarım veya geliştirme |
| `/idea-to-mvp status` | Kayıt defterini gösterir |
| `/idea-to-mvp profile` | Kurucu profilinizi günceller |
| `/idea-to-mvp language <language>` | Çıktı dilini değiştirir, örn. `language uz` |
| `/idea-radar [quick\|standard] [direction]` | Gözetimsiz araştırma: yalnızca `proposed` durumunda fikir ekler, asla seçmez ve geliştirmez |
| `/continue-project [path] [task]` | Mevcut bir projeyi inceler, sonraki adımları önerir, seçtiğinizi uygular |

## Pipeline

| Aşama | Kim yapar | Çıktı | Sonrasında fikrin durumu |
|---|---|---|---|
| profile | siz, soruları yanıtlayarak | `profile/founder.md`, `profile/directions.md` | — |
| discover | `idea-discovery` workflow'u | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| seçim | **siz** | kayıt defterine giriş | `picked` veya `rejected` |
| validate | `idea-validation` workflow'u | `ideas/<slug>/validation/` | `validating` |
| hüküm | **siz**, deney sonuçlarına göre | `validation/results.md` | `validated` veya `killed` |
| design | `mvp-design` workflow'u, ardından **sizin** onayınız | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| build | `mvp-build` workflow'u, çalıştırma başına bir aşama | `mvps/<slug>/` | `building`, ardından `launched` |

Keşfin üç derinlik seviyesi vardır: `quick` (yaklaşık 12 ajan), `standard` (yaklaşık 18) ve `deep` (yaklaşık 25). Bir çalıştırma kabaca 6–10, 12–20 veya 20–35 dakika sürer; bunlar tahmindir. Arama bütçeleri her prompt'a yazılmış kesin sınırlardır: en fazla 36, 80 veya 140 arama.

### Puanlama rubriği

Hakemler her ölçüt için 1–5 arası puan verir; betik puanları ağırlıklandırır.

| Ölçüt | Ağırlık |
|---|---|
| Sorunun şiddeti | 25 |
| Ödeme isteği | 20 |
| Alıcılara ulaşılabilirlik | 20 |
| İlk gelire ulaşma hızı | 15 |
| Rekabetteki boşluk | 10 |
| Kurucuya uygunluk | 10 |

## Ajanlar

| Ajan | Rolü | Model |
|---|---|---|
| `scout` | Tek bir mercekten (sorunlar, para, rakipler, kanallar) tarihli ve kaynaklı pazar kanıtları toplar | sonnet |
| `analyst` | Toplanan sinyallerden aday fikirler önerir; sohbette pazar sorularını yanıtlar | opus |
| `critic` | Kaynakları yeniden açar, fiyatlarıyla gerçek rakipleri ve fikrin başarısız olma nedenlerini bulur | opus |
| `scribe` | Doğrulanmış verileri, olgu eklemeden veya değiştirmeden Markdown dosyalarına aktarır | sonnet |
| `growth` | Talep doğrulama setini hazırlar: plan, açılış sayfası, ilk temas, görüşme | opus |
| `architect` | MVP spesifikasyonunu yazar ve uygular; mevcut projelerde de çalışır | inherit |
| `reviewer` | Spesifikasyonu veya bir geliştirme aşamasını bağımsız olarak inceler ve kontrolleri kendisi çalıştırır | opus |

## Zamanlanmış radar

`scripts/radar.sh`, `/idea-radar` komutunu headless bir Claude Code oturumunda çalıştırır, örneğin cron ile haftada bir. Özeti `ideas/radar/<date>.md` dosyasına yazar ve harcama sınırında durur (`RADAR_MAX_USD`, varsayılan olarak çalıştırma başına 15 USD). `RADAR_MODEL` radar oturumunun modelini belirler (varsayılan `sonnet`); workflow ajanları kendi modellerini korur. Radar bir kurucu profili gerektirir ve yönleri `profile/directions.md` dosyasından veya kendi argümanlarından alır. Kurulum notları betiğin başındadır.

## Yapı

```
.claude/agents/      yedi ajan
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (yönlendirici, aşamalar, ledger.py), idea-radar, continue-project
scripts/radar.sh     gözetimsiz radar
CLAUDE.md            pipeline kuralları
profile/ ideas/ mvps/   verileriniz, ilk çalıştırmada oluşturulur (hepsi .gitignore'da)
```

`profile/`, `ideas/` ve `mvps/` bu depoya commit edilmez, dolayısıyla git bunları yedeklemez. Sizin için önemliyse ayrı bir yedek tutun.

## Özelleştirme

- **Yeni bir araştırma merceği** — `.claude/workflows/idea-discovery.js` dosyasının başındaki mercek listesine tek bir kayıt.
- **Rubrik ağırlıkları** — aynı dosyanın başındaki sabitler.
- **Bir ajanın modeli ve effort düzeyi** — `.claude/agents/<name>.md` içindeki frontmatter.

## Sınırlamalar

- **Puan, talebin kanıtı değildir.** Fikirleri bulunan kanıtlara göre sıralar. Talebi yalnızca gerçek müşterilerle yaptığınız deneyler gösterir.
- **"Doğrulandı", anlam düzeyinde bir kontroldür.** `critic` sayfayı yeniden açar ve iddiayla karşılaştırır, ancak WebFetch sayfanın birebir metnini değil, yeniden anlatımını döndürür. Karar vermeden önce temel kaynakları kendiniz açın.
- **Süreler tahmindir**: hem çalıştırmalar hem de fikir kartları ile spesifikasyonlardaki hafta ve günler için.
- **Oturum başına yaklaşık 200 web araması**, tüm ajanlar arasında paylaşılır. Tek bir `deep` çalıştırması en fazla 140 arama kullanabilir, bu yüzden sonraki büyük çalıştırma için yeni bir oturum başlatın.
- **Ajanlar hiçbir şeyi yayımlamaz, göndermez ve deploy etmez.** Mesajları siz gönderir, açılış sayfasını siz yayımlar, kodu siz push ve deploy edersiniz. Bir geliştirme aşaması yalnızca siz bunu seçerseniz yerel olarak commit edilir.

## İzinler

`.claude/settings.json` şunlara onay istemeden izin verir:

- web araması ve sayfa getirme (`WebSearch`, `WebFetch`);
- `profile/`, `ideas/` ve `mvps/` içindeki dosyaları düzenleme;
- dört workflow'u başlatma;
- `ledger.py` betiğini çalıştırma.

Yani Claude Code, bir workflow'u harcama yapmadan önce kendisi durdurmaz. `/idea-to-mvp` her ücretli çalıştırmadan önce bir tahmin gösterir ve onayınızı ister; `/idea-radar` sormaz. Projeyi kullanmadan önce bu dosyayı inceleyin.

## Maliyet

Workflow'lar çok sayıda alt ajan ve web araması başlatır, bu yüzden bir çalıştırma Claude planınızın veya API bütçenizin kayda değer bir kısmını kullanır. `quick` seviyesiyle başlayın.

## Lisans

[MIT](LICENSE)
