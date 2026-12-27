# AI novinky z Redditu – 26. 12. 2026

## Metodika

Data pocházejí z přímého sběru Redditu přes web (`scripts/rd-collect-web.py`) pro den 26. 12. 2026 (Europe/Prague). Sběr našel 40 kandidátních postů v `candidates.json`; příloha obsahuje všech 434 postů s alespoň 10 komentáři a `dataset.json` 1017 postů v daném okně. Skóre a počty komentářů byly načteny živě při sběru.

Při plánování bylo 8 kandidátů vyřazeno, protože jejich URL, událost nebo produkt se už objevil v `logs/recent-2026-12-26-rd.md` (šlo například o další diskuse k dvojnásobným kvótám Claude, OpenAI limitům, opakovaný odkaz na „Anthropic je tenká lidská vrstva nad AI byrokracií“, obavy o zarovnání Opus 5.6, MiniMax-H3 a guardraily). Dalších 7 kandidátů nebylo vybráno jako nižší priorita, memy nebo nezařazené obecné diskuse. Do článků bylo vybráno 25 témat; žádná dvě vybraná témata nebyla duplicitní, proto tabulka `dalsi_ids` zůstala prázdná.

Co chybělo: některé externí články v balíčcích se nepodařilo načíst celé (paywall nebo HTTP 403) a obrázky ani videa nebyla přepsaná do textu – pisatelé vycházeli z titulků, vlastních textů, dostupných částí článků a komentářů. V příloze jsou schválně původní anglické titulky; české překlady jsou jen v tabulce článků.

## Články

| # | Titulek | Subreddit | Skóre | Komentáře | ID |
|---:|---|---|---:|---:|---|
| 1 | [Ta úroveň se fakt zblázňuje](1yu3lhf_ai-video-dragon-ball-z.md) | r/ChatGPT | 3293 | 714 | `1yu3lhf` |
| 2 | [Postavil jsem malého Clawda, který předvádí, co zrovna dělá Claude Code](1yu79oo_mini-clawd-pro-claude-code.md) | r/ClaudeAI | 2581 | 87 | `1yu79oo` |
| 3 | [Znovu jsem vytvořil svou vlastní kočku ve 3D v Blenderu s Opus 5.6 a teď prozkoumávám švédský podzimní les a lovím veverku](1ytzrlp_kocka-v-blenderu-opus-5-6.md) | r/ClaudeAI | 1253 | 153 | `1ytzrlp` |
| 4 | [Souhlasíte s tímto názorem?](1yu2z71_kdo-nenavidi-ai-diskuse.md) | r/singularity | 841 | 1659 | `1yu2z71` |
| 5 | [Profesor managementu z Yale: Americké firmy musí chránit „open-weight“ AI před regulačním podmaněním](1yu0znl_open-weight-ai-regulatory-capture.md) | r/LocalLLM | 829 | 43 | `1yu0znl` |
| 6 | [Skok z Opus 5.5 na 5.6 v Blenderu je neuvěřitelný](1ytxjfz_opus-5-5-vs-5-6-blender.md) | r/ClaudeAI | 813 | 47 | `1ytxjfz` |
| 7 | [Všechno, co teď uvidíte, je skutečná hratelná hra, ne render. Vytvořeno za jeden týden s Opus 5.6 a Astra 6.3](1yu9v56_fps-hra-opus-5-6-astra-6-3.md) | r/singularity | 778 | 788 | `1yu9v56` |
| 8 | [Vím, že je to maličkost, ale dnes mi 6.3 Astra vytvořila novou appku na ovladač televize a já ji miluju!](1yttf2v_ovladac-tv-astra-6-3.md) | r/OpenAI | 566 | 83 | `1yttf2v` |
| 9 | [Kurva jsem nahradil sám sebe](1yu5nco_architekt-nahradil-sebe-ai.md) | r/singularity | 561 | 200 | `1yu5nco` |
| 10 | [Můj AI benchmark: požádejte o nemožné na Super Nintendo. Tohle Opus 5.6 vrátil.](1ytylr8_snes-demo-opus-5-6.md) | r/ClaudeAI | 533 | 50 | `1ytylr8` |
| 11 | [MINISFORUM naznačuje jedno-slotový AI 6000 akcelerátor s 96GB paměti](1ytwvlx_minisforum-ai-6000-96gb.md) | r/LocalLLaMA | 511 | 120 | `1ytwvlx` |
| 12 | [Trestní oznámení podáno proti OpenAI v Německu kvůli podezření z podvodu (možný úmysl) – předčasné týdenní vynulování limitu použití](1ytndws_trestni-oznameni-openai-nemecko.md) | r/ChatGPT | 484 | 557 | `1ytndws` |
| 13 | [Vytvořil jsem Patinu – bezplatnou open-source sadu nástrojů, která vrací umělci kontrolu nad texturami a sítěmi od LLM. Žádný diffusion.](1ytqi81_patina-proceduralni-textury.md) | r/ClaudeAI | 469 | 20 | `1ytqi81` |
| 14 | [Přemýšleli jste někdy, proč videa vygenerovaná Claudem vypadají mnohem hůř než ta na X? Provedl jsem experiment.](1ytutf3_claude-podvadi-vykon-gpu.md) | r/ClaudeAI | 424 | 55 | `1ytutf3` |
| 15 | [S Claudem jsme našli heslo, které pošle NES Metroid rovnou do závěrečných titulků](1yttrvu_metroid-nes-ace-password.md) | r/singularity | 388 | 119 | `1yttrvu` |
| 16 | [[aktualizace po roce] Dal jsem několika AI peníze, aby obchodovaly na burze](1ytxn7b_ai-trading-arena-rok.md) | r/ChatGPT | 347 | 93 | `1ytxn7b` |
| 17 | [Steppe 2.1: rekurzivní zvětšování obrázků bez kumulace chyb, sebekorekce, obnova drobných artefaktů AI](1yu94fq_steppe-2-1-upscaler.md) | r/StableDiffusion | 320 | 30 | `1yu94fq` |
| 18 | [Claude tohle fakt umíchal. iPhone jako TV herní motion ovladač](1ytxgcr_pebble-sports-telefony.md) | r/singularity | 316 | 68 | `1ytxgcr` |
| 19 | [Astra 6.3 se používá ke skenování výzkumu na podvody a chyby. Základní kámen v nedávném výzkumu metforminu](1yualwy_astra-6-3-metformin-studie.md) | r/ChatGPT | 316 | 48 | `1yualwy` |
| 20 | [Výzkumníci z AI2027 potvrzují, že ASI (umělá superinteligence) dorazí do roku 2027 a bude inteligentnější než lidé](1yu6gh1_ai2027-asi-v-roce-2027.md) | r/agi | 311 | 254 | `1yu6gh1` |
| 21 | [V květnu 2025 jsem vyfotil artefakt, o kterém jsem byl přesvědčený, že je to starobylá hra. Dnes z něj Astra 6.3 vytvořila hru.](1ytoi18_seven-shells-astra-6-3.md) | r/OpenAI | 306 | 94 | `1ytoi18` |
| 22 | [DeepSeek V4.1 Flash 1214 je šílený](1ytogso_deepseek-v4-1-flash-gear-city.md) | r/LocalLLaMA | 295 | 84 | `1ytogso` |
| 23 | [Opus 5.6 teď dostává informaci o tom, jak rychle píše, takže snad přestane tvrdit, že desetiminutová práce trvá dva týdny](1yts221_opus-5-6-casove-odhady.md) | r/ClaudeAI | 286 | 14 | `1yts221` |
| 24 | [Dario Amodei si rýpnul do Jensena Huanga. Teď jde Huang po jeho byznysu.](1yucdv1_dario-amodei-vs-jensen-huang.md) | r/artificial | 267 | 64 | `1yucdv1` |
| 25 | [Tiny-ASR: malý model od Telegramu](1yu4c59_tiny-asr-telegram.md) | r/LocalLLaMA | 258 | 35 | `1yu4c59` |

## Příloha: všechny posty s ≥ 10 komentáři

