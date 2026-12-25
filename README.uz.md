# Claude Idea to MVP

**Yakka dasturchini bozor tadqiqotidan ishlaydigan MVPgacha olib boradigan Claude Code pipeline'i.** Yettita subagent va to'rtta saqlangan workflow yangi veb-ma'lumotlardan mahsulot g'oyalarini topadi, ularni tanqid ostiga oladi, baholaydi, talabni tekshirish uchun eksperimentlar tayyorlaydi, MVP spetsifikatsiyasini yozadi va uni bosqichma-bosqich quradi. Barcha qarorlarni siz qabul qilasiz, qora ishni agentlar bajaradi.

[English](README.md) · [Русский](README.ru.md) · **O'zbekcha** · [简体中文](README.zh-Hans.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
profil → tadqiqot → siz tanlaysiz → validatsiya → siz xulosa chiqarasiz → loyihalash → siz tasdiqlaysiz → qurish
```

## Nimasi bilan farq qiladi

- **Generator hech qachon o'zini o'zi baholamaydi.** `scout` dalil to'playdi, `analyst` g'oyalar taklif qiladi, `critic` manbalarni qayta ochib, g'oya nega muvaffaqiyatsiz bo'lishi mumkinligini qidiradi, hakam rubrika bo'yicha ball qo'yadi, hisob-kitobni esa oddiy kod bajaradi. Zaif g'oya ishonchli ohang hisobiga o'tib keta olmaydi.
- **Har bir faktning URL manzili va sanasi bor.** Manbasi yo'q har qanday gap gipoteza deb belgilanadi, g'oya uchun esa ikki xil sahifadan olingan kamida ikkita signal kerak. Modelning bilimi eskirgan deb hisoblanadi: qarorlar bugun topilgan ma'lumotga tayanadi.
- **Talab koddan oldin tekshiriladi.** Tanlangan g'oya uchun siz o'tdi/o'tmadi degan sonli chegaralari bor eksperimentlar rejasini, lending matnini, outreach xabarlarini va intervyu ssenariysini olasiz. Tanlanma hajmi har bir kanalning odatdagi javob darajasidan kelib chiqadi, juda kichik tanlanma esa g'oyaning muvaffaqiyatsizligi emas, "ma'lumot yetarli emas" degan natija beradi. MVP faqat siz xulosani yozib qo'yganingizdan keyin loyihalanadi.
- **Holat chatda emas, fayllarda saqlanadi.** Har bir g'oyaning o'z papkasi va `ideas/ledger.json` faylida statusi bor. Sessiya istalgan paytda uzilib qolishi mumkin, keyingisi o'sha joydan davom etadi.
- **Boshqaruv sizda qoladi.** Ishchi agentlar hech qachon savol bermaydi va qaror qabul qilmaydi. G'oyani tanlash, eksperimentlar bo'yicha xulosa, spetsifikatsiyani tasdiqlash va har bir qurish bosqichiga ruxsat berish sizning qadamlaringizdir.
- **Vebdagi matn ko'rsatma emas, ma'lumotdir.** Pipeline agentlari yo vebni o'qiydi, yo fayl yozib, buyruqlarni ishga tushiradi, ikkalasini birga qilmaydi (`architect` bundan mustasno), vebdagi matn esa promptga faqat belgilangan `<web_data>` bloki ichida tushadi. Profilingizning shaxsiy bo'limi hech qachon qidiruv so'rovlariga kirmaydi; agar profildagi bo'lim sarlavhalari topilmasa, veb-agentlar profil matnini umuman olmaydi.

## Tezkor boshlash

Sizga veb-qidiruvli [Claude Code](https://code.claude.com/docs) va Python 3 kerak.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

So'ng Claude Code ichida:

```
/idea-to-mvp
```

Birinchi ishga tushirishda avval qaysi tilda ishlash so'raladi, keyin o'zingiz haqingizda bir nechta savol beriladi (stek, bozorlar, vaqt, byudjet) va javoblar `profile/` papkasiga saqlanadi. Shundan so'ng tadqiqot o'tkaziladi va sizga ball bo'yicha tartiblangan g'oyalar ko'rsatiladi.

### Til

Hisobotlar, spetsifikatsiyalar va savollar siz tanlagan istalgan tilda chiqadi. Bu profile bosqichining birinchi savoli; tilni keyinroq til nomi yoki BCP 47 tegi bilan o'zgartirish mumkin:

```
/idea-to-mvp language uz
```

- Teg `profile/founder.md` faylining `language` maydonida saqlanadi: `ru` (til belgilanmagan bo'lsa, standart qiymat), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans` va hokazo.
- Rus va ingliz tillari uchun hujjat sarlavhalari qo'lda yozilgan. Boshqa tillar uchun model inglizcha sarlavhalarni tarjima qiladi, shuning uchun ularning matni hujjatdan hujjatga farq qilishi mumkin.
- Til almashtirilganda mavjud hujjatlar tarjima qilinmaydi.
- Sozlama Idea Lab pipeline'i va radarga taalluqli. `/continue-project` uni o'qimaydi.
- Lendinglar, outreach xabarlari va mijozlarga mo'ljallangan boshqa matnlar maqsadli bozor tilida qoladi. Manbalardan olingan iqtiboslar va mahsulot nomlari tarjima qilinmaydi.
- Fayl nomlari, JSON kalitlari, statuslar va kod ingliz tilida. Agentlarning ichki promptlari rus tilida yozilgan; ularni tarjima qilishingiz shart emas.
- `profile/founder.md` ichidagi ikkita `##` sarlavhasini tarjima qilmang: kod shaxsiy bo'limingizni veb-agentlardan ajratib turish uchun ulardan foydalanadi.

