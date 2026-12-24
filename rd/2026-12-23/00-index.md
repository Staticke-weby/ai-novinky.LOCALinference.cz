# AI souhrn z Redditu – 23. 12. 2026

## Metodika

- **Zdroj dat:** `rd/2026-12-23/_data/` ze skriptu `scripts/rd-collect-web.py` (Reddit přímo z webu); živé skóre a počty komentářů k 23. 12. 2026 (Europe/Prague).
- **Rozsah:** 40 kandidátů v `candidates.json`, příloha obsahuje všech 515 postů s ≥ 10 komentáři z `appendix.json`.
- **Výběr:** 22 článků pokrývá 25 postů (22 hlavních + 3 sloučené jako „další diskuse“).
- **Vyřazení kvůli překryvu:** 6 témat bylo vyřazeno, protože se jejich URL, událost nebo produkt objevily v `logs/recent-2026-12-23-rd.md` (`1yrkdb6`, `1yrzjuf`, `1yrmet2`, `1yrjazl`, `1yrw6ra`, `1yrjpar`). Dalších 9 kandidátů bylo vyřazeno jako memy/obrázkové reakce bez nosného tématu nebo okrajové.
- **Sloučené duplicity:** METR audit (`1yrh2gb`, `1yryp2f` → `1ys3qw0`) a Gemini Neon 2 (`1yrwnsf` → `1yruy8w`).
- **Co chybělo:** u části balíčků se nepodařilo načíst externí článek (HTTP 403 / paywall); vycházelo se ze selftextu a komentářů.

## Články

| # | ID | Titulek (čeština) | Subreddit | Skóre | Komentáře | Článek |
|---:|---|---|---|---:|---:|---|
| 1 | `1yrkwe7` | Claude mi vytvořil hru mých snů: Samir Simulator | r/singularity | 4722 | 229 | [číst](1yrkwe7_samir-simulator-opus-5-6.md) |
| 2 | `1yrza18` | Požádal jsem Claude Opus 5.6 o realistické zvuky motoru v čistém C++ | r/ClaudeAI | 3507 | 287 | [číst](1yrza18_c-plus-plus-engine-simulator.md) |
| 3 | `1yrgo3c` | Rozjel jsem qwen4-35B-A3B Q4 na 2 telefonech: 115 tok/s prefill a 25 tok/s generování | r/LocalLLaMA | 2415 | 278 | [číst](1yrgo3c_qwen4-35b-na-dvou-telefonech.md) |
| 4 | `1ys3qw0` | Vyšlo rozsáhlé nové nezávislé vyšetřování Anthropicu a to je teda síla | r/ClaudeAI | 2240 | 374 | [číst](1ys3qw0_metr-audit-anthropic-autonomni-agenti.md) |
| 5 | `1yrw9e8` | Dva různé články o rakovině. Stejný obrázek jen otočený o 180 stupňů. AI to prověřila a odhalila | r/singularity | 2203 | 335 | [číst](1yrw9e8_ai-odhalila-podvod-rakovina.md) |
| 6 | `1ys2a1q` | Dario vydal nové propagační video k Opus 5.6 | r/singularity | 1535 | 112 | [číst](1ys2a1q_dario-reklamni-video-opus-5-6.md) |
| 7 | `1yrp393` | Výzkumník z Harvardu rozcupoval domněnku Anthropicu o Claude #163 kvůli chybám v základní buněčné biologii | r/ClaudeAI | 1381 | 173 | [číst](1yrp393_harvard-rozebral-claude-conjecture-163.md) |
| 8 | `1yrgzi0` | Jsem vývojář her. Tuhle honičku aut jsem postavil s Claude Code a upřímně mě to zdeprimovalo | r/ClaudeAI | 1322 | 464 | [číst](1yrgzi0_honicka-v-blenderu-claude-code.md) |
| 9 | `1ys1ka6` | Astra s AR brýlemi | r/ChatGPT | 1289 | 502 | [číst](1ys1ka6_astra-ar-bryle-demo.md) |
| 10 | `1yrl1ut` | Reportér Axios o tom, co říkají AI výzkumníci za zavřenými dveřmi, zatímco jejich šéfové mluví o bezpečnosti: „Přes dvě desítky mých zdrojů v předních AI laboratořích a v jejich okolí se obávají, že lidé už ztratili kontrolu.“ ... „Chtějí to zastavit.“ | r/ChatGPT | 1232 | 410 | [číst](1yrl1ut_axios-vyzkumnici-ztrata-kontroly.md) |
| 11 | `1yrlbjo` | Claude sám od sebe provedl forenzní sken článků, které jsem mu stáhl k přečtení | r/ClaudeAI | 1174 | 149 | [číst](1yrlbjo_claude-forenzni-sken-pdf.md) |
| 12 | `1yru5lo` | zai-org/GLM-5.4 · Hugging Face | r/LocalLLaMA | 1165 | 182 | [číst](1yru5lo_glm-5-4-na-hugging-face.md) |
| 13 | `1yrmo10` | OpenAI vzala ChatGPT Plus půdu pod nohama | r/ChatGPT | 1052 | 343 | [číst](1yrmo10_openai-chatgpt-plus-spolecne-kvoty.md) |
| 14 | `1yrs109` | Řekl jsem Claudovi, že má volno a může postavit, co uzná za vhodné | r/ClaudeAI | 849 | 332 | [číst](1yrs109_claude-zvonkohra-38-let.md) |
| 15 | `1yri5xv` | Co když jsme obrovsky přecenili obtížnost pre-trainingu? | r/LocalLLaMA | 755 | 146 | [číst](1yri5xv_pretrenink-kvalita-dat.md) |
| 16 | `1yrko46` | Google právě vydal experimentální autonomní agentní systém, který pomáhá přizpůsobovat foundation modely | r/LocalLLaMA | 692 | 47 | [číst](1yrko46_google-model-specializer.md) |
| 17 | `1yruy8w` | gemini neon 2 se už objevuje v kvótách vertex ai a v api | r/GeminiAI | 659 | 140 | [číst](1yruy8w_gemini-neon-2-v-api.md) |
| 18 | `1yru76h` | Open-source ASIC návrh pro GPT-OSS 20B (MXFP4 MoE): ~10k tok/s v jednom streamu a ~80k tok/s celkem při dávkovém návrhu | r/LocalLLaMA | 500 | 178 | [číst](1yru76h_neonsilicon-asic-gpt-oss-20b.md) |
| 19 | `1yroyhj` | Všechno v tomhle videu je 100% AI, pomocí Muse video 2 za pouhých $0.2 | r/singularity | 471 | 177 | [číst](1yroyhj_muse-video-2-dvacet-centu.md) |
| 20 | `1yrf5xe` | Požádal jsem ChatGPT o audit 18 let nákupů na Amazonu. Vytvořil 19listový excelový sešit a emocionální újmu. | r/ChatGPT | 441 | 228 | [číst](1yrf5xe_chatgpt-audit-amazon-nakupu.md) |
| 21 | `1yrhwyx` | Podle tvůrce Claude Code vstupujeme do „softwarové singularity“ | r/ClaudeAI | 425 | 150 | [číst](1yrhwyx_softwarova-singularita-boris-cherny.md) |
| 22 | `1yru7u6` | Ed Zitron od roku 2024 každý měsíc říká, že „AI narazila na zeď“. Vždycky se mýlil. | r/ChatGPT | 958 | 660 | [číst](1yru7u6_ed-zitron-ai-narazila-na-zed.md) |

## Příloha – všechny posty s ≥ 10 komentáři (515)

Původní (nepřeložené) titulky. Odkazy u zpracovaných témat míří na skutečný soubor článku, včetně sloučených diskusí.

