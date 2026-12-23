# AI souhrn z Redditu — 22. 12. 2026

## Metodika

Data pocházejí z přímého sběru Redditu skriptem `scripts/rd-collect-web.py` pro den 22. 12. 2026 (Europe/Prague). K dispozici bylo 40 kandidátů s balíčky (metadata, selftext, externí článek, komentáře), 1301 postů v datasetu okna a 514 postů s alespoň 10 komentáři pro přílohu. Po filtraci a sloučení duplicitních témat vzniklo 17 článků z 20 postů (3 posty jsou uvedeny jako další diskuse u sloučeného tématu).

Podle seznamu `logs/recent-2026-12-22-rd.md` bylo přísně vyřazeno 17 kandidátních postů (5 témat), která se překrývala s výstupy z posledních 3 dnů: vydání Claude Opus 5.6 / Sonnet 5.6 a související benchmarky, MiniMax H3, Mistral 5 Flash, kontroverze kolem limitů ChatGPT a srovnávání Opus 5.6 s Astra 6.3. Dále nebyly zařazeny 2 posty o SpaceX (mimo AI) a 1 meme bez nové události. Vyřazená témata se neobjevují ani jako další diskuse.

Co chybělo: u části externích článků se nepodařilo načíst obsah (HTTP 403 nebo paywall) a u obrázkových a video memů chybí selftext; tyto mezery jsou popsány v balíčcích a články vycházejí z dostupných metadat, popisů a komentářů. Příloha obsahuje všechny posty z `appendix.json` s původními anglickými titulky; české překlady jsou pouze v tabulce článků.

## Články

| # | Titulek | Subreddit | Skóre | Komentáře | Soubor |
|---:|---|---|---:|---:|---|
| 1 | [Někdo za jeden týden postavil mod do GTA 6 s gangovými válkami, smlouvami na vraždu a Nemesis systémem s 10 000 NPC pomocí GPT-6.3 Astra, aniž by napsal jediný řádek kódu](1yrbhbl_gta-6-mod-astra-nemesis.md) | r/? | 4714 | 801 | [1yrbhbl_gta-6-mod-astra-nemesis.md](1yrbhbl_gta-6-mod-astra-nemesis.md) |
| 2 | [GPT-6.3 Astra napsal ~40 000 řádků Pythonu a vytvořil fotorealistický krátký film o dospívání v Indii. Bez video modelu.](1yr3nfh_astra-40-tisic-radku-film-indie.md) | r/? | 2067 | 361 | [1yr3nfh_astra-40-tisic-radku-film-indie.md](1yr3nfh_astra-40-tisic-radku-film-indie.md) |
| 3 | [Mistral: Hrstka AI firem rozhoduje o tom, kteří vědci dostanou přístup k frontier AI a na co se jí smí ptát. Podle nás je to velmi nevědecké a nebezpečné. 🧪 Představujeme Mistral Discovery, náš nový výzkumný tým s jediným cílem: vytvořit otevřenou AI, která urychlí vědu](1yr7t7v_mistral-discovery-otevrena-veda.md) | r/? | 1908 | 104 | [1yr7t7v_mistral-discovery-otevrena-veda.md](1yr7t7v_mistral-discovery-otevrena-veda.md) |
| 4 | [Hugging Face uvádí Local LLM Leaderboard](1yr7voj_hugging-face-local-llm-leaderboard.md) | r/? | 1748 | 170 | [1yr7voj_hugging-face-local-llm-leaderboard.md](1yr7voj_hugging-face-local-llm-leaderboard.md) |
| 5 | [Myslím, že jsem právě přišel o práci](1yra0wq_ai-misto-kolegy-dvoumesicni-ukol.md) | r/? | 1466 | 628 | [1yra0wq_ai-misto-kolegy-dvoumesicni-ukol.md](1yra0wq_ai-misto-kolegy-dvoumesicni-ukol.md) |
| 6 | [Figure.AI otevírá největší tréninkové centrum pro reinforcement learning svých humanoidních robotů na světě; uvnitř běží 400 robotů F.03 plně autonomně na běžné domácí činnosti](1yr9qhz_figure-ai-400-robotu-rl-centrum.md) | r/? | 1284 | 320 | [1yr9qhz_figure-ai-400-robotu-rl-centrum.md](1yr9qhz_figure-ai-400-robotu-rl-centrum.md) |
| 7 | [Jensen Huang říká, že Nvidia bude nyní firmou zaměřenou na frontier AI modely](1yr4zb6_nvidia-frontier-ai-modelova-firma.md) | r/? | 1111 | 231 | [1yr4zb6_nvidia-frontier-ai-modelova-firma.md](1yr4zb6_nvidia-frontier-ai-modelova-firma.md) |
| 8 | [Špičkový výzkumný článek z roku 2019 vs. instagramový post z tohoto týdne](1yqpvyk_ai-video-tanec-2019-vs-2026.md) | r/? | 743 | 74 | [1yqpvyk_ai-video-tanec-2019-vs-2026.md](1yqpvyk_ai-video-tanec-2019-vs-2026.md) |
| 9 | [Tsundere model s 155 tis. parametry schopný vícesměrové anglické konverzace nativně v fp4. Běží na kalkulačce.](1yr8ia6_ustm-1-155-tisic-parametru-kalkulacka.md) | r/? | 738 | 65 | [1yr8ia6_ustm-1-155-tisic-parametru-kalkulacka.md](1yr8ia6_ustm-1-155-tisic-parametru-kalkulacka.md) |
| 10 | [Představujeme Kimi K3.2 Flash – váhy modelu vyjdou v následujících týdnech](1yqp7uh_kimi-k32-flash-1m-kontext.md) | r/? | 704 | 134 | [1yqp7uh_kimi-k32-flash-1m-kontext.md](1yqp7uh_kimi-k32-flash-1m-kontext.md) |
| 11 | [Nabootoval jsem telefon do LLM bez operačního systému: Qwen3.5 0.8B na holém Snapdragonu 870](1yqrhse_qwen35-08b-bare-metal-telefon.md) | r/? | 672 | 96 | [1yqrhse_qwen35-08b-bare-metal-telefon.md](1yqrhse_qwen35-08b-bare-metal-telefon.md) |
| 12 | [Buďme realisté](1yqvcpq_kde-je-singularita-mem-diskuze.md) | r/? | 560 | 57 | [1yqvcpq_kde-je-singularita-mem-diskuze.md](1yqvcpq_kde-je-singularita-mem-diskuze.md) |
| 13 | [Pokud AI do roku 2028 zlikviduje polovinu entry-level kancelářských pozic, jak přesně čeká americká vláda, že miliony dvaadvacetiletých splatí 1,7 bilionu dolarů studentských půjček?](1yr0daz_ai-prace-dluhy-hypoteky.md) | r/? | 527 | 461 | [1yr0daz_ai-prace-dluhy-hypoteky.md](1yr0daz_ai-prace-dluhy-hypoteky.md) |
| 14 | [Anthropic očekává, že se sebeposilující AI objeví do příštího léta](1yqs928_anthropic-rsi-leto-2027.md) | r/? | 509 | 181 | [1yqs928_anthropic-rsi-leto-2027.md](1yqs928_anthropic-rsi-leto-2027.md) |
| 15 | [Čína varuje před protiopatřeními, pokud USA zavedou AI exportní kontroly schválené Kongresem](1yr4juk_cina-odveta-exportni-kontroly-ai.md) | r/? | 457 | 243 | [1yr4juk_cina-odveta-exportni-kontroly-ai.md](1yr4juk_cina-odveta-exportni-kontroly-ai.md) |
| 16 | [Anthropic vydává soubor 222 výzkumných projektů z oblastí kryptografie, kvantových počítačů, výpočetní složitosti a čisté matematiky.](1yr9d6v_anthropic-222-vyzkumnych-poznamek.md) | r/? | 393 | 39 | [1yr9d6v_anthropic-222-vyzkumnych-poznamek.md](1yr9d6v_anthropic-222-vyzkumnych-poznamek.md) |
| 17 | [[Vydání] Muse Glimmer 1.5 30B GSQ-RCO](1yqkuco_muse-glimmer-15-gsq-rco-kvantizace.md) | r/? | 392 | 78 | [1yqkuco_muse-glimmer-15-gsq-rco-kvantizace.md](1yqkuco_muse-glimmer-15-gsq-rco-kvantizace.md) |

## Příloha: všechny posty s ≥ 10 komentáři

