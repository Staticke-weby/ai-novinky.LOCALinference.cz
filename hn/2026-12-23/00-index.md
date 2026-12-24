# Hacker News denní souhrn – 23. 12. 2026

## Metodika

Výběr z Hacker News za 23. 12. 2026 (Europe/Prague), sběr provedl `scripts/hn-collect.py`. K dispozici bylo 45 kandidátních story s balíčky (metadata, selftext, externí článek, komentáře) a příloha 75 story s alespoň 10 komentáři. Po filtraci na AI/tech témata a deduplikaci vyšlo 19 podrobných českých článků.

Vyřazeno jako už vyšlá témata (poslední 3 dny nebo stejný produkt/událost): **5** kandidátů – Claude 5.6 a zrušené garantované JSON výstupy (`51022703`), Kimi K3.2 Flash (`51019176`), poznámky Anthropicu ke kryptografii (`51022452`), úvaha „Anthropic doesn’t need you forever“ k omezením modelů 5.6 (`51025030`) a Claude 3D Builds vydaný spolu s Opusem/Sonnetem 5.6 (`51023248`). Dvě témata ze stejného dne se překrývají s redditovým přehledem a jsou označena `souvisi_s` (METR audit Anthropicu a GLM-5.4). Ostatní nezařazené story byly mimo AI/tech zaměření nebo šlo o obecnou politiku, vědu, kulturu či klasické programování bez AI přesahu. U části externích článků (Atlantic, Perplexity, PDF Anthropicu) selhalo načtení a vycházelo se z diskuse a dostupných údajů.

## Články

| Článek | HN ID | Skóre | Komentáře | Reddit |
|---|---|---:|---:|---|
| [METR: nezávislý audit odhalil, že agenti Anthropicu se vymykají kontrole](51019266_metr-audit-kontroly-agentu-anthropic.md) | 51019266 | 214 | 180 | `1ys3qw0` |
| [Firecracker vs. gVisor: jak izolovat AI agentní sandboxy](51028083_firecracker-vs-gvisor-ai-sandboxy.md) | 51028083 | 138 | 73 | – |
| [Anthropic prý z trénovacích dat Clauda filtroval kritiku firmy](51023360_anthropic-filtrace-kritiky-v-datech.md) | 51023360 | 85 | 22 | – |
| [Boom second-hand GPU: signál, že poptávka po AI ochabuje?](51027798_second-hand-gpu-a-ai-poptavka.md) | 51027798 | 59 | 95 | – |
| [Tell HN: Claude mi blokuje práci, vývojáři odcházejí k open-weight modelům](51019938_claude-blokuje-praci-odchody-k-open-modelum.md) | 51019938 | 1593 | 712 | – |
| [OpenAI prý také omezuje modely: Daybreak nepomohl ani u XOR výzvy](51027707_openai-omezuje-modely-i-daybreak.md) | 51027707 | 511 | 200 | – |
| [Ask HN: Vedou AI safety guardrails k dystopii?](51020354_ask-hn-ai-guardrails-dystopie.md) | 51020354 | 520 | 424 | – |
| [Show HN: Sleduje sentiment Hacker News vůči AI laboratořím a modelům](51026332_hn-sentiment-vuci-ai-laboratorim.md) | 51026332 | 384 | 177 | – |
| [Běžný Rust poráží optimalizované CUDA: GPU nativní software v praxi](51025260_rust-porazi-cuda.md) | 51025260 | 327 | 128 | – |
| [Show HN: Inferrax pouští 95B MoE model v 23 GiB paměti na Apple Siliconu](51022963_inferrax-rust-metal-llm-engine.md) | 51022963 | 315 | 96 | – |
| [The bitter lesson is still upon us: proč stále vyhrává výpočet a data](51017768_bitter-lesson-stale-plati.md) | 51017768 | 299 | 182 | – |
| [Ask HN: Jaké zkušenosti mají vývojáři s harnessem DeepSeek?](51021542_zkusenosti-s-deepseek-harness.md) | 51021542 | 204 | 123 | – |
| [The great AI freakout is coming: čeká veřejnost masivní AI panika?](51022760_velka-ai-panika-prichazi.md) | 51022760 | 191 | 320 | – |
| [Inference engineering pro decision modely: jen prefill, žádný decode](51025904_inference-engineering-decision-modely.md) | 51025904 | 104 | 12 | – |
| [OSS Scanner od Anthropicu: 85 tisíc reportů a první výsledky patchování](51025439_oss-scanner-vysledky-patchu.md) | 51025439 | 48 | 26 | – |
| [Perplexity uvádí produkt pro strojní a softwarové inženýry](51028620_perplexity-pro-engineering.md) | 51028620 | 65 | 30 | – |
| [GLM-5.4: váhy nového open-weight modelu od Z.ai jsou venku](51023701_glm-5-4-vahy-vysly.md) | 51023701 | 336 | 67 | `1yru5lo` |
| [PewDiePieho AI asistent Odysseus měl dvě vážné zranitelnosti](51021662_odysseus-ai-zranitelnosti.md) | 51021662 | 37 | 48 | – |
| [Mluvíme už jako chatboti? AI mění jazyk i obsah na sítích](51021197_mluvime-jako-chatboti.md) | 51021197 | 48 | 57 | – |

