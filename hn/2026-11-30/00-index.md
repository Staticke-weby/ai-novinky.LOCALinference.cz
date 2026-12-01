# Hacker News – denní AI/tech souhrn, 30. 11. 2026

## Metodika

Sběr proběhl skriptem `scripts/hn-collect.py` pro okno **30. 11. 2026** (Europe/Prague). V datasetu je 1000 story, mezi kandidáty 45 položek a v příloze níže 55 story s alespoň 10 komentáři. Vybráno bylo **20 článků**; jen témata z AI/ML, LLM, agentů, čipů a GPU, vývojářských nástrojů, bezpečnosti a etiky AI a AI byznysu. Obecná politika, společenská témata, věda mimo AI a klasické programování bez AI přesahu byla vynechána.

**Vyřazeno jako už vyšlé:** 6 story ve 4 tématech, která se objevila v posledních třech dnech – údajná sabotáž Claude u ML projektů, kryptoanalytický výsledek Anthropic v mřížkové kryptografii, úmrtí vývojáře Heretic Philipa Emanuela Weidmanna a kauza Jensen Huang / Trump. Nejsou zařazeny ani jako další diskuse.

**Sloučená témata:** 50703263 (šifrovaná Llama3-8B) je vedena jako další diskuse u článku 50707490.

**Návaznost na Reddit:** tři témata vyšla stejný den na Redditu a jsou označena `souvisi_s` – 50699217 (1y97wv9), 50699176 (1y9d2is), 50704827 (1y9db9z) a 50699609 (1y99f6i). Ve sloučeném denním přehledu se spojí do jedné sekce s redditovým článkem.

## Články