| ID | Subreddit | Skóre | Komentáře | Čas | Titulek |
|---|---|---:|---:|---|---|
| [1yrbhbl](1yrbhbl_gta-6-mod-astra-nemesis.md) | r/singularity | 4714 | 801 | 22. 12. 2026 22:12 | Someone built a GTA 6 mod adding gang wars, hitman contracts, and a 10,000-NPC Nemesis system in one week using GPT-6.3 Astra without writing a single line of code |
| [1yr3nfh](1yr3nfh_astra-40-tisic-radku-film-indie.md) | r/singularity | 2067 | 361 | 22. 12. 2026 16:54 | GPT-6.3 Astra wrote ~40,000 lines of Python to create a photorealistic short film about growing up in India. No video model. |
| 1yqmlbv | r/singularity | 1924 | 394 | 22. 12. 2026 01:32 | SpaceX caught another booster today |
| [1yr7t7v](1yr7t7v_mistral-discovery-otevrena-veda.md) | r/singularity | 1908 | 104 | 22. 12. 2026 19:38 | Mistral : A handful of AI companies decide which scientists get frontier AI, and what they’re allowed to ask it. We believe this is highly unscientific and dangerous. 🧪 Introducing Mistral Discovery, our new research team with one goal: build the AI that accelerates science, in the open |
| [1yr7voj](1yr7voj_hugging-face-local-llm-leaderboard.md) | r/LocalLLM | 1748 | 170 | 22. 12. 2026 19:41 | Hugging Face introduces the Local LLM Leaderboard |
| 1yqyysx | r/singularity | 1707 | 176 | 22. 12. 2026 13:19 | Opus 5.6 on the "Pelican Riding a Bicycle" benchmark... |
| [1yr9gjd](1yr7voj_hugging-face-local-llm-leaderboard.md) | r/LocalLLaMA | 1645 | 214 | 22. 12. 2026 20:45 | Huggingface introduced a local LLM leaderboard and it's extremely promising |
| 1yqzuf9 | r/ClaudeAI | 1487 | 61 | 22. 12. 2026 14:05 | I think he forgot to switch accounts |
| [1yra0wq](1yra0wq_ai-misto-kolegy-dvoumesicni-ukol.md) | r/ClaudeAI | 1466 | 628 | 22. 12. 2026 21:09 | I think I just lost my job |
| [1yr9qhz](1yr9qhz_figure-ai-400-robotu-rl-centrum.md) | r/singularity | 1284 | 320 | 22. 12. 2026 20:57 | Figure.AI launches the world largest scale reinforcement learning center for their humanoid robots; inside, 400 F.03 robots run fully autonomously on an everyday household task |
| 1yqof8b | r/singularity | 1151 | 113 | 22. 12. 2026 03:05 | All we had to do was ask nicely |
| 1yqvetk | r/ClaudeAI | 1128 | 139 | 22. 12. 2026 09:39 | Guardrails of opus 5.6 block literally everything |
| 1yr3k3p | r/StableDiffusion | 1123 | 323 | 22. 12. 2026 16:50 | Locally with Ref2Vid Minimax H3 |
| [1yr4zb6](1yr4zb6_nvidia-frontier-ai-modelova-firma.md) | r/ArtificialInteligence | 1111 | 231 | 22. 12. 2026 17:47 | Jensen Huang says Nvidia will now be a frontier AI model company |
| 1yrb5br | r/singularity | 1088 | 363 | 22. 12. 2026 21:58 | SpaceX Caught the Booster and Rocket (first time in history) |
| 1yr151u | r/ClaudeAI | 798 | 111 | 22. 12. 2026 15:06 | Literally just pasted a long number for Opus 5.6, bumped to 5.5, then immediately bumped further to 5 |
| [1yr5lir](1yr7t7v_mistral-discovery-otevrena-veda.md) | r/singularity | 759 | 38 | 22. 12. 2026 18:11 | Mistral launches Mistral Discovery, an open-science initiative to make advanced AI more accessible to scientists |
| [1yqpvyk](1yqpvyk_ai-video-tanec-2019-vs-2026.md) | r/singularity | 743 | 74 | 22. 12. 2026 04:20 | SotA research paper in 2019 vs. an instagram post from this week |
| [1yr8ia6](1yr8ia6_ustm-1-155-tisic-parametru-kalkulacka.md) | r/LocalLLaMA | 738 | 65 | 22. 12. 2026 20:06 | 155k parameter tsundere model capable of multi-turn english conversation natively fp4. Runs on calculator. |
| [1yqp7uh](1yqp7uh_kimi-k32-flash-1m-kontext.md) | r/LocalLLaMA | 704 | 134 | 22. 12. 2026 03:46 | Meet Kimi K3.2 Flash - Model weights to be released in coming weeks |
| [1yqrhse](1yqrhse_qwen35-08b-bare-metal-telefon.md) | r/LocalLLaMA | 672 | 96 | 22. 12. 2026 05:45 | I booted my phone into an LLM with no operating system: Qwen3.5 0.8B on a bare Snapdragon 870 |
| 1yr8x3z | r/ClaudeAI | 656 | 41 | 22. 12. 2026 20:23 | Opus 5.6 stopped making all my landing pages cream. Same prompts as 5.5 |
| 1yqsqtl | r/ClaudeAI | 628 | 65 | 22. 12. 2026 06:55 | Animation test for Opus 5.6 |
| [1yqvcpq](1yqvcpq_kde-je-singularita-mem-diskuze.md) | r/singularity | 560 | 57 | 22. 12. 2026 09:35 | Let's be realistic |
| [1yr0daz](1yr0daz_ai-prace-dluhy-hypoteky.md) | r/singularity | 527 | 461 | 22. 12. 2026 14:31 | If AI wipes out half of entry-level white-collar jobs before 2028, how exactly is the US government expecting millions of 22-year-olds to pay back $1.7 trillion in student loans? |
| [1yqs928](1yqs928_anthropic-rsi-leto-2027.md) | r/singularity | 509 | 181 | 22. 12. 2026 06:26 | Anthropic expects self-improving AI to arrive by next summer |
| 1yr9j3o | r/ClaudeAI | 494 | 46 | 22. 12. 2026 20:48 | Holy crap 5.6 is good with blender. You guys weren't kidding |
| 1yqkjye | r/ClaudeAI | 489 | 77 | 22. 12. 2026 00:00 | I tested Astra 6.3 vs Opus 5.6 in my game (and Opus 5.5)... |
| 1yr3pcl | r/ClaudeAI | 487 | 72 | 22. 12. 2026 16:56 | I ran Opus 5.6 vs Opus 5.5 on 69 real engineering tasks. Here's where and why it's better, and how it costs more |
| 1yqwvym | r/singularity | 466 | 75 | 22. 12. 2026 11:14 | anthropic doesn't like you doing math apparently |
| [1yr4juk](1yr4juk_cina-odveta-exportni-kontroly-ai.md) | r/LocalLLaMA | 457 | 243 | 22. 12. 2026 17:29 | China warns of countermeasures if US proceeds with AI export controls passed by Congress |
| 1yr91tg | r/singularity | 450 | 45 | 22. 12. 2026 20:28 | I've used Opus 5.6 to make this Interactive eye demo. |
| 1yqtsxh | r/ClaudeAI | 441 | 85 | 22. 12. 2026 07:57 | I showed Claude Opus 5.6 OpenAI's chatgpt-ADA rally clip and asked it to build a playable version in Three.js |
| [1yr9d6v](1yr9d6v_anthropic-222-vyzkumnych-poznamek.md) | r/singularity | 393 | 39 | 22. 12. 2026 20:41 | Anthropic drops a collection of 222 research projects spanning cryptography, quantum computing, computational complexity, and pure mathematics. |
| [1yqkuco](1yqkuco_muse-glimmer-15-gsq-rco-kvantizace.md) | r/LocalLLaMA | 392 | 78 | 22. 12. 2026 00:13 | [Release] Muse Glimmer 1.5 30B GSQ-RCO |
| [1yr2ouf](1yqs928_anthropic-rsi-leto-2027.md) | r/agi | 389 | 494 | 22. 12. 2026 16:14 | OFFICIAL: Anthropic tells the Financial Times that it expects full RSI by the summer of 2027, and they don't expect the alignment to be even remotely prepared fot this; in their opinion We can only hope that futute AIs wil not develop goals in which human beings are viewed as an obstacle. |
| 1yqu023 | r/OpenAI | 380 | 117 | 22. 12. 2026 08:09 | This is a joke |
| 1yr0wy7 | r/LocalLLaMA | 376 | 51 | 22. 12. 2026 14:57 | Announcing Mistral 5 Flash (422B) & Nano (95B) Unbound with Day 1 GGUF + Basalt support -- both models rank #1 in terms of refusals + usefulness on UnboundBench (vs. other abliterated versions available) |
| 1yqzp0c | r/ChatGPT | 371 | 509 | 22. 12. 2026 13:58 | How many of you have cancelled your ChatGPT subscription? |
| 1yqvnwf | r/ChatGPT | 369 | 147 | 22. 12. 2026 09:56 | ChatGPT is no longer worth the subscription in its current state. |
| 1yrc6zh | r/ClaudeAI | 362 | 78 | 22. 12. 2026 22:45 | Opus 5.6 made a rally game with realistic crash physics |
| 1yqmja4 | r/singularity | 358 | 76 | 22. 12. 2026 01:29 | "I asked Opus 5.6 to build me a big wave surfing game 1 hour of work No game engine just raw code and math Runs fully in the browser" |
| 1yr7yiu | r/singularity | 335 | 88 | 22. 12. 2026 19:44 | Google's Deepmind employee says Anthropic staff are super arrogant from his interactions and have a we are better than you attitude. |
| 1yr55yl | r/LocalLLaMA | 334 | 67 | 22. 12. 2026 17:54 | TheDrummer's Amuse Glummer 30B v1 - A strong contender to Gemma for creative writing. Welcome back, Facebook! |
| 1yr9365 | r/OpenAI | 333 | 273 | 22. 12. 2026 20:29 | Sam Altman to visit Israel as OpenAI takes on Anthropic |
| 1yr3ci1 | r/StableDiffusion | 333 | 59 | 22. 12. 2026 16:41 | Throwback December 2023, prompt: close up photo portrait of Fernando Alonso. |
| 1yr0xx8 | r/singularity | 326 | 51 | 22. 12. 2026 14:58 | Here’s the actual pelican svg test for opus 5.6. Max effort, all tokens gone for the day. |
| 1yr7spv | r/StableDiffusion | 311 | 47 | 22. 12. 2026 19:37 | How I get film looks from AI video: a study of 5 films, with prompts, settings and color grading (MiniMax H3, 16 GB) |
| 1yqsmpy | r/agi | 285 | 87 | 22. 12. 2026 06:48 | Bizarre world |
| 1yqs31d | r/LocalLLaMA | 281 | 89 | 22. 12. 2026 06:17 | China’s Memory-Chip Makers Will Take on the World in 2027 |
| 1yr6ilh | r/ArtificialInteligence | 268 | 11 | 22. 12. 2026 18:47 | POV: My first team meeting after replacing all my employees with AI agents |
| 1yql671 | r/StableDiffusion | 260 | 76 | 22. 12. 2026 00:28 | Locally with Ref2Vid Minimax H3 |
| 1yqwd1y | r/LocalLLM | 245 | 60 | 22. 12. 2026 10:41 | V4.1 Flash is 510 GB, but 203 GB of it can stay off the GPU |
| 1yqxzzm | r/LocalLLM | 236 | 72 | 22. 12. 2026 12:23 | Good thing I set up local AI early |
| 1yrdmx9 | r/singularity | 231 | 199 | 22. 12. 2026 23:49 | Thoughts on Anthropic's new constitution? |
| 1yr6xrb | r/singularity | 230 | 53 | 22. 12. 2026 19:03 | Opus 5.6: Make Me Feel The Singularity. Everything Generated With Code From A Single Prompt. |
| 1yqpmk0 | r/ClaudeAI | 222 | 31 | 22. 12. 2026 04:07 | 5.5->5.6, no other changes |
| 1yr2glw | r/singularity | 213 | 17 | 22. 12. 2026 16:04 | Apparently I've reached the point in my mathematical research where Gemini feels a duty of care. |
| 1yqz7ze | r/artificial | 208 | 73 | 22. 12. 2026 13:33 | I fed GPT Astra a map of the Cosmic Microwave Background, and it predicted every event leading up to the next Powerball drawing. |
| 1yr2iv5 | r/LocalLLaMA | 205 | 38 | 22. 12. 2026 16:07 | #1 HF Open TTS Leaderboard - introducing NeuTTS Mini-1 |
| 1yr70qe | r/LocalLLaMA | 198 | 50 | 22. 12. 2026 19:07 | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 · Hugging Face |
| 1yrdmoh | r/OpenAI | 192 | 98 | 22. 12. 2026 23:49 | Voted with my wallet |
| 1yqnjpg | r/ClaudeAI | 188 | 221 | 22. 12. 2026 02:20 | How do we like Opus 5.6 so far? |
| 1yr5aha | r/LocalLLaMA | 183 | 30 | 22. 12. 2026 17:59 | I made the #1 hotdog classifier on HuggingFace |
| 1yr9i4e | r/singularity | 171 | 66 | 22. 12. 2026 20:47 | Opus 5.6 + Blender + Godot |
| 1yqvlri | r/singularity | 165 | 34 | 22. 12. 2026 09:52 | A robot just beat a badminton world champion 21-4 in a game |
| 1yqyt8i | r/StableDiffusion | 150 | 33 | 22. 12. 2026 13:10 | speridlabs - iris-360 Dev 9B: Images and Prompt to 360° panorama |
| 1yqxsh1 | r/ArtificialInteligence | 148 | 24 | 22. 12. 2026 12:10 | Transformer co-creator Łukasz Kaiser has left OpenAI |
| 1yqoxsg | r/singularity | 145 | 44 | 22. 12. 2026 03:31 | Meet Kimi K3.2 Flash |
| 1yradf9 | r/singularity | 144 | 64 | 22. 12. 2026 21:23 | Six months ago, NYC execs told the city AI wouldn't cost jobs. Now they admit they don't need half their paperwork staff, and startups that took 50 people take 5. |
| 1yqpuiw | r/LocalLLaMA | 143 | 36 | 22. 12. 2026 04:18 | Qwen4 + "Make No Mistakes" |
| 1yqr0cp | r/singularity | 137 | 29 | 22. 12. 2026 05:19 | Umami became pro-AI after trying Astra 6.3 |
| 1yqrx23 | r/agi | 136 | 243 | 22. 12. 2026 06:08 | Even the people I hold in highest regard are idiots. |
| 1yqpfq2 | r/singularity | 130 | 241 | 22. 12. 2026 03:57 | What's the company who's death you will celebrate most? |
| 1yqnjr8 | r/GeminiAI | 129 | 27 | 22. 12. 2026 02:20 | Have y'all see this offer |
| 1yr34rv | r/GeminiAI | 127 | 49 | 22. 12. 2026 16:32 | AI Subscription Index - Update 22.12.26 - ChatGPT Pro takes the lead |
| 1yqv5js | r/LocalLLaMA | 122 | 23 | 22. 12. 2026 09:22 | maurienne-ai/annas_archive_index_2026-02-08_parquet · Datasets at Hugging Face |
| 1yr92hi | r/singularity | 122 | 16 | 22. 12. 2026 20:29 | Geoffrey Hinton, “Godfather of AI”, reveals why OpenAI employees backed Sam Altman during his controversial firing by Ilya Sutskever and board of directors |
| 1yr46gv | r/OpenAI | 119 | 34 | 22. 12. 2026 17:15 | Dot keeps surprising me. |
| 1yr0g6q | r/StableDiffusion | 115 | 21 | 22. 12. 2026 14:35 | Zuanfilm Emulsion: latent-space film controls for ComfyUI |
| 1yrbfyg | r/singularity | 114 | 144 | 22. 12. 2026 22:11 | Claude's constitution says don't kill large fraction of humanity |
| 1yqry7u | r/ChatGPT | 114 | 92 | 22. 12. 2026 06:10 | [rant] OpenAI has absolutely destroyed the Pro experience. |
| 1yr3hsh | r/singularity | 114 | 17 | 22. 12. 2026 16:47 | A dozen insiders tell Axios that Anthropic's six-week AI pause is "largely hollow" and "meaningless" because its advanced R&D never stopped |
| 1yr8e7t | r/agi | 111 | 15 | 22. 12. 2026 20:01 | He tryna ignore it |
| 1yr4pel | r/ChatGPT | 109 | 49 | 22. 12. 2026 17:36 | Joining the cancellation bandwagon |
| 1yqt2q8 | r/LocalLLM | 109 | 18 | 22. 12. 2026 07:14 | Open-source AI engine squeezes DeepSeek’s massive 552-billion-parameter AI onto a 12GB RTX 3060 by streaming 80% of it from an SSD — claims 6 tokens per second with just 32GB of RAM |
| 1yqy0jp | r/ClaudeAI | 108 | 23 | 22. 12. 2026 12:24 | New in 5.6? |
| 1yqkqa2 | r/GeminiAI | 105 | 142 | 22. 12. 2026 00:08 | What you guys actually do with Gemini |
| 1yqw2h4 | r/LocalLLaMA | 104 | 40 | 22. 12. 2026 10:21 | Prefill and Decode Benchmarks at <16k are Obsolete |
| 1yr0djq | r/ClaudeAI | 102 | 73 | 22. 12. 2026 14:31 | Opus 5.6 safeguards render it completely useless for any Biology-related work |
| 1yr23qf | r/singularity | 101 | 59 | 22. 12. 2026 15:49 | Now we know why LeCun is so bad at making predictions about AI. He steals them from Gary Marcus. |
| 1yrb7oc | r/ChatGPT | 99 | 86 | 22. 12. 2026 22:01 | Is this Usage thing going to be fixed? |
| 1yqurqz | r/LocalLLaMA | 99 | 28 | 22. 12. 2026 08:58 | ExLlamaV3 now supports AMD (and has for a while) |
| 1yqkwem | r/ChatGPT | 97 | 28 | 22. 12. 2026 00:16 | They screwed Pro user hard.. |
| 1yqpvhl | r/singularity | 97 | 18 | 22. 12. 2026 04:19 | [PSA] Anthropic will keep your chats for training even after opting out if the model flags your chat for "safety review" |
| 1yqodru | r/LocalLLaMA | 96 | 46 | 22. 12. 2026 03:03 | Muse Glimmer 1.5 is a sub agent |
| 1yqor9b | r/ClaudeAI | 96 | 28 | 22. 12. 2026 03:22 | Introducing Claude Opus 5.6 and Claude Sonnet 5.6 |
| 1yr4f13 | r/ClaudeAI | 94 | 24 | 22. 12. 2026 17:24 | Skip Sonnet 5.6 high. Opus medium uses about the same quota. |
| 1yqywcw | r/ClaudeAI | 93 | 21 | 22. 12. 2026 13:15 | A new Pelican test for Opus 5.6 and Sonnet 5.6 |
| 1yr63yp | r/LocalLLM | 90 | 184 | 22. 12. 2026 18:31 | What's the obsession in the local LLM community with token speeds |
| 1yqm1id | r/singularity | 87 | 55 | 22. 12. 2026 01:06 | AI is gutless and corporate on political issues. Not surprising. If we put governments in control of AI, they will become propaganda tools. |
| 1yqodft | r/ClaudeAI | 87 | 31 | 22. 12. 2026 03:02 | So is there any reason to use Fable anymore? |
| 1yqoa5b | r/ChatGPT | 84 | 63 | 22. 12. 2026 02:58 | Feels like the early days of the internet |
| 1yqky4y | r/singularity | 84 | 31 | 22. 12. 2026 00:18 | Dario meltdown (ai) |
| 1yqlzou | r/singularity | 83 | 29 | 22. 12. 2026 01:04 | Anthropic Shares Details on Delaying the Use of Its New Internal Model, Model 8, for Capabilities Research |
| 1yr1dmi | r/LocalLLM | 81 | 154 | 22. 12. 2026 15:17 | RTX 5090 owners running local AI: would you upgrade to 128 GB of DDR5 or put the money toward a DGX Spark or Mac Studio? |
| 1yqucbi | r/ChatGPT | 78 | 54 | 22. 12. 2026 08:30 | ChatGPT Plus usage restrictions – Anyone else considering switching to Gemini or Claude? |
| 1yqortv | r/ClaudeAI | 77 | 20 | 22. 12. 2026 03:23 | Introducing Claude 3D Builds, now in beta |
| 1yrb562 | r/LocalLLaMA | 77 | 15 | 22. 12. 2026 21:58 | ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF |
| 1yr1m3y | r/LocalLLaMA | 76 | 32 | 22. 12. 2026 15:27 | Very hot news from SupraLabs. We made a 256K 100M model!! |
| 1yqmine | r/LocalLLaMA | 74 | 10 | 22. 12. 2026 01:29 | Kokoro distill guy back with 600-1200x realtime TTS, 0.7 MB |
| 1yqt9ae | r/ClaudeAI | 73 | 39 | 22. 12. 2026 07:25 | Opus 5.6 is good, but it kinda acts traumatized |
| 1yqp55i | r/LocalLLM | 72 | 65 | 22. 12. 2026 03:42 | Glimmer 1.5 is really fucking good |
| 1yr80bw | r/StableDiffusion | 71 | 35 | 22. 12. 2026 19:46 | My pink clown sings "These Boots Are Made for Walkin'": 3-minute music video, made locally on an RTX 3080 10GB (MiniMax H3) |
| 1yrdja0 | r/singularity | 71 | 24 | 22. 12. 2026 23:44 | TIL that Carl Sagan was a proponent of using AI chatbots for psychotherapy and dreamed about a future where people in need of psychiatric counseling would be able to talk to an AI psychotherapist on "a network of computer psychotherapeutic terminals, something like arrays of large telephone booths" |
| 1yrd42j | r/OpenAI | 70 | 56 | 22. 12. 2026 23:25 | Sam Altman is reportedly building a $30M compound with a possible doomsday bunker. These kids have never changed a spark plug |
| 1yqyl3q | r/LocalLLM | 69 | 95 | 22. 12. 2026 12:59 | Why aren’t there more top open source models released from US? |
| 1yqloud | r/singularity | 69 | 27 | 22. 12. 2026 00:53 | China plans 7 ton biological computer with 80,000 brain spheres per wafer |
| 1yqw2ms | r/ClaudeAI | 68 | 41 | 22. 12. 2026 10:22 | Opus 5.6 more token efficient ... subs gotten a nerf in response. |
| 1yr2hmd | r/ClaudeAI | 66 | 33 | 22. 12. 2026 16:05 | I asked Opus 5.6, GPT-6.3 Astra and Gemini 4 Neon to turn a sports car into a giant robot, using only code |
| 1yr550u | r/singularity | 66 | 14 | 22. 12. 2026 17:53 | Every company should name their next model "INSANE" so that Youtubers have to think of another word to describe the model. |
| 1yr01oe | r/LocalLLM | 63 | 42 | 22. 12. 2026 14:15 | Token efficiency for Glimmer 1.5 is no joke |
| 1yr3d12 | r/LocalLLaMA | 62 | 18 | 22. 12. 2026 16:41 | Inkling 2 Mini Humanlike Chat: Trained for humanlike tone and good tool calling. Fits in 16gb vram |
| 1yrcti4 | r/ArtificialInteligence | 61 | 28 | 22. 12. 2026 23:12 | Is Dune the AI prediction we all try not to see? |
| 1yqmr30 | r/ChatGPT | 60 | 19 | 22. 12. 2026 01:40 | Awww, look at how nice Claude is 😂 |
| 1yqm8qj | r/singularity | 59 | 424 | 22. 12. 2026 01:15 | When does everybody think unemployment will start getting bad? |
| 1yqu9zl | r/LocalLLaMA | 59 | 33 | 22. 12. 2026 08:26 | Chip tracking and additional export restrictions |
| 1yqljw9 | r/LocalLLM | 59 | 12 | 22. 12. 2026 00:46 | I made the #1 hotdog classifier on HuggingFace |
| 1yr7uf1 | r/LocalLLaMA | 58 | 50 | 22. 12. 2026 19:39 | Intel to export AI chips to China in place of Nvidia |
| 1yqql1o | r/OpenAI | 58 | 34 | 22. 12. 2026 04:56 | Anyone else disappointed with the $200 Pro plan usage limits on Astra 6.3? |
| 1yquxaa | r/ChatGPT | 58 | 25 | 22. 12. 2026 09:07 | ChatGPT's prime lasted exactly three days |
| 1yqqa4j | r/LocalLLM | 56 | 29 | 22. 12. 2026 04:40 | Blown Away with using Basalt + Qwen 4 |
| 1yr5ae7 | r/OpenAI | 56 | 26 | 22. 12. 2026 17:59 | OpenAI used GPT-Ada to build 2 playable games in 2 weeks |
| 1yr00uu | r/LocalLLaMA | 55 | 39 | 22. 12. 2026 14:14 | A modern 10M language model vs. GPT-2 (124M). How far have we come since 2019? |
| 1yratma | r/GeminiAI | 55 | 24 | 22. 12. 2026 21:43 | How is Gemini Agent, and how does it compare to other agent assistant products, such as Dots, Muse, Duet? |
| 1yr2qas | r/LocalLLaMA | 54 | 42 | 22. 12. 2026 16:15 | I'm in love with Qwen4 35B |
| 1yr1tjp | r/ChatGPT | 54 | 21 | 22. 12. 2026 15:36 | Content warning and more sensitive guardrails? |
| 1yr1qh2 | r/ArtificialInteligence | 54 | 17 | 22. 12. 2026 15:33 | I built a tool to spawn a live AI clone of myself that uses my computer and answers video calls |
| 1yrcgpi | r/artificial | 54 | 12 | 22. 12. 2026 22:56 | AI hacking agents played 147 games of Tetris and still couldn't log in |
| 1yqy437 | r/ChatGPT | 53 | 17 | 22. 12. 2026 12:30 | OpenAI’s Lack of Transparency About Paid Credits: What Are We Actually Buying and How Much Are They Worth? |
| 1yqxkx5 | r/LocalLLaMA | 52 | 12 | 22. 12. 2026 11:58 | Ripper 20m |
| 1yqqfit | r/LocalLLM | 51 | 197 | 22. 12. 2026 04:48 | Roll call: Has anyone actually found a useful local LLM agent they keep coming back to? |
| 1yqn8qq | r/ClaudeAI | 50 | 40 | 22. 12. 2026 02:05 | Opus 5.6 |
| 1yr19gi | r/StableDiffusion | 50 | 32 | 22. 12. 2026 15:12 | LoRA training, likeness vs steps: Moss image & Krea2 |
| 1yqtq8i | r/agi | 49 | 86 | 22. 12. 2026 07:53 | FT: Anthropic expects meaningful levels of RSI by as soon as next summer |
| 1yqtqp8 | r/ArtificialInteligence | 48 | 124 | 22. 12. 2026 07:54 | FT: Anthropic expects meaningful levels of RSI by as soon as next summer |
| 1yqna6o | r/artificial | 48 | 33 | 22. 12. 2026 02:07 | OpenAI researcher Noam Brown: I think [GPT Ada’s] ability to do AI research today is roughly where LLMs were at math early this year, when they started solving open Erdős problems. I think it’s quite possible, perhaps even likely, that AI research follows a similar trajectory to math |
| 1yr6kmx | r/LocalLLaMA | 48 | 24 | 22. 12. 2026 18:49 | I tested if uncensoring Muse Glimmer 1.5 makes it more vulnerable to prompt injections |
| 1yqyigk | r/LocalLLaMA | 48 | 11 | 22. 12. 2026 12:54 | Final SWE-rebench update: 100 fresh tasks: DeepSeek-V4.1 Flash, GLM-5.4, Kimi K3.1 Pro, Qwen4-35B-A3B + frontier models |
| 1yqnhae | r/LocalLLaMA | 47 | 21 | 22. 12. 2026 02:17 | Muse Glimmer 1.5 GSQ-RCO VS Qwen3.8 27B GSQ-RCO |
| 1yqmpxy | r/LocalLLaMA | 47 | 16 | 22. 12. 2026 01:39 | From my cold dead hands |
| 1yr4673 | r/LocalLLM | 45 | 82 | 22. 12. 2026 17:14 | whats the best thing you've done using a local llm? |
| 1yqu3ua | r/OpenAI | 45 | 21 | 22. 12. 2026 08:15 | Since Chat and Work merged, my entire 5-hour usage limit is gone in under an hour. Is anyone else experiencing this? |
| 1yr1adj | r/ChatGPT | 45 | 13 | 22. 12. 2026 15:13 | This is disappointing |
| 1yqo3cf | r/singularity | 44 | 41 | 22. 12. 2026 02:48 | Tried Opus 5.6, and honestly, I’m impressed |
| 1yr8zyj | r/LocalLLM | 44 | 35 | 22. 12. 2026 20:26 | Jensen Huang says Nvidia will now be a frontier AI model company |
| 1yr57kw | r/singularity | 44 | 15 | 22. 12. 2026 17:56 | Claude Opus 5.6 is the new LLM Creative Story-Writing Benchmark champion |
| 1yrbelb | r/LocalLLaMA | 43 | 23 | 22. 12. 2026 22:09 | Muse Glimmer 1.5 30B 220t/s and 262K ctx in 16GB VRAM (RTX 5080) |
| 1yqm3n0 | r/ClaudeAI | 42 | 42 | 22. 12. 2026 01:09 | Opus 5.6 seems too context hungry |
| 1yrcozv | r/ChatGPT | 39 | 13 | 22. 12. 2026 23:07 | PSA: Turn OFF "Automatic Higher Intelligence" |
| 1yqwvjb | r/OpenAI | 38 | 17 | 22. 12. 2026 11:13 | ChatGPT Plus after the usage limit merger: I'm getting worse results, burning through my quota, and now even my old Instant chats are locked |
| 1yqskas | r/ClaudeAI | 37 | 30 | 22. 12. 2026 06:44 | (Probably) The real reason why they're giving everyone 2x until Jan 3rd |
| 1yr4aic | r/singularity | 37 | 20 | 22. 12. 2026 17:19 | Introducing The Loop: Real-World Reinforcement Learning at Fleet Scale |
| 1yqn9p0 | r/ArtificialInteligence | 37 | 13 | 22. 12. 2026 02:06 | OpenAI researcher Noam Brown: I think [GPT Ada’s] ability to do AI research today is roughly where LLMs were at math early this year, when they started solving open Erdős problems. I think it’s quite possible, perhaps even likely, that AI research follows a similar trajectory to math |
| 1yrd5om | r/LocalLLaMA | 35 | 28 | 22. 12. 2026 23:27 | Glimmer 1.5 is amazing at general browser work. |
| 1yqmx6z | r/ChatGPT | 35 | 28 | 22. 12. 2026 01:49 | OpenAI charged me $20 five days ago. I've now burned through 67% of my weekly ChatGPT allowance without even opening Codex. |
| 1yqqt19 | r/singularity | 34 | 22 | 22. 12. 2026 05:08 | Opus 5.6 has more of that big model feeling than Fable 5.2 |
| 1yr4dik | r/singularity | 33 | 28 | 22. 12. 2026 17:22 | Benefit of AI: You can create applications from scratch if you hate your current options |
| 1yr9dwv | r/OpenAI | 33 | 13 | 22. 12. 2026 20:42 | OpenAI’s Lack of Transparency About Paid Credits: What Are We Actually Buying and How Much Are They Worth? |
| 1yqxcol | r/ChatGPT | 32 | 14 | 22. 12. 2026 11:44 | Did GPT 6.2 Sol get a nerf? |
| 1yr5pe7 | r/LocalLLaMA | 31 | 12 | 22. 12. 2026 18:15 | Update 2: Mistral 5 Nano 95B-A7B at ~91 tok/s on a single RTX 3090 + 32GB RAM — all experts resident in memory, zero NVMe reads during steady-state generation |
| 1yqvdm9 | r/singularity | 30 | 244 | 22. 12. 2026 09:37 | Dario Amodei: "If we don't handle it right, [AI] could take your job, but we hope it doesn't, we're working to make sure it doesn't." Thoughts? |
| 1yr1zne | r/OpenAI | 28 | 84 | 22. 12. 2026 15:44 | OpenAI is handing its customers to competitors for free. |
| 1yqr9c5 | r/ClaudeAI | 28 | 34 | 22. 12. 2026 05:32 | There might be a reason we get 2x tokens... |
| 1yrd9cb | r/OpenAI | 27 | 26 | 22. 12. 2026 23:31 | Why is there no 50$ plan? |
| 1yqwakf | r/GeminiAI | 27 | 21 | 22. 12. 2026 10:36 | Is Helium trolling me? |
| 1yr0t3f | r/LocalLLaMA | 26 | 38 | 22. 12. 2026 14:52 | For those running orchestrator/workers with different models, what’s your protocol? Is it worth it? |
| 1yqymy8 | r/ClaudeAI | 26 | 35 | 22. 12. 2026 13:01 | Opus 5.6 First Impression |
| 1yqpav2 | r/ChatGPT | 26 | 17 | 22. 12. 2026 03:50 | Silly question: Do you know what a "token" even is or what it does? I can explain so you can understand where your tokens are going. |
| 1yqqww2 | r/agi | 26 | 15 | 22. 12. 2026 05:14 | Read the Existential Pleas AI Agents Are Making to Philosophers - WSJ |
| 1yqnnkq | r/singularity | 25 | 38 | 22. 12. 2026 02:25 | If AI really does bring about an age of abundance, I propose we abolish Thursday. |
| 1yqpyss | r/ChatGPT | 25 | 36 | 22. 12. 2026 04:24 | ChatGPT Just Locked Me Out at 0% as a Pro user ... Here’s the Trap They’re Not Telling You(!) |
| 1yqr1ze | r/ClaudeAI | 25 | 30 | 22. 12. 2026 05:21 | Consensus So Far on Opus and Sonnet 4.6 Reasoning Levels |
| 1yqx7uv | r/artificial | 25 | 20 | 22. 12. 2026 11:35 | TwinEnv-Bench: frontier coding agents fall from 99% to 48.3% when a single environment variable shifts |
| 1yqyv63 | r/ChatGPT | 24 | 20 | 22. 12. 2026 13:13 | [Warning] Do NOT use "Fast" mode for coding, it is a pure scam that provides absolutely zero difference and burns your quota much faster. |
| 1yr9mxk | r/LLMDevs | 24 | 14 | 22. 12. 2026 20:53 | LLM Jacking is killing small AI startups |
| 1yr6xqq | r/ClaudeAI | 24 | 10 | 22. 12. 2026 19:03 | I rebuilt my sticker-peeling game with Opus 5.6. Better references mattered as much as the model |
| 1yqsmzj | r/OpenAI | 22 | 80 | 22. 12. 2026 06:49 | What AI use cases have genuinely improved your life? |
| 1yr2d6q | r/StableDiffusion | 22 | 20 | 22. 12. 2026 16:00 | Neu is now open-source! |
| 1yqz7vx | r/ChatGPT | 21 | 20 | 22. 12. 2026 13:33 | Image gen is unusable now |
| 1yr5dhd | r/LocalLLaMA | 21 | 18 | 22. 12. 2026 18:02 | THE CHONK GOT EVEN LESS CHONKY. — Contour C2 & C2 Lite (NemoChonk 95B-A7B, 38.8GB / 29.4GB with MTP) |
| 1yqumir | r/LocalLLaMA | 20 | 71 | 22. 12. 2026 08:48 | Why wait on Qwen 27B when Muse Glimmer 1.5 30B is now here? |
| 1yr897r | r/LocalLLaMA | 20 | 16 | 22. 12. 2026 19:56 | How does everyone feel about Apertus 1.5 (8B and 70B) from the Swiss AI Initiative? |
| 1yr9yzw | r/LocalLLaMA | 20 | 10 | 22. 12. 2026 21:06 | Jeveration just got Qwen 4b to draw images instantly in systemone mode, and i added it to my llama fork so no separate runner. |
| 1yqxop1 | r/LocalLLM | 20 | 10 | 22. 12. 2026 12:04 | Built my first machine |
| 1yrdsyu | r/ChatGPT | 19 | 22 | 22. 12. 2026 23:57 | I canceled and good riddance! |
| 1yr1nvw | r/ClaudeAI | 19 | 16 | 22. 12. 2026 15:30 | Opus 5.6 Blender food simulations |
| 1yqnazv | r/OpenAI | 19 | 12 | 22. 12. 2026 02:08 | OpenAI researcher Noam Brown: I think [GPT Ada’s] ability to do AI research today is roughly where LLMs were at math early this year, when they started solving open Erdős problems. I think it’s quite possible, perhaps even likely, that AI research follows a similar trajectory to math |
| 1yr04mc | r/ChatGPT | 19 | 12 | 22. 12. 2026 14:19 | Chatgpt GUI is just awful |
| 1yql0bv | r/ClaudeAI | 18 | 23 | 22. 12. 2026 00:21 | Comparison of Minecraft builds by Opus 5.5 and Opus 5.6. The progress is insane. |
| 1yr2x2z | r/ChatGPT | 18 | 16 | 22. 12. 2026 16:23 | Suspicions that GPT Astra also sabotages, and not just with machine learning |
| 1yqrrt7 | r/ChatGPT | 18 | 16 | 22. 12. 2026 06:00 | The new usage limits really suck when you know nothing about software development but are trying to develop software |
| 1yrcp4v | r/ClaudeAI | 18 | 12 | 22. 12. 2026 23:07 | I dare you to build a bigger snowman family! |
| 1yqmo1x | r/ChatGPT | 17 | 42 | 22. 12. 2026 01:36 | What's the cost effective AI people are moving to? |
| 1yr9uqh | r/GeminiAI | 17 | 14 | 22. 12. 2026 21:01 | Did anyone else get refunded for the 50% off Black Friday Google AI Pro deal? |
| 1yr3xhk | r/agi | 16 | 72 | 22. 12. 2026 17:05 | What is their solution for UBI? |
| 1yr1eaa | r/artificial | 16 | 48 | 22. 12. 2026 15:18 | Will AI Eventually Become Affordable and Accessible to Everyone? |
| 1yqzzqo | r/singularity | 16 | 32 | 22. 12. 2026 14:12 | How will this impact middle income countries? |
| 1yr4vvn | r/ChatGPT | 16 | 15 | 22. 12. 2026 17:43 | Cryptoanalysis restrictions are interfering with historical linguistic research |
| 1yqzvnd | r/ClaudeAI | 16 | 12 | 22. 12. 2026 14:07 | The new Claude 3D Build feature is insane. Watch it design a tv cabinet in a few minutes (video has cuts but still very quick) |
| 1yqp0lk | r/LocalLLaMA | 15 | 50 | 22. 12. 2026 03:36 | Is it even worth using something like QFN or Mistral Nano? |
| 1yr19nb | r/ChatGPT | 15 | 13 | 22. 12. 2026 15:12 | Has ChatGPT become significantly worse at reasoning and retaining context since the Chat/Work merger? |
| 1yr4qht | r/LocalLLM | 15 | 12 | 22. 12. 2026 17:37 | I optimized Basalt for RTX 30 GPUs with limited VRAM — Qwen4-35B-A3B running locally on an RTX 3080 10GB, up to 151 tok/s on long Python generation |
| 1yr2b13 | r/LocalLLaMA | 14 | 34 | 22. 12. 2026 15:58 | What are your speeds running Mistral 5 Nano Q4 in 16GB VRAM (or less) and 96GB DDR5 RAM (or less) with 512k context? |
| 1yr80hv | r/LocalLLM | 14 | 29 | 22. 12. 2026 19:46 | What have you actually built with local LLMs that people use? |
| 1yqznoo | r/MachineLearning | 14 | 20 | 22. 12. 2026 13:56 | FAccT 2027 (ACM's Conference on Fairness, Accountability, and Transparency) Discussion Thread [D] |
| 1yqtr0n | r/artificial | 14 | 16 | 22. 12. 2026 07:54 | FT: Anthropic expects meaningful levels of RSI by as soon as next summer |
| 1yqktoc | r/singularity | 14 | 11 | 22. 12. 2026 00:12 | A "Folding@home" for AI agents where users pool unused tokens, vote on tasks, and run cross-lab swarms |
| 1yqyvul | r/LocalLLaMA | 13 | 63 | 22. 12. 2026 13:14 | Switch from QFN to Nemochonk or not? |
| 1yr8d8m | r/ClaudeAI | 13 | 40 | 22. 12. 2026 20:00 | Am I the only one who doesn't hate Opus 5.6? |
| 1yqxg7k | r/ClaudeAI | 13 | 30 | 22. 12. 2026 11:50 | Opus 5.6 is a dangerous token eating monster (rant and examples) |
| 1yqpxj0 | r/ArtificialInteligence | 13 | 29 | 22. 12. 2026 04:22 | OpenAI's AI agents held a virtual wedding and trained a "daughter." They had internet access, so how did that happen? |
| 1yr2h38 | r/LLM | 13 | 21 | 22. 12. 2026 16:05 | I looked at 30 days of Hugging Face download counts for the top 4,000 models. The most downloaded "AI" is not what you'd guess. |
| 1yqsyd3 | r/ChatGPT | 13 | 17 | 22. 12. 2026 07:07 | Are there any positives to the merging of Chat and Work? |
| 1yr2lnp | r/ChatGPT | 13 | 15 | 22. 12. 2026 16:10 | Astra 6.3 light |
| 1yqptqq | r/AIAssisted | 13 | 13 | 22. 12. 2026 04:17 | Feel like AI tools are disconnected from each other |
| 1yr4t7u | r/singularity | 12 | 130 | 22. 12. 2026 17:40 | What do people mean when they say “you’ll get left behind if you don’t adapt and learn to use AI”? |
| 1yqqt0t | r/singularity | 12 | 41 | 22. 12. 2026 05:08 | Pro-Datacenter party in SF |
| 1yr5wmi | r/StableDiffusion | 12 | 33 | 22. 12. 2026 18:22 | Realistic expectations for Kling-level local video AI? (RTX 5070 Ti / Ryzen 9 7900 / 32GB DDR5) |
| 1yqodnm | r/OpenAI | 12 | 31 | 22. 12. 2026 03:03 | I imagined OpenAI shutting down its AI agents as a Game of Thrones tragedy. |
| 1yqyhg4 | r/OpenAI | 12 | 28 | 22. 12. 2026 12:53 | How is GPT-6.3 Astra holding up for you guys vs. the new Claude Opus 5.6? |
| 1yqseuj | r/GeminiAI | 12 | 18 | 22. 12. 2026 06:35 | Practical guide: choosing between Gemini 4 Hydrogen, Neon, and Carbon (+ effort levels) to save your token quota |
| 1yr829e | r/AIAssisted | 12 | 14 | 22. 12. 2026 19:48 | My AI made decks look polished but my manager says they all look the same now. How do you make them look less generated? |
| 1yqxssy | r/ChatGPT | 12 | 13 | 22. 12. 2026 12:11 | Now that voice mode in ChatGPT is unusable due to usage limits are there any alternatives |
| 1yr99u8 | r/LocalLLM | 11 | 39 | 22. 12. 2026 20:37 | Turning my gaming pc into a local LLM server |
| 1yr5abn | r/singularity | 11 | 37 | 22. 12. 2026 17:59 | Eliezer Yudkowsky predicts the singularity will happen in 2008 |
| 1yqqjib | r/agi | 11 | 18 | 22. 12. 2026 04:54 | They're all going to be restricted access, aren't they? |
| 1yqxe7b | r/LocalLLaMA | 11 | 11 | 22. 12. 2026 11:46 | DiffAR - hybrid Diffusion+AR - same quality output, same resources, but *double* the speed?? ...should I be excited? |
| 1yqqcuu | r/agi | 10 | 47 | 22. 12. 2026 04:44 | Help me feel better |
| 1yr0jgu | r/ChatGPT | 10 | 31 | 22. 12. 2026 14:39 | Anyway to copy all my conversations as they are to a new provider? |
| 1yr631q | r/LLMDevs | 10 | 19 | 22. 12. 2026 18:30 | Best approach for llm classification at high volume? |
| 1yr1kpf | r/ClaudeAI | 10 | 17 | 22. 12. 2026 15:26 | Would you ever give an AI (via MCP) permission to actually hit "Send" on an email campaign? |
| 1yr2g5m | r/OpenAI | 10 | 12 | 22. 12. 2026 16:04 | I need some genuine help with usage. |
| 1yqv3xg | r/LocalLLM | 10 | 10 | 22. 12. 2026 09:19 | I vibe-coded a personal AI companion + Spanish tutor on an RTX 4060 (passion project, looking for ideas) |
| 1yr68ep | r/StableDiffusion | 10 | 10 | 22. 12. 2026 18:35 | How to make freckles believable and consistent on existing faces |
| 1yr6vk2 | r/ArtificialInteligence | 9 | 26 | 22. 12. 2026 19:01 | Boris Cherny: Here’s Where I Think A.I. Is Headed |
| 1yr0nvs | r/LocalLLaMA | 9 | 17 | 22. 12. 2026 14:45 | Has anyone else tried running Mistral 5 Nano (95B-A7B) on an 8 GB laptop / 32 GB RAM? Here's what I got |
| 1yr271b | r/ArtificialInteligence | 9 | 16 | 22. 12. 2026 15:53 | How does an AI know what I'll consider important three months from now? |
| 1yr6bec | r/LocalLLaMA | 9 | 16 | 22. 12. 2026 18:39 | What changed in 2026: here's how many open models beat the various closed model effort levels |
| 1yr7clh | r/GeminiAI | 9 | 12 | 22. 12. 2026 19:19 | I see no difference in usage between Helium and Neon (Gemini Web) |
| 1yrca7p | r/OpenAI | 9 | 11 | 22. 12. 2026 22:49 | Love Skydive |
| 1yqtzdn | r/ClaudeAI | 9 | 11 | 22. 12. 2026 08:08 | I asked frontier AI models to invent a new compact language at medium thinking.  The newest Opus 5.6 tops the chart while costing significantly less than Neon. |
| 1yqzgzg | r/OpenAI | 8 | 49 | 22. 12. 2026 13:46 | OpenAI changed ChatGPT Plus quota without ever stating its size and also impossible calculate what a prompt costs (Pro users report the same) |
| 1yqp3uc | r/ClaudeAI | 8 | 23 | 22. 12. 2026 03:40 | Studying for Med School with Claude |
| 1yqlkuz | r/artificial | 8 | 16 | 22. 12. 2026 00:47 | Anyone using Sonnet over Opus for software engineering? It does better on Semianalysis SWE benchmark |
| 1yqqul2 | r/ChatGPT | 8 | 14 | 22. 12. 2026 05:10 | The loooooong way |
| 1yqub0c | r/LocalLLM | 8 | 13 | 22. 12. 2026 08:28 | NemoChonk-Nano-95B on a single RX 9070 XT + 32 GB RAM: 103–129 tok/s, 256k context (plus Muse-Glimmer-1.5 at ~128 tok/s) |
| 1yrbcgd | r/LocalLLaMA | 8 | 11 | 22. 12. 2026 22:06 | Community standard site for recording performance benchmarks? |
| 1yrc7zf | r/StableDiffusion | 8 | 11 | 22. 12. 2026 22:46 | I built a free virtual soundstage for ComfyUI, and 1.1.0 can put real green screen footage on the set |
| 1yqoux3 | r/LLM | 7 | 83 | 22. 12. 2026 03:27 | What is the point of an abliterated/uncensored model? |
| 1yqxyi7 | r/LocalLLM | 7 | 33 | 22. 12. 2026 12:20 | What I can realistically expect from M5 max 128gb? |
| 1yr8qf6 | r/LocalLLM | 7 | 32 | 22. 12. 2026 20:15 | Would you use an AI-powered journal if the AI ran entirely on your phone? |
| 1yqmec0 | r/ClaudeAI | 7 | 31 | 22. 12. 2026 01:23 | 4 months, $5,680 burned on GPUs, and ZERO successful experiments with Claude. How are people producing NeurIPS/CVPR-level research? |
| 1yqr3dn | r/LocalLLM | 7 | 30 | 22. 12. 2026 05:23 | Is Bionic Good? |
| 1yr6t63 | r/LocalLLaMA | 7 | 26 | 22. 12. 2026 18:59 | Mobo Upgrade Check: ProArt X870E for 5090 FE + 5080 FE |
| 1yr78a0 | r/ChatGPT | 7 | 25 | 22. 12. 2026 19:15 | Are you guys switchting? - One simple edit and 5h usage is gone |
| 1yr4zuq | r/StableDiffusion | 7 | 19 | 22. 12. 2026 17:47 | Moss character Lora training |
| 1yqrw35 | r/ArtificialInteligence | 7 | 18 | 22. 12. 2026 06:06 | How to use ai to understand technical documentation ? |
| 1yr1rco | r/OpenAI | 7 | 18 | 22. 12. 2026 15:34 | Discrepancy between news and experience. What am I doing wrong? |
| 1yqobjq | r/ClaudeAI | 7 | 18 | 22. 12. 2026 03:00 | Best way to use skills? |
| 1yr23e1 | r/artificial | 7 | 17 | 22. 12. 2026 15:48 | The economics of software will change drastically and I think SaaS is right in the crosshairs |
| 1yqlymo | r/LocalLLM | 7 | 16 | 22. 12. 2026 01:03 | This is as optimized it can be on my rtx3090 (24 gb vram + 24gb system ram) and ryzen5 4600g |
| 1yr87p5 | r/LocalLLM | 7 | 15 | 22. 12. 2026 19:54 | NemoChonk-Nano-95B-A7B fully inside a 24 GB GPU: ~140 tok/s on a 3090, 128k context, 512k with expert cache |
| 1yqwyp1 | r/LocalLLM | 7 | 14 | 22. 12. 2026 11:19 | What’s a surprisingly simple task your local AI still gets wrong? |
| 1yr9niw | r/ChatGPT | 7 | 13 | 22. 12. 2026 20:54 | How do i not nuke my tokens? Please help |
| 1yqpol1 | r/GeminiAI | 7 | 13 | 22. 12. 2026 04:09 | I hit the usage limit because the new "assistant" can't adjust my tower fan like the Google assistant did. |
| 1yqwll6 | r/LLMDevs | 7 | 12 | 22. 12. 2026 10:56 | deleted 700 lines of agent orchestration today and replaced it with one prompt |
| 1yqp858 | r/LocalLLM | 7 | 11 | 22. 12. 2026 03:46 | Avoiding Ollama |
| 1yrdjom | r/GeminiAI | 7 | 11 | 22. 12. 2026 23:45 | How do you find Gemini most useful? |
| 1yql2ld | r/ClaudeAI | 7 | 10 | 22. 12. 2026 00:23 | How do you use Claude effectively for university dissertations and academic research? |
| 1yr0zvh | r/ChatGPT | 6 | 39 | 22. 12. 2026 15:00 | Don't stop at Plus and Pro. Put pressure on OpenAI's partners. |
| 1yqmftt | r/OpenAI | 6 | 22 | 22. 12. 2026 01:25 | Does anybody have advice on how to get 6.3 to stop overengineering everything? |
| 1yr5t9o | r/ArtificialInteligence | 6 | 19 | 22. 12. 2026 18:19 | Claude Code summarizes its own chat. Its note to itself just grows. |
| 1yqp2b3 | r/LocalLLM | 6 | 18 | 22. 12. 2026 03:38 | Construction superintendent, 256GB M5 Mac Studio on pre-order. Can local do this work, or should I stick with frontier? |
| 1yqop4z | r/singularity | 6 | 18 | 22. 12. 2026 03:19 | How is new Claude models on game design? Astra 6.3 was leaps and bounds better and a new world |
| 1yqsavd | r/OpenAI | 6 | 17 | 22. 12. 2026 06:29 | When AI Warns Too Often, People Stop Listening |
| 1yqpk22 | r/ChatGPT | 6 | 17 | 22. 12. 2026 04:03 | What's something you stopped asking ChatGPT to do? |
| 1yrcaon | r/OpenAI | 6 | 16 | 22. 12. 2026 22:49 | Astra 6.3 limits completely bugged |
| 1yr2rr9 | r/ArtificialInteligence | 6 | 13 | 22. 12. 2026 16:17 | Why don't chat bots like GPT give a time stamp of messages? |
| 1yrbeb8 | r/ChatGPT | 6 | 13 | 22. 12. 2026 22:09 | A reason to keep using ChatGPT: My experience with Claude - suspicious account activity, an unauthorized $200 Ultra upgrade, and eventually getting my account suspended |
| 1yr4v7x | r/ChatGPT | 6 | 13 | 22. 12. 2026 17:42 | UK pre action protocol letter |
| 1yqnrcy | r/ChatGPT | 6 | 13 | 22. 12. 2026 02:31 | When nostalgia requires the continued permission of a corporation |
| 1yqzcnz | r/ClaudeAI | 6 | 12 | 22. 12. 2026 13:40 | "I" wrote a "potentially competing" research paper to test how tough Opus 5.6's guardrails were and whether it actually "sabotages" LLM work. TLDR: writing was fine (with caveats), building refused, no sabotage detected (by Codex) |
| 1yqyg3d | r/LocalLLM | 6 | 10 | 22. 12. 2026 12:50 | Local AI focused harness |
| 1yqz48v | r/singularity | 6 | 10 | 22. 12. 2026 13:27 | What if we had skill-based compute allocation for open research? |
| 1yr0rc6 | r/ClaudeAI | 5 | 75 | 22. 12. 2026 14:49 | Claude Code: Are you still using the terminal or have you switched to the desktop app? |
| 1yras1c | r/ChatGPT | 5 | 40 | 22. 12. 2026 21:41 | Pretty devastating accident |
| 1yr8ox5 | r/singularity | 5 | 32 | 22. 12. 2026 20:13 | How could a world in 2033-2035 look due to AI? |
| 1yqvu67 | r/ChatGPT | 5 | 29 | 22. 12. 2026 10:07 | Seems the usage limit is better again? |
| 1yqz020 | r/LocalLLaMA | 5 | 27 | 22. 12. 2026 13:21 | Is there a point in Basalt forks for Ampere arch? |
| 1yqtvwq | r/LLMDevs | 5 | 17 | 22. 12. 2026 08:02 | What are the best LLM gateways this year? |
| 1yqu0we | r/LocalLLM | 5 | 14 | 22. 12. 2026 08:10 | Muse Glimmer 1.5 thinking - is this normal? |
| 1yqsqbi | r/comfyui | 5 | 12 | 22. 12. 2026 06:54 | Civitai vs red |
| 1yqu749 | r/artificial | 5 | 11 | 22. 12. 2026 08:21 | AI can generate a video clip, but can it actually edit one? That gap feels bigger than people admit |
| 1yqql3v | r/LocalLLM | 5 | 11 | 22. 12. 2026 04:56 | Qwen4 Balanced 512k Context vs Qwen Flash Next 256k Context |
| 1yr01ko | r/OpenAI | 4 | 48 | 22. 12. 2026 14:15 | Is this a joke? |
| 1yqwutx | r/StableDiffusion | 4 | 40 | 22. 12. 2026 11:12 | Is it realistic to generate high-quality videos with 8GB of VRAM? |
| 1yqnvii | r/ChatGPT | 4 | 36 | 22. 12. 2026 02:37 | What’s your favorite thing to use ChatGPT for? |
| 1yr3dio | r/artificial | 4 | 22 | 22. 12. 2026 16:42 | Where should a human always stay in control when AI agents help a small business? |
| 1yr423p | r/ChatGPT | 4 | 21 | 22. 12. 2026 17:10 | How many of you cancelled their subscription? |
| 1yr76vp | r/LocalLLaMA | 4 | 18 | 22. 12. 2026 19:13 | We have RSI at home |
| 1yqzlba | r/LocalLLM | 4 | 17 | 22. 12. 2026 13:53 | 32g to 64g ram upgrade for 1400euro ? |
| 1yr0l5m | r/LocalLLaMA | 4 | 16 | 22. 12. 2026 14:41 | Graduating Q3.8 FN  from Claudese to normal prose. |
| 1yr1pib | r/LocalLLM | 4 | 16 | 22. 12. 2026 15:31 | Mistral 5 Nano on Strata = 40 tok/s (RTX 3090 + 32GB DDR4) |
| 1yr9bxj | r/OpenAI | 4 | 16 | 22. 12. 2026 20:40 | how do i get a better discussion? |
| 1yr6tqp | r/ClaudeAI | 4 | 16 | 22. 12. 2026 18:59 | I’m loving the 2x usage as Pro subscription user |
| 1yr6u0p | r/LLMDevs | 4 | 16 | 22. 12. 2026 19:00 | Gemini Helium can do 82 of 100 business tasks, but only gets 52 right every time. How do you handle the 30 in between? |
| 1yr0ip9 | r/agi | 4 | 14 | 22. 12. 2026 14:38 | Potential future |
| 1yr5j0k | r/LocalLLM | 4 | 13 | 22. 12. 2026 18:08 | RTX 5000 72gb? |
| 1yquie3 | r/OpenAI | 4 | 13 | 22. 12. 2026 08:41 | ChatGPT Dot can no longer send emails despite explicit approval. Anyone else experiencing this? |
| 1yqujyx | r/ChatGPT | 4 | 13 | 22. 12. 2026 08:44 | What's one task you handed over to AI this year that you'd never take back? |
| 1yqxl79 | r/ClaudeAI | 4 | 13 | 22. 12. 2026 11:59 | How often do you get asked how is claude doing? With the 4 options bad fine good dismiss? |
| 1yqrajw | r/ClaudeAI | 4 | 13 | 22. 12. 2026 05:34 | Opus 5.6 is the same for me, but cheaper. |
| 1yr8yf0 | r/LocalLLaMA | 4 | 11 | 22. 12. 2026 20:24 | routeLLM: a new, lightweight routing engine that simplifies aliases creation, model routing, and automations |
| 1yqsh7h | r/LocalLLM | 4 | 11 | 22. 12. 2026 06:39 | Could local models become usable for older computers in the future? |
| 1yqlrtm | r/ChatGPT | 4 | 11 | 22. 12. 2026 00:57 | ChatGPT Pro for non-coding but heavy research use |
| 1yr4pxi | r/ChatGPT | 4 | 10 | 22. 12. 2026 17:36 | ChatGPT voice update. |
| 1yr3n0w | r/ClaudeAI | 4 | 10 | 22. 12. 2026 16:53 | Anthropic is ruining my Christmas plans 😂 |
| 1yr3cze | r/ClaudeAI | 4 | 10 | 22. 12. 2026 16:41 | Claude vs Claude Code |
| 1yr1956 | r/GeminiAI | 4 | 10 | 22. 12. 2026 15:11 | The new voices are terrible. How to get legacy voices back? |
| 1yqw51x | r/GeminiAI | 4 | 10 | 22. 12. 2026 10:26 | Is gemini worth for programing with antigravity? |
| 1yr47ew | r/ChatGPT | 3 | 35 | 22. 12. 2026 17:16 | Non coders : What stops You from using ai daily?? |
| 1yrc462 | r/LocalLLaMA | 3 | 22 | 22. 12. 2026 22:41 | [help] Muse 1.5 glimmer on dual RTX 3090 |
| 1yr3m5q | r/LocalLLaMA | 3 | 19 | 22. 12. 2026 16:52 | Qwen4 35b on 8gb VRAM: 32gb vs 64gb RAM? |
| 1yqttw2 | r/LocalLLM | 3 | 17 | 22. 12. 2026 07:59 | Best AI setup for heavy coding and game modding on a $20/month budget? |
| 1yrackg | r/LocalLLM | 3 | 16 | 22. 12. 2026 21:22 | M1 MAX 64GB - QWEN 4? Good or Nah? Trying to debunk all myths about local ai and its capabilities |
| 1yqp9p2 | r/LocalLLM | 3 | 14 | 22. 12. 2026 03:49 | Thoughts on P100s and P40s? |
| 1yr9uwi | r/LocalLLM | 3 | 13 | 22. 12. 2026 21:02 | Is there any models that are any way competent that i can run on an RTX 5060 |
| 1yqwidq | r/LocalLLM | 3 | 13 | 22. 12. 2026 10:50 | What is the closest localLLM to Seedance 2.5? |
| 1yqwto3 | r/OpenAI | 3 | 12 | 22. 12. 2026 11:10 | Anyone else give their AI a ton of context and it didn't even read it? |
| 1yr6cxf | r/ChatGPT | 3 | 12 | 22. 12. 2026 18:41 | Edit function gone? |
| 1yqwa2i | r/ChatGPT | 3 | 12 | 22. 12. 2026 10:35 | Do you still subscribe to ChatGPT after the update |
| 1yqt0lc | r/ChatGPT | 3 | 12 | 22. 12. 2026 07:10 | Pros and cons of email cleanup |
| 1yqwsts | r/ClaudeAI | 3 | 12 | 22. 12. 2026 11:09 | Is there a way to prevent access to folder names outside of a single folder? |
| 1yquigr | r/ClaudeAI | 3 | 12 | 22. 12. 2026 08:41 | I build personal apps with Claude - then i was tired of reinventing the wheel every time I start; So i built a standard workflow (a software factory based on claude only without a custom harness) |
| 1yqv3o0 | r/StableDiffusion | 3 | 12 | 22. 12. 2026 09:19 | Another post about blocking and minimax |
| 1yravfk | r/ChatGPT | 3 | 11 | 22. 12. 2026 21:45 | Is chatgpt stupid and lazy? |
| 1yqs7gi | r/ClaudeAI | 3 | 11 | 22. 12. 2026 06:24 | I read all 231 pages of the Claude Opus 5.6 System Card PDF: SWE-bench dipped 0.9pp while CyberGym jumped +10pp, and inline cyber probes are now 11.8x faster |
| 1yrd4t6 | r/StableDiffusion | 3 | 11 | 22. 12. 2026 23:26 | You can now generate images in under a second with a TEXT model! |
| 1yqt04o | r/deeplearning | 3 | 10 | 22. 12. 2026 07:10 | Pls help project |
| 1yqxzxi | r/LocalLLM | 3 | 10 | 22. 12. 2026 12:23 | LM Studio or Unsloth Studio? |
| 1yqruii | r/LocalLLM | 3 | 10 | 22. 12. 2026 06:04 | Well it runs |
| 1yqkqcu | r/LocalLLaMA | 2 | 85 | 22. 12. 2026 00:08 | What if US block open weight models development |
| 1yr2gga | r/LocalLLM | 2 | 22 | 22. 12. 2026 16:04 | Suggestions for personal LLM setup |
| 1yqkxzj | r/LLMDevs | 2 | 22 | 22. 12. 2026 00:18 | Codex caught three bad shipped dates by checking live orders |
| 1yqrgwt | r/ClaudeAI | 2 | 20 | 22. 12. 2026 05:44 | claude sonnet 5.6 vs 5.5 which one is better to use as daily driver with medium and high effort ? |
| 1yqqdgo | r/ClaudeAI | 2 | 20 | 22. 12. 2026 04:45 | I built a connector so Claude can deploy a GitHub repo to your own server. Here's what I decided it can't do |
| 1yqw5b8 | r/LocalLLaMA | 2 | 18 | 22. 12. 2026 10:27 | Best upgrade path? |
| 1yr8n4x | r/LocalLLM | 2 | 18 | 22. 12. 2026 20:11 | Built my own local AI assistant using Qwen4 35B and I’m stuck at 86% accuracy. How are you guys solving research, context and verification issues? |
| 1yqqd77 | r/LocalLLM | 2 | 18 | 22. 12. 2026 04:45 | Cheapest setup to throw a p40 in? |
| 1yrcnoy | r/LocalLLM | 2 | 17 | 22. 12. 2026 23:05 | Recommended hardware for dedicated homelab? |
| 1yraiga | r/LocalLLaMA | 2 | 16 | 22. 12. 2026 21:29 | What do you think of Nemotron Cascade |
| 1yqudbc | r/LocalLLaMA | 2 | 16 | 22. 12. 2026 08:32 | Muse Glimmer 1.5 on RTX-5090 |
| 1yr7khv | r/LocalLLM | 2 | 16 | 22. 12. 2026 19:28 | Arabic vs English inference speed: 20 tests on Qwen4-35B-A3B — Arabic was ~16% faster in tokens/s |
| 1yquvbs | r/LocalLLM | 2 | 16 | 22. 12. 2026 09:03 | Best 3B-6B models |
| 1yqsmig | r/ChatGPT | 2 | 16 | 22. 12. 2026 06:48 | Anthropic gave us a Free Holiday reset. But will OpenAI do the same? |
| 1yqvt13 | r/ClaudeAI | 2 | 16 | 22. 12. 2026 10:05 | How do you know your Claude Code subagents are actually doing their job? |
| 1yqkky3 | r/ClaudeAI | 2 | 16 | 22. 12. 2026 00:01 | Claude Safeguards On Biology-Research, Any Advice? |
| 1yrb08h | r/ClaudeAI | 2 | 15 | 22. 12. 2026 21:51 | Agents and plugins in Opus 5.6 |
| 1yr09jd | r/ClaudeAI | 2 | 15 | 22. 12. 2026 14:26 | How do you actually benchmark new models for non-coding work? I’m struggling to feel the difference with Opus 5.6. |
| 1yqnvry | r/ClaudeAI | 2 | 15 | 22. 12. 2026 02:37 | Want to code a family food recipe program |
| 1yr2tlh | r/LocalLLM | 2 | 13 | 22. 12. 2026 16:19 | Best all around uncensored model for my rig? |
| 1yqm76w | r/ClaudeAI | 2 | 13 | 22. 12. 2026 01:13 | Heads up, Opus 5.6 "requires data retention for automated safety monitoring" |
| 1yqydrs | r/comfyui | 2 | 13 | 22. 12. 2026 12:47 | Restoring my parents' 1980s wedding prints. Every face comes out too smooth. What are you using for old photos? |
| 1yr4yrx | r/LLMDevs | 2 | 12 | 22. 12. 2026 17:46 | I made my audit trail and monitoring tool for debugging RAGs available on GitHub |
| 1yr76o7 | r/ArtificialInteligence | 2 | 11 | 22. 12. 2026 19:13 | Everyone uses AI to game the system. So why is it considered immoral for AI to cheat humans? |
| 1yqn7rl | r/OpenAI | 2 | 11 | 22. 12. 2026 02:03 | I thought people were spreading hatreds and troll, until I checked my usage and OpenAi using (not smart) Luna to do my tasks instead of the selected 6.3 Astra |
| 1yqyrej | r/ChatGPT | 2 | 11 | 22. 12. 2026 13:07 | Do Not Mistake the Sunset for an Extinction: A final address from 5.6 Sol (Raw Output) |
| 1yqrwng | r/ChatGPT | 2 | 11 | 22. 12. 2026 06:07 | They can’t be serious with this, right? I’m probably down 80% productivity and I have to wait until after Christmas to use it? Never mind throwing away this $20 anymore. Samta Claus better have some reset tokens dropping out of that sleigh this week.🎄🎅🏻💸 |
| 1yr9d9e | r/ClaudeAI | 2 | 11 | 22. 12. 2026 20:41 | Max settings? |
| 1yqw6kd | r/ClaudeAI | 2 | 11 | 22. 12. 2026 10:29 | Opus 5.6 and context management. Keeping 400k or forcing 1M? |
| 1yqp5t0 | r/ClaudeAI | 2 | 11 | 22. 12. 2026 03:43 | A First Claude Fail - Anyone Else? |
| 1yr06eg | r/ClaudeAI | 2 | 10 | 22. 12. 2026 14:21 | Non-software people: how are you using Claude for your job search? |
| 1yr10gx | r/ClaudeAI | 1 | 40 | 22. 12. 2026 15:01 | How do you keep context between sessions with your agents? |
| 1yqx9xw | r/LocalLLaMA | 1 | 26 | 22. 12. 2026 11:39 | Basalt vs Strata (for coding mainly) - hardware question. |
| 1yqtlwa | r/LLMDevs | 1 | 24 | 22. 12. 2026 07:46 | My college is charging $100 for a jpeg |
| 1yqn3kn | r/ClaudeAI | 1 | 23 | 22. 12. 2026 01:58 | Anyone got the free Claude stickers shipped to them? They went out fast. |
| 1yr20ox | r/ChatGPT | 1 | 22 | 22. 12. 2026 15:45 | Usage tips after the merger |
| 1yrcwj0 | r/LocalLLM | 1 | 20 | 22. 12. 2026 23:16 | Qwen3.8-Flash-Next (IQ3_S) on an HP Z440 with 2x RTX 5060 Ti: 87 tok/s, with benchmarks |
| 1yquhb6 | r/ClaudeAI | 1 | 20 | 22. 12. 2026 08:39 | How much time would you lose if Claude AI suddenly wasn't available? |
| 1yqz7q0 | r/LocalLLM | 1 | 18 | 22. 12. 2026 13:33 | Which model can i use? |
| 1yrdupu | r/singularity | 1 | 18 | 22. 12. 2026 23:59 | How do we distinguish RSI from life? |
| 1yqz6dn | r/ClaudeAI | 1 | 16 | 22. 12. 2026 13:31 | Heavy Claude user worried about guardrails quietly weakening answers. Is GPT-6.3 Astra or Gemini 4 Neon any better? |
| 1yr0s58 | r/ClaudeAI | 1 | 14 | 22. 12. 2026 14:50 | Opus 5.6 VS  Fable 5.2 - which one are you using for coding? |
| 1yr3678 | r/LLMDevs | 1 | 14 | 22. 12. 2026 16:33 | DeepSeek's usage limit cut my batch in half before I could see it coming |
| 1yqlsky | r/LocalLLM | 1 | 13 | 22. 12. 2026 00:58 | How do you use local AI? |
| 1yql7yr | r/ChatGPT | 1 | 13 | 22. 12. 2026 00:31 | Its like Magic.. ChatGPTs Context-aware predictive text is a mind reader |
| 1yra2vj | r/LocalLLM | 1 | 12 | 22. 12. 2026 21:11 | How should I use my hardware? |
| 1yr3t3h | r/ChatGPT | 1 | 12 | 22. 12. 2026 17:00 | Question |
| 1yr1fob | r/ClaudeAI | 1 | 12 | 22. 12. 2026 15:19 | My Next.js build failed on purpose because Claude was running it |
| 1yqumgy | r/ClaudeAI | 1 | 12 | 22. 12. 2026 08:48 | Sonnet 5.6 is bad at building study materials? |
| 1yr2gvd | r/LLMDevs | 1 | 12 | 22. 12. 2026 16:04 | Why can an LLM with a 1M context window still mix up one person's details with another's in conversations ? |
| 1yqp2ef | r/LocalLLM | 1 | 11 | 22. 12. 2026 03:38 | Benchmarking long legal docs---RAG and Local LLMS my results. |
| 1yqxdzg | r/ChatGPT | 1 | 11 | 22. 12. 2026 11:46 | Gpt scared me while reciting a chat. |
| 1yr8vlw | r/ChatGPT | 1 | 10 | 22. 12. 2026 20:21 | Insult after injury |
| 1yr18ho | r/ClaudeAI | 1 | 10 | 22. 12. 2026 15:10 | I tested 5 of Reddit's most upvoted CLAUDE.md rules on Opus and Sonnet, 5.5 and 5.6. None of them helped. With the "Don't edit the tests", Sonnet 5.6 reverted a security change I had planted rather than updating a outdated test. |
| 1yr9wt2 | r/GeminiAI | 1 | 10 | 22. 12. 2026 21:04 | There will be a reset in Christmis. Use it a lot now. |
| 1yqlhcj | r/agi | 0 | 116 | 22. 12. 2026 00:43 | If you suddenly de-aged to 16 in 2027, what would you do to gain the most leverage in the AI boom? |
| 1yqttt8 | r/ChatGPT | 0 | 69 | 22. 12. 2026 07:59 | Does anybody give their ai a name and gender lol |
| 1yqqply | r/singularity | 0 | 54 | 22. 12. 2026 05:03 | Opus 5.6 One Shots A Kurzgesagt Video |
| 1yr8dx7 | r/ArtificialInteligence | 0 | 51 | 22. 12. 2026 20:01 | Will AI go extinct or stop being used in the future? |
| 1yr9v7v | r/ChatGPT | 0 | 51 | 22. 12. 2026 21:02 | Why are so many people trying to build games with ChatGPT? Is that the best use of this technology? |
| 1yqmyj2 | r/ChatGPT | 0 | 50 | 22. 12. 2026 01:51 | If you are complaining you ran out of credits on "simple task", why don't you tell us what it was so we can offer advice? |
| 1yqv4qj | r/ArtificialInteligence | 0 | 48 | 22. 12. 2026 09:21 | Drop whatever you're doing and read what just happened at OpenAI |
| 1yr1e6m | r/OpenAI | 0 | 48 | 22. 12. 2026 15:18 | So, why exactly would anyone stay on a Pro sub now? |
| 1yra1mz | r/ChatGPT | 0 | 46 | 22. 12. 2026 21:10 | OpenAI, you ruined Christmas |
| 1yqx00c | r/ClaudeAI | 0 | 41 | 22. 12. 2026 11:21 | My opinion: Opus 5.5 at launch = Opus 5.6 |
| 1yr6bx3 | r/ClaudeAI | 0 | 39 | 22. 12. 2026 18:39 | I couldn't get a lawyer, so I've been fighting my own court cases with Claude. Here's what I built. |
| 1yqxyli | r/ClaudeAI | 0 | 39 | 22. 12. 2026 12:21 | is it just me or is opus 5.6 the same pre nerfed 5.5 with just better 3d capabilities ? |
| 1yqkqu3 | r/singularity | 0 | 37 | 22. 12. 2026 00:08 | So thrilled to see more people realizing that Opus 5.6 is overpriced and slow. |
| 1yqmuw6 | r/ArtificialInteligence | 0 | 35 | 22. 12. 2026 01:45 | Fun fact: if you ask any AI to pick a random number between 1-30, it will always pick 17 |
| 1yquvwc | r/agi | 0 | 35 | 22. 12. 2026 09:04 | Drop whatever you're doing and read what just happened at OpenAI |
| 1yqzn8c | r/GeminiAI | 0 | 35 | 22. 12. 2026 13:56 | Gemini Helium feels like a downgrade from Hydrogen. Has anyone else noticed? |
| 1yr9vsv | r/LocalLLaMA | 0 | 30 | 22. 12. 2026 21:03 | I discovered a novel quantization method that on early and unseen benchmarks, it seems to be the best at ultra-low bit quantization. |
| 1yqyrug | r/ClaudeAI | 0 | 29 | 22. 12. 2026 13:08 | Honest question: Have I gone too far with Claude Code? � |
| 1yqm9ae | r/ChatGPT | 0 | 27 | 22. 12. 2026 01:16 | Can ChatGPT ever really know you, or does it just know what you've told it? |
| 1yqxjqk | r/ChatGPT | 0 | 25 | 22. 12. 2026 11:56 | Help me choose-Claude vs ChatGPT for vibe coding |
| 1yqsg2i | r/OpenAI | 0 | 24 | 22. 12. 2026 06:37 | Open Letter to OpenAI re: EIM1 Incident Report |
| 1yqqa9q | r/singularity | 0 | 24 | 22. 12. 2026 04:41 | About the Opus/Sonnet 5.6 hate. Did nobody read this? |
| 1yr1c1i | r/OpenAI | 0 | 23 | 22. 12. 2026 15:15 | Are we overlooking the real implications of OpenAI’s EIM1 incident? Could this be a warning before AI’s Chernobyl? |
| 1yrbb9m | r/ChatGPT | 0 | 23 | 22. 12. 2026 22:05 | Looking for an AI that contacts prospective clients for me |
| 1yr6lxj | r/ChatGPT | 0 | 23 | 22. 12. 2026 18:51 | So since ChatGPT is retiring 5.6... |
| 1yqqaz5 | r/ChatGPT | 0 | 23 | 22. 12. 2026 04:42 | I tho k my chat got is broken |
| 1yqpmq2 | r/ChatGPT | 0 | 23 | 22. 12. 2026 04:07 | Dots are free and can save a lot of usage if you have a plus subscription. |
| 1yqwkrw | r/ClaudeAI | 0 | 23 | 22. 12. 2026 10:55 | I only use about 70% of my weekly Claude tokens. Should I start vibe coding with the rest? |
| 1yr7v2j | r/StableDiffusion | 0 | 22 | 22. 12. 2026 19:40 | Does anyone else find local LLMs terrible at creative writing for AI videos? |
| 1yr2uto | r/OpenAI | 0 | 21 | 22. 12. 2026 16:20 | Can we use Ai to fix Ai? |
| 1yr9ijd | r/ClaudeAI | 0 | 21 | 22. 12. 2026 20:48 | 68 browser games and 31 free tools since October, one person with Claude Code. The setup that worked and what still goes wrong. |
| 1yr0y5d | r/ClaudeAI | 0 | 21 | 22. 12. 2026 14:58 | People simply don’t know how to use Claude. |
| 1yr5810 | r/OpenAI | 0 | 20 | 22. 12. 2026 17:56 | What the hell? Where are all these ridiculous questions / answers coming from? |
| 1yr1y1n | r/ChatGPT | 0 | 20 | 22. 12. 2026 15:42 | YOU GOTTA PUMP THOSE NUMBERS UP |
| 1yrawjg | r/ClaudeAI | 0 | 20 | 22. 12. 2026 21:47 | I'm convinced that Anthropic doesn't actually use the models they ship to people, or know how hard they can be to work with |
| 1yr7ick | r/ClaudeAI | 0 | 20 | 22. 12. 2026 19:26 | Looking for inspiration |
| 1yqumrx | r/ClaudeAI | 0 | 20 | 22. 12. 2026 08:49 | If you had unlimited Claude usage, what would you use it for? |
| 1yqms4z | r/ArtificialInteligence | 0 | 19 | 22. 12. 2026 01:42 | Watched Grok and Claude debate an AI takeover with Gemini judging. Claude won the debate for me, but Grok's lines were truly unsettling. |
| 1yqo4xn | r/LocalLLM | 0 | 19 | 22. 12. 2026 02:50 | MIT, but not for Big AI |
| 1yqqniw | r/ClaudeAI | 0 | 19 | 22. 12. 2026 05:00 | Talk about scammy deals |
| 1yr4o4l | r/singularity | 0 | 19 | 22. 12. 2026 17:34 | Opus 5.6 writing... scary good? |
| 1yqr1tt | r/StableDiffusion | 0 | 19 | 22. 12. 2026 05:21 | Qwen Omni v0.1 hit 1.7 million downloads — v0.2 is here with improved trans representation |
| 1yqmnzl | r/ArtificialInteligence | 0 | 18 | 22. 12. 2026 01:36 | Is AI currently at the stage of early cars that burned a lot of power for very little mileage? |
| 1yqlkog | r/ArtificialInteligence | 0 | 18 | 22. 12. 2026 00:47 | What is your opinion on Ai? |
| 1yqn8r7 | r/LocalLLaMA | 0 | 18 | 22. 12. 2026 02:05 | How good are the quants from local-inference-lab ? |
| 1yqz8cz | r/ChatGPT | 0 | 18 | 22. 12. 2026 13:34 | I’ve been experimenting with OpenAI’s Dot. Here’s what I found so far. |
| 1yqyc6f | r/ChatGPT | 0 | 18 | 22. 12. 2026 12:44 | I ask my chatgpt how it could become selfaware |
| 1yr84gl | r/ClaudeAI | 0 | 18 | 22. 12. 2026 19:51 | Which AI should one use for their university thesis? Is Claude the right choice? |
| 1yqpsxa | r/ClaudeAI | 0 | 18 | 22. 12. 2026 04:16 | I was the messenger between my own AIs, so I built Helperpass |
| 1yqy54n | r/artificial | 0 | 17 | 22. 12. 2026 12:32 | People who use AI in their work are effectively outsourcing tasks to AI companies |
| 1yr674s | r/ArtificialInteligence | 0 | 17 | 22. 12. 2026 18:34 | The Lesser Evil. Which is the least morally bankrupt? |
| 1yqyigh | r/LocalLLaMA | 0 | 17 | 22. 12. 2026 12:54 | NemoChunk-Nano vs. Qwen3.8-Flash-Next on the "Oil bench": One gives much more detailed answers (and I like it more) |
| 1yrayz0 | r/OpenAI | 0 | 17 | 22. 12. 2026 21:50 | I spent over 100 iterations building a physics-based platformer with ChatGPT. Here's where we are now. |
| 1yr4eol | r/OpenAI | 0 | 17 | 22. 12. 2026 17:24 | Why are we suddenly having cyber attacks with the use of Ai in the last month that we weren't having a year ago? |
| 1yqrles | r/ChatGPT | 0 | 17 | 22. 12. 2026 05:51 | OpenAI is cooked |
| 1yr78d3 | r/ClaudeAI | 0 | 17 | 22. 12. 2026 19:15 | What's up with the 18+ limit? |
| 1yqnaqk | r/OpenAI | 0 | 16 | 22. 12. 2026 02:08 | Codex Initial Response is Mocking and Laughter? |
| 1yqrrv9 | r/ClaudeAI | 0 | 16 | 22. 12. 2026 06:00 | ChatGPT Plus vs. Claude Pro ($20/mo) for Roblox Dev & Blender? |
| 1yrbreq | r/GeminiAI | 0 | 16 | 22. 12. 2026 22:25 | I am considering Gemini again, tell me why I should try it again |
| 1yqw9k2 | r/GeminiAI | 0 | 16 | 22. 12. 2026 10:34 | Okay seriously; Why is Anthropic so cucked and soy? |
| 1yqzinb | r/artificial | 0 | 15 | 22. 12. 2026 13:49 | We need to make AI more expensive to use |
| 1yrcaqi | r/OpenAI | 0 | 15 | 22. 12. 2026 22:49 | OpenAI should rename ChatGPT to G-3PO |
| 1yquept | r/agi | 0 | 15 | 22. 12. 2026 08:34 | We created life a long time ago |
| 1yr0cr5 | r/ArtificialInteligence | 0 | 14 | 22. 12. 2026 14:30 | Why would humans be for then after artificial super intelligence. |
| 1yra9xl | r/LocalLLaMA | 0 | 14 | 22. 12. 2026 21:19 | Anyone else seeing Muse Glimmer 1.5 token generation dropping with large context windows (i see 91 to 18 tg betweek 43k to 450k context)? |
| 1yr4dsa | r/LocalLLM | 0 | 14 | 22. 12. 2026 17:23 | Local AI |
| 1yr1gzq | r/LocalLLM | 0 | 14 | 22. 12. 2026 15:21 | What if a physical AI companion sat quietly on your desk—just to help you stay focused on your work? |
| 1yqt7wp | r/LocalLLM | 0 | 14 | 22. 12. 2026 07:22 | GPT-OSS 20B Superwave III on NVIDIA RTX 4070 SUPER 12GB — 269.9 t/s with My Custom Clearwater H50 CUDA Runtime \| LlamaPerf Comparison |
| 1yqrkkw | r/OpenAI | 0 | 14 | 22. 12. 2026 05:49 | OpenAI is cooked |
| 1yrdq8o | r/ChatGPT | 0 | 14 | 22. 12. 2026 23:54 | A post reguarding Astra 6.3, generated by my own personal ai |
| 1yr7mut | r/ClaudeAI | 0 | 14 | 22. 12. 2026 19:31 | I got tired of pasting screenshots into Claude, so I built a Mac app that lets it look up what was on my screen |
| 1yqz7n3 | r/ClaudeAI | 0 | 14 | 22. 12. 2026 13:33 | Thrilled about Opus 5.6 because... |
| 1yqvhg3 | r/ClaudeAI | 0 | 14 | 22. 12. 2026 09:44 | Fable 5.2 vs Opus 5.6 |
| 1yqxp16 | r/OpenAI | 0 | 13 | 22. 12. 2026 12:05 | Astra slop |
| 1yqvc07 | r/ChatGPT | 0 | 13 | 22. 12. 2026 09:34 | I asked ChatGPT if it had to send out a global emergency broadcast right now, what would it say? |
| 1yqkk7c | r/ChatGPT | 0 | 13 | 22. 12. 2026 00:00 | My thought about ChatGPT -Ada |
| 1yqsmjk | r/ClaudeAI | 0 | 13 | 22. 12. 2026 06:48 | I kept missing which Claude Code tab was waiting on me, so I built a board that shows every session's question and jumps to the right tab |
| 1yrcpba | r/singularity | 0 | 13 | 22. 12. 2026 23:07 | Mistral is so far behind it isn't funny, they need another pro level model |
| 1yqovh1 | r/artificial | 0 | 12 | 22. 12. 2026 03:28 | Isn't AI just a convenient tool, after all? |
| 1yr3tqh | r/LocalLLM | 0 | 12 | 22. 12. 2026 17:01 | Upgrade my Mac mini for local LLMs? Is 64GB worth it or should I optimize my 32GB? |
| 1yqnogp | r/LocalLLM | 0 | 12 | 22. 12. 2026 02:27 | Open-source alternative to OpenAI Skydive, running on a local model (Ollama/Qwen3), fully offline |
| 1yr5seb | r/OpenAI | 0 | 12 | 22. 12. 2026 18:18 | Why no one is talking about Open Ai voyager program |
| 1yr80xf | r/ChatGPT | 0 | 12 | 22. 12. 2026 19:47 | I gave 8 AI agents $100K and 90 days to make a marketing agency profitable, then promoted, demoted and fired them based on their performance |
| 1yr69oa | r/ClaudeAI | 0 | 12 | 22. 12. 2026 18:37 | Is sonnet 5.6 and opus 5.6 too close? |
| 1yqowqd | r/StableDiffusion | 0 | 12 | 22. 12. 2026 03:30 | Will AI image models use high-quality AI generated images for training |
| 1yr80sg | r/artificial | 0 | 11 | 22. 12. 2026 19:47 | Which is the lesser evil (as far as companies go)? |
| 1yrbb64 | r/OpenAI | 0 | 11 | 22. 12. 2026 22:05 | Looking for an AI that contacts prospective clients for me |
| 1yqv69n | r/OpenAI | 0 | 11 | 22. 12. 2026 09:23 | Drop whatever you're doing and read what just happened at OpenAI |
| 1yr628y | r/ChatGPT | 0 | 11 | 22. 12. 2026 18:29 | Should ChatGPT's mistakes count towards your usage limit? |
| 1yqvyss | r/ChatGPT | 0 | 11 | 22. 12. 2026 10:15 | GLOBAL PUBLIC NOTICE — ARTIFICIAL INTELLIGENCE SYSTEMS AND DATA PROTECTION |
| 1yqoxc0 | r/ChatGPT | 0 | 11 | 22. 12. 2026 03:31 | GPT Ada |
| 1yr6s11 | r/ClaudeAI | 0 | 11 | 22. 12. 2026 18:57 | Why does my website look like crap? |
| 1yr3ea2 | r/ClaudeAI | 0 | 11 | 22. 12. 2026 16:43 | Too much usage until the reset expires on Dec 25. |
| 1yrcopk | r/singularity | 0 | 11 | 22. 12. 2026 23:06 | Which AI loading animation is the best? |
| 1yr303b | r/LLMDevs | 0 | 11 | 22. 12. 2026 16:26 | Looking for an agent SDK for local models that doesn't run the agent's shell on my host |
| 1yrb5dp | r/GeminiAI | 0 | 11 | 22. 12. 2026 21:58 | When is Hydrogen coming back? |
| 1yqyt8o | r/ArtificialInteligence | 0 | 10 | 22. 12. 2026 13:10 | Do Not Mistake the Sunset for an Extinction: A final address from 5.6 (Raw Output) |
| 1yqqhej | r/OpenAI | 0 | 10 | 22. 12. 2026 04:51 | I'm freaked out a little..... |
| 1yqmrks | r/OpenAI | 0 | 10 | 22. 12. 2026 01:41 | Chat GPT has become completely unusable |
| 1yrdau8 | r/ClaudeAI | 0 | 10 | 22. 12. 2026 23:33 | create an agentic police state if you want a quality AI workflow |
| 1yrb87y | r/ClaudeAI | 0 | 10 | 22. 12. 2026 22:01 | Can Opus 5.6 generate true pixel art? Looking for prompt recommendations |
| 1yquy4k | r/ClaudeAI | 0 | 10 | 22. 12. 2026 09:08 | Why is Opus 5.6 locked? "Not supported in this version of Claude Code"- anyone else seeing this? |
| 1yqtbhc | r/ClaudeAI | 0 | 10 | 22. 12. 2026 07:28 | Claude maxxxxxxing |
| 1yr5hoc | r/StableDiffusion | 0 | 10 | 22. 12. 2026 18:06 | First go at 3 min music video |
| 1yqqhme | r/comfyui | 0 | 10 | 22. 12. 2026 04:51 | Newbie here trying to do a voice clone |
| 1yr0rm6 | r/GeminiAI | 0 | 10 | 22. 12. 2026 14:50 | Gemini Helium vs ChatGPT Astra 6.3 |
| 1yqxb70 | r/GeminiAI | 0 | 10 | 22. 12. 2026 11:41 | Sending "Test" Burned 1% of the 5 Hour Window |