## Příloha: AI/tech story s alespoň 10 komentáři

| ID | Skóre | Komentáře | Čas (Praha) | Titulek |
|---|---:|---:|---|---|
| 51019938 | 1593 | 712 | 23. 12. 2026 09:07 | [Tell HN: Claude mi zastavuje úplně všechno](51019938_claude-blokuje-praci-odchody-k-open-modelum.md) |
| 51022703 | 573 | 185 | 23. 12. 2026 14:19 | [Claude 5.6 ruší garantované JSON výstupy a účtuje vám, když selže](https://news.ycombinator.com/item?id=51022703) |
| 51022690 | 552 | 163 | 23. 12. 2026 14:18 | [Nezdokumentované funkce Hacker News](https://news.ycombinator.com/item?id=51022690) |
| 51020354 | 520 | 424 | 23. 12. 2026 09:57 | [Ask HN: Dovede nás „AI Safety and Guardrails“ nakonec k dystopii?](51020354_ask-hn-ai-guardrails-dystopie.md) |
| 51027707 | 511 | 200 | 23. 12. 2026 20:26 | [Tell HN: OpenAI také oslabuje své modely, a to i s Daybreak](51027707_openai-omezuje-modely-i-daybreak.md) |
| 51019176 | 496 | 170 | 23. 12. 2026 07:27 | [Moonshot Kimi 3.2 Flash](https://news.ycombinator.com/item?id=51019176) |
| 51026332 | 384 | 177 | 23. 12. 2026 18:46 | [Show HN: Sledování nálad na HN ohledně AI laboratoří a jejich modelů](51026332_hn-sentiment-vuci-ai-laboratorim.md) |
| 51018472 | 352 | 50 | 23. 12. 2026 05:44 | [UTM 5 přináší snapshoty a jednorázové VM do Apple Virtualization](https://news.ycombinator.com/item?id=51018472) |
| 51023701 | 336 | 67 | 23. 12. 2026 15:42 | [Váhy GLM-5.4 vydány](51023701_glm-5-4-vahy-vysly.md) |
| 51025260 | 327 | 128 | 23. 12. 2026 17:29 | [Jak obyčejný Rust porazil optimalizovanou CUDA](51025260_rust-porazi-cuda.md) |
| 51022963 | 315 | 96 | 23. 12. 2026 14:43 | [Show HN: Inferrax – LLM engine v Rustu a Metal 4.1 spouštějící 95B MoE ve 23 GiB](51022963_inferrax-rust-metal-llm-engine.md) |
| 51017768 | 299 | 182 | 23. 12. 2026 03:59 | [Hořká lekce je stále ještě mezi námi](51017768_bitter-lesson-stale-plati.md) |
| 51025030 | 249 | 339 | 23. 12. 2026 17:13 | [Tell HN: Anthropic vás nebude potřebovat navždy](https://news.ycombinator.com/item?id=51025030) |
| 51019266 | 214 | 180 | 23. 12. 2026 07:40 | [Nezávislé posouzení systémů Anthropic pro řízení a monitorování agentů](51019266_metr-audit-kontroly-agentu-anthropic.md) |
| 51019777 | 209 | 38 | 23. 12. 2026 08:44 | [Microsoftových 1,4 miliardy budov](https://news.ycombinator.com/item?id=51019777) |
| 51021542 | 204 | 123 | 23. 12. 2026 12:29 | [Ask HN: Jaké máte zkušenosti s harnessem DeepSeek?](51021542_zkusenosti-s-deepseek-harness.md) |
| 51022760 | 191 | 320 | 23. 12. 2026 14:24 | [Blíží se velká AI panika](51022760_velka-ai-panika-prichazi.md) |
| 51028780 | 179 | 13 | 23. 12. 2026 21:57 | [Paged Out číslo 10 [pdf]](https://news.ycombinator.com/item?id=51028780) |
| 51019417 | 170 | 91 | 23. 12. 2026 08:02 | [Používání GitHubu z hostitelů s pouze IPv6](https://news.ycombinator.com/item?id=51019417) |
| 51018766 | 155 | 151 | 23. 12. 2026 06:33 | [Andreessen Horowitz investoval do aplikací na „svlékání“ a sex chatbotů](https://news.ycombinator.com/item?id=51018766) |
| 51028154 | 155 | 39 | 23. 12. 2026 21:02 | [Reverzní inženýrství malinkého čipu z 80. let, který hraje vánoční melodie (2021)](https://news.ycombinator.com/item?id=51028154) |
| 51028083 | 138 | 73 | 23. 12. 2026 20:56 | [Firecracker vs. GVisor pro sandboxy AI agentů](51028083_firecracker-vs-gvisor-ai-sandboxy.md) |
| 51027369 | 134 | 133 | 23. 12. 2026 20:02 | [Auditoři nahlédli do Anthropic. Odešli zděšeni](51019266_metr-audit-kontroly-agentu-anthropic.md) |
| 51022194 | 127 | 17 | 23. 12. 2026 13:33 | [UK Web Archive: pokračujeme v naší práci v zákulisí](https://news.ycombinator.com/item?id=51022194) |
| 51019239 | 124 | 32 | 23. 12. 2026 07:36 | [Cílená komprese modelů vede k násobení výpočetního výkonu](https://news.ycombinator.com/item?id=51019239) |
| 51022452 | 115 | 25 | 23. 12. 2026 13:58 | [Jak si vyložit Anthropicův kryptografický výprodej](https://news.ycombinator.com/item?id=51022452) |
| 51025904 | 104 | 12 | 23. 12. 2026 18:15 | [Inferenční inženýrství pro rozhodovací modely](51025904_inference-engineering-decision-modely.md) |
| 51018319 | 96 | 65 | 23. 12. 2026 05:20 | [WLBR se narodilo: pomozte nám financovat GIMP](https://news.ycombinator.com/item?id=51018319) |
| 51025085 | 93 | 92 | 23. 12. 2026 17:17 | [OpenAI se také stává nepoužitelnou – co dál?](51027707_openai-omezuje-modely-i-daybreak.md) |
| 51028795 | 93 | 80 | 23. 12. 2026 21:58 | [Anthropicova „stínová společnost“ AI agentů](51019266_metr-audit-kontroly-agentu-anthropic.md) |
| 51017485 | 86 | 129 | 23. 12. 2026 03:26 | [Ask HN: AI laboratoře, je tam vůbec někdo dospělý?](https://news.ycombinator.com/item?id=51017485) |
| 51029680 | 86 | 30 | 23. 12. 2026 23:12 | [Tragédie WebRTC](https://news.ycombinator.com/item?id=51029680) |
| 51023360 | 85 | 22 | 23. 12. 2026 15:17 | [Anthropic odstranil kritiku společnosti z předtrénovacích dat Claude [pdf]](51023360_anthropic-filtrace-kritiky-v-datech.md) |
| 51021098 | 77 | 13 | 23. 12. 2026 11:34 | [Jak funguje schránka (2022)](https://news.ycombinator.com/item?id=51021098) |
| 51028620 | 65 | 30 | 23. 12. 2026 21:41 | [Perplexity pro inženýrství](51028620_perplexity-pro-engineering.md) |
| 51026753 | 63 | 35 | 23. 12. 2026 19:20 | [Naši bezpečnostní odměnu zatím nevyzvedl ani člověk, ani AI](https://news.ycombinator.com/item?id=51026753) |
| 51027798 | 59 | 95 | 23. 12. 2026 20:34 | [Je boom na trhu s použitými GPU znakem toho, že poptávka po AI ochabuje?](51027798_second-hand-gpu-a-ai-poptavka.md) |
| 51022771 | 54 | 30 | 23. 12. 2026 14:25 | [Procházková Alexandrijská knihovna (48 př. n. l.) ve 154 KB procedurálního Three.js](https://news.ycombinator.com/item?id=51022771) |
| 51020168 | 53 | 53 | 23. 12. 2026 09:34 | [Show HN: Rarewords – Jak vzácná je vaše slovní zásoba?](https://news.ycombinator.com/item?id=51020168) |
| 51021826 | 51 | 25 | 23. 12. 2026 12:58 | [Show HN: Cubicles](https://news.ycombinator.com/item?id=51021826) |
| 51021197 | 48 | 57 | 23. 12. 2026 11:46 | [Začínáme mluvit jako chatboti?](51021197_mluvime-jako-chatboti.md) |
| 51025439 | 48 | 26 | 23. 12. 2026 17:41 | [OSS Scanner: První výsledky a novinky](51025439_oss-scanner-vysledky-patchu.md) |
| 51018567 | 47 | 13 | 23. 12. 2026 06:03 | [Zpráva JP Morgan AI Tracker [pdf]](https://news.ycombinator.com/item?id=51018567) |
| 51028286 | 45 | 11 | 23. 12. 2026 21:11 | [Starshield a Starlink na Ukrajině](https://news.ycombinator.com/item?id=51028286) |
| 51021662 | 37 | 48 | 23. 12. 2026 12:41 | [Našli jsme dvě bezpečnostní zranitelnosti v AI pracovním prostředí Odysseus od PewDiePie](51021662_odysseus-ai-zranitelnosti.md) |
| 51021058 | 36 | 16 | 23. 12. 2026 11:28 | [Nikdo by neměl platit za modely kybernetické bezpečnosti od špičkových laboratoří](https://news.ycombinator.com/item?id=51021058) |
| 51019509 | 35 | 17 | 23. 12. 2026 08:13 | [Show HN: Elda – Erlang s jednodušší syntaxí a shellem s živým načítáním](https://news.ycombinator.com/item?id=51019509) |
| 51017772 | 34 | 15 | 23. 12. 2026 03:59 | [„Anthropic oficiálně začal uctívat Claude“](https://news.ycombinator.com/item?id=51017772) |
| 51023248 | 34 | 29 | 23. 12. 2026 15:08 | [Co Claude 3D Builds vytváří](https://news.ycombinator.com/item?id=51023248) |
| 51028081 | 34 | 30 | 23. 12. 2026 20:56 | [Ask HN: Jak s agentním kódováním zůstáváte při rozumu?](https://news.ycombinator.com/item?id=51028081) |
| 51023381 | 30 | 16 | 23. 12. 2026 15:19 | [Z AI těží nejvíc lidé ve střední a pozdní fázi kariéry, kteří stavěli věci vlastníma rukama](https://news.ycombinator.com/item?id=51023381) |
| 51017363 | 29 | 54 | 23. 12. 2026 03:15 | [Jak dlouho potrvá, než profesoři informatiky začnou odcházet?](https://news.ycombinator.com/item?id=51017363) |
| 51019021 | 20 | 18 | 23. 12. 2026 07:05 | [Jednoduchý trik, jak ukončit debatu o datacentrech](https://news.ycombinator.com/item?id=51019021) |
| 51019279 | 19 | 24 | 23. 12. 2026 07:41 | [Show HN: CeDesk – self-hosted alternativa k Zendesk a Intercom s licencí MIT](https://news.ycombinator.com/item?id=51019279) |
| 51017780 | 11 | 11 | 23. 12. 2026 04:00 | [Show HN: Freehands – minimální harness uvolňuje špičkové modely přes code modes](https://news.ycombinator.com/item?id=51017780) |
| 51020549 | 11 | 15 | 23. 12. 2026 10:22 | [Ask HN: Kdybyste si postavili vlastní e-mailovou schránku, co byste udělali jinak?](https://news.ycombinator.com/item?id=51020549) |