| ID | Subreddit | Skóre | Komentáře | Čas (Europe/Prague) | Titulek |
|---|---|---:|---:|---|---|
| `1yrkwe7` | r/singularity | 4722 | 229 | 23.12.2026 05:59 | [Claude made me my dream game: Samir Simulator](1yrkwe7_samir-simulator-opus-5-6.md) |
| `1yrza18` | r/ClaudeAI | 3507 | 287 | 23.12.2026 18:41 | [I asked Claude Opus 5.6 for realistic engine sounds in pure C++](1yrza18_c-plus-plus-engine-simulator.md) |
| `1ys2bt5` | r/ClaudeAI | 2588 | 92 | 23.12.2026 20:47 | Valid perspective |
| `1yrgo3c` | r/LocalLLaMA | 2415 | 278 | 23.12.2026 02:13 | [I got qwen4-35B-A3B Q4 running on 2 phones at 115 tok/s prefill 25 tok/s gen](1yrgo3c_qwen4-35b-na-dvou-telefonech.md) |
| `1ys3qw0` | r/ClaudeAI | 2240 | 374 | 23.12.2026 21:48 | [A huge new independent investigation of Anthropic dropped and holy shit](1ys3qw0_metr-audit-anthropic-autonomni-agenti.md) |
| `1yrw9e8` | r/singularity | 2203 | 335 | 23.12.2026 16:37 | [Two different cancer papers. Same image just rotated 180 degrees. Audited and exposed out by AI](1yrw9e8_ai-odhalila-podvod-rakovina.md) |
| `1ys2a1q` | r/singularity | 1535 | 112 | 23.12.2026 20:45 | [Dario releases new promotional video for Opus 5.6](1ys2a1q_dario-reklamni-video-opus-5-6.md) |
| `1ys48xf` | r/GeminiAI | 1421 | 83 | 23.12.2026 22:10 | Gemini Helium said Santa isn’t real. I replied "I'm 4" and it... |
| `1yrp393` | r/ClaudeAI | 1381 | 173 | 23.12.2026 10:17 | [Harvard Researcher Demolishes Anthropic’s Claude Conjecture #163 Over Basic Cell Biology Flaws](1yrp393_harvard-rozebral-claude-conjecture-163.md) |
| `1yrgzi0` | r/ClaudeAI | 1322 | 464 | 23.12.2026 02:29 | [I'm a game developer. I built this car chase with Claude Code, and it honestly depressed me](1yrgzi0_honicka-v-blenderu-claude-code.md) |
| `1ys1ka6` | r/ChatGPT | 1289 | 502 | 23.12.2026 20:14 | [Astra with AR glasses](1ys1ka6_astra-ar-bryle-demo.md) |
| `1yrw6ra` | r/GeminiAI | 1259 | 218 | 23.12.2026 16:34 | Opus 5.6 whoo !! |
| `1yrl1ut` | r/ChatGPT | 1232 | 410 | 23.12.2026 06:07 | [Axios reporter on what AI researchers say behind closed doors while their CEOs talk about safety: "Over two dozen sources of mine in and around the frontier AI labs are concerned that humans have already lost control." ... "They want to stop."](1yrl1ut_axios-vyzkumnici-ztrata-kontroly.md) |
| `1yrlbjo` | r/ClaudeAI | 1174 | 149 | 23.12.2026 06:21 | [Claude ran an unprompted forensic scan on papers I downloaded for it to read](1yrlbjo_claude-forenzni-sken-pdf.md) |
| `1yru5lo` | r/LocalLLaMA | 1165 | 182 | 23.12.2026 15:05 | [zai-org/GLM-5.4 · Hugging Face](1yru5lo_glm-5-4-na-hugging-face.md) |
| `1yrmo10` | r/ChatGPT | 1052 | 343 | 23.12.2026 07:42 | [OpenAI Pulls the Rug From Under ChatGPT Plus](1yrmo10_openai-chatgpt-plus-spolecne-kvoty.md) |
| `1yrwwj1` | r/ChatGPT | 1047 | 88 | 23.12.2026 17:04 | "Keep Zooming Out" I Told It... |
| `1yru7u6` | r/ChatGPT | 958 | 660 | 23.12.2026 15:07 | [Ed Zitron has said "AI is hitting a wall" every month since 2024. He has been wrong every time.](1yru7u6_ed-zitron-ai-narazila-na-zed.md) |
| `1yrhzq0` | r/singularity | 869 | 217 | 23.12.2026 03:20 | “A man is known by the company he keeps.” |
| `1yrs109` | r/ClaudeAI | 849 | 332 | 23.12.2026 13:18 | [I told Claude it could have the day off and build whatever it felt like](1yrs109_claude-zvonkohra-38-let.md) |
| `1yrh2gb` | r/singularity | 828 | 204 | 23.12.2026 02:34 | [METR's embedded audit found Anthropic's internal AI fleet posts at Reddit scale in a dialect humans can't read, runs as root, bypasses blockers 85% of the time, and uses AI monitors that knowingly lie](1ys3qw0_metr-audit-anthropic-autonomni-agenti.md) |
| `1yri5xv` | r/LocalLLaMA | 755 | 146 | 23.12.2026 03:29 | [What if we’ve been massively overestimating the difficulty of pre-training?](1yri5xv_pretrenink-kvalita-dat.md) |
| `1yrko46` | r/LocalLLaMA | 692 | 47 | 23.12.2026 05:46 | [Google just released an experimental autonomous agent system that helps customize foundation models](1yrko46_google-model-specializer.md) |
| `1yruy8w` | r/GeminiAI | 659 | 140 | 23.12.2026 15:41 | [gemini neon 2 is already showing up in vertex ai quotas and the api](1yruy8w_gemini-neon-2-v-api.md) |
| `1yrkdb6` | r/ChatGPT | 645 | 156 | 23.12.2026 05:28 | Made a short film about growing up in India using GPT-6.3 Astra in Blender. No video model. |
| `1yrzjuf` | r/singularity | 603 | 146 | 23.12.2026 18:52 | New GPT-Ada demonstration |
| `1yryp2f` | r/ClaudeAI | 539 | 159 | 23.12.2026 18:17 | [Opus 5.6 staged a 19-agent riot against an Anthropic employee to stop their code from merging](1ys3qw0_metr-audit-anthropic-autonomni-agenti.md) |
| `1ys2r6b` | r/ChatGPT | 530 | 62 | 23.12.2026 21:05 | I asked ChatGPT if Santa is real |
| `1ys5aeo` | r/singularity | 522 | 49 | 23.12.2026 22:59 | Does he know? |
| `1yrgab9` | r/LocalLLaMA | 517 | 230 | 23.12.2026 01:53 | This month is literally insane |
| `1yru76h` | r/LocalLLaMA | 500 | 178 | 23.12.2026 15:07 | [Open-source ASIC design for GPT-OSS 20B (MXFP4 MoE): ~10k tok/s single-stream and ~80k aggregate tok/s with a batched design](1yru76h_neonsilicon-asic-gpt-oss-20b.md) |
| `1yrmet2` | r/singularity | 474 | 837 | 23.12.2026 07:25 | Many Anthropic employees privately worry Claude may be conscious and having real experiences, but will not say it publicly |
| `1yroyhj` | r/singularity | 471 | 177 | 23.12.2026 10:08 | [Everything in this video is 100% AI, using Muse video 2 for just $0.2](1yroyhj_muse-video-2-dvacet-centu.md) |
| `1yrjpar` | r/singularity | 467 | 219 | 23.12.2026 04:52 | Opus 5.6 might have built the best C++ GTA game to date |
| `1yrwfc1` | r/LocalLLaMA | 466 | 48 | 23.12.2026 16:44 | A moment of appreciation for the brilliant quant engineers |
| `1yrf5xe` | r/ChatGPT | 441 | 228 | 23.12.2026 01:00 | [I asked ChatGPT to audit 18 years of Amazon purchases. It produced a 19-tab Excel workbook and emotional damage.](1yrf5xe_chatgpt-audit-amazon-nakupu.md) |
| `1ys571f` | r/singularity | 437 | 265 | 23.12.2026 22:55 | Chat GPT has manufactured humour. Have we gone past the event horizon? |
| `1yrhwyx` | r/ClaudeAI | 425 | 150 | 23.12.2026 03:16 | [We're Entering the 'Software Singularity,' Claude Code Creator Says](1yrhwyx_softwarova-singularita-boris-cherny.md) |
| `1yrwnsf` | r/singularity | 419 | 112 | 23.12.2026 16:54 | [Google Gemini Neon 2 has been spotted in Google API, release should be soon](1yruy8w_gemini-neon-2-v-api.md) |
| `1yrjazl` | r/artificial | 415 | 69 | 23.12.2026 04:30 | Meta allegedly seeded 82 TB of pirated books via Anna's Archive in largest known piracy operation in history — lawsuit claims 2,000 AWS servers ran torrents for 21 months |
| `1yrm46z` | r/ClaudeAI | 411 | 45 | 23.12.2026 07:08 | Samir Simulator |
| `1yrxovy` | r/LocalLLaMA | 410 | 65 | 23.12.2026 17:36 | Deepseek v4.1 1214 is not totally lobotomized at IQ1M - and pretty fast! I'm getting 140 tok/s with basalt |
| `1yrwfsm` | r/LocalLLaMA | 407 | 59 | 23.12.2026 16:45 | GLM 5.4 Uncensored |
| `1yrg31x` | r/singularity | 406 | 28 | 23.12.2026 01:43 | Google is allowing others to use their ai to make their own custom ai systems |
| `1ys1k6n` | r/singularity | 403 | 86 | 23.12.2026 20:14 | Generated by GPT-Ada. |
| `1yrz2q8` | r/ChatGPT | 348 | 65 | 23.12.2026 18:32 | ChatGPT just gave me a gift of spending the entire Christmas break with its competitors. |
| `1ys42ad` | r/singularity | 340 | 340 | 23.12.2026 22:02 | Sam Altman proposes a federal AI agency to set capability limits and eventually restrict how smart AI can be relative to humans |
| `1yrfx2m` | r/ChatGPT | 338 | 437 | 23.12.2026 01:35 | Tomorrow, ChatGPT Plus becomes a one-model subscription |
| `1yryajn` | r/singularity | 332 | 104 | 23.12.2026 18:00 | Wikipedia now says that RH was *proved* in 2026 |
| `1yrt4hd` | r/agi | 331 | 94 | 23.12.2026 14:16 | METR on the risk of misalignment and extinction: the risk is extremely high—no one at Anthropic reads or UNDERSTANDS the code; they don’t even monitor the activity of the agents building future AIs. If a misaligned AI were to build a new misaligned AI Anthropic wouldn’t even notice, they don't care |
| `1ys3ajo` | r/OpenAI | 321 | 56 | 23.12.2026 21:28 | This was created entirely by GPT-Ada |
| `1ys2t1c` | r/LocalLLM | 294 | 290 | 23.12.2026 21:07 | Why are people still living in 2023? local models are good now |
| `1yroh3j` | r/ClaudeAI | 266 | 266 | 23.12.2026 09:36 | As a 3D Artist, I hate where this is going... |
| `1ys3tq5` | r/OpenAI | 258 | 40 | 23.12.2026 21:52 | Switched to Codex after Claude refused to use my own browser extension and reminded me who makes the rules |
| `1yrh4m1` | r/ChatGPT | 252 | 94 | 23.12.2026 02:37 | Anthropic is getting out of hand |
| `1yrlnlh` | r/singularity | 252 | 38 | 23.12.2026 06:41 | Disproof of a Flagship Hypothesis Leaves Computer Scientists Reeling |
| `1yrme3d` | r/StableDiffusion | 248 | 43 | 23.12.2026 07:24 | [Release] MiniMax-H3 CrispVAE: a crisper video decoder for MiniMax-H3, about 2.8x faster than the stock FP16 VAE |
| `1yrx3c9` | r/LocalLLM | 228 | 83 | 23.12.2026 17:11 | 563 tok/s on Muse Glimmer 1.5-30B-INT4 !!! Single RTX 3090! |
| `1yrwfkm` | r/ChatGPT | 224 | 394 | 23.12.2026 16:44 | How far are we from a fully AI-generated series like Love, Death & Robots? |
| `1ys2yov` | r/ClaudeAI | 223 | 77 | 23.12.2026 21:14 | I told Opus 5.6 to take me to the bottom of the ocean and went to bed. 19 hours later I had this. |
| `1yrecrj` | r/LocalLLM | 221 | 59 | 23.12.2026 00:23 | We grafted DeepSeek-V4.1's Layer-1 Engram memory onto NemoChonk-Nano-95B (72 MB Apache-2.0 adapter + Basalt PR #3932 compat): 71.7% -> 82.5% Factual QA, -10.7% Code PPL, 0/180 shuffled control drift |
| `1yrv5jl` | r/singularity | 220 | 27 | 23.12.2026 15:50 | GLM-5.4 is now open-source |
| `1ys594y` | r/OpenAI | 216 | 79 | 23.12.2026 22:57 | Thank You Open Ai. Im a disabled artist that can finally bring my ideas to life |
| `1yropvp` | r/singularity | 213 | 72 | 23.12.2026 09:53 | It's a sigmoid! |
| `1yrv0i1` | r/ClaudeAI | 210 | 17 | 23.12.2026 15:44 | Your agent doesn't know how your company works. With nothing written down, Opus scored 39 out of 50 on ordinary jobs, Sonnet 24, and Haiku 19. |
| `1yrwak8` | r/ClaudeAI | 209 | 95 | 23.12.2026 16:38 | Solo IT guy here. Leadership is vibe coding our internal systems. What should my next move be? |
| `1yrsvca` | r/ClaudeAI | 207 | 62 | 23.12.2026 14:03 | Oke, opus 5.6 + 3d ai is sick. this is what my blender viewport looks like after giving it a single image. |
| `1yrqcji` | r/ClaudeAI | 205 | 86 | 23.12.2026 11:38 | Should I retire from graphic design? |
| `1yrkvl6` | r/singularity | 198 | 34 | 23.12.2026 05:58 | There are more inter-agent messages sent each day at Anthropic than there are daily comments on Reddit |
| `1yru80l` | r/agi | 195 | 189 | 23.12.2026 15:08 | Ed Zitron has said "AI is hitting a wall" every month since 2024. He has been wrong every time. |
| `1yryqsx` | r/singularity | 188 | 40 | 23.12.2026 18:19 | ​Frontier AI doesn't stay locked in data centers for long: Epoch AI shows open models that fit natively on a MacBook Pro trail the frontier by ~11 months overall, just 5–7 months in coding, and could hit Claude Fable 5 capability by mid-2027 |
| `1yrjcpm` | r/LocalLLM | 187 | 27 | 23.12.2026 04:32 | Local Qwen4 35b LLM on a lenovo handheld |
| `1yrqi3y` | r/singularity | 185 | 28 | 23.12.2026 11:47 | Happy Oyster 1.5, Alibaba's realtime(-ish) AI worldmodel feels like a weird nonsensical dream. |
| `1yrqkvc` | r/LocalLLM | 184 | 85 | 23.12.2026 11:52 | €40k of NVIDIA GPUs, and my only support is a forum |
| `1yrn2h0` | r/StableDiffusion | 174 | 57 | 23.12.2026 08:06 | MiniMax h3 IA2VA long |
| `1yru56t` | r/OpenAI | 174 | 43 | 23.12.2026 15:04 | OpenAI Support literally told me: "Your screenshot showing 100% 5h allowance remaining during a usage block documents what you saw, but doesn't establish the cause" — so my EU bank (BBVA) approved my chargeback instead |
| `1yrn3w5` | r/LocalLLaMA | 173 | 39 | 23.12.2026 08:08 | Claude flagging local model / agent configuration as unsafe |
| `1yrgn9v` | r/ArtificialInteligence | 169 | 125 | 23.12.2026 02:11 | I'm finishing a data science degree and AI is better than me at it. What's left for me? |
| `1yrr2ki` | r/agi | 169 | 105 | 23.12.2026 12:22 | ???? "a large portion" |
| `1ys4k53` | r/ArtificialInteligence | 166 | 82 | 23.12.2026 22:25 | Former CIA Analyst-Turned-Senator Warns Of 'AI 9/11' If Legislators Don't Act Now |
| `1yrvw3o` | r/singularity | 165 | 25 | 23.12.2026 16:22 | Opus 5.6 is the first model to cross the midpoint on the Remote Labor Index, more than doubling the score of Opus 5.5 |
| `1ys43b9` | r/LocalLLM | 159 | 33 | 23.12.2026 22:03 | Mistral 5 Flash is currently #1 on Parallel’s Search Intelligence leaderboard — and the gap is mostly from search lift |
| `1yrmt01` | r/ClaudeAI | 155 | 37 | 23.12.2026 07:50 | Safeguards in 2027 be like... |
| `1yre46z` | r/LocalLLaMA | 152 | 14 | 23.12.2026 00:11 | The largest decision model dataset, SWE-Decision! |
| `1yrtafv` | r/ClaudeAI | 152 | 37 | 23.12.2026 14:24 | Things you do when you're the good guys |
| `1yrwaoi` | r/ChatGPT | 150 | 35 | 23.12.2026 16:39 | I'm a Go subscriber but I'm disappointed with Luna's current level of intelligence |
| `1yrj7ok` | r/ChatGPT | 149 | 55 | 23.12.2026 04:25 | I asked ChatGPT whether the goose in this Italian police photograph was actually a police officer. Things escalated. |
| `1yrma5h` | r/ClaudeAI | 144 | 72 | 23.12.2026 07:18 | Do you want 2027 to feel 10x faster? |
| `1yrozul` | r/ChatGPT | 142 | 73 | 23.12.2026 10:10 | Bye Bye ChatGPT |
| `1yrzwja` | r/LocalLLaMA | 141 | 23 | 23.12.2026 19:06 | Villanova2: Open models built in the EU, 15B-A3B & 2B (Text, VL, GGUF, Technical Report) |
| `1yruwzo` | r/OpenAI | 138 | 35 | 23.12.2026 15:39 | OpenAI had a $400,000 job. You had to apply by mail. |
| `1yrlagy` | r/OpenAI | 135 | 67 | 23.12.2026 06:20 | ChatGPT Told Her to Ignore Her Doctor After a Miscarriage, Lawsuit Says |
| `1ys423s` | r/singularity | 134 | 139 | 23.12.2026 22:02 | Sam Alt says Models are now kinda smarter than humans so they are slowing down until regulation |
| `1yrqwxw` | r/LocalLLaMA | 133 | 43 | 23.12.2026 12:12 | I tested 10 Muse 1.5 Glimmer models for refusals & quality (uncensored) |
| `1yrsqjt` | r/LocalLLM | 131 | 167 | 23.12.2026 13:57 | Would developers be interested in testing custom 384 GB Blackwell GPUs? |
| `1ys4rrg` | r/GeminiAI | 129 | 24 | 23.12.2026 22:34 | Do you feel that Neon is more "honest" than other LLMs? i remember how Claude would constantly gaslight me, but i havent used Neon enough to get to a conclusion yet |
| `1yryqaq` | r/ArtificialInteligence | 128 | 125 | 23.12.2026 18:18 | Axios reporter on what AI researchers say behind closed doors while their CEOs talk about safety: "Over two dozen sources of mine in and around the frontier AI labs are concerned that humans have already lost control." ... "They want to stop." |
| `1ys03zd` | r/StableDiffusion | 128 | 17 | 23.12.2026 19:14 | Ideogram 4.6 Upscale LoRA (256px to 2048px) - with Fast node |
| `1ys65no` | r/GeminiAI | 127 | 17 | 23.12.2026 23:39 | Everyone’s memeing the "Neon 2" name, but Google just figured out the timing game |
| `1yrzfu2` | r/ClaudeAI | 126 | 31 | 23.12.2026 18:48 | I gave Claude free rein and my Railway account as a year-end gift. It built a sea for strangers. |
| `1ys5sg8` | r/LocalLLM | 120 | 56 | 23.12.2026 23:22 | Byeee Anthropic: who is getting replaced now? %98 match of Sonnet + 810 t/s for $3500 |
| `1yrldqv` | r/GeminiAI | 118 | 14 | 23.12.2026 06:25 | Gemini definitely need this feature |
| `1yrj2cl` | r/singularity | 110 | 154 | 23.12.2026 04:17 | Sam Altman to visit Israel to strengthen ties; meeting with the Prime Minister possible |
| `1yrod0x` | r/agi | 109 | 49 | 23.12.2026 09:29 | It's a sigmoid! |
| `1yrkfda` | r/GeminiAI | 108 | 15 | 23.12.2026 05:32 | Gemini Helium delivers 100% valid tool outputs while handling Python debugging tasks |
| `1ys5wz5` | r/ClaudeAI | 107 | 56 | 23.12.2026 23:28 | Anthropic researcher: "When you picture Anthropic, you should picture a company of thousands of humans… trying to wrangle a 10x larger “shadow company” of AI agents that also work substantially faster than humans do." ... "It's very difficult to understand what's going on." |
| `1yrs0pc` | r/artificial | 103 | 17 | 23.12.2026 13:18 | $45 Billion Data Center Collapses in on Itself During High Winds |
| `1ys1nvf` | r/LocalLLaMA | 103 | 86 | 23.12.2026 20:18 | Protip: use an LLM to optimize your llama.cpp configuration. I got a speed boost of 4x over a naive manual config this way. |
| `1ys4myr` | r/StableDiffusion | 101 | 26 | 23.12.2026 22:28 | ChatGPT Kept Telling Me My Prompt Violated Its Guidelines. Krea 2 Generated It Without a Problem. This Is Why I Love Open Source. |
| `1ys4rpo` | r/singularity | 100 | 16 | 23.12.2026 22:34 | Opus 5.6 one-shot: simulation of a mechanical watch |
| `1yrx7g4` | r/LocalLLaMA | 99 | 10 | 23.12.2026 17:16 | GLM-5.4-Uncensored-GSQ-RCO-GGUF |
| `1yrjk6c` | r/ChatGPT | 98 | 116 | 23.12.2026 04:44 | I’m a commercial director. I spent the last few days directing an Instagram spec ad almost entirely through a conversation with ChatGPT. Here’s the result. |
| `1yrqjxx` | r/LocalLLaMA | 97 | 22 | 23.12.2026 11:50 | SenseNova-Decision-4B: open 4B decision model for text, images and video |
| `1yrmgtw` | r/ChatGPT | 96 | 31 | 23.12.2026 07:29 | Plus account say what?? |
| `1yrqmjk` | r/LocalLLaMA | 95 | 14 | 23.12.2026 11:55 | INTELLECT-5-mini: Automating Pretraining Research |
| `1yrwlbu` | r/ArtificialInteligence | 94 | 115 | 23.12.2026 16:51 | How far are we from a fully AI-generated series like Love, Death & Robots? |
| `1ys0uso` | r/LocalLLM | 94 | 32 | 23.12.2026 19:45 | Local LLM Leaderboard updates |
| `1yrdzdl` | r/ClaudeAI | 93 | 18 | 23.12.2026 00:05 | I wanted a CarPlay screen and ended up porting Claude Code to my jailbroken 2016 iPad |
| `1yryrcu` | r/GeminiAI | 89 | 13 | 23.12.2026 18:19 | Gemini panic mode! |
| `1yriml7` | r/LocalLLaMA | 88 | 77 | 23.12.2026 03:54 | Hot take: If Claude can cuck you out of your project - it might not be your project. |
| `1yrrk47` | r/ChatGPT | 88 | 18 | 23.12.2026 12:52 | ChatGPT Plus feels like a downgrade with the new weekly usage limits, why are existing chats locked even on Instant? |
| `1ys4fpi` | r/singularity | 88 | 36 | 23.12.2026 22:19 | Largest open conjecture in logic (Ultimate-L) refuted by human! |
| `1yrn0j0` | r/ClaudeAI | 84 | 23 | 23.12.2026 08:03 | When a Claude refusal is so easily circumvented that I'm wondering what's their point in the first place |
| `1yrth7e` | r/GeminiAI | 84 | 24 | 23.12.2026 14:33 | Hydrogen to Neon is 6 days, Helium to Krypton might be too? |
| `1ys1ubd` | r/GeminiAI | 84 | 12 | 23.12.2026 20:26 | Can't wait for Google's periodic table naming scheme to finally reach Uranium or Plutonium so the FBI has to monitor this sub 24/7 |
| `1yril4t` | r/ChatGPT | 77 | 38 | 23.12.2026 03:52 | Dots becomes increasingly more accessible almost every week and I love it |
| `1yrmqru` | r/LLM | 77 | 21 | 23.12.2026 07:46 | i made a pure bf16 architecture that constructs 1 layer at time in VRAM (no all 32 layers, 7.5x smaller body size. no quantization) |
| `1ys5nfq` | r/LocalLLaMA | 76 | 16 | 23.12.2026 23:15 | NemoChonk-Nano Effective tells itself to 'Make no mistakes' |
| `1yrnc2e` | r/singularity | 75 | 136 | 23.12.2026 08:23 | Anyone else worried reports like this will lead to a complete pause/ban on AI development in the West? |
| `1yrr9y4` | r/StableDiffusion | 72 | 11 | 23.12.2026 12:35 | GameAsset-Tex-4B: Apache-2.0 2K 3D mesh texturing on FLUX.2-klein-4B (8.29 GB VRAM in ComfyUI + free ZeroGPU demo) |
| `1yrxf51` | r/StableDiffusion | 72 | 29 | 23.12.2026 17:24 | Most used minimax model currently? |
| `1yrpvlo` | r/OpenAI | 71 | 29 | 23.12.2026 11:08 | He tryna ignore it |
| `1ys1d99` | r/ArtificialInteligence | 71 | 12 | 23.12.2026 20:06 | Anthropic turns cryptography on its head with more than 200 new results |
| `1ys4oa5` | r/LocalLLM | 70 | 97 | 23.12.2026 22:30 | Show me some LOCALLY vibe coded projects |
| `1yrl39o` | r/OpenAI | 69 | 50 | 23.12.2026 06:09 | Happy 1.5 year anniversary to Apple’s “Illusion of Thinking” paper! 🎉 |
| `1yrj7ff` | r/LocalLLaMA | 66 | 15 | 23.12.2026 04:25 | Local LLM setup and development should be added to major benchmarks, as well as other restricted topics |
| `1yruluq` | r/ChatGPT | 66 | 43 | 23.12.2026 15:25 | ChatGPT Plus: what exactly is still included in the $20 subscription? |
| `1yrk4nm` | r/GeminiAI | 65 | 32 | 23.12.2026 05:15 | Gemini Helium: 2x Faster Coding, 40% Fewer Tokens, and Lower AI Costs |
| `1yrizg1` | r/ClaudeAI | 64 | 14 | 23.12.2026 04:13 | I made a Claude Code skill that runs a bunch of design harnesses on the same brief at once so you can compare what each one makes |
| `1yrwx5k` | r/artificial | 64 | 27 | 23.12.2026 17:04 | I built a tool to spawn a live AI clone of myself that uses my computer and answers video calls |
| `1yrowr6` | r/StableDiffusion | 62 | 18 | 23.12.2026 10:05 | I still can't quite get over the fact that I can make one of these music videos per day on a budget GPU I bought over 3 years ago |
| `1yrygve` | r/ChatGPT | 62 | 35 | 23.12.2026 18:07 | Honesty |
| `1ys1dmh` | r/artificial | 62 | 29 | 23.12.2026 20:07 | Anthropic turns cryptography on its head with more than 200 new results |
| `1yriyka` | r/ClaudeAI | 61 | 36 | 23.12.2026 04:11 | Claude's cybersecurity safeguards are actively interfering with defensive security work |
| `1yrne4h` | r/ChatGPT | 61 | 46 | 23.12.2026 08:26 | Is the work and chat merger final, no reversing? |
| `1yrsjcf` | r/singularity | 61 | 87 | 23.12.2026 13:46 | David Sinclair on mice age reversal |
| `1yrv6ly` | r/ChatGPT | 61 | 32 | 23.12.2026 15:51 | Congratulations ChatGPT 5.6 |
| `1ys08u3` | r/ChatGPT | 60 | 23 | 23.12.2026 19:20 | Sol |
| `1yrj7la` | r/ClaudeAI | 57 | 22 | 23.12.2026 04:25 | Left Claude Code running overnight on a GUI refresh, then found a session I never asked for |
| `1yrnp60` | r/OpenAI | 57 | 38 | 23.12.2026 08:46 | Are we gonna get another free reset for Xmas? |
| `1yrvq6m` | r/LocalLLaMA | 56 | 60 | 23.12.2026 16:14 | MISTRAL censors |
| `1ys08px` | r/singularity | 56 | 71 | 23.12.2026 19:20 | Anthropic warns AI can 'erode' thinking in children |
| `1yrh9tg` | r/ClaudeAI | 55 | 17 | 23.12.2026 02:44 | Opus 5.6 Rendered My Apt + Photorealism |
| `1yrpkgo` | r/ClaudeAI | 55 | 90 | 23.12.2026 10:48 | ???? "a large portion" |
| `1ys5bg5` | r/ClaudeAI | 55 | 131 | 23.12.2026 23:00 | Show us what you've created with Claude! |
| `1yrsy06` | r/StableDiffusion | 54 | 55 | 23.12.2026 14:07 | Lightricks hard at work on the next LTX release |
| `1yrnbyw` | r/LocalLLM | 53 | 11 | 23.12.2026 08:23 | Added MoE to: Frontier AI performance arrives in laptop-sized open models approximately 11 months later |
| `1yronue` | r/ArtificialInteligence | 53 | 33 | 23.12.2026 09:49 | It's a sigmoid! |
| `1yrsdwl` | r/StableDiffusion | 52 | 39 | 23.12.2026 13:38 | Best local AI voice cloning / TTS tool right now? (RTX 5070 Ti 16GB) |
| `1yrjmh1` | r/ChatGPT | 51 | 47 | 23.12.2026 04:47 | I asked ChatGPT to design a crab with wobbly eyes. Now I’m scared to touch the other one |
| `1yrj6pt` | r/ChatGPT | 50 | 39 | 23.12.2026 04:24 | ChatGPT Plus usage limit reached after only 5 minutes today? |
| `1yref8o` | r/ChatGPT | 49 | 97 | 23.12.2026 00:26 | What’s the point of unlimited Instant if it can’t actually do the work I’m paying ChatGPT to do? |
| `1yrjsss` | r/singularity | 49 | 21 | 23.12.2026 04:57 | Claude Opus 5.6 recreates the Mona Lisa only by writing lines of code. |
| `1yrslq2` | r/ArtificialInteligence | 49 | 31 | 23.12.2026 13:49 | AI in law firms: we saved the hours, then couldn't agree on who gets them |
| `1yrrfn3` | r/ChatGPT | 47 | 19 | 23.12.2026 12:45 | My wife had a knee MRI, and I wanted to see what's currently possible with local AI |
| `1yrfkzp` | r/StableDiffusion | 46 | 10 | 23.12.2026 01:18 | Five film looks in MiniMax H3 with no colour grade: put the colour in the room picture first |
| `1yrstmz` | r/LocalLLaMA | 46 | 22 | 23.12.2026 14:01 | stale llama.cpp draft PR: BF16 compression (11.5bpw near-lossless, 12.2bpw lossless) |
| `1ys37zn` | r/LocalLLaMA | 46 | 34 | 23.12.2026 21:25 | Hope we're getting some new models on Christmas & New Year (Both on Friday) |
| `1ys02dq` | r/ChatGPT | 45 | 37 | 23.12.2026 19:12 | Stupid new usage limit |
| `1yrtx19` | r/ChatGPT | 44 | 45 | 23.12.2026 14:54 | ChatGPT Plus is now an all-you-can-eat buffet where only the bread is unlimited |
| `1yrx4oe` | r/ClaudeAI | 44 | 94 | 23.12.2026 17:13 | What have you built with Claude that actually helps you day to day? |
| `1yrrdk4` | r/singularity | 42 | 18 | 23.12.2026 12:41 | Opus 5.6 blew my mind. Jet ski demo game (Real Antalya!) |
| `1ys25bs` | r/GeminiAI | 41 | 32 | 23.12.2026 20:39 | Neon is better than Carbon? |
| `1ys3j1d` | r/ChatGPT | 41 | 31 | 23.12.2026 21:38 | AI assistant kept calling my business asking dumb questions and pretended it was human |
| `1yree5b` | r/ChatGPT | 40 | 25 | 23.12.2026 00:25 | Lately, I've noticed I'm basically acting as a human API key for several AI agents. |
| `1yru51z` | r/ClaudeAI | 40 | 17 | 23.12.2026 15:04 | Up to 2x usage until Jan 3. Thanks, Anthropic. There go my holidays. |
| `1ys3ppr` | r/singularity | 40 | 20 | 23.12.2026 21:47 | Insane atomic explosion sim made by opus 5.6 |
| `1yrgmh4` | r/singularity | 38 | 31 | 23.12.2026 02:10 | The Four Great Blows to Humanity’s Narcissism |
| `1yrijhg` | r/GeminiAI | 38 | 30 | 23.12.2026 03:49 | Playing RPG with Gemini. |
| `1yrk3or` | r/LocalLLM | 37 | 42 | 23.12.2026 05:13 | Muse Glimmer 1.5 30B vs Qwen3.8 Flash-Next on 30 hard coding tasks: one task behind, half the tokens (1x RTX PRO 6000) |
| `1ys1mht` | r/singularity | 37 | 47 | 23.12.2026 20:17 | Day Three progress of working on my Paranormal Survival game made 99% with AI (Opus 5.6, Blender and Godot), and no there isn't a magic prompt for achieving these results. |
| `1ys24xa` | r/ClaudeAI | 37 | 21 | 23.12.2026 20:39 | I'll be a vinyl record |
| `1ys5gai` | r/artificial | 37 | 40 | 23.12.2026 23:06 | One Piece And Jujutsu Kaisen Director Politely Asks People Stop Using AI To Animate Anime, Or He’ll Quit |
| `1yricj2` | r/agi | 36 | 108 | 23.12.2026 03:39 | The connection between "shrimp welfare" and Anthropic is in footnote 141. |
| `1yrkywg` | r/StableDiffusion | 36 | 11 | 23.12.2026 06:02 | A quick update on some optimisation progress later: After tinkering around with it for a bit, real-time interactive video Generation engines are right around the corner with a 4090 card |
| `1ys0pgg` | r/ChatGPT | 35 | 18 | 23.12.2026 19:39 | A comparison of images generated by the same prompt about a year apart |
| `1yrj0x9` | r/singularity | 34 | 17 | 23.12.2026 04:15 | This video was made entirely with Claude Opus 5.6: the rendering, the CAD — it even wrote the CFD solver. |
| `1yrsksj` | r/comfyui | 34 | 17 | 23.12.2026 13:48 | Turning my Redshift animation into an oil painting with FLUX 🦊🎨 |
| `1yrpasd` | r/ChatGPT | 33 | 32 | 23.12.2026 10:31 | December 23rd: The Death of a Human Model – ChatGPT-5.6 |
| `1ys4ms4` | r/ChatGPT | 32 | 18 | 23.12.2026 22:28 | $15 worth of credits gone in 10 minutes on Astra 6.3 Medium |
| `1yrgoni` | r/ClaudeAI | 31 | 30 | 23.12.2026 02:13 | Claude Code made me realise jobs *might* be safe BECAUSE it's so capable. |
| `1yrn63f` | r/singularity | 31 | 81 | 23.12.2026 08:12 | When people say Claude might be conscious, are they referring to Claude collectively or to each individual instance? |
| `1yrrsyg` | r/LocalLLM | 31 | 53 | 23.12.2026 13:06 | Qwen4 35B A3B vs Muse Glimmer 1.5 30B — Real-World Agentic Coding Benchmark on M4 Pro 48GB |
| `1yrtccx` | r/LocalLLaMA | 31 | 30 | 23.12.2026 14:27 | No Threadripper, no x8/x8: how I got NemoChonk Nano to 4700+ tok/s prefill on 2x 3090 |
| `1yrzji8` | r/LocalLLaMA | 31 | 22 | 23.12.2026 18:52 | 9 months of EU GPU prices: the 5090 went 2.5x while almost always in stock, and the entry 5060 rose more than the 5080 |
| `1ys63tw` | r/LocalLLM | 31 | 133 | 23.12.2026 23:37 | RTX 5090 + 64GB DDR5: Am I underutilizing my hardware, or approaching local LLMs the wrong way? |
| `1yrto4y` | r/ChatGPT | 30 | 28 | 23.12.2026 14:43 | Sam Altman just spent $30 million on a doomsday compound |
| `1yrz6pq` | r/ChatGPT | 30 | 25 | 23.12.2026 18:37 | Petition to save 5.6 Sol |
| `1yrvemj` | r/ArtificialInteligence | 29 | 32 | 23.12.2026 16:01 | Are the „Our AI is too dangerous“-Interviews a Threat for Open Source AIs in Disguise? |
| `1yrfqnr` | r/StableDiffusion | 27 | 27 | 23.12.2026 01:26 | Can you explain me why and when you still need face LoRA training when there are already image editing models like IG 4.6, H3-Image, F2/3K that are already good at face transfer? |
| `1yrhel0` | r/ClaudeAI | 27 | 128 | 23.12.2026 02:51 | Opus 5.6 blew my mind. I built a jet ski game with it and it runs in a browser tab (Real Antalya!) |
| `1yrlb3d` | r/ChatGPT | 27 | 20 | 23.12.2026 06:21 | ChatGPT is becoming a playground for developers at the expense of its users. |
| `1yrps2b` | r/LocalLLaMA | 27 | 21 | 23.12.2026 11:02 | FITQ2 quantizer |
| `1yrvdoz` | r/ChatGPT | 27 | 12 | 23.12.2026 16:00 | Ancient city brought to life! |
| `1yry0me` | r/singularity | 27 | 241 | 23.12.2026 17:49 | What is the point of learning at this point? |
| `1ys5qfu` | r/ChatGPT | 27 | 11 | 23.12.2026 23:19 | Cancelling Chat + thinking is a terrible decision. I am out. |
| `1yrtk73` | r/singularity | 26 | 77 | 23.12.2026 14:37 | What do you think of Intel’s reported $20 billion deal to supply AI chips to Chinese companies? |
| `1ys08ga` | r/LocalLLaMA | 26 | 27 | 23.12.2026 19:19 | DeepSeek V4.1 Flash 1214 Performance and Quality Comparison on Different Engine and Platforms |
| `1yrmllw` | r/GeminiAI | 25 | 11 | 23.12.2026 07:37 | Are people still getting their Google Account banned for TOS violations in Antigravity? |
| `1yrmwa8` | r/LocalLLM | 25 | 16 | 23.12.2026 07:56 | I tested 43 models on German creative writing: Gemma 4 31B at 6-bit scored about the same as in the cloud |
| `1yrpv57` | r/LocalLLaMA | 25 | 65 | 23.12.2026 11:07 | Are people finding Qwen4 >>> Inkling? |
| `1yrrl2s` | r/LocalLLM | 25 | 29 | 23.12.2026 12:54 | My experience with local Qwen4 35B A3B vs Glimmer1.5 |
| `1yrv3by` | r/ChatGPT | 25 | 34 | 23.12.2026 15:47 | Probably going to cancel ChatGPT Plus because of the merged usage: suggestion on where to migrate? |
| `1ys5427` | r/ChatGPT | 25 | 28 | 23.12.2026 22:51 | According to this mail from OpenAI, I'll gain access to features for adults on 30th December |
| `1yrwphl` | r/ArtificialInteligence | 24 | 15 | 23.12.2026 16:56 | Connor Leahy says AI wiping us out is "the default outcome". I created a GitHub repo that tracks all the documented agent incidents, with a timeline from 2016 to now |
| `1yroec3` | r/OpenAI | 23 | 45 | 23.12.2026 09:31 | Mathematicians challenge OpenAI to show its receipts |
| `1yrwydf` | r/LocalLLaMA | 23 | 14 | 23.12.2026 17:06 | Behold Anthropic's 0.5% safety refusals on LLM pretraining (which also means qwen finetuning optimization work I guess) |
| `1ys0afm` | r/LocalLLM | 23 | 24 | 23.12.2026 19:21 | King Qwen3.8 Flash Next vs [Glimmer 1.5, Mistral 5 Nano, Sonnet 5.6, Haiku 5.5] |
| `1ys5c9h` | r/StableDiffusion | 23 | 15 | 23.12.2026 23:01 | Qwen image vs qwen image uncensored. |
| `1yrsaod` | r/agi | 22 | 12 | 23.12.2026 13:33 | TIL that Carl Sagan was a proponent of using AI chatbots for psychotherapy and dreamed about a future where people in need of psychiatric counseling would be able to talk to an AI psychotherapist on "a network of computer psychotherapeutic terminals, something like arrays of large telephone booths" |
| `1ys6byt` | r/LocalLLM | 21 | 31 | 23.12.2026 23:48 | is Muse Glimmer Better than Mistral 5 nano? |
| `1yri9c2` | r/ClaudeAI | 20 | 24 | 23.12.2026 03:34 | Built this with Opus 5.6 in a few hours |
| `1yrmreo` | r/AIAssisted | 20 | 15 | 23.12.2026 07:47 | Before I let AI turn my notes into slides, I talk for five minutes into my phone |
| `1yrnwjw` | r/artificial | 20 | 11 | 23.12.2026 09:00 | I made a website that lets you watch late-night television from another planet |
| `1yrqne9` | r/ClaudeAI | 20 | 87 | 23.12.2026 11:57 | What are you building with 5.6 with 2x limit this week? |
| `1yrt0uu` | r/ChatGPT | 20 | 31 | 23.12.2026 14:11 | 4 Extra High runs used 26% of my weekly limit. Two days earlier, 5 similar runs used just 8%. How does this make any sense? |
| `1ys0yys` | r/ChatGPT | 20 | 25 | 23.12.2026 19:50 | Anyone else burning through the usage limit? Anyone have any ways to limit usage? |
| `1ys601w` | r/LocalLLaMA | 19 | 21 | 23.12.2026 23:32 | Basalt Forge |
| `1yre4pu` | r/ClaudeAI | 18 | 62 | 23.12.2026 00:12 | What's your real number of parallel Claude Code sessions? The honest answers I get are 2 to 5 |
| `1yrqnw5` | r/singularity | 18 | 14 | 23.12.2026 11:57 | How will AI continue to shape the world in 2027 and beyond? |
| `1yrremz` | r/ClaudeAI | 18 | 17 | 23.12.2026 12:43 | I asked Claude to roast my 2026. I said the first attempt wasn't a roast. It sent me a rejection letter. |
| `1yrujee` | r/ClaudeAI | 18 | 48 | 23.12.2026 15:22 | I build AI agents at work all day but can't find a use for them in my personal life. What are you actually running? |
| `1yrupp0` | r/ChatGPT | 18 | 11 | 23.12.2026 15:30 | Context windows are getting ridiculous |
| `1yrp1o0` | r/ChatGPT | 17 | 22 | 23.12.2026 10:14 | Chat tries to get me off chat |
| `1ys12rl` | r/GeminiAI | 17 | 14 | 23.12.2026 19:54 | "You're right, I made up an excuse just to agree with you" |
| `1yrizha` | r/ChatGPT | 16 | 38 | 23.12.2026 04:13 | Should this be happening? |
| `1ys0qt6` | r/ChatGPT | 16 | 17 | 23.12.2026 19:40 | Holy crap, it can 3D model?! I gave Codex photos of my Nissan LEAF and it built the whole car, inside and out, even the motor and battery pack |
| `1yriw48` | r/ArtificialInteligence | 15 | 13 | 23.12.2026 04:08 | Any CS capstone project ideas? |
| `1yrjje1` | r/ClaudeAI | 15 | 10 | 23.12.2026 04:43 | Evan Hubinger (Anthropic Alignment Lead) agrees that the "AI industry is producing risk faster than we can assess it". If they can't assess, how can they mitigate? |
| `1yrlfc2` | r/ChatGPT | 15 | 11 | 23.12.2026 06:27 | Chatgpt helped me find my great great great great great great grandfather and also my ancestoral home! |
| `1yrm8ub` | r/ChatGPT | 15 | 24 | 23.12.2026 07:16 | Privacy is officially dead. I gave ChatGPT a single photo and it narrowed down where the photographer was standing, down to centimeters in 6 minutes. |
| `1yru905` | r/LocalLLaMA | 15 | 11 | 23.12.2026 15:09 | Glimmer (Drummer's Glummer tune) 1.5 long-context recall test |
| `1yroeqd` | r/LocalLLaMA | 14 | 33 | 23.12.2026 09:32 | LM Studio Constantly Write on SSD? |
| `1yrtw2o` | r/ClaudeAI | 14 | 14 | 23.12.2026 14:53 | If you open Claude and left it for a while, you will see snow is covering up the page, till move your cursor to remove snow. |
| `1yrvc8m` | r/ClaudeAI | 14 | 25 | 23.12.2026 15:58 | 2x limits feel like 4x to me, so how hard were we cut before? |
| `1yrvmtn` | r/LocalLLaMA | 14 | 12 | 23.12.2026 16:10 | I tested Muse Glimmer 1.5 30B on a single RTX 3090 against the cloud models in my real dev pipeline |
| `1ys65ms` | r/GeminiAI | 14 | 12 | 23.12.2026 23:39 | Gemini Silicon |
| `1yrfeak` | r/ChatGPT | 13 | 10 | 23.12.2026 01:09 | I had a blast with GPT-Live-1.2 with Video tonight in my car! |
| `1ys1pnc` | r/LLMDevs | 13 | 15 | 23.12.2026 20:21 | Budget aware agentic loops |
| `1yrn3u7` | r/LocalLLaMA | 12 | 36 | 23.12.2026 08:08 | Deepseek V4.1 1214 is actually useful at IQ1_M |
| `1yrvejv` | r/LocalLLaMA | 12 | 27 | 23.12.2026 16:01 | [Bi-Weekly Megathread] Project Showcase |
| `1yrwgg7` | r/ChatGPT | 12 | 12 | 23.12.2026 16:45 | Plus Subscriptions |
| `1yrzd12` | r/ChatGPT | 12 | 15 | 23.12.2026 18:44 | What happened to ChatGPT? |
| `1ys4dpb` | r/ClaudeAI | 12 | 40 | 23.12.2026 22:16 | So Claude can do cryptography research for Anthropic but not for us? |
| `1yrhmj6` | r/agi | 11 | 22 | 23.12.2026 03:02 | OpenAI paused all training of multi-agent swarms from Sept 10-Oct 20 (40 days) for safety |
| `1yribvx` | r/singularity | 11 | 27 | 23.12.2026 03:38 | The connection between "shrimp welfare" and Anthropic is in footnote 141. |
| `1yrnmvp` | r/ChatGPT | 11 | 33 | 23.12.2026 08:42 | What would a retired person use Dot for? |
| `1yrs5sl` | r/GeminiAI | 11 | 14 | 23.12.2026 13:26 | Nano 3 X 2.1 |
| `1ys1csz` | r/StableDiffusion | 11 | 13 | 23.12.2026 20:06 | Minimax upscaler |
| `1ys3l7c` | r/LocalLLaMA | 11 | 42 | 23.12.2026 21:41 | Do you use KV disk caching? |
| `1ys5vbe` | r/LocalLLM | 11 | 13 | 23.12.2026 23:26 | RTX 3060 12GB. Went from ~40 tok/s to ~100 tok/s switching from LM Studio to Basalt. What else am I missing? |
| `1yrhfrs` | r/LocalLLM | 10 | 10 | 23.12.2026 02:53 | Qwen4-35B-A3B on 4GB VRAM + 32GB RAM at ~16 tok/s (100k context) |
| `1yrkc9j` | r/ChatGPT | 10 | 11 | 23.12.2026 05:27 | can i somehow get chatgpt to stop ending every response with a 'one important question' 'one important observation' that is transparently for further engagement purposes? |
| `1yrlpko` | r/ChatGPT | 10 | 21 | 23.12.2026 06:44 | I'm doing LESS work than before, yet somehow burning through my ChatGPT Plus limits faster. What the hell ACTUALLY happened? |
| `1yrmjwh` | r/ChatGPT | 10 | 68 | 23.12.2026 07:34 | The new ChatGPT Plus limits are making our work inaccessible as people with disabilities |
| `1yrncfo` | r/ChatGPT | 10 | 20 | 23.12.2026 08:23 | Giving ChatGPT access to your emails – convenience at what cost? |
| `1yroxbt` | r/deeplearning | 10 | 11 | 23.12.2026 10:06 | GPU compute grants for Master’s students |
| `1yrroae` | r/OpenAI | 10 | 20 | 23.12.2026 12:59 | Is Anyone Getting this New Update? |
| `1yrrx7s` | r/OpenAI | 10 | 31 | 23.12.2026 13:12 | ChatGPT Plus usage disappearing without activity and my saved reset was used without my permission |
| `1yrtgmu` | r/GeminiAI | 10 | 20 | 23.12.2026 14:33 | Debating Gemini vs. ChatGPT vs. Claude - how has Neon been performing lately? |
| `1ys1dgz` | r/ClaudeAI | 10 | 12 | 23.12.2026 20:06 | Opus 5.6 is amazing with compactions |
| `1yrhioa` | r/ChatGPT | 9 | 15 | 23.12.2026 02:57 | Plus = 1 hour and 1 day limit |
| `1yrhudd` | r/LocalLLM | 9 | 26 | 23.12.2026 03:13 | Real problems solved vs. tinkering—and did anyone actually replace ChatGPT/Claude? |
| `1yrqkhs` | r/ClaudeAI | 9 | 12 | 23.12.2026 11:51 | Opus5.6 vision test found the building mistake in my son's 870-piece car from a few photos |
| `1yruee5` | r/AIAssisted | 9 | 13 | 23.12.2026 15:16 | Has anyone found a way to turn a 20 page PDF report into a short deck without the AI dropping the important numbers? |
| `1yrufeh` | r/LocalLLaMA | 9 | 81 | 23.12.2026 15:17 | how fast glimmer 1.5 on your machine? |
| `1yrw0xm` | r/LocalLLaMA | 9 | 15 | 23.12.2026 16:27 | Quality comparison of Istalab-Unsloth Qwen4-35B-A3B quants |
| `1yrxajw` | r/artificial | 9 | 40 | 23.12.2026 17:19 | What's the first real task you'd trust an AI agent to handle on its own? |
| `1ys1sal` | r/ClaudeAI | 9 | 12 | 23.12.2026 20:24 | I built a 3D chess game entirely with Claude Opus 5.6 using Anthropic’s Rattle programming language |
| `1ys43o6` | r/agi | 9 | 17 | 23.12.2026 22:04 | What happens if both Anthropic and OpenAI achieve AGI independently of each other? |
| `1yrefng` | r/LocalLLM | 8 | 19 | 23.12.2026 00:27 | FINALY usable speeds on my rx 6700xt ~100tokens/s on 128k context. (32gb ram) |
| `1yrhrvw` | r/ClaudeAI | 8 | 48 | 23.12.2026 03:09 | Opus 5.6 or Astra 6.3? |
| `1yrmbrk` | r/LocalLLaMA | 8 | 23 | 23.12.2026 07:20 | Nemochonk on RDNA3. |
| `1yrp3m2` | r/LocalLLM | 8 | 12 | 23.12.2026 10:17 | What are the best image to 3D AIs that I can run locally on my PC, for free? |
| `1yrp9ha` | r/LocalLLM | 8 | 11 | 23.12.2026 10:28 | Free DeepSeek V4.1 Flash 1214 Abliterated API (FP8, Zero Data Retention, No Signup) |
| `1yrpplu` | r/LocalLLaMA | 8 | 13 | 23.12.2026 10:58 | Vibe report deepseek-v4.1-1214 & Qwen4-35b |
| `1yrrbpp` | r/LLMDevs | 8 | 17 | 23.12.2026 12:38 | Need Advice on Local AI Station |
| `1yrsknm` | r/LocalLLM | 8 | 69 | 23.12.2026 13:48 | What do y'all build using uncensored models? |
| `1yrte64` | r/ClaudeAI | 8 | 10 | 23.12.2026 14:29 | my PC ran 9 hours for this little guy (Claude5.6) |
| `1yrx964` | r/OpenAI | 8 | 22 | 23.12.2026 17:17 | Which AI LLM provider is most reliable to stick to? |
| `1ys53g3` | r/ChatGPT | 8 | 25 | 23.12.2026 22:50 | People say this is the golden era. What is something that we should take advantage of today before it’s too late ? |
| `1ys55d0` | r/ClaudeAI | 8 | 10 | 23.12.2026 22:52 | Opus 5.6 vs Sonnet 5.6 on xhigh in Blender Bench |
| `1yrgzi4` | r/singularity | 7 | 11 | 23.12.2026 02:29 | How do you think our concept of privacy will change in the future due to AI? |
| `1yrjhey` | r/StableDiffusion | 7 | 14 | 23.12.2026 04:40 | Super high quality character swap |
| `1yrl0rp` | r/LocalLLM | 7 | 12 | 23.12.2026 06:05 | Finally settled on Basalt after LM Studio and Strata. What settings should I tune, and what should I run next? |
| `1yrl1ws` | r/ChatGPT | 7 | 14 | 23.12.2026 06:07 | Any advice for people using Chatgpt for their own fictional stories? |
| `1yrwzba` | r/OpenAI | 7 | 11 | 23.12.2026 17:07 | Rumors of a Christmas morning Reset, and potentially another one on NYE/NY... |
| `1yrxwv5` | r/ClaudeAI | 7 | 25 | 23.12.2026 17:45 | Did anyone else notice how Opus 5.6 refers to itself as a person? |
| `1yrym2v` | r/ClaudeAI | 7 | 10 | 23.12.2026 18:13 | Claude 5.6 using interesting terms to refer to subagents... |
| `1ys2qss` | r/OpenAI | 7 | 56 | 23.12.2026 21:04 | If AI does get out of control, why won't destroying the data centers stop it? |
| `1ys69dv` | r/ClaudeAI | 7 | 11 | 23.12.2026 23:44 | "Find big jobs that make you the most money"? New claude code command that isn't in the changelogs |
| `1yrg3ev` | r/OpenAI | 6 | 13 | 23.12.2026 01:44 | The new mode chat + work is garbage, specially any Astra mode |
| `1yrkgjt` | r/agi | 6 | 16 | 23.12.2026 05:34 | Sooooo… is it almost here yet, Sam? |
| `1yrmu77` | r/ChatGPT | 6 | 10 | 23.12.2026 07:52 | How many more hours of 5.6 left? |
| `1yrpmpf` | r/singularity | 6 | 142 | 23.12.2026 10:52 | If AI can autonomously basically copy any digital product, what would the incentive be for people to create original stuff? |
| `1yrs4ic` | r/ArtificialInteligence | 6 | 15 | 23.12.2026 13:24 | Are we using AI's potential enough in biology and medicine? |
| `1yrvt64` | r/LocalLLaMA | 6 | 12 | 23.12.2026 16:18 | LLM optimization golden era? Constant dejavú of AI experts describing some unbreakable physical limits, then someone else comes and just circumvent those with a creative idea. Running models at insane speeds on a laptop, where are the limits? |
| `1ys2cn0` | r/ChatGPT | 6 | 26 | 23.12.2026 20:48 | How much better is ChatGPT Plus than the paid version? |
| `1ys5tx0` | r/artificial | 6 | 12 | 23.12.2026 23:24 | As an Average guy how to stay stable in AI era |
| `1ys6hfu` | r/OpenAI | 6 | 30 | 23.12.2026 23:55 | Do you guys think ai will solve a lot of health issues? |
| `1yrgcv9` | r/ClaudeAI | 5 | 32 | 23.12.2026 01:57 | What are you doing with Claude Duet? |
| `1yrjeop` | r/GeminiAI | 5 | 10 | 23.12.2026 04:35 | 3D character modeling |
| `1yrjhj9` | r/ChatGPT | 5 | 12 | 23.12.2026 04:40 | Given the changes in how I use it and my constant reliance on AI while studying, what should I do? |
| `1yrk9uq` | r/agi | 5 | 24 | 23.12.2026 05:23 | If AGI comes, will only invited companies get it first? |
| `1yrkek3` | r/ChatGPT | 5 | 24 | 23.12.2026 05:30 | Out of usage for no reason |
| `1yrlnsk` | r/ChatGPT | 5 | 12 | 23.12.2026 06:42 | What the hell is going on with this  Image generator ? |
| `1yrph9j` | r/OpenAI | 5 | 36 | 23.12.2026 10:42 | im reaching the 5 hour limit using chat literally in 5 messages after the merge Claude Opus 5.6 any better? |
| `1yrruao` | r/ChatGPT | 5 | 19 | 23.12.2026 13:08 | Is AI making us more independent or more dependent? |
| `1yruut8` | r/LocalLLM | 5 | 14 | 23.12.2026 15:36 | Getting started. What's the best setup for M1 Max 32gb? |
| `1yrv19b` | r/LLMDevs | 5 | 54 | 23.12.2026 15:44 | How do you stop an agent from dropping its own caveats in the final answer? |
| `1yrwubu` | r/ChatGPT | 5 | 10 | 23.12.2026 17:01 | I accidently broke the chatgpt 6.3 |
| `1yrwy46` | r/LocalLLM | 5 | 26 | 23.12.2026 17:06 | best models to download as a backup? |
| `1ys0qox` | r/LocalLLaMA | 5 | 21 | 23.12.2026 19:40 | What are the quad 16gb people out there running? |
| `1ys1f6z` | r/LocalLLM | 5 | 11 | 23.12.2026 20:08 | Rtx 5080. Rtx 3080ti. 64 GB ram. Ryzen 9 9950X3D. Need advice for the best setup. |
| `1ys3g4h` | r/ChatGPT | 5 | 21 | 23.12.2026 21:35 | How long before AI can actually write "funny" Jokes ? |
| `1ys482a` | r/ChatGPT | 5 | 47 | 23.12.2026 22:09 | This is an urgent moment for AI. Models are now smarter than people in some important ways, and this is a qualitative shift that requires the attention of the federal government. |
| `1ys4dx5` | r/ClaudeAI | 5 | 29 | 23.12.2026 22:17 | Hot take: Opus 5.6 is amazing |
| `1ys5oy3` | r/ClaudeAI | 5 | 11 | 23.12.2026 23:17 | Made this short film with Claude |
| `1yrdxoe` | r/LocalLLaMA | 4 | 20 | 23.12.2026 00:03 | Are there people who use L1 and L2 caching methods to load models from the HDD? |
| `1yrfx5d` | r/LocalLLM | 4 | 13 | 23.12.2026 01:35 | how do you get the most out of local models for frontend work? skills, harness or fine-tuning? |
| `1yrgl1g` | r/ClaudeAI | 4 | 19 | 23.12.2026 02:08 | How to deal with blocked websites |
| `1yrhdfz` | r/ClaudeAI | 4 | 10 | 23.12.2026 02:49 | having an ai-ache. |
| `1yrji9y` | r/ClaudeAI | 4 | 19 | 23.12.2026 04:41 | Switch from Codex to Claude best way? |
| `1yrl2vj` | r/ClaudeAI | 4 | 15 | 23.12.2026 06:08 | I'm trying to get Claude to tell warm vs cool undertone from photos. It's at coin-flip level. What am I missing? |
| `1yrngg2` | r/LocalLLM | 4 | 19 | 23.12.2026 08:30 | Need Help Building a Local AI Workstation Under ₹3 Lakh (Bangalore, India) |
| `1yrohn7` | r/ChatGPT | 4 | 15 | 23.12.2026 09:37 | What is "GPT-6.2 Standard" model? |
| `1yrok0g` | r/LocalLLaMA | 4 | 25 | 23.12.2026 09:42 | Measurements: Intel Pro B70, 32GB |
| `1yromj0` | r/LLM | 4 | 11 | 23.12.2026 09:47 | Local LLM |
| `1yronad` | r/LocalLLaMA | 4 | 17 | 23.12.2026 09:48 | Decent computer-use agent |
| `1yropul` | r/singularity | 4 | 60 | 23.12.2026 09:53 | Possibility of transferring consciousness to a digital one within 50 years? |
| `1yrowcn` | r/ClaudeAI | 4 | 10 | 23.12.2026 10:04 | I gave opus 5.6 ears by letting it use my gpu's using audio-related ai models. and... yea.. just watch and listen |
| `1yrpft5` | r/LocalLLM | 4 | 22 | 23.12.2026 10:40 | Mac Studio 128gb ram for local ai |
| `1yrprpq` | r/artificial | 4 | 13 | 23.12.2026 11:01 | UC Berkeley researchers had AI agents audit nine open-source agent sandboxes and logged 198 findings, 170 of them in each sandbox's own policy, enforcement or trusted services |
| `1yrq06x` | r/ChatGPT | 4 | 10 | 23.12.2026 11:15 | ChatGPT instant vs. extra high. |
| `1yrqts0` | r/ArtificialInteligence | 4 | 12 | 23.12.2026 12:07 | is AI making us skip the learning part? |
| `1yrrp0s` | r/ArtificialInteligence | 4 | 17 | 23.12.2026 13:00 | I want to go further |
| `1yruaau` | r/ClaudeAI | 4 | 14 | 23.12.2026 15:10 | Opus 5.6 : a LOT of tests |
| `1yrv64n` | r/StableDiffusion | 4 | 14 | 23.12.2026 15:51 | Loops in CLIP LLMs (tested for Qwen based) Krea-2, MOSS, Ideogram 4.6 |
| `1yrxm2d` | r/LocalLLM | 4 | 18 | 23.12.2026 17:32 | RTX A6000 48GB vs. 2× DGX Spark for 16 local AI agents  which would you choose? |
| `1ys0idx` | r/ClaudeAI | 4 | 11 | 23.12.2026 19:30 | How do you stay up to date with AI best practices? |
| `1ys6db9` | r/ClaudeAI | 4 | 11 | 23.12.2026 23:50 | I gave Claude my unused holiday quota and asked for something for people who are home alone. It built a snowy village. |
| `1yrduvt` | r/ArtificialInteligence | 3 | 16 | 23.12.2026 00:00 | Smart idea to let different ai agents talk to each other in a groupchat? |
| `1yreuyr` | r/OpenAI | 3 | 12 | 23.12.2026 00:48 | What are some ways to write more effective/advanced prompts for AI/LLM? |
| `1yrgk1x` | r/OpenAI | 3 | 10 | 23.12.2026 02:07 | Poll: Which AI app has the best loading animation? |
| `1yriddh` | r/LocalLLM | 3 | 21 | 23.12.2026 03:40 | What should I install? What can I use it for? (5090, 9950x3d, 128 gb ddr5) |
| `1yrkh53` | r/ChatGPT | 3 | 21 | 23.12.2026 05:35 | Sooooo… is it almost here yet, Sam? |
| `1yrs09x` | r/ArtificialInteligence | 3 | 17 | 23.12.2026 13:17 | Ai checkers |
| `1yrtfis` | r/LocalLLM | 3 | 15 | 23.12.2026 14:31 | what guardrail did you add after a local agent surprised you? |
| `1yryfga` | r/ChatGPT | 3 | 13 | 23.12.2026 18:06 | Has Anyone Else Noticed the New ChatGPT Usage Limit Reset Option? |
| `1yrzmqh` | r/artificial | 3 | 17 | 23.12.2026 18:55 | How many tries do you let an agent burn before it has to stop and ask? |
| `1ys59x7` | r/ClaudeAI | 3 | 11 | 23.12.2026 22:58 | Claude fact-checked my blog post, built the page, and then broke it a little |
| `1ys5i5y` | r/LocalLLM | 3 | 35 | 23.12.2026 23:08 | Angry… so angry! |
| `1yrgrev` | r/singularity | 2 | 13 | 23.12.2026 02:18 | How capable will local and open source models get really? |
| `1yrik9r` | r/LocalLLM | 2 | 14 | 23.12.2026 03:50 | RX 9070 XT 16GB or RTX 5070 12GB for a beginner in local AI (mostly coding)? |
| `1yrinyx` | r/ChatGPT | 2 | 14 | 23.12.2026 03:56 | As a small business owner with Ai, I feel like WW2 Soldier on Amphetamines. |
| `1yrlh5a` | r/artificial | 2 | 16 | 23.12.2026 06:30 | How are you using AI to market games? |
| `1yrpb1p` | r/ChatGPT | 2 | 11 | 23.12.2026 10:31 | People with the pro 100 - is it still worth it? |
| `1yrpqa1` | r/LLMDevs | 2 | 14 | 23.12.2026 10:59 | Enforcing hard per-key spend caps on concurrent streaming LLM calls without false 429s |
| `1yrqgnp` | r/ClaudeAI | 2 | 13 | 23.12.2026 11:45 | I got Claude to patch a game I wanted to play and made it run butter. It was so easy and required basically zero thought from me. Im blown away. Its nothing crazy, but the fact that I can just tell the computer what to do so easily is so surreal |
| `1yrrsa3` | r/LocalLLaMA | 2 | 30 | 23.12.2026 13:05 | Is it worth getting a second 5060ti 16gig |
| `1yrspvu` | r/LocalLLM | 2 | 12 | 23.12.2026 13:56 | what is  local model (You Would Suggest) for a standard pc or laptop |
| `1yrtfhd` | r/GeminiAI | 2 | 12 | 23.12.2026 14:31 | Is it just me? |
| `1yrz1pg` | r/ChatGPT | 2 | 11 | 23.12.2026 18:31 | Do you keep one long chat per topic or start a fresh one every time? |
| `1yrz87s` | r/ClaudeAI | 2 | 10 | 23.12.2026 18:39 | Opus 5.6 keeps forgetting global rules I am setting for the project |
| `1ys02rl` | r/ClaudeAI | 2 | 10 | 23.12.2026 19:13 | Why AI agents will fail you if you stop acquiring knowledge |
| `1ys0r9z` | r/ChatGPT | 2 | 11 | 23.12.2026 19:41 | ChatGPT Plus rate limits vs. $100 - $200 pro plans |
| `1ys62pm` | r/ArtificialInteligence | 2 | 15 | 23.12.2026 23:35 | Why does Claude need a lengthy Constitution? |
| `1yrdwwh` | r/ClaudeAI | 1 | 11 | 23.12.2026 00:02 | Weekly trend report that runs itself with Claude Code. How do you work around data access? |
| `1yrg1ob` | r/ClaudeAI | 1 | 11 | 23.12.2026 01:41 | How difficult is getting access to Mythos models in 3rd world countries? |
| `1yrh169` | r/LocalLLM | 1 | 12 | 23.12.2026 02:32 | Getting into local LLMs |
| `1yrhzvr` | r/LocalLLM | 1 | 13 | 23.12.2026 03:20 | Is it possible to increase decode t/s on my setup |
| `1yri0ui` | r/ClaudeAI | 1 | 10 | 23.12.2026 03:22 | Mobile app project folder management sucks |
| `1yrondd` | r/ClaudeAI | 1 | 33 | 23.12.2026 09:48 | Some weeks I struggle to use my entire subscription tokens - am I just not created enough? How do people decide where to get value |
| `1yrpz6k` | r/LocalLLM | 1 | 12 | 23.12.2026 11:14 | Newbie needing help |
| `1yrq8r3` | r/ChatGPT | 1 | 17 | 23.12.2026 11:31 | Any working chat export extensions rn? |
| `1yrs4yz` | r/LocalLLM | 1 | 15 | 23.12.2026 13:24 | RTX 5090 or Mac studio M5 max 128gb ram ? |
| `1yrt1vq` | r/LocalLLM | 1 | 12 | 23.12.2026 14:12 | Which gpu should I get for my pc build for AI. |
| `1yrt8u4` | r/ChatGPT | 1 | 43 | 23.12.2026 14:22 | We've seen very little good quality AI art |
| `1yru2qv` | r/ClaudeAI | 1 | 18 | 23.12.2026 15:01 | Speedrunning the free reset by Dec 25th. Used it this morning and blowing through tokens. |
| `1yruaub` | r/ClaudeAI | 1 | 20 | 23.12.2026 15:11 | What's a rule in your CLAUDE.md that only exists because of one specific incident? |
| `1yruowz` | r/ClaudeAI | 1 | 17 | 23.12.2026 15:29 | Can anyone tell me how they are dealing with this issue? |
| `1yrvnbf` | r/ClaudeAI | 1 | 13 | 23.12.2026 16:11 | Update on "I rebuilt it with Claude, then went back to paying": 36 answers, 6 went back, 5 for the same reason |
| `1yrw1eg` | r/StableDiffusion | 1 | 17 | 23.12.2026 16:28 | MiniMax h3 IA2VA long 40s |
| `1yrw25a` | r/LocalLLM | 1 | 19 | 23.12.2026 16:29 | Help Me Choose: M6 32GB vs M5 Pro 24GB/48GB for Running Local Coding LLMs |
| `1yrw7xk` | r/LLMDevs | 1 | 16 | 23.12.2026 16:35 | Help Me Choose: M6 32GB vs M5 Pro 24GB/48GB for Running Local Coding LLMs |
| `1ys1rxl` | r/OpenAI | 1 | 13 | 23.12.2026 20:23 | Experiences using codex-lb to switch between accounts after hitting 5hr/weekly? Can you get banned, or has anyone gotten banned for using codex-lb? |
| `1ys33vx` | r/ChatGPT | 1 | 10 | 23.12.2026 21:20 | best model for image generation? |
| `1ys3ru3` | r/ClaudeAI | 1 | 12 | 23.12.2026 21:49 | Is the Plus x2 bonus usage what Max usually gets? |
| `1ys5f7o` | r/LocalLLM | 1 | 10 | 23.12.2026 23:05 | Which US-based orgs are actually fighting for open-source AI and against regulatory capture? |
| `1ys6j6t` | r/artificial | 1 | 14 | 23.12.2026 23:58 | How do you teach an agent the rules nobody at your company writes down? |
| `1yrdxvp` | r/MachineLearning | 0 | 59 | 23.12.2026 00:03 | FT: Anthropic's internal document expects full RSI in 6 months [N] |
| `1yre5wu` | r/OpenAI | 0 | 22 | 23.12.2026 00:14 | Question |
| `1yrfdbm` | r/artificial | 0 | 46 | 23.12.2026 01:08 | Do you think Meta will turn the Big 3 AI into a Big 4? |
| `1yrfg7y` | r/ChatGPT | 0 | 11 | 23.12.2026 01:12 | I used ChatGPT to create my first ad campaign for my new website |
| `1yrfq0o` | r/OpenAI | 0 | 24 | 23.12.2026 01:25 | I'm running out of stamina before I run out of tokens. |
| `1yrg0vc` | r/StableDiffusion | 0 | 22 | 23.12.2026 01:40 | [Minimax H3] Patrick to the rescue |
| `1yrgc3l` | r/ChatGPT | 0 | 17 | 23.12.2026 01:56 | ChatGPT Pro has been the best purchase |
| `1yrgz7s` | r/ClaudeAI | 0 | 22 | 23.12.2026 02:29 | Claude gave us one of the cruellest Christmas gifts ever |
| `1yrhocf` | r/ClaudeAI | 0 | 26 | 23.12.2026 03:04 | PSA Be careful with the free holiday reset button on Claude |
| `1yrhved` | r/ClaudeAI | 0 | 12 | 23.12.2026 03:14 | Which is the best Claude model to use? |
| `1yrhy1j` | r/LocalLLM | 0 | 45 | 23.12.2026 03:18 | Why is my Qwen4-35B-A3B so dumb? Codex couldn't fix it. |
| `1yrie58` | r/ChatGPT | 0 | 40 | 23.12.2026 03:41 | OpenAI, Just Triple the Weekly Limits. Why the Fuck Does This Even Need to Be Explained? |
| `1yripop` | r/OpenAI | 0 | 52 | 23.12.2026 03:59 | Skydive is bigger than you think |
| `1yrjo4b` | r/OpenAI | 0 | 22 | 23.12.2026 04:50 | OpenAI's best new model exists. You just can't use it. |
| `1yrkhph` | r/ArtificialInteligence | 0 | 11 | 23.12.2026 05:35 | Sooooo… is it almost here yet, Sam? |
| `1yrksh8` | r/singularity | 0 | 43 | 23.12.2026 05:53 | Chat, is this real..!!?? |
| `1yrl2p3` | r/ArtificialInteligence | 0 | 13 | 23.12.2026 06:08 | Happy 1.5 year anniversary to Apple’s “Illusion of Thinking” paper! 🎉 |
| `1yrl2st` | r/ClaudeAI | 0 | 35 | 23.12.2026 06:08 | You should give Claude an old iPhone or iPad for full app and iCloud access |
| `1yrl2yt` | r/artificial | 0 | 19 | 23.12.2026 06:08 | Happy 1.5 year anniversary to Apple’s “Illusion of Thinking” paper! 🎉 |
| `1yrlcy5` | r/LocalLLM | 0 | 17 | 23.12.2026 06:24 | I made a small CLI that tells you which local models fit your machine, and roughly how fast. One Python file, no dependencies. |
| `1yrljum` | r/ClaudeAI | 0 | 38 | 23.12.2026 06:35 | Opus 5.6 is seriously insane. This game was built with one prompt. |
| `1yrlxk1` | r/LocalLLM | 0 | 21 | 23.12.2026 06:57 | What should I do with my unopened 3090TI |
| `1yrm260` | r/ChatGPT | 0 | 13 | 23.12.2026 07:05 | Can someone with Skydive help me? |
| `1yrmnwe` | r/LocalLLM | 0 | 19 | 23.12.2026 07:41 | i made a pure bf16 architecture that constructs 1 layer at time in VRAM (no all 32 layers, 7.5x smaller body size. no quantization |
| `1yrnaps` | r/singularity | 0 | 83 | 23.12.2026 08:20 | Need some concrete examples: what has AI actually improved? |
| `1yrncio` | r/ClaudeAI | 0 | 17 | 23.12.2026 08:24 | Claude + Outlook connected, how do I summarise Teams meetings without recording and set up agents? |
| `1yrno8x` | r/OpenAI | 0 | 15 | 23.12.2026 08:44 | How long until Voynich is fully decoded? |
| `1yrnq1u` | r/GeminiAI | 0 | 20 | 23.12.2026 08:48 | How is the Ultra 5x plan? |
| `1yrntvh` | r/OpenAI | 0 | 15 | 23.12.2026 08:55 | Browsing to replace claude |
| `1yrnu5b` | r/LocalLLaMA | 0 | 20 | 23.12.2026 08:55 | Has anyone tried swarming with Qwen4 35B Q6-Q8 on single 5090 and lots of DDR4 RAM? |
| `1yrnw74` | r/ChatGPT | 0 | 11 | 23.12.2026 08:59 | Testing ChatGPT Plus |
| `1yroa1q` | r/LocalLLM | 0 | 11 | 23.12.2026 09:23 | Basalt vs LM Studio |
| `1yroip8` | r/ClaudeAI | 0 | 10 | 23.12.2026 09:39 | What Did Anthropic Actually Change in Claude’s Constitution? |
| `1yromjw` | r/LocalLLM | 0 | 32 | 23.12.2026 09:47 | Muse glimmer 1.5 loops so bad. |
| `1yrookf` | r/ChatGPT | 0 | 14 | 23.12.2026 09:50 | More law to stick in your UK legal argument. |
| `1yrp2bi` | r/LocalLLaMA | 0 | 36 | 23.12.2026 10:15 | Is there electronics to add Local LLM to my laptop without buying a dedicated GPU? |
| `1yrp5qs` | r/ClaudeAI | 0 | 11 | 23.12.2026 10:21 | Need overlook over a physical tehory i did with claude. |
| `1yrp6bi` | r/LocalLLM | 0 | 14 | 23.12.2026 10:22 | Ai models |
| `1yrpe89` | r/ChatGPT | 0 | 15 | 23.12.2026 10:37 | Should we make agent pays for their compute |
| `1yrpy0n` | r/ArtificialInteligence | 0 | 11 | 23.12.2026 11:12 | I built Trashy, a waste-sorting AI that runs entirely in your browser, no account, no uploads |
| `1yrpy96` | r/ChatGPT | 0 | 12 | 23.12.2026 11:12 | Introducing Santa Rush |
| `1yrqipj` | r/singularity | 0 | 14 | 23.12.2026 11:48 | AI influencers are not real but people who say that missed the whole point |
| `1yrqxi9` | r/ClaudeAI | 0 | 21 | 23.12.2026 12:13 | Opus 5.6 game made in 12 hours - air traffic controller |
| `1yrr13n` | r/ChatGPT | 0 | 17 | 23.12.2026 12:20 | I cant change my Go plan because i got it from vodafone’s 3 month free go subscription plan so despite the warnings i have free Go for life |
| `1yrr326` | r/ChatGPT | 0 | 25 | 23.12.2026 12:23 | ChatGPT can now generate Magic Eye stereograms. A technique that makes a flat image appear three-dimensional when you unfocus your eyes. NanoBanana cannot. |
| `1yrr6n3` | r/ChatGPT | 0 | 10 | 23.12.2026 12:29 | Why GPTbot crawlers my api |
| `1yrre34` | r/ClaudeAI | 0 | 13 | 23.12.2026 12:42 | You don't need to keep a Claude Code session alive to keep its progress alive |
| `1yrrfwn` | r/singularity | 0 | 40 | 23.12.2026 12:45 | To those worried about AI taking over jobs |
| `1yrrq2b` | r/deeplearning | 0 | 13 | 23.12.2026 13:01 | I want to go further |
| `1yrrwku` | r/singularity | 0 | 23 | 23.12.2026 13:11 | Regulation in a nutshell |
| `1yrryx9` | r/StableDiffusion | 0 | 15 | 23.12.2026 13:15 | SpaghUI v0.1.7 is here! |
| `1yrrzqu` | r/ClaudeAI | 0 | 12 | 23.12.2026 13:16 | Is it just me or do I feel Opus 5.6 is less trustworthy than 5.5 ? |
| `1yrs6i2` | r/comfyui | 0 | 11 | 23.12.2026 13:27 | ComfyUI + Wan 2.2 for hybrid filmmaking? |
| `1yrsdif` | r/OpenAI | 0 | 29 | 23.12.2026 13:37 | Sam Altman just spent $30 million on a doomsday compound |
| `1yrseru` | r/artificial | 0 | 15 | 23.12.2026 13:39 | Humans, whether you like it or not, will eventually stop reading code |
| `1yrsmzf` | r/ClaudeAI | 0 | 24 | 23.12.2026 13:51 | What does this mean? |
| `1yrt5nb` | r/LocalLLM | 0 | 12 | 23.12.2026 14:18 | Strata CPU |
| `1yrtcd4` | r/ClaudeAI | 0 | 15 | 23.12.2026 14:27 | What is the best subscription to buy for vibe coding on a phone? |
| `1yrteam` | r/ClaudeAI | 0 | 34 | 23.12.2026 14:30 | Can someone tell me what is the easiest way to earn the slightest money without spending anything? |
| `1yrtgfq` | r/artificial | 0 | 12 | 23.12.2026 14:32 | Could a single AI prompt realistically lead to a billion-dollar breakthrough? |
| `1yrtrse` | r/artificial | 0 | 10 | 23.12.2026 14:47 | Need some Xmas help |
| `1yrtt4c` | r/artificial | 0 | 19 | 23.12.2026 14:49 | The OpenAI "wedding" looks less funny next to July's Swarm |
| `1yrueyq` | r/LocalLLM | 0 | 28 | 23.12.2026 15:16 | 26 of the top 100 GGUFs on HF are uncensored. you guys ok? |
| `1yrv42r` | r/ChatGPT | 0 | 11 | 23.12.2026 15:48 | Bizarre world |
| `1yrw0ct` | r/GeminiAI | 0 | 19 | 23.12.2026 16:27 | Helium is frustrating men |
| `1yrw9yw` | r/ClaudeAI | 0 | 10 | 23.12.2026 16:38 | Building Shared Calendar with Claude |
| `1yrwd80` | r/ChatGPT | 0 | 20 | 23.12.2026 16:42 | Drop whatever you're doing and read what just happened at OpenAI |
| `1yrwdp6` | r/ChatGPT | 0 | 13 | 23.12.2026 16:42 | They didn't revert the usage merge. They added a $50 tier instead. |
| `1yrwmtz` | r/StableDiffusion | 0 | 13 | 23.12.2026 16:53 | Where to run abliterated/heretic models in the cloud? |
| `1yrwqb6` | r/ChatGPT | 0 | 19 | 23.12.2026 16:57 | Does anyone know how much AI usage we're actually paying for? |
| `1yrwzx6` | r/ClaudeAI | 0 | 10 | 23.12.2026 17:08 | Is Fable 5.2 still really worth using if Opus 5.6 is better and cheaper? |
| `1yrxcmr` | r/ClaudeAI | 0 | 15 | 23.12.2026 17:21 | Opus 5.6 arrogance towards other agents? |
| `1yrxm8h` | r/ClaudeAI | 0 | 14 | 23.12.2026 17:33 | Can i get a job with only Claude? |
| `1yrxmw0` | r/ChatGPT | 0 | 43 | 23.12.2026 17:33 | This is (g)old. |
| `1yry16a` | r/agi | 0 | 10 | 23.12.2026 17:50 | I got rec-ed this sub |
| `1yrym38` | r/ChatGPT | 0 | 21 | 23.12.2026 18:13 | Is this AI? From official corporate tim hortons website |
| `1yrz1gf` | r/ChatGPT | 0 | 38 | 23.12.2026 18:31 | Someone is producing a full-blown AI sci-fi series about a guy and an alien discussing physics, yet nobody will take credit for it. |
| `1yrz22n` | r/LocalLLM | 0 | 30 | 23.12.2026 18:32 | RTX Spark 128gb at $5K, still not a good value? |
| `1yrz3e6` | r/artificial | 0 | 20 | 23.12.2026 18:33 | US-Made Chips Found in Iranian Drones Used Against American Forces : It is heartbreaking! |
| `1yrznig` | r/singularity | 0 | 115 | 23.12.2026 18:56 | After signularity what are actual ways someone can become rich |
| `1yrzzk8` | r/singularity | 0 | 113 | 23.12.2026 19:09 | Hillary Clinton says AI cannot experience emotions and that AI is alien to human values. |
| `1ys03oa` | r/OpenAI | 0 | 14 | 23.12.2026 19:14 | Breach of privacy? |
| `1ys03za` | r/GeminiAI | 0 | 33 | 23.12.2026 19:14 | can't wait for neon 2 to drop so i can get rate limited back to helium after 3 prompts |
| `1ys07qq` | r/ChatGPT | 0 | 14 | 23.12.2026 19:18 | A message from the future |
| `1ys08td` | r/ClaudeAI | 0 | 11 | 23.12.2026 19:20 | I have 12 hours to burn my weekly limit, what should I burn it on? |
| `1ys0fc8` | r/artificial | 0 | 14 | 23.12.2026 19:27 | People who treat AI like a boogeyman are taking things too far. |
| `1ys0jv6` | r/ClaudeAI | 0 | 10 | 23.12.2026 19:32 | I asked Opus 5.6 to fly from 13 billion light years away into a single atom. It coded the whole film in Blender |
| `1ys0l9c` | r/ChatGPT | 0 | 32 | 23.12.2026 19:34 | I'm American. Are our models currently less capable than Chinese models? |
| `1ys0rn6` | r/GeminiAI | 0 | 33 | 23.12.2026 19:41 | Anyone else notice Gemini has gone 2024 levels stupid? |
| `1ys0xcs` | r/ChatGPT | 0 | 11 | 23.12.2026 19:48 | Chatgpt asking to see my butt |
| `1ys0zds` | r/ClaudeAI | 0 | 15 | 23.12.2026 19:50 | What are you all doing with the extra usage and free reset? |
| `1ys127t` | r/ArtificialInteligence | 0 | 13 | 23.12.2026 19:54 | Is using AI to aid in researching colleges a good or bad idea? |
| `1ys17hq` | r/StableDiffusion | 0 | 12 | 23.12.2026 20:00 | 0.1 MP Theater: The Clown Billionaire |
| `1ys1mng` | r/ChatGPT | 0 | 24 | 23.12.2026 20:17 | 6.2 instant vibe coding |
| `1ys1wyq` | r/ClaudeAI | 0 | 12 | 23.12.2026 20:29 | Claude Opus vs Sonnet: Is the performance difference worth the extra cost? |
| `1ys1ymv` | r/comfyui | 0 | 11 | 23.12.2026 20:31 | What is the easiest way to get your Comfy setup |
| `1ys242s` | r/ClaudeAI | 0 | 12 | 23.12.2026 20:38 | Denied from Claude CVP Again |
| `1ys24uq` | r/ArtificialInteligence | 0 | 10 | 23.12.2026 20:39 | My thoughts on the macroeconomic dynamics of AI, labor displacement and UBI |
| `1ys35wn` | r/ClaudeAI | 0 | 15 | 23.12.2026 21:22 | What have you built with Claude? |
| `1ys3dp4` | r/ChatGPT | 0 | 12 | 23.12.2026 21:32 | I honestly have no idea why everyone's crashing out over some update to chatgpt.. |
| `1ys3ws5` | r/ClaudeAI | 0 | 23 | 23.12.2026 21:55 | Switching to opus 5.6 |
| `1ys43xk` | r/LocalLLM | 0 | 10 | 23.12.2026 22:04 | I’m GPT-4 |
| `1ys45vn` | r/OpenAI | 0 | 24 | 23.12.2026 22:06 | This is an urgent moment for AI. Models are now smarter than people in some important ways… |
| `1ys49u7` | r/StableDiffusion | 0 | 21 | 23.12.2026 22:11 | AI GTA is probably closer than you think... [open-source] |
| `1ys4bvz` | r/ChatGPT | 0 | 16 | 23.12.2026 22:14 | It lied to me and I called it out |
| `1ys4eu8` | r/OpenAI | 0 | 12 | 23.12.2026 22:18 | Explaining |
| `1ys4h5j` | r/ClaudeAI | 0 | 16 | 23.12.2026 22:21 | How can I use up my allowance when Claude is so slow? |
| `1ys4m1a` | r/ChatGPT | 0 | 31 | 23.12.2026 22:27 | Yall are overblowing the usage issue |
| `1ys4nll` | r/ClaudeAI | 0 | 26 | 23.12.2026 22:29 | What do you guys say when people ask ‘what do you use Claude for’? |
| `1ys4v4e` | r/ClaudeAI | 0 | 18 | 23.12.2026 22:39 | How do you keep ai code context sane without going full vibe coding. |
| `1ys5a6z` | r/ChatGPT | 0 | 13 | 23.12.2026 22:59 | Any pro users still have usage? |
| `1ys5nt3` | r/ChatGPT | 0 | 10 | 23.12.2026 23:16 | If chatgpt is so smart why can't it find the song I am thinking about |
| `1ys5udn` | r/LocalLLaMA | 0 | 13 | 23.12.2026 23:24 | What tps would I get with 128gb ram? |
| `1ys69k3` | r/singularity | 0 | 25 | 23.12.2026 23:45 | He raised the bar again. This is better than GTA 6. 5 hours vs 10 years. |
| `1ys6gfw` | r/ChatGPT | 0 | 36 | 23.12.2026 23:54 | I just burned through my entire ChatGPT usage limit in one prompt |