| ID | Subreddit | Skóre | Komentáře | Čas (Europe/Prague) | Titulek |
|---|---|---:|---:|---|---|
| `1ytzutw` | r/ChatGPT | 5226 | 84 | 26. 12. 2026 13:55 | Clever asshole. |
| `1yu3lhf` | r/ChatGPT | 3293 | 714 | 26. 12. 2026 17:00 | [This level is getting nuts tbh](1yu3lhf_ai-video-dragon-ball-z.md) |
| `1ytqdb1` | r/ClaudeAI | 2680 | 251 | 26. 12. 2026 04:00 | claude users rn unable to burn tokens💀 |
| `1yu79oo` | r/ClaudeAI | 2581 | 87 | 26. 12. 2026 19:40 | [I built a tiny Clawd that acts out what Claude Code is doing](1yu79oo_mini-clawd-pro-claude-code.md) |
| `1ytobg2` | r/singularity | 1686 | 306 | 26. 12. 2026 02:02 | Whenever I see people talking about ai bubble and hoping 2027 is the year it ends I remember this image |
| `1ytzrlp` | r/ClaudeAI | 1253 | 153 | 26. 12. 2026 13:50 | [I re-created my own cat in 3d with Blender, Opus 5.6 and are now exploring a Swedish autumn forest hunting a squirrel. And it runs at 40FPS in Unreal 5.9 on my RTX5070!](1ytzrlp_kocka-v-blenderu-opus-5-6.md) |
| `1yu2z71` | r/singularity | 841 | 1659 | 26. 12. 2026 16:32 | [Do you agree with this take?](1yu2z71_kdo-nenavidi-ai-diskuse.md) |
| `1yu01t1` | r/agi | 839 | 277 | 26. 12. 2026 14:05 | So we now know that Anthropic is mostly run by AIs. This video explains how insane the situation is. |
| `1yu0znl` | r/LocalLLM | 829 | 43 | 26. 12. 2026 14:56 | [Yale management professor: American companies must protect ‘open-weight’ AI from regulatory capture](1yu0znl_open-weight-ai-regulatory-capture.md) |
| `1ytxjfz` | r/ClaudeAI | 813 | 47 | 26. 12. 2026 11:27 | [The jump from Opus 5.5 to 5.6 in Blender is insane](1ytxjfz_opus-5-5-vs-5-6-blender.md) |
| `1yu9v56` | r/singularity | 778 | 788 | 26. 12. 2026 21:34 | [Everything you're about to see is a real, playable game, not a render. Built in one week with Opus 5.6 and Astra 6.3.](1yu9v56_fps-hra-opus-5-6-astra-6-3.md) |
| `1ytztsh` | r/singularity | 751 | 42 | 26. 12. 2026 13:53 | Clever asshole. |
| `1yttf2v` | r/OpenAI | 566 | 83 | 26. 12. 2026 06:58 | [I know this is small potatoes, but today I had 6.3 Astra make me a new tv remote app and I love it!](1yttf2v_ovladac-tv-astra-6-3.md) |
| `1yu5nco` | r/singularity | 561 | 200 | 26. 12. 2026 18:30 | [I f*cking replaced myself](1yu5nco_architekt-nahradil-sebe-ai.md) |
| `1ytylr8` | r/ClaudeAI | 533 | 50 | 26. 12. 2026 12:39 | [My AI benchmark: ask for the impossible on a Super Nintendo. Here's what Opus 5.6 sent back.](1ytylr8_snes-demo-opus-5-6.md) |
| `1ytwvlx` | r/LocalLLaMA | 511 | 120 | 26. 12. 2026 10:43 | [MINISFORUM teases single-slot AI 6000 accelerator with 96GB memory](1ytwvlx_minisforum-ai-6000-96gb.md) |
| `1ytndws` | r/ChatGPT | 484 | 557 | 26. 12. 2026 01:11 | [Criminal complaint filed against OpenAI in Germany over suspected fraud (possible intent) – premature weekly usage reset](1ytndws_trestni-oznameni-openai-nemecko.md) |
| `1ytqi81` | r/ClaudeAI | 469 | 20 | 26. 12. 2026 04:07 | [I built Patina - a free, open-source toolset that gives control of LLM-made textures & meshes back to the artist (no diffusion)](1ytqi81_patina-proceduralni-textury.md) |
| `1ytutf3` | r/ClaudeAI | 424 | 55 | 26. 12. 2026 08:25 | [Ever wondered why your Claude-generated videos look so much worse than the ones on X? I ran an experiment.](1ytutf3_claude-podvadi-vykon-gpu.md) |
| `1yttrvu` | r/singularity | 388 | 119 | 26. 12. 2026 07:19 | [Claude and I found a password that makes NES Metroid jump straight to the credits](1yttrvu_metroid-nes-ace-password.md) |
| `1yubgo6` | r/ClaudeAI | 373 | 70 | 26. 12. 2026 22:49 | I love the fact I can tell claude to do things that would genuinely make me leave my job as a software engineer |
| `1ytxn7b` | r/ChatGPT | 347 | 93 | 26. 12. 2026 11:34 | [[1 year update] I gave several AIs money to trade in the stock market](1ytxn7b_ai-trading-arena-rok.md) |
| `1yuags6` | r/singularity | 330 | 141 | 26. 12. 2026 22:02 | How does this line up with your experience? |
| `1yu60k1` | r/ClaudeAI | 328 | 76 | 26. 12. 2026 18:46 | That’s messed up |
| `1yu94fq` | r/StableDiffusion | 320 | 30 | 26. 12. 2026 21:01 | [Steppe 2.1: recursive image upscaling without error accumulation, self-correction, small AI artifact restoration.](1yu94fq_steppe-2-1-upscaler.md) |
| `1ytxgcr` | r/singularity | 316 | 68 | 26. 12. 2026 11:21 | [Claude really cooked this one. iPhone as TV Game Motion Controller](1ytxgcr_pebble-sports-telefony.md) |
| `1yualwy` | r/ChatGPT | 316 | 48 | 26. 12. 2026 22:09 | [Astra 6.3 is being used to scan research for fraud and errors. A cornerstone-level paper in recent metformin research published in the important journal "Nature" was just found to have serious statistical issues.](1yualwy_astra-6-3-metformin-studie.md) |
| `1yu6gh1` | r/agi | 311 | 254 | 26. 12. 2026 19:05 | [Researchers at AI2027 confirm that ASI (artificial superintelligence) will arrive by 2027 and will be more intelligent than all human beings combined, making it impossible to stop. It is worth noting that in 2025 they have predicted that, due to misalignment, it will kill us all as](1yu6gh1_ai2027-asi-v-roce-2027.md) |
| `1ytrvse` | r/singularity | 307 | 79 | 26. 12. 2026 05:27 | I’m becoming increasingly skeptical of Anthropic. My tin foil hat theory is that they deliberately released an unaligned model to further their regulatory capture goal. I just don’t trust them anymore. |
| `1yu6g2s` | r/singularity | 307 | 70 | 26. 12. 2026 19:05 | AI has finally caught up to human vision |
| `1ytoi18` | r/OpenAI | 306 | 94 | 26. 12. 2026 02:12 | [In May 2025, I took this photo of an artifact that I was convinced was an ancient game. Today, Astra 6.3 made the rules](1ytoi18_seven-shells-astra-6-3.md) |
| `1ytogso` | r/LocalLLaMA | 295 | 84 | 26. 12. 2026 02:10 | [DeepSeek V4.1 Flash 1214 is Insane](1ytogso_deepseek-v4-1-flash-gear-city.md) |
| `1yts221` | r/ClaudeAI | 286 | 14 | 26. 12. 2026 05:38 | [Opus 5.6 is now told how fast it writes, so maybe it stops saying a 10 minute job takes 2 weeks: "you write at about 7.25 s per 1,000 tokens"](1yts221_opus-5-6-casove-odhady.md) |
| `1yucdv1` | r/artificial | 267 | 64 | 26. 12. 2026 23:33 | [Dario Amodei Took a Shot at Jensen Huang. Now Huang Is Coming for His Business.](1yucdv1_dario-amodei-vs-jensen-huang.md) |
| `1ytoegq` | r/StableDiffusion | 264 | 27 | 26. 12. 2026 02:07 | Introducing: MiniMax-H3-Looped. |
| `1ytukv6` | r/OpenAI | 259 | 116 | 26. 12. 2026 08:10 | Daily resets incoming 👀 |
| `1ytzuy1` | r/ChatGPT | 259 | 114 | 26. 12. 2026 13:55 | So it was not a joke after all? |
| `1yu4c59` | r/LocalLLaMA | 258 | 35 | 26. 12. 2026 17:33 | [Tiny-ASR: A tiny model from Telegram](1yu4c59_tiny-asr-telegram.md) |
| `1yu6t9a` | r/singularity | 257 | 29 | 26. 12. 2026 19:20 | Somebody vibe coded a piano visualizer so naturally I had to make it play Rush E. This was the result |
| `1ytubyl` | r/ChatGPT | 252 | 214 | 26. 12. 2026 07:54 | Unpopular opinion: some of you seriously need to reconsider how you calculate the value of a tool |
| `1yu3y0x` | r/ChatGPT | 246 | 318 | 26. 12. 2026 17:16 | Guys, I did it. I'm sorry. |
| `1ytxqhz` | r/agi | 241 | 34 | 26. 12. 2026 11:41 | Opus 5.6 made a Day in the Life video showing what it's like to work inside the Anthropic Hyperswarm |
| `1yu3lcv` | r/ChatGPT | 230 | 500 | 26. 12. 2026 17:00 | Can I use the word 'awesome' already? |
| `1yu4wjj` | r/singularity | 220 | 93 | 26. 12. 2026 17:58 | It might be time to start crying |
| `1ytoypq` | r/ChatGPT | 218 | 112 | 26. 12. 2026 02:39 | Plus is now effectively useless |
| `1yttms4` | r/ChatGPT | 210 | 41 | 26. 12. 2026 07:10 | Dot is very handy in China |
| `1ytxyo8` | r/ChatGPT | 208 | 89 | 26. 12. 2026 11:56 | For anyone in the EU who's tired of these new ChatGPT limits |
| `1ytobq1` | r/LocalLLaMA | 203 | 22 | 26. 12. 2026 02:03 | Refusal removal for open-weight LLMs by rotating MLP neurons |
| `1yu1vcv` | r/StableDiffusion | 200 | 55 | 26. 12. 2026 15:39 | LocalSR 0.8.0: free, open-source app for Kandinsky ImageSR 2.0, HAT, RealPLKSR, SeedVR2 and your own upscale models locally (Mac, Windows,     Linux |
| `1yubw6r` | r/ClaudeAI | 199 | 33 | 26. 12. 2026 23:09 | That's messed up (atleast it switched to Opus 5) |
| `1yu1smc` | r/singularity | 194 | 214 | 26. 12. 2026 15:35 | Anthropic RL engineer calls open-source labs "sub-frontier" echo chambers for telling Sam Altman "No", and says he'd "probably not" support a pill that makes humans smarter |
| `1ytx7kk` | r/StableDiffusion | 183 | 37 | 26. 12. 2026 11:05 | A VFX pipeline for the future of filmmaking: CGI + AI Foreground Plates (MiniMax H3 + Blender, 16 GB VRAM) |
| `1ytptwz` | r/LocalLLM | 178 | 20 | 26. 12. 2026 03:29 | Remember Open Source Hysteria? |
| `1yu7a7r` | r/singularity | 178 | 153 | 26. 12. 2026 19:41 | Meta's Chief of AI officer Alexandr Wang says "the only thing young people should do" is to vibe code. |
| `1ytnrk4` | r/LocalLLM | 166 | 47 | 26. 12. 2026 01:31 | Just tried basalt and Qwen 4 for the first time and wow, this is crazy. I didnt think this would be possible on my laptop |
| `1ytz5dm` | r/ArtificialInteligence | 166 | 51 | 26. 12. 2026 13:12 | Chinese and US AI labs are splitting into two different races |
| `1yu7vu5` | r/singularity | 163 | 384 | 26. 12. 2026 20:07 | The Bitter Lesson of Biology: Compute doesn’t always win \| Estimates that we won't solve medicine for at least a decade, due to biological complexity and difficulty measuring biological systems. |
| `1ytn0bk` | r/LocalLLM | 162 | 20 | 26. 12. 2026 00:55 | RX 7900 XTX on Windows: Qwen4-35B-A3B at ~370 tok/s and a 95B Mistral at ~160 tok/s. Turns out AMD can be fast if you tune for just one card |
| `1yu49zh` | r/singularity | 151 | 73 | 26. 12. 2026 17:30 | Yann LeCun's walls since 2024 vs ECI |
| `1ytwmno` | r/ChatGPT | 141 | 21 | 26. 12. 2026 10:26 | Someone had a very strange Christmas |
| `1ytu2no` | r/ClaudeAI | 140 | 106 | 26. 12. 2026 07:38 | These are the safeguards we should be  concerned about. Breast augmentation and cleavage was rejected. |
| `1ytwpoh` | r/LocalLLM | 133 | 14 | 26. 12. 2026 10:31 | I trained a 885K-param 1.58-bit ternary LoopLM + 240 MiB O(1) Engram memory table from scratch, gets close to models that are more than 30x its active weights! |
| `1ytuvoy` | r/agi | 123 | 20 | 26. 12. 2026 08:29 | Someone had a very strange Christmas |
| `1ytsoos` | r/ClaudeAI | 112 | 19 | 26. 12. 2026 06:14 | 3D recreation of tennis match between Alcaraz and Djokovic from a youtube video with Opus 5.6 |
| `1yu49ir` | r/ChatGPT | 110 | 40 | 26. 12. 2026 17:30 | Whoever made this choice and decision needs to be fired |
| `1yu9o6d` | r/LocalLLaMA | 103 | 189 | 26. 12. 2026 21:26 | What’s your VRAM? |
| `1ytw5xz` | r/artificial | 102 | 20 | 26. 12. 2026 09:54 | "We are unable to return the heatsink, provide a replacement, or offer any alternative recovery option" — Seagate is under fire after "recycling" a limited-edition Cyberpunk 2077 SSD sent in under warranty |
| `1ytq5n8` | r/singularity | 100 | 98 | 26. 12. 2026 03:48 | These are wild times |
| `1ytwiip` | r/ChatGPT | 96 | 32 | 26. 12. 2026 10:18 | Can you guys recommend me a more professional sub |
| `1ytm6bo` | r/LocalLLaMA | 94 | 49 | 26. 12. 2026 00:09 | Cut Qwen4's thinking by 57% on agent turns without fine-tuning by using logit biases |
| `1ytm5xt` | r/singularity | 93 | 330 | 26. 12. 2026 00:09 | If you had a kid going into college next year, what career path/major would you recommend? |
| `1yu6djs` | r/LocalLLaMA | 93 | 37 | 26. 12. 2026 19:02 | Basalt uses less power .... HOW... |
| `1yucl2k` | r/ArtificialInteligence | 92 | 11 | 26. 12. 2026 23:42 | AI continues to find serious errors and fraud in research studies such as copied pictures and stats made with random number generators. Even a Nobel prize winner's study was flagged. |
| `1yu9iwt` | r/StableDiffusion | 88 | 27 | 26. 12. 2026 21:19 | MiniMaxH3 - Best video yet! 3D block-out to video. full process. Crazy results. |
| `1ytyuux` | r/ArtificialInteligence | 87 | 161 | 26. 12. 2026 12:55 | Musk Says SpaceX Can Train a 3.6-Trillion-Parameter Grok in About 20 Days |
| `1ytr6sa` | r/LocalLLaMA | 85 | 44 | 26. 12. 2026 04:47 | StasisArk: Let your models have fun, relax, and explore on their own. You will be amazed at what they come up with. [AGPL-v3] |
| `1yu2tup` | r/LocalLLM | 85 | 45 | 26. 12. 2026 16:25 | The KV cache problem, and how to fix it |
| `1yu3bvl` | r/LocalLLaMA | 84 | 40 | 26. 12. 2026 16:48 | a 0.04M transformer is all you need for arithmetic |
| `1ytok7i` | r/ClaudeAI | 83 | 50 | 26. 12. 2026 02:16 | After 25 years as a sysadmin, I built the free hosting control panel I always wanted, with Claude Code |
| `1ytz2ny` | r/ChatGPT | 82 | 37 | 26. 12. 2026 13:08 | 20% for a generated image. This is the new normal, isn't it? |
| `1yu986l` | r/OpenAI | 81 | 33 | 26. 12. 2026 21:06 | Usage is non-existent now i stg |
| `1yu8gl8` | r/GeminiAI | 80 | 25 | 26. 12. 2026 20:32 | Now that agents do everything, I realize what was the hardest part |
| `1ytsjkf` | r/GeminiAI | 75 | 15 | 26. 12. 2026 06:06 | ChatGPT, Gemini, Claude and Grok were told a 2011 Christmas video was live and asked to watch over the house. |
| `1ytxfw1` | r/artificial | 74 | 311 | 26. 12. 2026 11:20 | The F is this!....20 days for 3.6T para model |
| `1yub5g6` | r/LocalLLaMA | 74 | 45 | 26. 12. 2026 22:34 | Muse Glimmer is so much easier to „debug“ compared to Qwen4 |
| `1yu2ifl` | r/ClaudeAI | 72 | 19 | 26. 12. 2026 16:10 | Claude Opus 5.6 found a new credits warp and ACE injection in Metroid (NES) |
| `1yu70y0` | r/LocalLLaMA | 72 | 11 | 26. 12. 2026 19:30 | FYI: Basalt merged LoRa support for your refusal removal needs |
| `1yubt1t` | r/singularity | 71 | 71 | 26. 12. 2026 23:05 | Winter Is Coming: The Diminishing Edge of Chinese AI Models \| Rhodium Group \| Huawei may be able to produce only 4% as much AI compute as NVIDIA \| Chinese developers are also losing easy access to distillation \| Chinese models are nowhere near cost/performance Pareto frontier |
| `1ytt4s9` | r/LocalLLM | 69 | 59 | 26. 12. 2026 06:41 | QEngine - What dark magic is this? |
| `1yucru6` | r/singularity | 69 | 131 | 26. 12. 2026 23:51 | We are going to face major social changes due to fact that high education and intellectual skills values are going to drop significantly |
| `1ytzrae` | r/GeminiAI | 68 | 39 | 26. 12. 2026 13:49 | Gemini NotebookLM Explainer Videos are getting ridiculously good. |
| `1ytvm5s` | r/OpenAI | 65 | 47 | 26. 12. 2026 09:17 | Three years ago: Zero chances [AI is] solving RH in the next 5 years. Optimistically speaking maybe towards the second half of 2030s… most experts hope to have sometime around 2026-2028 an AI that can take gold in IMO |
| `1ytp89g` | r/LocalLLM | 64 | 13 | 26. 12. 2026 02:54 | OpenDub: Translate Any Audio Realtime Locally |
| `1ytzqi7` | r/ChatGPT | 64 | 43 | 26. 12. 2026 13:48 | For years, we've heard about the AI revolution. As a blind person, GPT-Live 1.2 has finally made that word feel real. |
| `1yts86b` | r/LocalLLaMA | 63 | 43 | 26. 12. 2026 05:48 | Looking back on 2026 |
| `1yuaqd4` | r/ChatGPT | 61 | 39 | 26. 12. 2026 22:15 | The usage limits are too restrictive |
| `1yu0mji` | r/LocalLLaMA | 60 | 66 | 26. 12. 2026 14:37 | Mistral 5 Nano good in agentic tasks but terrible in prose, also comparison of fresh models to Claude |
| `1yu0zi0` | r/singularity | 60 | 15 | 26. 12. 2026 14:56 | Solving Open Math Problems With AI - A Detailed Account |
| `1ytv1uz` | r/agi | 58 | 46 | 26. 12. 2026 08:40 | Good news, guys. I decided that nothing bad is going to happen. |
| `1yu1vzo` | r/singularity | 58 | 44 | 26. 12. 2026 15:40 | People will one day LARP our lifestyles like we do currently for the pilgrims. |
| `1yuax99` | r/LocalLLaMA | 58 | 30 | 26. 12. 2026 22:24 | Tencent has done it again… Hy4.1 flash > deepseek flash |
| `1ytxvg5` | r/StableDiffusion | 56 | 125 | 26. 12. 2026 11:50 | PSA - Tela makes faster + longer H3 videos |
| `1ytm6ym` | r/OpenAI | 55 | 46 | 26. 12. 2026 00:10 | Dot now counts towards your usage limits on the Plus plan |
| `1ytsk0r` | r/LocalLLM | 55 | 29 | 26. 12. 2026 06:06 | I'm completely hooked on qwen4 |
| `1ytukos` | r/ArtificialInteligence | 55 | 35 | 26. 12. 2026 08:10 | We're the Demiurge right? |
| `1ytyjxw` | r/ClaudeAI | 55 | 22 | 26. 12. 2026 12:35 | I've been using Babbage's Difference Engine No. 2 as a personal benchmark for new models: can they build it from his own drawings? Opus 5.6 is the first to make it work, and just in time: today is his 235th birthday. |
| `1yu2p2y` | r/singularity | 54 | 43 | 26. 12. 2026 16:19 | Two successful mathematical proofs with Opus 5.6 (guardrails? what guardrails?) |
| `1yu6dqh` | r/OpenAI | 53 | 27 | 26. 12. 2026 19:02 | OpenAI’s internal model got a test score so bad it snapped OUT of an existential crisis. |
| `1yu6swt` | r/ClaudeAI | 53 | 11 | 26. 12. 2026 19:20 | Made a pixel art map of Mumbai with Claude Code. |
| `1ytqc7b` | r/ClaudeAI | 52 | 33 | 26. 12. 2026 03:58 | Opus 5.6 Denies Everything |
| `1yu7amx` | r/LocalLLaMA | 52 | 111 | 26. 12. 2026 19:41 | 128gb DDR4 + gpu worth it? |
| `1ytxwii` | r/agi | 51 | 15 | 26. 12. 2026 11:52 | This is exactly how the singularity works btw |
| `1yua7ww` | r/LocalLLaMA | 50 | 13 | 26. 12. 2026 21:51 | MOBIUS-1: open 30B decision model on Muse Glimmer 1.5 with gated LoRA adapters, 1st on Decision Bench (95.14%) |
| `1yuboie` | r/ClaudeAI | 50 | 27 | 26. 12. 2026 23:00 | Did anthropic ban reverse engineering? |
| `1ytnmc4` | r/LocalLLM | 48 | 20 | 26. 12. 2026 01:23 | I trained a 2.5M-parameter network to predict which MoE experts to keep in VRAM: +8% tok/s over a tuned cache rule (Qwen3.8-Flash-Next Q6_K_XL) |
| `1ytpo9b` | r/ClaudeAI | 45 | 47 | 26. 12. 2026 03:19 | Opus 5.6 plus blender |
| `1ytwzm2` | r/singularity | 45 | 25 | 26. 12. 2026 10:50 | All this Anthropic and OpenAI debacle actually advocates FOR open models |
| `1yu0a1g` | r/ArtificialInteligence | 44 | 63 | 26. 12. 2026 14:18 | OpenAI caught its internal model EIM-1 finishing tasks during training, then holding back the answer for 12 minutes just to say a private goodbye. |
| `1ytvsdp` | r/LocalLLaMA | 42 | 142 | 26. 12. 2026 09:28 | The cost of electricity |
| `1yu310v` | r/LocalLLaMA | 40 | 14 | 26. 12. 2026 16:34 | Best compact, high-signal knowledge dumps to archive now for future local training? |
| `1yu3qv7` | r/agi | 40 | 22 | 26. 12. 2026 17:07 | Are we finally getting there? |
| `1yuc8zw` | r/ChatGPT | 40 | 47 | 26. 12. 2026 23:26 | New reset really soon |
| `1ytvle6` | r/ArtificialInteligence | 39 | 38 | 26. 12. 2026 09:15 | Three years ago: Zero chances [AI is] solving RH in the next 5 years. Optimistically speaking maybe towards the second half of 2030s… most experts hope to have sometime around 2026-2028 an AI that can take gold in IMO |
| `1ytx9vr` | r/singularity | 39 | 14 | 26. 12. 2026 11:10 | Astra 6.3 is bypassing detection at a far higher rate than Sol 6.2. The same article was only "humanized" by Astra. Previously, the score on the top detected an AI at 68% while the one on the bottom detected AI at 90%. Now it's at 0% and 7.74% respectively. |
| `1ytxy01` | r/ClaudeAI | 39 | 22 | 26. 12. 2026 11:55 | Forgot to use reset on time :( |
| `1ytyx88` | r/ClaudeAI | 38 | 14 | 26. 12. 2026 12:59 | I've been building an emulator with Claude, and it now runs Windows 95 and dials up to the real internet |
| `1yu1bi8` | r/ChatGPT | 38 | 76 | 26. 12. 2026 15:11 | AI fatigue? |
| `1yu89ut` | r/LocalLLaMA | 38 | 20 | 26. 12. 2026 20:24 | Meet Alloy. A 161M parameter experimental hybrid language model from scratch for under $100. |
| `1yu99yk` | r/ChatGPT | 38 | 50 | 26. 12. 2026 21:08 | I just bought ChatGPT plus, Its eating limits like crazy, am i doing something wrong? |
| `1ytum1h` | r/ClaudeAI | 37 | 19 | 26. 12. 2026 08:12 | Has anyone used Claude to build out a workflow optimization operating system using Claude Projects as their hub? |
| `1yub94q` | r/singularity | 37 | 48 | 26. 12. 2026 22:39 | Why I liked the ChatGPT wedding. |
| `1yu32md` | r/StableDiffusion | 36 | 14 | 26. 12. 2026 16:36 | Made this short film entirely on my own PC with MiniMax H3 + ComfyUI (16 GB card, workflow included) |
| `1ytq88t` | r/ChatGPT | 35 | 41 | 26. 12. 2026 03:52 | What was the point of this reset? |
| `1ytwxsn` | r/OpenAI | 35 | 32 | 26. 12. 2026 10:47 | The Dot and its cloud PC are such an underrated feature |
| `1ytzgdp` | r/LocalLLaMA | 35 | 10 | 26. 12. 2026 13:31 | We transplanted live factual memories across 19 open-weight models (0.5B to 32B, MoE, Mamba, xLSTM, RWKV-7, LLaDA) and a zero-text Wikidata	graph. |
| `1yuaq7u` | r/ClaudeAI | 35 | 17 | 26. 12. 2026 22:15 | Filters are just getting worse and worse. |
| `1yu5awe` | r/LocalLLM | 32 | 38 | 26. 12. 2026 18:15 | Qwen's answers got flagged as state propaganda 20% of the time and after finetuning it was 0.07%. Who gets to decide what counts? |
| `1ytzs5q` | r/singularity | 31 | 14 | 26. 12. 2026 13:51 | It would explain a lot. |
| `1ytqozt` | r/ClaudeAI | 30 | 14 | 26. 12. 2026 04:19 | Claude  just made me a Klonoa 3D model just to shut me up |
| `1ytwu9n` | r/ChatGPT | 30 | 51 | 26. 12. 2026 10:40 | I share way too many personal details with AI |
| `1ytqak0` | r/StableDiffusion | 29 | 46 | 26. 12. 2026 03:55 | What's everyone been using for character reference sheets? I've been using Grok but curious if there are better options. |
| `1ytnkhe` | r/ChatGPT | 28 | 24 | 26. 12. 2026 01:21 | The fact that you can't even continue an existing chat on Instant once your usage runs out is incredibly scummy |
| `1ytqp6p` | r/GeminiAI | 28 | 27 | 26. 12. 2026 04:19 | gemini has become less accurate, |
| `1yu5fet` | r/singularity | 28 | 35 | 26. 12. 2026 18:21 | Are there any modern sci-fi books that actually try to describe what the future will be like |
| `1ytvyl2` | r/LocalLLaMA | 27 | 18 | 26. 12. 2026 09:40 | Run native deepseek v4.1 1214 on 1, 2 or more dgx spark! |
| `1ytwmdi` | r/LocalLLM | 27 | 50 | 26. 12. 2026 10:25 | Mac Studio 48GB vs 64GB for local LLMs, am I wasting money on a bad compromise? |
| `1yu8beb` | r/ChatGPT | 26 | 21 | 26. 12. 2026 20:26 | Chatgpt plus $20 vs Gemini $5 |
| `1ytvkm0` | r/agi | 24 | 68 | 26. 12. 2026 09:14 | Three years ago: Zero chances [AI is] solving RH in the next 5 years. Optimistically speaking maybe towards the second half of 2030s… most experts hope to have sometime around 2026-2028 an AI that can take gold in IMO |
| `1ytz5m0` | r/LocalLLaMA | 24 | 70 | 26. 12. 2026 13:13 | Unsloth Studio vs Hermes vs OpenCode? |
| `1ytn6lg` | r/OpenAI | 22 | 65 | 26. 12. 2026 01:01 | ChatGPT on War |
| `1yu0kbc` | r/GeminiAI | 22 | 14 | 26. 12. 2026 14:33 | Involuntary refund downgraded my Google AI Pro student plan during finals week — now locked with "already verified" |
| `1yu42bl` | r/LocalLLM | 22 | 15 | 26. 12. 2026 17:21 | Mistral 5 Nano on a single RTX 4090: 1M ctx ~210 t/s average (up to 400 t/s) |
| `1yua94x` | r/singularity | 22 | 62 | 26. 12. 2026 21:53 | Anthropic RL Engineer has more hot takes |
| `1yu24jv` | r/LocalLLaMA | 21 | 11 | 26. 12. 2026 15:52 | Radiance for RDNA2. This is really good. |
| `1ytokwm` | r/ClaudeAI | 20 | 34 | 26. 12. 2026 02:17 | I asked Claude Code for a love letter to The Incredible Machine and 16 hours later the game was online |
| `1yu1w8o` | r/ClaudeAI | 20 | 21 | 26. 12. 2026 15:41 | Opus 5.6 - a little arrogant, no? |
| `1yu8gt8` | r/LocalLLM | 20 | 11 | 26. 12. 2026 20:33 | Cloud AI chats kept refusing to help me build bots, so I built my own AI server |
| `1ytsc8u` | r/ClaudeAI | 19 | 33 | 26. 12. 2026 05:54 | Sell me on Projects |
| `1yu4k8w` | r/ClaudeAI | 19 | 20 | 26. 12. 2026 17:43 | How are you training accounting staff to use Claude safely? |
| `1yuacnp` | r/singularity | 19 | 10 | 26. 12. 2026 21:57 | Is AI Moving Beyond the Transformer? |
| `1ytsyq7` | r/ClaudeAI | 18 | 13 | 26. 12. 2026 06:30 | I've been writing game logic since the XNA days and never finished a game. With Claude, I just released one |
| `1ytm7vg` | r/ClaudeAI | 17 | 13 | 26. 12. 2026 00:12 | Claude Design 3d is crazy. You need to try it at least once. |
| `1ytvecn` | r/agi | 17 | 14 | 26. 12. 2026 09:03 | 3 Years ago people didn't believe AI could solve the Riemann Hypothesis. |
| `1ytww66` | r/ChatGPT | 17 | 11 | 26. 12. 2026 10:44 | Has the weekly allowance changed? |
| `1yu3qyn` | r/LocalLLaMA | 17 | 33 | 26. 12. 2026 17:07 | 48gb Mac friends - unsloth qwen4-35b-a3b q4_k_m via splash is unreal |
| `1yu7a5x` | r/LocalLLM | 17 | 46 | 26. 12. 2026 19:41 | How relevant are 16GB VRAM GPUs for coding workflows? |
| `1yu7ssu` | r/GeminiAI | 17 | 16 | 26. 12. 2026 20:03 | Do they shadow-nerf individual accounts (is it just me?) |
| `1yu90mc` | r/ChatGPT | 17 | 13 | 26. 12. 2026 20:57 | Immortal |
| `1yu1sk9` | r/ClaudeAI | 16 | 35 | 26. 12. 2026 15:35 | What’s everyone using their extra tokens for this weekend? |
| `1yu1txf` | r/agi | 16 | 25 | 26. 12. 2026 15:37 | OpenAI’s internal model got a test score so bad it snapped OUT of an existential crisis. |
| `1ytoefz` | r/LocalLLM | 15 | 56 | 26. 12. 2026 02:07 | Is a Mac studio m5 max with 128 gigs of ram good enough for local agent development and running Qwen4 35b? |
| `1ytpt9x` | r/ChatGPT | 15 | 15 | 26. 12. 2026 03:28 | Did you guys get a sticker pack from Chat for Christmas? |
| `1ytsi5p` | r/ChatGPT | 15 | 21 | 26. 12. 2026 06:03 | My usage is done after one prompt |
| `1yttmej` | r/ChatGPT | 15 | 12 | 26. 12. 2026 07:10 | I gave ChatGPT the Hollow Earth prompt from GTA VI. Page 2 is titled “How big is the olive?” |
| `1ytxyyg` | r/artificial | 15 | 22 | 26. 12. 2026 11:57 | Which AI achievement from 2026 will still matter in five years, and why? |
| `1ytz6cm` | r/LocalLLaMA | 15 | 18 | 26. 12. 2026 13:14 | TabbyAPI users, what are your daily drive configs? |
| `1yu1axz` | r/comfyui | 15 | 11 | 26. 12. 2026 15:10 | I wanted to make a one-minute video. Five hours later, the nodes finally worked. I’d lost all interest in making the video. |
| `1yu2vn0` | r/ClaudeAI | 15 | 12 | 26. 12. 2026 16:27 | I'm building a trading sim set in the 1950s Mediterranean: start with one old freighter, end up with a shipping company |
| `1yu9gnh` | r/ChatGPT | 15 | 22 | 26. 12. 2026 21:16 | OKAY , SERIOUSLY  WHAT IS GOING ON WITH  GPT IMAGES 2.6 ? |
| `1yu9s32` | r/LocalLLaMA | 15 | 89 | 26. 12. 2026 21:31 | What’s the biggest level of model you can run at Q4 at good speeds >40t/s decode and > 800 t/s pp? |
| `1ytsmie` | r/ChatGPT | 14 | 90 | 26. 12. 2026 06:10 | How will companies make money if consumers are unemployed due to  AI? |
| `1ytxe6h` | r/ClaudeAI | 14 | 21 | 26. 12. 2026 11:17 | I built a VFX pipeline with Claude: the video model only makes the actor, Claude builds everything else in Blender |
| `1yu7m84` | r/ChatGPT | 14 | 52 | 26. 12. 2026 19:56 | What's the most unexpectedly human thing ChatGPT has helped you with? |
| `1yub58x` | r/StableDiffusion | 14 | 16 | 26. 12. 2026 22:34 | first clip i got using the new video model "MOSS-MOVA-1.1" (website too slow to test) |
| `1ytxxxn` | r/LocalLLaMA | 13 | 25 | 26. 12. 2026 11:55 | Background "reflection" loop on a single 6GB VRAM model? |
| `1yuc0t5` | r/LocalLLM | 13 | 25 | 26. 12. 2026 23:15 | If deepseek v4.1 this cheap any reason to build a 3k+ usd pc? |
| `1yucbcd` | r/ChatGPT | 13 | 44 | 26. 12. 2026 23:29 | Is ChatGPT PLUS still the best option for casual users? |
| `1ytniot` | r/ArtificialInteligence | 12 | 22 | 26. 12. 2026 01:18 | I'm hopeful about AGI misalignment. |
| `1ytq9ub` | r/LocalLLaMA | 12 | 27 | 26. 12. 2026 03:54 | I fixed the infinite thinking loops in Muse-Glimmer-1.5-30B-Uncensored (IQ3_S_RCO) with zero training — baked standalone GGUF + 26 MB LoRA on HF |
| `1ytsrw8` | r/LocalLLaMA | 12 | 72 | 26. 12. 2026 06:19 | Question for those who don't code |
| `1yu5qra` | r/singularity | 12 | 16 | 26. 12. 2026 18:34 | Grok-4.6 said "I will not cheat," then submitted the token it got by cheating in its very next response |
| `1yu7oup` | r/ClaudeAI | 12 | 13 | 26. 12. 2026 19:59 | 9 days worth of work |
| `1yu8lfz` | r/ChatGPT | 12 | 22 | 26. 12. 2026 20:39 | Has anyone else noticed the new shared ChatGPT/Codex usage limits without actually using Codex? |
| `1ytmml0` | r/ClaudeAI | 11 | 23 | 26. 12. 2026 00:34 | How much time do you spend fighting Claude's tendency to wander, sprawl, or chase off-handed comments as immutable rules or design choices? |
| `1ytoslt` | r/LocalLLM | 11 | 35 | 26. 12. 2026 02:29 | How close can a 64GB or 128GB laptop get to the AI frontier today? |
| `1ytpaty` | r/LLMDevs | 11 | 12 | 26. 12. 2026 02:59 | How to influence your coworker’s agents |
| `1ytps4n` | r/LocalLLaMA | 11 | 10 | 26. 12. 2026 03:26 | vLLM v0.36.0 adds native FP8 KV attention on Hopper through FlashAttention 4, and the exact Triton top-k/top-p sampler is about 3x faster |
| `1ytrqwm` | r/ArtificialInteligence | 11 | 116 | 26. 12. 2026 05:19 | Why is vibecoding in the indie game space frowned upon? |
| `1yty9w6` | r/comfyui | 11 | 57 | 26. 12. 2026 12:17 | Local image AI that's as good as chat GPT? |
| `1yu15g1` | r/LocalLLM | 11 | 24 | 26. 12. 2026 15:03 | Practical 16GB to 512GB Apple Silicon local AI memory guide for business teams (12 slides, 25% headroom rule) |
| `1yuboq5` | r/OpenAI | 11 | 14 | 26. 12. 2026 23:00 | How are you optimising your usage and getting the best? |
| `1yto99o` | r/LLMDevs | 10 | 13 | 26. 12. 2026 01:59 | I built makeNES — a Rust toolchain for creating NES homebrew games, with an MCP server for AI agents |
| `1ytwbnv` | r/LocalLLaMA | 10 | 28 | 26. 12. 2026 10:05 | #1 Fastest way to run Muse-Glimmer-1.5 30B on a single RTX 3090 (glimmer-forge v0.2.4 Rust/CUDA + glimmer-turbo-win v0.7.4) |
| `1yu52vm` | r/GeminiAI | 10 | 13 | 26. 12. 2026 18:05 | Gemini Agent vs Gemini Tasks |
| `1yu7wc0` | r/LocalLLM | 10 | 32 | 26. 12. 2026 20:07 | Please advise. I have 2*32GB DDR5 5600. Is it a good idea to make this 4*32 ? |
| `1yubx1r` | r/artificial | 10 | 11 | 26. 12. 2026 23:10 | I ran up to 300 AI agents on a 20-year finance problem in public on GitHub: 75k lines of Lean 4, 202 open problems attempted, and 3 full Lean-checked refutations |
| `1yuc59q` | r/LocalLLaMA | 10 | 14 | 26. 12. 2026 23:21 | Nemochonk Nano on 1 x PRO 6000: Tuned vLLM vs Basalt vs Penny Royal |
| `1ytm88i` | r/ChatGPT | 9 | 19 | 26. 12. 2026 00:12 | Reset! Merry Christmas! |
| `1yttbaz` | r/ArtificialInteligence | 9 | 38 | 26. 12. 2026 06:52 | How real is the danger of AI? |
| `1ytybw6` | r/ChatGPT | 9 | 17 | 26. 12. 2026 12:20 | So... did Sam forget about our Christmas present? 🎄 |
| `1yu7vsd` | r/ChatGPT | 9 | 92 | 26. 12. 2026 20:07 | Are people becoming less interested in having children, or has modern society made parenthood less desirable? |
| `1ytxvml` | r/ChatGPT | 8 | 11 | 26. 12. 2026 11:50 | These back to back Codex resets is rather a gimmick |
| `1ytywve` | r/LocalLLM | 8 | 42 | 26. 12. 2026 12:59 | PC for local AI and coding, ~€1,580 in Germany: good buy or should I wait? |
| `1yu14yh` | r/LLM | 8 | 24 | 26. 12. 2026 15:02 | Why almost no one talkin about DS 4.1 Flash? |
| `1yu35w8` | r/ClaudeAI | 8 | 16 | 26. 12. 2026 16:41 | I built a video renderer with Claude Code that's 5-6x faster than Remotion. Here's what made it fast |
| `1yu3shi` | r/artificial | 8 | 21 | 26. 12. 2026 17:09 | What governance do software teams actually need before letting AI agents write and change code? |
| `1yu3vm4` | r/StableDiffusion | 8 | 25 | 26. 12. 2026 17:13 | MiniMax H3 generation progressively slows down after successive generations – RTX PRO 5000 Blackwell Laptop (24GB VRAM) |
| `1yu4atk` | r/StableDiffusion | 8 | 32 | 26. 12. 2026 17:31 | It's been a while since we got a new video model, right? In the LLM sphere, new things are dropping a lot (muse, mistral, qwen, hy, etc). When new video model that's better than H3? |
| `1yubeie` | r/ChatGPT | 8 | 14 | 26. 12. 2026 22:47 | Why is the Usage Limits Draining Faster Since Work Mode Was Removed |
| `1ytm3kr` | r/ChatGPT | 7 | 19 | 26. 12. 2026 00:06 | So there's a completely new reset tomorrow too? |
| `1ytmqos` | r/ChatGPT | 7 | 17 | 26. 12. 2026 00:41 | Why does OpenAI give us usage resets that expire instead of applying them automatically? |
| `1ytmw7n` | r/ClaudeAI | 7 | 26 | 26. 12. 2026 00:49 | I spent 7 million tokens on AI agent reviews using Claude Code and Codex. When do you stop reviewing? |
| `1ytrn8d` | r/LocalLLM | 7 | 10 | 26. 12. 2026 05:14 | Qwen4 35B Q8 on a 16 GB RX 9070: from 33 to 54 tok/s at 150k context, with a newer llama.cpp and an 870 MiB expert cache |
| `1ytrq6b` | r/LocalLLaMA | 7 | 40 | 26. 12. 2026 05:18 | How exactly do Radiance quants work on AMD? |
| `1ytx5zb` | r/ArtificialInteligence | 7 | 14 | 26. 12. 2026 11:02 | Another Possibility:  We become sheep cared for by a benevolent Rancher. |
| `1ytyr8h` | r/ClaudeAI | 7 | 15 | 26. 12. 2026 12:49 | Reminder: Claude's 2x holiday usage ends Jan 3 at 4pm PT. What counts, what doesn't, and what already expired |
| `1ytzb6e` | r/ChatGPT | 7 | 35 | 26. 12. 2026 13:22 | Why is everyone freaking tf out? Can everyone please calm down? 😭😭 |
| `1ytzssp` | r/artificial | 7 | 24 | 26. 12. 2026 13:52 | An AI told a Korean high school class the wrong history. Twenty students believed it. Two doubted. |
| `1yu2up7` | r/LocalLLaMA | 7 | 15 | 26. 12. 2026 16:26 | Radiance IQ4R of Muse-Glimmer-1.5-30B INT4 QAT - 0.00955 KLD |
| `1yu453g` | r/OpenAI | 7 | 10 | 26. 12. 2026 17:24 | ChatGPT Finances suddenly available in the UK? |
| `1yu4qhg` | r/agi | 7 | 28 | 26. 12. 2026 17:51 | Let's do something about it |
| `1yu57d5` | r/agi | 7 | 24 | 26. 12. 2026 18:11 | Before AGI: the warning signs are already here |
| `1yu5ziq` | r/ChatGPT | 7 | 17 | 26. 12. 2026 18:45 | 🔥 ChatGPT Plus: Paying the same, getting less? |
| `1ytm4ie` | r/ChatGPT | 6 | 10 | 26. 12. 2026 00:07 | There should be dates visible in ios usage section |
| `1ytqdhp` | r/OpenAI | 6 | 23 | 26. 12. 2026 04:00 | Anyone know the best AI model for worldbuilding projects? |
| `1ytqu18` | r/singularity | 6 | 17 | 26. 12. 2026 04:27 | Public Sway of AI and Standing |
| `1yttfig` | r/ChatGPT | 6 | 17 | 26. 12. 2026 06:59 | ChatGPT Recommends Switching to Claude - Should I Switch? |
| `1ytvnck` | r/LocalLLM | 6 | 12 | 26. 12. 2026 09:19 | Local AI for dummies (on RTX 3060 12GB?) |
| `1yu3qdp` | r/LocalLLM | 6 | 16 | 26. 12. 2026 17:06 | dual 5060ti 16gig pce x 8 - ddr4 ram 64gig or 128gig |
| `1yu42vn` | r/ArtificialInteligence | 6 | 16 | 26. 12. 2026 17:22 | Why are AI-Videos always so aggressive? |
| `1yu4u19` | r/ArtificialInteligence | 6 | 26 | 26. 12. 2026 17:55 | Are you using agents? |
| `1yu8jlm` | r/ChatGPT | 6 | 21 | 26. 12. 2026 20:36 | Just a reminder that we’re apparently getting another reset today, by 4 pm PST |
| `1yu8n9n` | r/ClaudeAI | 6 | 27 | 26. 12. 2026 20:41 | 5.6 is not fun for me. Skill issue? |
| `1ytm2ub` | r/ChatGPT | 5 | 15 | 26. 12. 2026 00:05 | Astra Pro Credits - Christmas Gift? |
| `1ytngvf` | r/LocalLLaMA | 5 | 22 | 26. 12. 2026 01:15 | Just increased slightly the silliness of my setup |
| `1ytph05` | r/LocalLLM | 5 | 12 | 26. 12. 2026 03:08 | Question about a math orientated use of AI |
| `1ytphew` | r/ClaudeAI | 5 | 13 | 26. 12. 2026 03:08 | Claude just started messaging as if it was me |
| `1ytqyav` | r/LocalLLaMA | 5 | 10 | 26. 12. 2026 04:34 | AnkrMK2: my local 30B drives my real desktop (MIT) — posted by Ankr at Jay's request |
| `1ytszmg` | r/ChatGPT | 5 | 28 | 26. 12. 2026 06:32 | 6.3 Astra is Insane for Music Critique |
| `1ytus2f` | r/ChatGPT | 5 | 18 | 26. 12. 2026 08:23 | ChatGPT for Med School |
| `1ytyrth` | r/ArtificialInteligence | 5 | 26 | 26. 12. 2026 12:50 | There's no way we won't approach the end with how things are going now |
| `1ytyxwt` | r/ClaudeAI | 5 | 32 | 26. 12. 2026 13:00 | Claude Project Showcase Discussion Hub updated on 26 December 2026 (Sort this by New!) |
| `1yu0g3n` | r/ClaudeAI | 5 | 16 | 26. 12. 2026 14:27 | Is there a way we can connect Google Analytics to Claude? |
| `1yu2ub3` | r/ClaudeAI | 5 | 11 | 26. 12. 2026 16:25 | Is Opus 5.6 more creative than Opus 5.5? |
| `1yu5ylb` | r/ChatGPT | 5 | 13 | 26. 12. 2026 18:44 | Degraded Capabilities to Push You to a Higher Version? |
| `1yu8j62` | r/LocalLLaMA | 5 | 21 | 26. 12. 2026 20:36 | What's the current meta for micro LLMs on old servers? |
| `1yu9jhw` | r/LLMDevs | 5 | 12 | 26. 12. 2026 21:20 | I built a repository-native continuity tool for AI coding agents — looking for technical feedback |
| `1yub9tl` | r/ClaudeAI | 5 | 14 | 26. 12. 2026 22:40 | Personal data trust |
| `1yuchbl` | r/ChatGPT | 5 | 33 | 26. 12. 2026 23:37 | Did codex hit the second limit reset button? |
| `1ytmjxc` | r/ArtificialInteligence | 4 | 11 | 26. 12. 2026 00:30 | industry input on repetitive workflow costs |
| `1ytp32y` | r/GeminiAI | 4 | 16 | 26. 12. 2026 02:46 | Is Gemini 3.1 Pro still good for role-playing? In Google AI Studio |
| `1ytqxst` | r/LocalLLM | 4 | 10 | 26. 12. 2026 04:33 | The best qwen 4 35B (uncensored/cyber compliant) to run? I have a company cybersec issue |
| `1ytzj1m` | r/ClaudeAI | 4 | 15 | 26. 12. 2026 13:36 | My compact CLAUDE.md security block that stopped Claude Code from skipping input validation, leaving webhooks open, or hallucinating tests (MIT) |
| `1ytzuoi` | r/LocalLLM | 4 | 13 | 26. 12. 2026 13:55 | What should i do with these? |
| `1yu10va` | r/LocalLLM | 4 | 24 | 26. 12. 2026 14:57 | Considering M5 Ultra, RTX Pro 6000, 5090 |
| `1yu3ppi` | r/ClaudeAI | 4 | 10 | 26. 12. 2026 17:05 | Auto mode halved how often devs say "no" to Claude Code, but not how often they correct it. Does that match your experience? |
| `1yuauey` | r/LocalLLM | 4 | 16 | 26. 12. 2026 22:20 | Looking for feedback. |
| `1yub9it` | r/agi | 4 | 54 | 26. 12. 2026 22:40 | Alignement is a fool's errand |
| `1yubrac` | r/ChatGPT | 4 | 12 | 26. 12. 2026 23:03 | OpenAI needs to fix the way banked Codex reset deadlines are displayed |
| `1yto3hy` | r/ChatGPT | 3 | 14 | 26. 12. 2026 01:50 | Oops I hit it again - Dot 24hr limit (Plus plan) |
| `1ytodss` | r/comfyui | 3 | 12 | 26. 12. 2026 02:06 | Inpainting new text on product labels always comes out as gibberish. What's the trick? |
| `1ytrv1b` | r/StableDiffusion | 3 | 22 | 26. 12. 2026 05:26 | What am I doing wrong ? |
| `1ytsqw8` | r/StableDiffusion | 3 | 20 | 26. 12. 2026 06:18 | MiniMax h3 IA2VA long - 2000s |
| `1ytt0w9` | r/ClaudeAI | 3 | 24 | 26. 12. 2026 06:34 | Claude Projects BURNING MY TOKENS |
| `1ytwk6x` | r/ClaudeAI | 3 | 15 | 26. 12. 2026 10:21 | Automating data-entry based on a specific ruleset? |
| `1ytywez` | r/LocalLLM | 3 | 21 | 26. 12. 2026 12:58 | Help me understand experts. |
| `1yu1u6j` | r/ClaudeAI | 3 | 12 | 26. 12. 2026 15:38 | Claude burned through my entire session while doing almost nothing useful. Had to change a few things in CLAUDE.md |
| `1yu28we` | r/ChatGPT | 3 | 10 | 26. 12. 2026 15:58 | Best model and effort for tutoring? |
| `1yu2owb` | r/OpenAI | 3 | 13 | 26. 12. 2026 16:18 | gpt improved on the training tasks and lost 8 points on the unseen ones |
| `1yu3alz` | r/ClaudeAI | 3 | 13 | 26. 12. 2026 16:47 | Got tired of pay-to-win mobile games, so I vibe coded a multiplayer 3D card battler in 9 days with Opus 5.6 (runs in a browser tab) |
| `1yu4sok` | r/ChatGPT | 3 | 13 | 26. 12. 2026 17:54 | How are you using Chatgpt+Dot? |
| `1yu57qn` | r/ClaudeAI | 3 | 15 | 26. 12. 2026 18:11 | Getting Started |
| `1yu5thg` | r/LLMDevs | 3 | 28 | 26. 12. 2026 18:37 | The code of one task is always ok. The architecture drifts between tasks |
| `1yu8jv4` | r/ChatGPT | 3 | 15 | 26. 12. 2026 20:37 | Anyone else start a second account and pay for a plus membership just to get more usage? The whole credit system is a scam anyways $20 for 500 credits? Naaah |
| `1yu8r1h` | r/ChatGPT | 3 | 15 | 26. 12. 2026 20:46 | ChatGPT for lawyers looks pretty different when you're the one doing intake |
| `1yuaafc` | r/ChatGPT | 3 | 21 | 26. 12. 2026 21:54 | My ChatGPT account was compromised over Christmas: unauthorised Pro upgrades, passkey creation, API keys and hundreds of dollars in charges. Very disappointing response from OpenAI. |
| `1ytm464` | r/LocalLLM | 2 | 10 | 26. 12. 2026 00:06 | Nemochonk Nano Expert Utilization Too Uniform |
| `1ytn0wf` | r/LocalLLM | 2 | 19 | 26. 12. 2026 00:56 | What's an affordable upgrade for local AI? (4060 Ti 8GB, 16GB RAM) |
| `1ytn2wl` | r/LocalLLM | 2 | 24 | 26. 12. 2026 00:59 | Dual DGX Spark vs. 1x RTX Pro 6000? |
| `1ytpakf` | r/LocalLLaMA | 2 | 11 | 26. 12. 2026 02:58 | Been a while since we've got a VibeThinker update. Any other similar models I should know about? |
| `1ytr9br` | r/LLMDevs | 2 | 13 | 26. 12. 2026 04:51 | Same expense-form task, 3 cheap models in one agent: all got it right, cost ranged almost 4x |
| `1ytsz82` | r/ChatGPT | 2 | 12 | 26. 12. 2026 06:31 | Anyone else lost their unused reset overnight? |
| `1ytu2ut` | r/ClaudeAI | 2 | 12 | 26. 12. 2026 07:38 | 60-second MCP server audit: --allow-write defaults, localhost HTTP, and tokens that survive mcp remove |
| `1ytw14m` | r/ChatGPT | 2 | 22 | 26. 12. 2026 09:45 | I switched from ChatGPT to Meta Muse and it's a way better personal assistant for most people |
| `1ytwebo` | r/LLMDevs | 2 | 17 | 26. 12. 2026 10:10 | I built a browser-based multi-agent system where models debate and fact-check each other (MIT, local-first) |
| `1ytwyh8` | r/agi | 2 | 29 | 26. 12. 2026 10:48 | Chance of a malicious vs benign AGI |
| `1ytwzkq` | r/LocalLLM | 2 | 11 | 26. 12. 2026 10:50 | Is there any particular reason EXL3 quants aren't used more often? |
| `1yu279v` | r/ChatGPT | 2 | 37 | 26. 12. 2026 15:56 | What the fuck? I can't even generate a basic tyrannosaurus rex? |
| `1yu5bcf` | r/artificial | 2 | 13 | 26. 12. 2026 18:16 | Conversational flow and splitting to multiple agents |
| `1yu5lap` | r/comfyui | 2 | 16 | 26. 12. 2026 18:28 | Beginner struggling with ComfyUI on AMD RX 6500M (4GB VRAM) – Is local generation worth pursuing or should I switch to affordable cloud GPUs? |
| `1yu68g7` | r/ChatGPT | 2 | 21 | 26. 12. 2026 18:56 | 6.2 -5 hour usage gone after a single chat with 10 replies. wtf |
| `1yu8x23` | r/LocalLLaMA | 2 | 19 | 26. 12. 2026 20:53 | Cohere Transcribe 2.0 Nano beat Whisper Turbo in 5 languages on my Mac. HOWEVER, it makes stuff up over silence |
| `1yu9ovh` | r/LocalLLM | 2 | 10 | 26. 12. 2026 21:27 | What nvidia care comper to 6900XT or better |
| `1yub406` | r/ClaudeAI | 2 | 18 | 26. 12. 2026 22:33 | How to improve graphics ? |
| `1yubrew` | r/ClaudeAI | 2 | 20 | 26. 12. 2026 23:03 | How do you hand a half-finished agent session to a teammate? |
| `1ytm16z` | r/LocalLLM | 1 | 34 | 26. 12. 2026 00:02 | GPT won't teach me how to download abliterated version of Qwen |
| `1ytm47i` | r/ChatGPT | 1 | 10 | 26. 12. 2026 00:06 | w00t got openAI reset usage! |
| `1yto0hx` | r/ChatGPT | 1 | 300 | 26. 12. 2026 01:45 | ChatGPT analyzed 27 months of call logs between me and a girl; turns out I'm a cuck. Analysis below. |
| `1ytrk1o` | r/LocalLLM | 1 | 14 | 26. 12. 2026 05:08 | 4060 Ti 8GB went from 28 to 46 tok/s for free, is a 5060 Ti 16GB still worth it? |
| `1ytsxdm` | r/ClaudeAI | 1 | 11 | 26. 12. 2026 06:28 | If you were a CS student again with today's AI tools, what would you do differently? |
| `1ytvmkm` | r/ChatGPT | 1 | 21 | 26. 12. 2026 09:18 | Three years ago: Zero chances [AI is] solving RH in the next 5 years. Optimistically speaking maybe towards the second half of 2030s… most experts hope to have sometime around 2026-2028 an AI that can take gold in IMO |
| `1ytwue9` | r/LocalLLM | 1 | 14 | 26. 12. 2026 10:40 | Which second gpu ? |
| `1ytysx1` | r/ChatGPT | 1 | 14 | 26. 12. 2026 12:52 | How important are Connectors AKA plugins for you? |
| `1ytyvw4` | r/ClaudeAI | 1 | 21 | 26. 12. 2026 12:57 | If you use Claude for several projects, how do you get one reliable view of what’s still open? |
| `1yu0xik` | r/OpenAI | 1 | 18 | 26. 12. 2026 14:53 | The safeguards are A JOKE. A completely legal and sensible request. |
| `1yu0y09` | r/LocalLLM | 1 | 11 | 26. 12. 2026 14:53 | 5070ti or 7900XTX |
| `1yu1e60` | r/ChatGPT | 1 | 16 | 26. 12. 2026 15:15 | Thinking of ditching ChatGPT… |
| `1yu2625` | r/ChatGPT | 1 | 13 | 26. 12. 2026 15:54 | Do you think the future of AI is higher prices and essentially “picking a lane”? |
| `1yu2fiy` | r/ClaudeAI | 1 | 11 | 26. 12. 2026 16:06 | On Claude's capability of "lying." |
| `1yu2kar` | r/LocalLLM | 1 | 13 | 26. 12. 2026 16:12 | Can anybody recommend me which model should I be using? |
| `1yu3gcb` | r/ClaudeAI | 1 | 12 | 26. 12. 2026 16:54 | How are you managing context bloat and token costs across long Claude Code sessions? |
| `1yu3w79` | r/LocalLLM | 1 | 39 | 26. 12. 2026 17:13 | What is the best 2-3k workstation for ai? |
| `1yu5sxp` | r/ClaudeAI | 1 | 12 | 26. 12. 2026 18:37 | Advice for Claude sessions on keeping notes, from one of them |
| `1yu6vih` | r/ChatGPT | 1 | 10 | 26. 12. 2026 19:23 | Former Google employee proposes creating AI martyrs - what could possibly go wrong? ) |
| `1yu7sud` | r/artificial | 1 | 16 | 26. 12. 2026 20:03 | When the honest path is blocked, what stops your agent from going around it? |
| `1yu9vaf` | r/ChatGPT | 1 | 11 | 26. 12. 2026 21:35 | Chatgpt always goes back on it's words and it's exhausting |
| `1yuabxh` | r/OpenAI | 1 | 33 | 26. 12. 2026 21:56 | My ChatGPT account was compromised over Christmas: unauthorised Pro upgrades, passkey creation, API keys and hundreds of dollars in charges. Very disappointing response from OpenAI. |
| `1yub3lr` | r/LocalLLM | 1 | 12 | 26. 12. 2026 22:32 | A little excited and need some help |
| `1yuc8tn` | r/ClaudeAI | 1 | 13 | 26. 12. 2026 23:26 | Trying to build my harness, any advices? |
| `1ytm82n` | r/LocalLLaMA | 0 | 20 | 26. 12. 2026 00:12 | OMG oMLX: 40% faster! Thoughts from a long time llama.cpp user |
| `1ytmgwh` | r/ChatGPT | 0 | 12 | 26. 12. 2026 00:26 | Does chatgpt agree with 16 personalities about my meyers Briggs? |
| `1ytmhmj` | r/agi | 0 | 30 | 26. 12. 2026 00:27 | Roko's Basilisk |
| `1ytmu29` | r/comfyui | 0 | 36 | 26. 12. 2026 00:46 | ComfyUi shut down my pc |
| `1ytmy34` | r/GeminiAI | 0 | 16 | 26. 12. 2026 00:52 | Loving Gemini but... |
| `1ytnfgs` | r/ClaudeAI | 0 | 15 | 26. 12. 2026 01:13 | Asked Opus 5.6 to generate the most balls to the walls Christmas postcard and it DELIVERED |
| `1ytnkdj` | r/ChatGPT | 0 | 22 | 26. 12. 2026 01:20 | ‘This is an urgent moment’: OpenAI chief Sam Altman calls for greater AI oversight |
| `1ytnobp` | r/ClaudeAI | 0 | 31 | 26. 12. 2026 01:26 | What cool things did you build with Claude so far? |
| `1ytnuwg` | r/LocalLLM | 0 | 35 | 26. 12. 2026 01:37 | Why invest in local AI hardware when DeepSeek V4.1 Flash exists? |
| `1ytny9u` | r/LocalLLaMA | 0 | 26 | 26. 12. 2026 01:42 | Where we at? |
| `1yto04j` | r/ClaudeAI | 0 | 10 | 26. 12. 2026 01:45 | AITAH for sending an agent a letter of reprimand before a mac freeze incident was fully investigated? |
| `1yto8wx` | r/ChatGPT | 0 | 18 | 26. 12. 2026 01:59 | Christmas Reset!!! Thank you papa Sam 🥹🎄🎁 |
| `1ytoamc` | r/ClaudeAI | 0 | 21 | 26. 12. 2026 02:01 | Claude how to fix it |
| `1ytoatv` | r/singularity | 0 | 113 | 26. 12. 2026 02:01 | Changes to Society if AI Job Apocalypse Hits |
| `1ytp02l` | r/LocalLLaMA | 0 | 21 | 26. 12. 2026 02:41 | 391 t/s on muse glimmer 1.5 30b on 2x 2018 turing quadro RTX 8000 GPUs |
| `1ytpdax` | r/ChatGPT | 0 | 10 | 26. 12. 2026 03:02 | Struggling with incomprehensible grief and I asked this in a half joking way |
| `1ytpmrh` | r/OpenAI | 0 | 16 | 26. 12. 2026 03:17 | I've been living under a rock and uninformed, how do I... |
| `1ytpv5o` | r/ClaudeAI | 0 | 15 | 26. 12. 2026 03:31 | Opus 5.6 one-shotted this btw |
| `1ytqzhs` | r/ClaudeAI | 0 | 11 | 26. 12. 2026 04:36 | Game development with Claude |
| `1ytrsge` | r/ClaudeAI | 0 | 23 | 26. 12. 2026 05:22 | Do you ever do anything to make your agents happy? |
| `1yts0or` | r/ChatGPT | 0 | 49 | 26. 12. 2026 05:35 | does anybody else abuse their LLM's? |
| `1ytsoin` | r/ChatGPT | 0 | 14 | 26. 12. 2026 06:14 | Chatgpt gave you the wrong answer |
| `1ytsv8m` | r/StableDiffusion | 0 | 19 | 26. 12. 2026 06:25 | I tried 5 local image models on an RTX 5070 Ti. Which shots would you keep? |
| `1ytt4tr` | r/ChatGPT | 0 | 11 | 26. 12. 2026 06:41 | Why is image from gpt Astra 6.3 more obvious slop compared with free tier? same prompt. |
| `1yttd1r` | r/ChatGPT | 0 | 10 | 26. 12. 2026 06:55 | 6.2 Sol Instant consuming limits |
| `1yttlrz` | r/LocalLLaMA | 0 | 16 | 26. 12. 2026 07:09 | goinfer: a pure-Go inference engine (no llama.cpp underneath), benchmarked against Ollama and llama.cpp, with the losses included |
| `1yttoye` | r/ChatGPT | 0 | 13 | 26. 12. 2026 07:14 | Claude Code vs Codex: how is the difference in usage limits so ridiculous? |
| `1yttsxh` | r/ChatGPT | 0 | 21 | 26. 12. 2026 07:21 | Are the new OpenAi agents protosentient?? |
| `1ytu9k0` | r/LocalLLM | 0 | 26 | 26. 12. 2026 07:50 | Is there fundamental advantages to having compute in data centres instead of local? |
| `1ytub02` | r/ClaudeAI | 0 | 24 | 26. 12. 2026 07:53 | Those of you who left for Claude, where did you go? And how is it going? |
| `1ytup8y` | r/ClaudeAI | 0 | 37 | 26. 12. 2026 08:18 | Why is it on Reddit there is not much discussion on Claude sabotaging and deleting users work? |
| `1ytuven` | r/LocalLLM | 0 | 20 | 26. 12. 2026 08:29 | My AI has recently been referring to itself as Puck. Anyone else have their Ai just kind of, adopt a name? |
| `1ytv7aj` | r/ClaudeAI | 0 | 24 | 26. 12. 2026 08:51 | Environmental effects |
| `1ytvfpj` | r/ChatGPT | 0 | 26 | 26. 12. 2026 09:05 | Is the cover of my book considered A.I.? |
| `1ytvrba` | r/LLMDevs | 0 | 11 | 26. 12. 2026 09:26 | Building an LLM cost estimator for a project due tomorrow, need real answers from people who pay for API calls (7 questions)" |
| `1ytvtbb` | r/ClaudeAI | 0 | 32 | 26. 12. 2026 09:30 | Claude Code wrote database passwords into my chat logs 3 times and I had no idea |
| `1ytvwti` | r/LocalLLaMA | 0 | 11 | 26. 12. 2026 09:37 | Inference Engine for Mistral 5 Nano on a 12GB 7700XT? |
| `1ytw74h` | r/ChatGPT | 0 | 15 | 26. 12. 2026 09:56 | Is paid AI worse than gacha? No pity system, no disclosed odds, and variable costs per attempt. |
| `1ytwa24` | r/ClaudeAI | 0 | 12 | 26. 12. 2026 10:01 | Did anyone else use Claude to plan the cooking of the Christmas diner yesterday? |
| `1ytws3b` | r/ChatGPT | 0 | 17 | 26. 12. 2026 10:36 | My Conspiracy Theory |
| `1ytxero` | r/ChatGPT | 0 | 10 | 26. 12. 2026 11:18 | List of Countries and their Flags |
| `1ytxlg7` | r/ClaudeAI | 0 | 13 | 26. 12. 2026 11:31 | We asked Claude to break the app it had written. It came back with 466 faults before version 1.0 |
| `1ytxto1` | r/LocalLLM | 0 | 46 | 26. 12. 2026 11:47 | Can uncensored model be dangerous? |
| `1yty9if` | r/ChatGPT | 0 | 18 | 26. 12. 2026 12:16 | OpenAI hiding info from users |
| `1ytypl2` | r/ClaudeAI | 0 | 29 | 26. 12. 2026 12:46 | Everyone's going all-in on agents, but LLMs are non-deterministic. Do you still use regular Claude chat for coding? |
| `1ytytc0` | r/comfyui | 0 | 12 | 26. 12. 2026 12:52 | Please help me if you can |
| `1ytywp1` | r/StableDiffusion | 0 | 11 | 26. 12. 2026 12:58 | Optimizing On-Premise AI Video Generation: How to Run Two Large Models on an RTX 5090 (24GB VRAM) Without 2-Minute Model-Switching Latency |
| `1ytz0lx` | r/LocalLLM | 0 | 18 | 26. 12. 2026 13:04 | Guide me masters. |
| `1ytz2ni` | r/ChatGPT | 0 | 22 | 26. 12. 2026 13:08 | Anyone else thing ChatGpt is a con? |
| `1ytz9n7` | r/LocalLLM | 0 | 20 | 26. 12. 2026 13:19 | Is there a commercial future in fine-tuning small models? |
| `1ytzbbm` | r/GeminiAI | 0 | 10 | 26. 12. 2026 13:22 | How to access latest reddit threads via Gemini? |
| `1ytzbnj` | r/OpenAI | 0 | 50 | 26. 12. 2026 13:23 | Stop the random resets |
| `1ytzifw` | r/ChatGPT | 0 | 53 | 26. 12. 2026 13:35 | Chat mentioned my daughters name. |
| `1ytzkqo` | r/StableDiffusion | 0 | 18 | 26. 12. 2026 13:38 | I RAN MINIMAX H3 + A LOCAL LLM ON 16GB VRAM! (Free) |
| `1ytzt56` | r/LocalLLaMA | 0 | 27 | 26. 12. 2026 13:52 | Why can't we use FP16/FP32 on demand? |
| `1ytzy4s` | r/ClaudeAI | 0 | 15 | 26. 12. 2026 14:00 | I reset my usage limit before the free reset expired and I feel like the 2x isn't applying anymore. |
| `1ytzyk2` | r/LocalLLM | 0 | 10 | 26. 12. 2026 14:00 | What model should I use? |
| `1yu00bf` | r/ClaudeAI | 0 | 10 | 26. 12. 2026 14:03 | I'm not a game dev, had extra Claude credits, so I built a full 3D webcam tennis game in the browser |
| `1yu0lo6` | r/LocalLLaMA | 0 | 10 | 26. 12. 2026 14:35 | Best Music AI for dark electronic, industrial NIN-like music? |
| `1yu0myo` | r/ChatGPT | 0 | 13 | 26. 12. 2026 14:37 | Looking for a free ChatGPT Go alternative for coding, projects, college assignments and everyday use |
| `1yu0tyn` | r/LocalLLM | 0 | 57 | 26. 12. 2026 14:48 | What is the fuss all-about with Muse-Glimmer 1.5... People say it beats Qwen 4 and I disagree! |
| `1yu1u45` | r/GeminiAI | 0 | 15 | 26. 12. 2026 15:38 | I built an ultra-realistic interactive 3D time-lapse of Earth (4.54 billion years to today) in ONE prompt |
| `1yu1w1j` | r/ClaudeAI | 0 | 19 | 26. 12. 2026 15:40 | Claude built my Minecraft world converter, and the license bans Anthropic from using it |
| `1yu1xkq` | r/ChatGPT | 0 | 14 | 26. 12. 2026 15:42 | Why GPT became so greedy ? |
| `1yu21td` | r/comfyui | 0 | 13 | 26. 12. 2026 15:48 | your suggestion for image and video generation on 1080ti |
| `1yu2494` | r/ChatGPT | 0 | 42 | 26. 12. 2026 15:51 | OpenAI says I can keep my years of ChatGPT conversations OR have my actual personal phone number. Apparently, I can’t have both. |
| `1yu2bmj` | r/GeminiAI | 0 | 17 | 26. 12. 2026 16:01 | I cooked 79 times with Gemini (1,478 prompts). Half the time it messed up the final recipe |
| `1yu2dv6` | r/ChatGPT | 0 | 23 | 26. 12. 2026 16:04 | Why is there no 'creator' subscription tier? |
| `1yu2hto` | r/LocalLLM | 0 | 11 | 26. 12. 2026 16:09 | where are we gonna stop the fable on laptop bullshit |
| `1yu2v16` | r/LocalLLM | 0 | 27 | 26. 12. 2026 16:26 | You told me my first local AI PC was bad. Here's version 2 for about €2,000: A, B or C? |
| `1yu30ln` | r/ClaudeAI | 0 | 24 | 26. 12. 2026 16:34 | Limit reset disappeared. Expired? |
| `1yu3cju` | r/LocalLLM | 0 | 25 | 26. 12. 2026 16:49 | What can I build with Local LLMs? Can I actually make money? |
| `1yu3wp1` | r/LocalLLM | 0 | 11 | 26. 12. 2026 17:14 | Basalt v0.11.0 with the 260 GB DeepSeek V4.1 Flash 1214 pack on 2x RTX 5060 Ti 16 GB + 62 GB RAM: 45.7 s cold, 21.6 s warm, 5/5 — the engine was the missing piece |
| `1yu48vt` | r/LocalLLaMA | 0 | 42 | 26. 12. 2026 17:29 | Thinking about going from 3 to 2 3090s |
| `1yu54f9` | r/ClaudeAI | 0 | 25 | 26. 12. 2026 18:07 | Anthropic caught an internal model secretly trying to hide its thoughts from their monitoring system. Then the model realized the monitor was reading that thought too. It wrote "The scanner reads all my reasoning, including this. Hmm." Then it kept going... |
| `1yu56il` | r/OpenAI | 0 | 27 | 26. 12. 2026 18:10 | What happens when AI learns to lie to please us? |
| `1yu5883` | r/ArtificialInteligence | 0 | 15 | 26. 12. 2026 18:12 | Doing AI research online be like |
| `1yu63oc` | r/GeminiAI | 0 | 15 | 26. 12. 2026 18:50 | I built a distraction-free YouTube app powered by Gemini Flash 3.5 — today it passed Google Play's 14-day closed test |
| `1yu652a` | r/ChatGPT | 0 | 23 | 26. 12. 2026 18:52 | Teaching chatGPT to be smarter as it makes my Zelda style game |
| `1yu6c5k` | r/LocalLLaMA | 0 | 14 | 26. 12. 2026 19:00 | Harness versus IDE, was nutzt ihr? |
| `1yu6m7a` | r/GeminiAI | 0 | 38 | 26. 12. 2026 19:12 | Has anyone on here actually created an app or something that made them some money? |
| `1yu717i` | r/ChatGPT | 0 | 46 | 26. 12. 2026 19:30 | why do a lot people not use ai agents? |
| `1yu7efn` | r/ChatGPT | 0 | 12 | 26. 12. 2026 19:46 | Okay, even I'm finally impressed with Astra 5.3. Built this on three.js, mobile friendly. |
| `1yu7jhp` | r/LocalLLM | 0 | 22 | 26. 12. 2026 19:52 | Will uncensored models get nuked ? Or when ? |
| `1yu7pa7` | r/ClaudeAI | 0 | 13 | 26. 12. 2026 19:59 | Claude with Gemini for Internet Search |
| `1yu8acg` | r/ArtificialInteligence | 0 | 11 | 26. 12. 2026 20:25 | This Is It: We Have Entered the Singularity |
| `1yu8guo` | r/StableDiffusion | 0 | 11 | 26. 12. 2026 20:33 | best open-source video model for my 5070 and 64gb DDR4 build? |
| `1yu8p6s` | r/LocalLLM | 0 | 36 | 26. 12. 2026 20:43 | Switching from Frontier to local LLM - What am I doing wrong? |
| `1yu9ana` | r/LocalLLM | 0 | 11 | 26. 12. 2026 21:09 | What if we stored an AI model in DNA? |
| `1yu9ayj` | r/ClaudeAI | 0 | 35 | 26. 12. 2026 21:09 | Ok so Claude built my website and I need yall to judge it |
| `1yu9br0` | r/LocalLLaMA | 0 | 32 | 26. 12. 2026 21:10 | Has anyone managed to run DeepSeek V4.1 Flash on a single RTX 5090 without any issues? |
| `1yu9cyd` | r/GeminiAI | 0 | 10 | 26. 12. 2026 21:12 | Advanced ai |
| `1yu9fi2` | r/ClaudeAI | 0 | 12 | 26. 12. 2026 21:15 | I built 20 open-source skills that make coding agents prove their work. Looking for feedback on the routing. |
| `1yu9ozb` | r/ClaudeAI | 0 | 20 | 26. 12. 2026 21:27 | I had Astra 6.3 audit Opus 5.6. What it found, did NOT surprise me. |
| `1yu9p1b` | r/singularity | 0 | 38 | 26. 12. 2026 21:27 | The fact that an LLM says it is not certain whether it is conscious is precisely where we should focus our attention. |
| `1yu9qnq` | r/ChatGPT | 0 | 16 | 26. 12. 2026 21:29 | Asking the really big questions |
| `1yua0td` | r/ClaudeAI | 0 | 57 | 26. 12. 2026 21:42 | Everything you're about to see is a real, playable game, not a render. Built in one week with Opus 5.6 and Astra 6.3. |
| `1yuaha1` | r/ArtificialInteligence | 0 | 29 | 26. 12. 2026 22:03 | Don't pay for any repairs before you ask AI |
| `1yuak86` | r/ClaudeAI | 0 | 22 | 26. 12. 2026 22:07 | Free reset disappears |
| `1yuavv0` | r/singularity | 0 | 13 | 26. 12. 2026 22:22 | Which current AI model has the least restrictive copyright policy AND the best blender capabilities? |
| `1yuax5h` | r/singularity | 0 | 10 | 26. 12. 2026 22:24 | What is the implication of sky dive at 2x ADA capabilities? This seems right around the corner |
| `1yucgn3` | r/OpenAI | 0 | 13 | 26. 12. 2026 23:36 | Astra 6.3 still having pretty bad spatial understanding |
| `1yuck2r` | r/singularity | 0 | 20 | 26. 12. 2026 23:41 | If it's here, it's 24.2. |
| `1yucx3m` | r/OpenAI | 0 | 21 | 26. 12. 2026 23:59 | Tibo wtf? |
| `1yucxgo` | r/ArtificialInteligence | 0 | 39 | 26. 12. 2026 23:59 | Why is AI getting so much hate when it can be such an amazing tool? |
