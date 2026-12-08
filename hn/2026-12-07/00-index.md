# AI a tech na Hacker News – 7. prosince 2026

## Metodika

Výchozím zdrojem je sběr `scripts/hn-collect.py` pro okno 7. 12. 2026 (Europe/Prague): 38 kandidátů s vlastním balíčkem (metadata, selftext, externí článek, komentáře) a 43 story s alespoň 10 komentáři v `appendix.json`. Z kandidátů vzniklo 15 článků; tři diskuse byly sloučeny pod jeden text (Ask HN o AI dovednosti `50796504`, o učení `50797973` a o tom, co AI nepohltí `50799316`).

Jako už vyšlé bylo vyřazeno 5 témat: AI objev v násobení (sub-n-log-n) a 4D Poincaré (obojí už 4.–5. 12.), Jensen Huang a jeho senátní výpověď (4. a 6. 12.), kanál *The Nvidia Trainwreck* (stejná nvidia linka) a Amodeiho „AI pacing“ (navazuje na Anthropic text z 4. 12.). Redditová výjimka platí pro jedno téma: terénní vibecoding souvisí s dnešním redditovým postem `1yf1968` a v denním přehledu se s ním spojí.

Zařazena jsou témata AI/ML, agentů, hardwaru, vývojářských nástrojů, soukromí a bezpečnosti technologií; čistě obecná politika, společenská témata a matematika bez AI přesahu zůstala stranou. U článků je vždy použitý balíček `_data/bundles/<id>.md`; u paywallovaných zdrojů se opíráme i o diskusi. Příloha obsahuje AI/tech story z `appendix.json` bez ohledu na to, zda dostaly samostatný článek.

## Články

| # | Titulek | Skóre | Komentáře |
|---|---|---:|---:|
| 1 | [DoorDash a únik 274 milionů účtů. Uživatelé se ptají, jestli je vůbec informoval](50795410_doordash-unik-274-milionu.md) | 538 | 157 |
| 2 | [TeamViewer opravil řetěz kritických zranitelností ve klientech](50793983_teamviewer-zranitelnosti-klientu.md) | 537 | 146 |
| 3 | [Adobe zdarma? AI klony Creative Suite už zvládnou základy, píše autor](50792816_ai-klony-adobe-zdarma.md) | 529 | 431 |
| 4 | [Neprivilegovaní uživatelé mohou od jádra 4.11 převzít TCP porty na Linuxu](50800677_linux-hijack-tcp-portu.md) | 496 | 116 |
| 5 | [Vibecoding na útesech. Terénní vědci si s Claudem staví nástroje bez programátorů](50797510_vibecoding-terenni-vedci.md) | 492 | 281 |
| 6 | [P-256 po 29 letech končí. Křivka, na které stojí TLS i passkeys, ztrácí bezpečnostní rezervu](50794739_p-256-konec-krivky.md) | 420 | 159 |
| 7 | [Cohere vydal Transcribe 2. Open-weight přepis řeči vede žebříček ASR](50799662_cohere-transcribe-2.md) | 302 | 99 |
| 8 | [„AI dovednost“ je mýtus, tvrdí Ask HN. Rozhoduje znalost oboru a síla modelu](50796504_ai-dovednost-neexistuje.md) (+ 50797973, 50799316) | 246 | 226 |
| 9 | [Dvacet let stará chyba IPv6 obchází firewall. Opravit je nutné hned](50800830_ipv6-firewall-bypass-21-let.md) | 204 | 59 |
| 10 | [GitHub potřebuje nástroje pro kolektivní moderaci, píše maintainer](50797440_github-kolektivni-moderace.md) | 195 | 104 |
| 11 | [Kdo stojí za rezidenčními proxy. Studie mapuje backhaul sítě uživatelských zařízení](50797112_rezidencni-proxy-backhaul.md) | 165 | 109 |
| 12 | [Bento rozebírá cizí aplikace. S vaším AI modelem vás naučí, jak jsou postavené](50796407_bento-rozebira-aplikace.md) | 164 | 59 |
| 13 | [Kultura se zplošťuje i v éře AI. New Yorker si všímá univerzálního vkusu](50795092_zplostovani-kultury-v-ere-ai.md) | 156 | 128 |
| 14 | [New York vypnul AI ve Vyhledávání Google. Distrikt se pře s Googlem o podobu výuky](50798847_nyc-vypnul-ai-vyhledavani-google.md) | 115 | 73 |
| 15 | [Maxwell zrychlil DeepSeek-v4.1-Flash na B200. Výkonem prý překonal srovnatelné GB300](50792703_maxwell-deepseek-b200-rychlost.md) | 108 | 36 |