## Buyruqlar

| Buyruq | Nima qiladi |
|---|---|
| `/idea-to-mvp` | To'xtagan joyingizdan davom etadi yoki profildan boshlaydi |
| `/idea-to-mvp <direction>` | Yo'nalishni tadqiq qiladi, masalan `B2B AI tools` |
| `/idea-to-mvp check <idea>` | O'zingizning g'oyangizni o'sha tanqidchilar va rubrikadan o'tkazadi |
| `/idea-to-mvp <slug>` | Muayyan g'oyani davom ettiradi: validatsiya, loyihalash yoki qurish |
| `/idea-to-mvp status` | Reyestrni ko'rsatadi |
| `/idea-to-mvp profile` | Asoschi profilingizni yangilaydi |
| `/idea-to-mvp language <language>` | Natijalar tilini o'zgartiradi, masalan `language uz` |
| `/idea-radar [quick\|standard] [direction]` | Nazoratsiz tadqiqot: faqat `proposed` statusli g'oyalar qo'shadi, hech qachon tanlamaydi va qurmaydi |
| `/continue-project [path] [task]` | Mavjud loyihani o'rganadi, keyingi qadamlarni taklif qiladi va siz tanlaganini amalga oshiradi |

## Pipeline

| Bosqich | Kim bajaradi | Natija | G'oyaning bosqichdan keyingi statusi |
|---|---|---|---|
| profile | siz, savollarga javob berib | `profile/founder.md`, `profile/directions.md` | — |
| discover | `idea-discovery` workflow'i | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| tanlov | **siz** | reyestrdagi yozuv | `picked` yoki `rejected` |
| validate | `idea-validation` workflow'i | `ideas/<slug>/validation/` | `validating` |
| xulosa | **siz**, eksperiment natijalari asosida | `validation/results.md` | `validated` yoki `killed` |
| design | `mvp-design` workflow'i, so'ng **sizning** tasdig'ingiz | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| build | `mvp-build` workflow'i, har ishga tushirishda bitta bosqich | `mvps/<slug>/` | `building`, keyin `launched` |

Tadqiqotning uchta chuqurlik darajasi bor: `quick` (taxminan 12 agent), `standard` (taxminan 18) va `deep` (taxminan 25). Bitta ishga tushirish taxminan 6–10, 12–20 yoki 20–35 daqiqa davom etadi; bular taxminiy baholar. Qidiruv byudjetlari har bir promptga yozilgan qat'iy limitlardir: ko'pi bilan 36, 80 yoki 140 ta qidiruv.

### Baholash rubrikasi

Hakamlar har bir mezon bo'yicha 1–5 ball qo'yadi, skript ballarni vaznlarga ko'ra hisoblaydi.

| Mezon | Vazn |
|---|---|
| Muammoning og'irligi | 25 |
| To'lashga tayyorlik | 20 |
| Xaridorlarga yetib borish imkoni | 20 |
| Birinchi daromadgacha tezlik | 15 |
| Raqobatdagi bo'shliq | 10 |
| Asoschiga moslik | 10 |

## Agentlar

| Agent | Vazifasi | Model |
|---|---|---|
| `scout` | Bitta linza (muammolar, pul, raqobatchilar, kanallar) orqali sanasi va manbasi ko'rsatilgan bozor dalillarini to'playdi | sonnet |
| `analyst` | To'plangan signallardan nomzod g'oyalar taklif qiladi; chatda bozor haqidagi savollarga javob beradi | opus |
| `critic` | Manbalarni qayta ochadi, narxlari bilan haqiqiy raqobatchilarni va g'oyaning muvaffaqiyatsizlikka uchrash sabablarini topadi | opus |
| `scribe` | Tekshirilgan ma'lumotlarni fakt qo'shmasdan va o'zgartirmasdan Markdown fayllariga ko'chiradi | sonnet |
| `growth` | Talabni tekshirish to'plamini tayyorlaydi: reja, lending, outreach, intervyu | opus |
| `architect` | MVP spetsifikatsiyasini yozadi va amalga oshiradi; mavjud loyihalar ustida ham ishlaydi | inherit |
| `reviewer` | Spetsifikatsiyani yoki qurish bosqichini mustaqil ko'rib chiqadi va tekshiruvlarni o'zi ishga tushiradi | opus |