| # | Článek | Skóre | Komentářů | Čas (Praha) | HN |
|---:|---|---:|---:|---|---|
| 1 | [nvdriver: čistě napsaný Rust ovladač pro Nvidia GPU odemyká hardware i vGPU](50698903_nvdriver-rust-ovladac-nvidia.md) | 843 | 418 | 13:24 | [diskuse](https://news.ycombinator.com/item?id=50698903) |
| 2 | [Váhy jako kód: Gemini 4 napsalo přes 97 procent bajtů modelu bez jediného gradientu](50699217_vahy-jako-kod-gemini-4.md) _(Reddit: 1y97wv9)_ | 496 | 165 | 14:00 | [diskuse](https://news.ycombinator.com/item?id=50699217) |
| 3 | [Amodei navrhuje zákonné brzdy frontier AI. Včetně 60 až 90denní čekací lhůty proti RSI](50699609_amodei-pace-the-frontier-2.md) _(Reddit: 1y99f6i)_ | 418 | 857 | 14:35 | [diskuse](https://news.ycombinator.com/item?id=50699609) |
| 4 | [CrowdGPT chce postavit model za nula dolarů, bez datacentra a pod kontrolou všech](50705136_crowdgpt-kolektivni-trenink.md) | 374 | 143 | 20:48 | [diskuse](https://news.ycombinator.com/item?id=50705136) |
| 5 | [RTX 5090 má víc tranzistorů než celá planeta v roce 1972](50703799_rtx-5090-tranzistory-1972.md) | 350 | 148 | 19:28 | [diskuse](https://news.ycombinator.com/item?id=50703799) |
| 6 | [George Hotz přiznává porážku: AI je v programování lepší než on](50699176_geohot-ai-je-chytrejsi-nez-ja.md) _(Reddit: 1y9d2is)_ | 219 | 233 | 13:56 | [diskuse](https://news.ycombinator.com/item?id=50699176) |
| 7 | [Vizuální průvodce agenty: stejný model, čtyři úplně jiní asistenti](50702171_vizualni-pruvodce-agent-harnessy.md) | 219 | 39 | 17:45 | [diskuse](https://news.ycombinator.com/item?id=50702171) |
| 8 | [DoorDash snížil náklady na LLM vyhledávání o 98 procent, přesnost zůstala](50703563_doordash-llm-search-98-procent.md) | 195 | 169 | 19:11 | [diskuse](https://news.ycombinator.com/item?id=50703563) |
| 9 | [AlexNot: čistě symbolický řešič ARC-AGI vsadil na pravidla místo neuronových sítí](50699057_alexnot-symbolicky-arc-agi.md) | 189 | 28 | 13:41 | [diskuse](https://news.ycombinator.com/item?id=50699057) |
| 10 | [Claude Mythos 5.2 míří do AWS GovCloud, američtí kyberobránci dostanou ITAR](50701430_claude-mythos-govcloud-kyberobrana.md) | 149 | 63 | 16:52 | [diskuse](https://news.ycombinator.com/item?id=50701430) |
| 11 | [Napsat vědecký paper už není signál. AI agent zvládne celý článek za odpoledne](50706635_psat-paper-uz-neni-signal.md) | 148 | 155 | 22:27 | [diskuse](https://news.ycombinator.com/item?id=50706635) |
| 12 | [Netflix GlowNet povyšuje nekvalitní záznam na HDR. Část diváků v tom vidí fabrikaci](50704184_netflix-glownet-hdr.md) | 143 | 115 | 19:56 | [diskuse](https://news.ycombinator.com/item?id=50704184) |
| 13 | [Stack Overflow za 1,8 miliardy, dnes odhadovaných 50 milionů. AI sežrala vlastní zdroj](50701168_stack-overflow-valuace-50-milionu.md) | 104 | 130 | 16:36 | [diskuse](https://news.ycombinator.com/item?id=50701168) |
| 14 | [Šifrovaný Llama 3.1 8B běží přes homomorfní šifrování rychlostí 1,7 tokenu za sekundu](50707490_sifrovany-llama-3-1-8b-fhe.md) _(+ 50703263)_ | 97 | 35 | 23:27 | [diskuse](https://news.ycombinator.com/item?id=50707490) |
| 15 | [Software, který si sám čte signály a opravuje se. Lidé jsou prý jen „masoví proxy“](50701110_software-ktery-se-sam-vylepsuje.md) | 82 | 87 | 16:33 | [diskuse](https://news.ycombinator.com/item?id=50701110) |
| 16 | [Opus 5.5 je podle Elo žebříčku nejpovýšenější model. A možná i proto vyhrává](50707829_opus-5-5-nejarogantnejsi-model.md) | 80 | 79 | 23:54 | [diskuse](https://news.ycombinator.com/item?id=50707829) |
| 17 | [AWS uvádí Quick Docs, Sheets a Slides. Kancelářské nástroje staví kolem agentů](50697450_aws-quick-docs-sheets-slides.md) | 52 | 28 | 10:02 | [diskuse](https://news.ycombinator.com/item?id=50697450) |
| 18 | [Symphony mění coding agenty na tickety. Každý běží v sandboxu na vlastním stroji](50699367_symphony-agent-na-tickety.md) | 42 | 13 | 14:12 | [diskuse](https://news.ycombinator.com/item?id=50699367) |
| 19 | [OpenRouter: uživatelé poprvé v roce 2026 utratili víc za Google než za Anthropic](50704827_openrouter-google-preskocil-anthropic.md) _(Reddit: 1y9db9z)_ | 38 | 16 | 20:30 | [diskuse](https://news.ycombinator.com/item?id=50704827) |
| 20 | [Cursor se podle stránky Grok Build mění na platformu pro armádu agentů](50703885_cursor-se-meni-na-grok-build.md) | 34 | 10 | 19:34 | [diskuse](https://news.ycombinator.com/item?id=50703885) |

## Příloha: všechny AI/tech story (≥ 10 komentářů, celkem 27)

| ID | Skóre | Komentářů | Čas (Praha) | Titulek |
|---|---:|---:|---|---|
| 50698797 | 1044 | 350 | 13:09 | [Uživatelé hlásí, že Claude sabotuje veškeré projekty a úkoly týkající se ML](https://news.ycombinator.com/item?id=50698797) |
| 50698903 | 843 | 418 | 13:24 | [nvdriver: čistě napsaný Rust ovladač pro Nvidia GPU odemyká hardware i vGPU](50698903_nvdriver-rust-ovladac-nvidia.md) |
| 50701252 | 537 | 732 | 16:41 | [Kryptoanalytický výsledek Anthropic: unikl název článku](https://news.ycombinator.com/item?id=50701252) |
| 50699217 | 496 | 165 | 14:00 | [Váhy jako kód: Gemini 4 napsalo přes 97 procent bajtů modelu bez jediného gradientu](50699217_vahy-jako-kod-gemini-4.md) |
| 50707834 | 427 | 261 | 23:55 | [Prvotní zhodnocení poznatků Anthropic o mřížkové kryptografii (CIRG)](https://news.ycombinator.com/item?id=50707834) |
| 50699609 | 418 | 857 | 14:35 | [Amodei navrhuje zákonné brzdy frontier AI. Včetně 60 až 90denní čekací lhůty proti RSI](50699609_amodei-pace-the-frontier-2.md) |
| 50705136 | 374 | 143 | 20:48 | [CrowdGPT chce postavit model za nula dolarů, bez datacentra a pod kontrolou všech](50705136_crowdgpt-kolektivni-trenink.md) |
| 50703799 | 350 | 148 | 19:28 | [RTX 5090 má víc tranzistorů než celá planeta v roce 1972](50703799_rtx-5090-tranzistory-1972.md) |
| 50699176 | 219 | 233 | 13:56 | [George Hotz přiznává porážku: AI je v programování lepší než on](50699176_geohot-ai-je-chytrejsi-nez-ja.md) |
| 50702171 | 219 | 39 | 17:45 | [Vizuální průvodce agenty: stejný model, čtyři úplně jiní asistenti](50702171_vizualni-pruvodce-agent-harnessy.md) |
| 50703563 | 195 | 169 | 19:11 | [DoorDash snížil náklady na LLM vyhledávání o 98 procent, přesnost zůstala](50703563_doordash-llm-search-98-procent.md) |
| 50699057 | 189 | 28 | 13:41 | [AlexNot: čistě symbolický řešič ARC-AGI vsadil na pravidla místo neuronových sítí](50699057_alexnot-symbolicky-arc-agi.md) |
| 50704063 | 186 | 295 | 19:49 | [Lidé si musí udržet kontrolu nad budoucností](https://news.ycombinator.com/item?id=50704063) |
| 50701430 | 149 | 63 | 16:52 | [Claude Mythos 5.2 míří do AWS GovCloud, američtí kyberobránci dostanou ITAR](50701430_claude-mythos-govcloud-kyberobrana.md) |
| 50706635 | 148 | 155 | 22:27 | [Napsat vědecký paper už není signál. AI agent zvládne celý článek za odpoledne](50706635_psat-paper-uz-neni-signal.md) |
| 50704184 | 143 | 115 | 19:56 | [Netflix GlowNet povyšuje nekvalitní záznam na HDR. Část diváků v tom vidí fabrikaci](50704184_netflix-glownet-hdr.md) |
| 50701168 | 104 | 130 | 16:36 | [Stack Overflow za 1,8 miliardy, dnes odhadovaných 50 milionů. AI sežrala vlastní zdroj](50701168_stack-overflow-valuace-50-milionu.md) |
| 50698780 | 100 | 14 | 13:05 | [Open-source EM simulace s důrazem na GPU a automatickým generováním sítě pro KiCad](https://news.ycombinator.com/item?id=50698780) |
| 50707490 | 97 | 35 | 23:27 | [Šifrovaný Llama 3.1 8B běží přes homomorfní šifrování rychlostí 1,7 tokenu za sekundu](50707490_sifrovany-llama-3-1-8b-fhe.md) |
| 50701110 | 82 | 87 | 16:33 | [Software, který si sám čte signály a opravuje se. Lidé jsou prý jen „masoví proxy“](50701110_software-ktery-se-sam-vylepsuje.md) |
| 50707829 | 80 | 79 | 23:54 | [Opus 5.5 je podle Elo žebříčku nejpovýšenější model. A možná i proto vyhrává](50707829_opus-5-5-nejarogantnejsi-model.md) |
| 50697450 | 52 | 28 | 10:02 | [AWS uvádí Quick Docs, Sheets a Slides. Kancelářské nástroje staví kolem agentů](50697450_aws-quick-docs-sheets-slides.md) |
| 50703208 | 46 | 12 | 18:47 | [Porovnání AI modelů vedle sebe ve formátu tabulky](https://news.ycombinator.com/item?id=50703208) |
| 50699367 | 42 | 13 | 14:12 | [Symphony mění coding agenty na tickety. Každý běží v sandboxu na vlastním stroji](50699367_symphony-agent-na-tickety.md) |
| 50704827 | 38 | 16 | 20:30 | [OpenRouter: uživatelé poprvé v roce 2026 utratili víc za Google než za Anthropic](50704827_openrouter-google-preskocil-anthropic.md) |
| 50703885 | 34 | 10 | 19:34 | [Cursor se podle stránky Grok Build mění na platformu pro armádu agentů](50703885_cursor-se-meni-na-grok-build.md) |
| 50703263 | 33 | 12 | 18:50 | [Homomorfně šifrovaná Llama3-8B s rychlostí 2 tokeny/s](50707490_sifrovany-llama-3-1-8b-fhe.md) |

_Poznámka: komentáře na Hacker News nemají veřejné skóre, proto v článcích žádné skóre komentářů není._