## Příloha: AI/tech story s ≥ 10 komentáři

| HN id | Skóre | Koment. | Čas (Praha) | Titulek |
|---|---:|---:|---|---|
| [50795410](https://news.ycombinator.com/item?id=50795410) | 538 | 157 | 15:06 | [Ask HN: Dostali jste od DoorDash oznámení o úniku dat 274 milionů účtů?](50795410_doordash-unik-274-milionu.md) |
| [50793983](https://news.ycombinator.com/item?id=50793983) | 537 | 146 | 12:35 | [Kritický řetězec zranitelností v klientech TeamViewer](50793983_teamviewer-zranitelnosti-klientu.md) |
| [50792816](https://news.ycombinator.com/item?id=50792816) | 529 | 431 | 09:43 | [Takže všechen software je teď zdarma?](50792816_ai-klony-adobe-zdarma.md) |
| [50793627](https://news.ycombinator.com/item?id=50793627) | 526 | 173 | 11:46 | [Žádný internet, žádný problém: LoRa pro odlehlou alpskou chatu](https://news.ycombinator.com/item?id=50793627) |
| [50800677](https://news.ycombinator.com/item?id=50800677) | 496 | 116 | 22:06 | [Neprivilegovaní uživatelé mohou na linuxových jádrech od verze 4.11 převzít TCP porty](50800677_linux-hijack-tcp-portu.md) |
| [50797510](https://news.ycombinator.com/item?id=50797510) | 492 | 281 | 18:00 | [V terénu se vibekóduje](50797510_vibecoding-terenni-vedci.md) |
| [50797973](https://news.ycombinator.com/item?id=50797973) | 474 | 446 | 18:37 | [Ask HN: Je učení ztráta času?](50796504_ai-dovednost-neexistuje.md) |
| [50794739](https://news.ycombinator.com/item?id=50794739) | 420 | 159 | 14:02 | [P-256, pracant mezi eliptickými křivkami, zemřel ve věku 29 let](50794739_p-256-konec-krivky.md) |
| [50792971](https://news.ycombinator.com/item?id=50792971) | 310 | 68 | 10:06 | [Android 17 běžící v záložce prohlížeče na Linuxu zkompilovaný do WebAssembly (unkernel)](https://news.ycombinator.com/item?id=50792971) |
| [50799662](https://news.ycombinator.com/item?id=50799662) | 302 | 99 | 20:49 | [Cohere Transcribe 2: rozpoznávání řeči s otevřenými váhami](50799662_cohere-transcribe-2.md) |
| [50796504](https://news.ycombinator.com/item?id=50796504) | 246 | 226 | 16:39 | [Ask HN: Je „dovednost“ v AI irelevantní?](50796504_ai-dovednost-neexistuje.md) |
| [50792109](https://news.ycombinator.com/item?id=50792109) | 243 | 98 | 08:08 | [Jak vypadá AI matematika: pohled na algoritmus násobení v čase sub-n-log-n](https://news.ycombinator.com/item?id=50792109) |
| [50797207](https://news.ycombinator.com/item?id=50797207) | 223 | 118 | 17:35 | [Little Snitch 7 je k dispozici](https://news.ycombinator.com/item?id=50797207) |
| [50800830](https://news.ycombinator.com/item?id=50800830) | 204 | 59 | 22:20 | [21 let stará chyba v linuxovém jádře umožňuje obejít firewall pomocí podvržených IPv6 paketů](50800830_ipv6-firewall-bypass-21-let.md) |
| [50797440](https://news.ycombinator.com/item?id=50797440) | 195 | 104 | 17:54 | [GitHub potřebuje kolektivní moderační primitivy](50797440_github-kolektivni-moderace.md) |
| [50796259](https://news.ycombinator.com/item?id=50796259) | 192 | 72 | 16:19 | [Zákonodárci prověřují zabezpečení dat u firem ověřujících identity](https://news.ycombinator.com/item?id=50796259) |
| [50797112](https://news.ycombinator.com/item?id=50797112) | 165 | 109 | 17:26 | [Výstupní značky: Hluboký ponor do páteřní infrastruktury rezidenčních proxy](50797112_rezidencni-proxy-backhaul.md) |
| [50796407](https://news.ycombinator.com/item?id=50796407) | 164 | 59 | 16:30 | [Bento: rozeberte software na části](50796407_bento-rozebira-aplikace.md) |
| [50795092](https://news.ycombinator.com/item?id=50795092) | 156 | 128 | 14:37 | [Zplošťování kultury vstupuje do éry A.I.](50795092_zplostovani-kultury-v-ere-ai.md) |
| [50794140](https://news.ycombinator.com/item?id=50794140) | 149 | 115 | 12:53 | [Hladká 4D Poincarého domněnka neplatí](https://news.ycombinator.com/item?id=50794140) |
| [50794603](https://news.ycombinator.com/item?id=50794603) | 118 | 42 | 13:47 | [Našel jsem RCE na www.google.com](https://news.ycombinator.com/item?id=50794603) |
| [50798847](https://news.ycombinator.com/item?id=50798847) | 115 | 73 | 19:47 | [Newyorské školy vypnuly AI funkce ve Vyhledávání Google: „Zaujímáme stanovisko“](50798847_nyc-vypnul-ai-vyhledavani-google.md) |
| [50792703](https://news.ycombinator.com/item?id=50792703) | 108 | 36 | 09:28 | [Maxwell zrychlil DeepSeek-v4.1-Flash na B200 více než na srovnatelných GB300](50792703_maxwell-deepseek-b200-rychlost.md) |
| [50799396](https://news.ycombinator.com/item?id=50799396) | 105 | 70 | 20:30 | [Výpadek s GitHub Actions](https://news.ycombinator.com/item?id=50799396) |
| [50797974](https://news.ycombinator.com/item?id=50797974) | 82 | 18 | 18:37 | [Jensen Huang řekl nahlas, co si mnozí myslí: v Silicon Valley jsou zákony volitelné](https://news.ycombinator.com/item?id=50797974) |
| [50797630](https://news.ycombinator.com/item?id=50797630) | 72 | 34 | 18:10 | [Tento měsíc v Ladybird – listopad 2026](https://news.ycombinator.com/item?id=50797630) |
| [50796264](https://news.ycombinator.com/item?id=50796264) | 67 | 64 | 16:20 | [NamiOS: Deklarativní, názorově vyhraněný a vyladěný Linux](https://news.ycombinator.com/item?id=50796264) |
| [50792257](https://news.ycombinator.com/item?id=50792257) | 33 | 10 | 08:28 | [Nvidia vlaková havárie](https://news.ycombinator.com/item?id=50792257) |
| [50799648](https://news.ycombinator.com/item?id=50799648) | 17 | 12 | 20:48 | [Amodei couvá od zpomalování AI](https://news.ycombinator.com/item?id=50799648) |
| [50796130](https://news.ycombinator.com/item?id=50796130) | 16 | 17 | 16:10 | [Ask HN: Je po agentních transakcích skutečně poptávka?](https://news.ycombinator.com/item?id=50796130) |
| [50799316](https://news.ycombinator.com/item?id=50799316) | 4 | 11 | 20:25 | [Ask HN: Co AI nepohltí?](50796504_ai-dovednost-neexistuje.md) |

_Časy jsou v Europe/Prague. U story bez samostatného článku vede odkaz na diskusi na HN; sloučené diskuse míří na společný text._