## Jadval bo'yicha radar

`scripts/radar.sh` `/idea-radar` buyrug'ini headless Claude Code sessiyasida ishga tushiradi, masalan cron orqali har hafta. U dayjestni `ideas/radar/<date>.md` fayliga yozadi va xarajat limitiga yetganda to'xtaydi (`RADAR_MAX_USD`, standart qiymati har ishga tushirish uchun 15 USD). `RADAR_MODEL` radar sessiyasining modelini belgilaydi (standart qiymati `sonnet`); workflow agentlari o'z modellarida qoladi. Radarga asoschi profili kerak, yo'nalishlarni esa u `profile/directions.md` faylidan yoki o'z argumentlaridan oladi. Sozlash bo'yicha izohlar skriptning boshida.

## Tuzilishi

```
.claude/agents/      yettita agent
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (marshrutizator, bosqichlar, ledger.py), idea-radar, continue-project
scripts/radar.sh     nazoratsiz radar
CLAUDE.md            pipeline qoidalari
profile/ ideas/ mvps/   sizning ma'lumotlaringiz, birinchi ishga tushirishda yaratiladi (hammasi .gitignore'da)
```

`profile/`, `ideas/` va `mvps/` bu repozitoriyga commit qilinmaydi, shuning uchun git ularning zaxira nusxasini saqlamaydi. Agar ular siz uchun muhim bo'lsa, alohida zaxira nusxasini saqlang.

## Moslashtirish

- **Yangi tadqiqot linzasi** — `.claude/workflows/idea-discovery.js` boshidagi linzalar ro'yxatiga bitta yozuv.
- **Rubrika vaznlari** — o'sha faylning boshidagi konstantalar.
- **Agentning modeli va effort darajasi** — `.claude/agents/<name>.md` ichidagi frontmatter.

## Cheklovlar

- **Ball talabning isboti emas.** U g'oyalarni topilgan dalillar bo'yicha tartiblaydi. Talabni faqat haqiqiy mijozlar bilan o'tkazgan eksperimentlaringiz ko'rsatadi.
- **"Tasdiqlangan" degani ma'no bo'yicha tekshirilganini bildiradi.** `critic` sahifani qayta ochib, uni da'vo bilan solishtiradi, lekin WebFetch sahifaning aniq matnini emas, qayta bayonini qaytaradi. Qaror qabul qilishdan oldin asosiy manbalarni o'zingiz oching.
- **Muddatlar taxminiy**: ishga tushirishlar davomiyligi ham, g'oya kartalari va spetsifikatsiyalardagi hafta va kunlar ham.
- **Har sessiyaga taxminan 200 ta veb-qidiruv**, u barcha agentlar uchun umumiy. Bitta `deep` ishga tushirish 140 tagacha qidiruv sarflashi mumkin, shuning uchun keyingi katta ishga tushirishni yangi sessiyada boshlang.
- **Agentlar hech narsani e'lon qilmaydi, yubormaydi va deploy qilmaydi.** Xabarlarni yuborish, lendingni e'lon qilish, kodni push va deploy qilish sizning ishingiz. Qurish bosqichi faqat siz shuni tanlasangiz, lokal commit qilinadi.

## Ruxsatlar

`.claude/settings.json` quyidagilarga so'rovsiz ruxsat beradi:

- veb-qidiruv va sahifalarni yuklash (`WebSearch`, `WebFetch`);
- `profile/`, `ideas/` va `mvps/` ichidagi fayllarni tahrirlash;
- to'rtta workflow'ni ishga tushirish;
- `ledger.py` skriptini ishga tushirish.

Demak, Claude Code'ning o'zi workflow'ni biror narsa sarflashidan oldin to'xtatmaydi. `/idea-to-mvp` har bir pullik ishga tushirishdan oldin taxminiy bahoni ko'rsatadi va roziligingizni so'raydi; `/idea-radar` so'ramaydi. Loyihadan foydalanishdan oldin bu faylni ko'rib chiqing.

## Narxi

Workflow'lar ko'plab subagent va veb-qidiruvlarni ishga tushiradi, shuning uchun bitta ishga tushirish Claude tarifingiz yoki API byudjetingizning sezilarli qismini sarflaydi. `quick` darajasidan boshlang.

## Litsenziya

[MIT](LICENSE)
