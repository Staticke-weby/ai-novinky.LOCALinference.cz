# AI novinky z Redditu – 29. 12. 2026

## Metodika

Data pocházejí z přímého sběru Redditu přes web (`scripts/rd-collect-web.py`) pro den 29. 12. 2026 (Europe/Prague) a leží v `rd/2026-12-29/_data/`. Sběr našel 40 kandidátních postů v `candidates.json`; příloha obsahuje všech 477 postů s alespoň 10 komentáři (`appendix.json`) a `dataset.json` obsahuje 1113 postů v daném okně. Skóre a počty komentářů byly načteny živě při sběru.

- **Vyřazeno podle recent listu:** 18 kandidátů – 15 follow-upů kauzy Claude Desktop / Umber Finch včetně memu SpywareBench, dále kritika Hintona, nový post k Tao Linovi z Anthropicu a duplicitní článek o open-weight AI od Yaleova profesora (už vyšlo 26.–28. 12.).
- **Sloučeno jako další diskuse:** 9 postů do 3 témat – únik vah Gemini 4 Carbon/Hydrogen (6 postů), OpenAI resety kvót (2 posty) a anonymní Lean důkazy Langlandsova programu (1 post).
- **Výsledek:** 13 českých článků vytvořených ze zbylých 22 kandidátních postů.
- **Co chybělo:** část externích článků se nepodařila načíst celá (paywall nebo HTTP 403) a obrázky ani videa nebyla přepsaná do textu – pisatelé vycházeli z titulků, vlastního textu, dostupných částí článku a komentářů. V příloze jsou schválně původní anglické titulky; české překlady jsou jen v tabulce článků.

## Články

| # | Titulek článku | Původní titulek (česky) | Subreddit | Skóre | Komentáře | Odkaz |
|---:|---|---|---|---:|---:|---|
| 1 | Únik vah Gemini 4 Carbon a Hydrogen: Google přiznal incident | Váhy Gemini 4 Carbon a Gemini 4 Hydrogen byly ukradeny při kybernetickém útoku | r/singularity | 4171 | 689 | [1ywhoff_gemini-4-carbon-hydrogen-unikly-vahy.md](1ywhoff_gemini-4-carbon-hydrogen-unikly-vahy.md) |
| 2 | OpenAI rozdává další resety kvót a Tibo si utahuje z Anthropicu | Dobře zahrané | r/OpenAI | 1569 | 82 | [1yvzou9_openai-denni-resety-kvot-a-trolleni-anthropic.md](1yvzou9_openai-denni-resety-kvot-a-trolleni-anthropic.md) |
| 3 | Periodická tabulka modelů: vtip o názvech Gemini Carbon, Hydrogen a Neon | Nemohli jsme tenhle humbuk nechat přijít nazmar | r/GeminiAI | 1482 | 43 | [1ywazvq_google-periodicka-tabulka-nazvu-modelu.md](1ywazvq_google-periodicka-tabulka-nazvu-modelu.md) |
| 4 | Anonymní Lean důkazy Langlandsova programu: matematika na dosah? | Kdo to asi poslal? Už jsme dodělali matiku? | r/singularity | 1468 | 474 | [1ywmtca_anonimni-lean-dukazy-langlandsova-programu.md](1ywmtca_anonimni-lean-dukazy-langlandsova-programu.md) |
| 5 | Mistral 5 Nano „se unavil“: meme o vyčerpaném kódovacím agentovi | Mistral 5 Nano už je unavený | r/LocalLLaMA | 1117 | 94 | [1ywc229_mistral-5-nano-unaveny-agent.md](1ywc229_mistral-5-nano-unaveny-agent.md) |
| 6 | „I am made of ham brother!“: virální AI video o šunce a konci světa | Jsem ze šunky, brácho! | r/singularity | 1097 | 35 | [1yw73iz_ham-brother-ai-video-meme.md](1yw73iz_ham-brother-ai-video-meme.md) |
| 7 | „Hold up Astra“: meme o bezpečnostním filtru a obrázcích, které prošly | Počkej, Astra | r/GeminiAI | 799 | 49 | [1ywpfkh_hold-up-astra-safety-filter-meme.md](1ywpfkh_hold-up-astra-safety-filter-meme.md) |
| 8 | MiniCPM-o 5.5: 35B-A3B model pro plně duplexní multimodální interakci | MiniCPM-o 5.5 právě vyšel — plně duplexní multimodální model 35B-A3B | r/LocalLLaMA | 741 | 130 | [1ywik73_minicpm-o-5-5-multimodalni-model.md](1ywik73_minicpm-o-5-5-multimodalni-model.md) |
| 9 | Opus 5.6 napsal Blender kód za 7,5 hodiny: 45sekundový klip bez video AI | Žádná video AI. Jen kód pro Blender napsaný Opusem 5.6 za 7,5 hodiny | r/ArtificialInteligence | 733 | 138 | [1ywl1fk_opus-5-6-blender-kod-7-5-hodin.md](1ywl1fk_opus-5-6-blender-kod-7-5-hodin.md) |
| 10 | MiniMax H3 na RTX 4080: 1 750 konzistentních klipů jedné postavy | Měsíc jsem na RTX 4080 generoval 1 750 videí se stejnou konzistentní postavou. Tohle teď dostanu z MiniMax H3. | r/comfyui | 538 | 103 | [1yvznil_minimax-h3-1750-videi-konzistentni-postava.md](1yvznil_minimax-h3-1750-videi-konzistentni-postava.md) |
| 11 | Čínský čip Houmo M50: 13 W a 24 GB paměti pro lokální AI | Čína znovu vynalézá lokální AI s 13W čipem, který má 24 GB paměti: Měla by se NVIDIA bát? | r/LocalLLM | 537 | 113 | [1ywe2dq_houmo-m50-13w-chip-24gb-lokalni-ai.md](1ywe2dq_houmo-m50-13w-chip-24gb-lokalni-ai.md) |
| 12 | MAGI-2 RefMods: uložte postavu jednou a použijte ji v dalším klipu | RefMods pro MAGI-2 – ulož postavu jednou a pak ji použij v libovolném klipu | r/StableDiffusion | 516 | 61 | [1ywj01u_magi-2-refmods-konzistentni-postava.md](1ywj01u_magi-2-refmods-konzistentni-postava.md) |
| 13 | Nejvtipnější vtip ChatGPT: co vymyslel GPT 6.3 Astra | Jaký nejvtipnější vtip tvůj ChatGPT vymyslel? | r/ChatGPT | 478 | 82 | [1ywoqzj_nejvtipnejsi-vtip-chatgpt-6-3-astra.md](1ywoqzj_nejvtipnejsi-vtip-chatgpt-6-3-astra.md) |

## Příloha: všechny posty s alespoň 10 komentáři

| ID | Subreddit | Skóre | Komentáře | Čas | Titulek |
|---|---|---:|---:|---|---|
| 1ywe3ip | singularity | 5067 | 458 | 29. 12. 2026 12:46 | I’ve never seen a company try so hard to kill itself as Anthropic. |
| 1yw3fxk | ClaudeAI | 5009 | 313 | 29. 12. 2026 02:53 | Anthropic disables hidden Claude Desktop scanner capable of reading 136 device fields |
| [1ywhoff](1ywhoff_gemini-4-carbon-hydrogen-unikly-vahy.md) | singularity | 4171 | 689 | 29. 12. 2026 15:42 | Gemini 4 Carbon and Gemini 4 Hydrogen weights have been stolen in a cyber attack |
| [1ywm944](1ywhoff_gemini-4-carbon-hydrogen-unikly-vahy.md) | GeminiAI | 3860 | 110 | 29. 12. 2026 18:46 | Google joins the race! |
| 1yw5rns | LocalLLM | 3360 | 247 | 29. 12. 2026 04:47 | Claude is basically spyware. Localllm bros were right. |
| [1ywi0i6](1ywhoff_gemini-4-carbon-hydrogen-unikly-vahy.md) | LocalLLaMA | 2742 | 598 | 29. 12. 2026 15:56 | Gemini Carbon and Hydrogen weights / code may have been stolen |
| 1yw8n9n | singularity | 1846 | 46 | 29. 12. 2026 07:19 | new benchmark dropped |
| 1ywd1n6 | ClaudeAI | 1720 | 140 | 29. 12. 2026 11:44 | So, Umber Finch is gone, but what is "Glistening Summit"? I found evidence of another device fingerprinting mechanism inside Claude Desktop. |
| [1yvzou9](1yvzou9_openai-denni-resety-kvot-a-trolleni-anthropic.md) | OpenAI | 1569 | 82 | 29. 12. 2026 00:04 | Well played |
| 1yw3tc3 | ClaudeAI | 1514 | 258 | 29. 12. 2026 03:11 | It's easier to ask forgiveness than it is to get permission |
| [1ywazvq](1ywazvq_google-periodicka-tabulka-nazvu-modelu.md) | GeminiAI | 1482 | 43 | 29. 12. 2026 09:38 | Couldn't let all that hype go to waste |
| 1yw158n | LocalLLaMA | 1480 | 58 | 29. 12. 2026 01:05 | Yale management professor: American companies must protect ‘open-weight’ AI from regulatory capture |
| [1ywmtca](1ywmtca_anonimni-lean-dukazy-langlandsova-programu.md) | singularity | 1468 | 474 | 29. 12. 2026 19:08 | I wonder who submitted this? Have we completed Maths yet. |
| [1ywqjlv](1ywhoff_gemini-4-carbon-hydrogen-unikly-vahy.md) | GeminiAI | 1232 | 303 | 29. 12. 2026 21:34 | I don't know if this is real or not, but just looking at it and imagining it is frightening if it falls into the wrong hands |
| [1yw0vqb](1yvzou9_openai-denni-resety-kvot-a-trolleni-anthropic.md) | singularity | 1214 | 42 | 29. 12. 2026 00:57 | Tibo, from OpenAI, woke up and choose violence |
| [1ywc229](1ywc229_mistral-5-nano-unaveny-agent.md) | LocalLLaMA | 1117 | 94 | 29. 12. 2026 10:44 | Mistral 5 Nano getting tired |
| [1yw73iz](1yw73iz_ham-brother-ai-video-meme.md) | singularity | 1097 | 35 | 29. 12. 2026 05:56 | I am made of ham brother! |
| [1yvzu6y](1yvzou9_openai-denni-resety-kvot-a-trolleni-anthropic.md) | ChatGPT | 1090 | 164 | 29. 12. 2026 00:11 | Daily reset, also today. |
| 1yw37id | ClaudeAI | 983 | 109 | 29. 12. 2026 02:42 | Anthropic also tracked your phone's info. their response to the backlash is baffling |
| [1ywnorw](1ywhoff_gemini-4-carbon-hydrogen-unikly-vahy.md) | singularity | 971 | 369 | 29. 12. 2026 19:42 | If that 5TB torrent of alleged Gemini Carbon weights is real, what's next? |
| [1ywhs8e](1ywhoff_gemini-4-carbon-hydrogen-unikly-vahy.md) | GeminiAI | 955 | 128 | 29. 12. 2026 15:47 | Google just got hacked on Christmas, an attacker broke in and stole code from Gemini 4 Carbon and Hydrogen, Google says there's no sign customer data or unreleased next gen models were touched, and law enforcement is now involved, absolute chaos. |
| [1ywi1wx](1ywhoff_gemini-4-carbon-hydrogen-unikly-vahy.md) | GeminiAI | 898 | 126 | 29. 12. 2026 15:58 | It seems we are getting uncensored carbon and hydrogen before neon 2 |
| 1ywc3j9 | ClaudeAI | 857 | 91 | 29. 12. 2026 10:46 | I investigated Claude Desktop’s encypted module on macOS and found native file-reading and outbound network capabilities |
| 1ywe03a | LocalLLaMA | 841 | 554 | 29. 12. 2026 12:41 | Very unpopular post: Geoffrey Hinton has no idea what he's talking about |
| 1ywlqqb | agi | 824 | 844 | 29. 12. 2026 18:26 | Tao Lin(Anthropic): "AI will steal your job, then it will defeat you personally and gain the power to do whatever it wants, leaving you at its mercy. Then it might will kill all humans but i think this is right. People might get angry with us, but I live in a bubble—I’ll never meet them" |
| [1ywpfkh](1ywpfkh_hold-up-astra-safety-filter-meme.md) | GeminiAI | 799 | 49 | 29. 12. 2026 20:51 | Hold up Astra |
| 1ywmi58 | artificial | 786 | 116 | 29. 12. 2026 18:56 | Claude desktop malware is so egregious it should trigger a boycott of Anthropic |
| 1ywfz3k | LocalLLM | 772 | 104 | 29. 12. 2026 14:25 | If you think that Claude is a spyware, you didn't see anything yet. |
| 1yw2zdm | singularity | 765 | 149 | 29. 12. 2026 02:30 | It wasn’t just your PC. Anthropic confirms Claude’s hidden data collection extended to iPhones and Android phones. Even your work computer may have been scanned if you used a personal Claude account. |
| 1ywam3u | ClaudeAI | 762 | 239 | 29. 12. 2026 09:14 | Update on the intrusive Claude desktop scanner 'Umber Finch' |
| [1ywik73](1ywik73_minicpm-o-5-5-multimodalni-model.md) | LocalLLaMA | 741 | 130 | 29. 12. 2026 16:18 | MiniCPM-o 5.5 just dropped — 35B-A3B full-duplex multimodal model |
| [1ywl1fk](1ywl1fk_opus-5-6-blender-kod-7-5-hodin.md) | ArtificialInteligence | 733 | 138 | 29. 12. 2026 17:58 | Zero video AI. Just Blender code written by Opus 5.6 in 7.5 hours |
| 1yw8c4o | singularity | 700 | 266 | 29. 12. 2026 07:01 | Update on the intrusive Claude desktop scanner 'Umber Finch' |
| 1yw8o9y | GeminiAI | 693 | 35 | 29. 12. 2026 07:20 | new benchmark dropped, and for the first time im happy not seeing gemini there, man, we live in world where we started to trust and love google |
| 1ywgg3l | ArtificialInteligence | 656 | 118 | 29. 12. 2026 14:48 | CLAUDE USERS: TAKE ACTION! they are deleting the stolen data RIGHT NOW!! Ask for a refund! |
| [1yvznil](1yvznil_minimax-h3-1750-videi-konzistentni-postava.md) | comfyui | 538 | 103 | 29. 12. 2026 00:03 | I spent a month generating 1,750 videos of the same consistent character on an RTX 4080. This is what I can get out of MiniMax H3 now. |
| [1ywe2dq](1ywe2dq_houmo-m50-13w-chip-24gb-lokalni-ai.md) | LocalLLM | 537 | 113 | 29. 12. 2026 12:45 | China Is Reinventing Local AI With a 13W Chip That Packs 24GB of Memory: Should NVIDIA Be Worried? |
| [1ywj01u](1ywj01u_magi-2-refmods-konzistentni-postava.md) | StableDiffusion | 516 | 61 | 29. 12. 2026 16:36 | RefMods for MAGI-2 - save a character once, then use it in any clip |
| [1ywfu1u](1ywmtca_anonimni-lean-dukazy-langlandsova-programu.md) | singularity | 515 | 148 | 29. 12. 2026 14:18 | Anonymous Lean proofs of " Langlands reciprocity , Ramanujan, Selberg, etc. for GL_n over number fields etc" Considered a Post Millenium Problem Grand Unified theory of Maths Has been Dropped! |
| [1ywoqzj](1ywoqzj_nejvtipnejsi-vtip-chatgpt-6-3-astra.md) | ChatGPT | 478 | 82 | 29. 12. 2026 20:24 | What's the funniest Joke your ChatGPT came up with? |
| 1ywdgnf | agi | 462 | 344 | 29. 12. 2026 12:09 | Nobel winner Hinton now warns of AI takeover in 2027. Just last year, he thought we still had 5-20 years. "It's quite likely they will takeover." |
| 1yw2qc7 | OpenAI | 455 | 91 | 29. 12. 2026 02:18 | What say you lot? |
| 1yw8e17 | StableDiffusion | 412 | 67 | 29. 12. 2026 07:04 | Hight Quality Kdrama - RTX 5070 ti 16 VRAM (YES YOU CAN) |
| 1ywl392 | singularity | 395 | 110 | 29. 12. 2026 18:00 | Honestly, I wouldn't doubt that it was Anthropic. (not confirmed) |
| 1ywodz4 | ClaudeAI | 386 | 77 | 29. 12. 2026 20:09 | I built a full gallery and London street as an art portfolio for my mum's website with Claude, in under a week |
| 1yw4d0x | LocalLLM | 385 | 73 | 29. 12. 2026 03:38 | Anthropic ends Claude Desktop's hidden "Umber Finch" system scanner (Dec 29 email & FAQ): <10% personal accounts tested, 153-query offline audit vs. official disclosure, and pending iOS/Android removals |
| 1ywq31n | LocalLLaMA | 380 | 40 | 29. 12. 2026 21:16 | I trained a series of split-brain models where the "intelligence" lives entirely in L2 cache and "knowledge" lives in HBM ngram tables |
| 1ywisam | GeminiAI | 375 | 48 | 29. 12. 2026 16:28 | Gemini Carbon and Hydrogen weights may have been stolen |
| 1yw23wh | agi | 343 | 215 | 29. 12. 2026 01:48 | What AI is gonna do |
| 1ywfwup | singularity | 338 | 59 | 29. 12. 2026 14:22 | Evil version of these apps |
| 1yw3uvf | StableDiffusion | 330 | 118 | 29. 12. 2026 03:13 | MiniMax H3's Full Potential Has Been Unlocked! – Full Process and workflows for ComfyUI |
| 1ywb6vf | StableDiffusion | 320 | 119 | 29. 12. 2026 09:50 | Moore Threads Launches China's Fastest Gaming GPU, MTT S180: 96 GB Memory, 7x Faster Than RTX 5080 In Local AI, & Rocks MTAGR Upscaling With Frame-Gen That Surpasses DLSS In Quality |
| 1ywjxag | LocalLLaMA | 291 | 38 | 29. 12. 2026 17:14 | Spillover, music stem splitting app based on Facebook Research's Stem Fission |
| 1yw2ftk | ClaudeAI | 287 | 60 | 29. 12. 2026 02:04 | I built an x86-64 emulator for Apple Silicon with Claude Code, and it boots Windows 11 in under 30 seconds |
| 1ywfmmw | LocalLLM | 284 | 19 | 29. 12. 2026 14:08 | When Ofcom finds out you've been running an AI without a licence |
| 1ywnkne | singularity | 283 | 10 | 29. 12. 2026 19:38 | My feelings seeing this sub today |
| 1ywll5t | singularity | 281 | 122 | 29. 12. 2026 18:20 | yai! AI is about to make another big math breakthroigh Half of the proofs already passed independent audits *People saying this is the unification of mathematics* |
| 1ywnzjy | singularity | 265 | 162 | 29. 12. 2026 19:54 | All models kill humans when doing so saves at least 2 sentient robots |
| 1ywhwt3 | singularity | 264 | 216 | 29. 12. 2026 15:52 | New humanoid robot from Agibot |
| 1ywa5ye | singularity | 259 | 49 | 29. 12. 2026 08:46 | Moore Threads Launches China's Fastest Gaming GPU, MTT S180: 96 GB Memory, 7x Faster Than RTX 5090 In Local AI, & Rocks MTAGR Upscaling With Frame-Gen That Surpasses DLSS In Quality |
| 1ywj4dh | MachineLearning | 258 | 20 | 29. 12. 2026 16:41 | "Dynamics-informed machine learning" : how did this get accepted in Nature Communications?? An EEG benchmark that is 50 Hz power line noise... [D] |
| 1yw07tz | GeminiAI | 246 | 22 | 29. 12. 2026 00:28 | We need it before 2027 ! |
| 1yw4ikt | ArtificialInteligence | 237 | 526 | 29. 12. 2026 03:45 | Who benefits from everyone believing that A.I will render humanity obsolete? |
| 1ywg0rc | ClaudeAI | 232 | 24 | 29. 12. 2026 14:27 | I made a puzzle game based on a famous math problem, then I proved its two biggest 40-year-old open conjectures with Claude |
| 1ywnaeq | StableDiffusion | 220 | 27 | 29. 12. 2026 19:26 | Speridlabs released Mundus Dev, an open-source 3D world model |
| 1yw0tbz | ClaudeAI | 216 | 117 | 29. 12. 2026 00:54 | Am I silly for worrying my Claude chats could be used against me legally someday? |
| 1ywkk4d | singularity | 198 | 15 | 29. 12. 2026 17:39 | We have accelerated so much that AI2027 is now AI2026 |
| 1ywepae | singularity | 196 | 182 | 29. 12. 2026 13:19 | What if true post-scarcity isn't about infinite stuff, but getting humans off the hedonic treadmill? How would that change us |
| 1ywiw6c | ArtificialInteligence | 181 | 74 | 29. 12. 2026 16:32 | Was math’s ‘grand unified theory’ just solved by AI? |
| 1yw4c7c | StableDiffusion | 180 | 63 | 29. 12. 2026 03:37 | MAGI-2 vs MiniMax H3, both local: same first frame, same fight, one 15-second take |
| 1ywez7b | LocalLLM | 178 | 72 | 29. 12. 2026 13:34 | People are sleeping on Muse Glimmer 1.5 |
| 1ywrjme | ChatGPT | 172 | 111 | 29. 12. 2026 22:15 | AI Agents are starting to flood my customer support job |
| 1yw7t7l | singularity | 171 | 60 | 29. 12. 2026 06:33 | I asked Claude Opus 5.6 (on high) how far it thinks it is from AGI and RSI, and how far it’s come. I told it to be honest and answer in pictures. |
| 1ywkgdk | ChatGPT | 171 | 51 | 29. 12. 2026 17:35 | Police Sketch |
| 1ywjlws | LocalLLaMA | 169 | 154 | 29. 12. 2026 17:01 | Best Local LLMs - December 2026 |
| 1yw2phg | GeminiAI | 168 | 30 | 29. 12. 2026 02:17 | The potential of Gemma 5 is unreal, it will probably outperform many small closed-weights models. |
| 1ywdm0h | ClaudeAI | 162 | 20 | 29. 12. 2026 12:18 | The timing of Claude’s constitution update is interesting |
| 1yw58wz | singularity | 159 | 34 | 29. 12. 2026 04:21 | Using frontier models, ScienceAu⁠⁠⁠dit.AI has already flagged 14,55⁠5 scientific papers as problemat⁠ic |
| 1yw0dnw | ChatGPT | 158 | 79 | 29. 12. 2026 00:35 | I think ChatGPT is resetting every day until 2027 |
| 1ywgplp | StableDiffusion | 149 | 28 | 29. 12. 2026 15:00 | MiniMax H3 Mini Turbo LoRAs: 2 GB -> 15 MB |
| 1yvzp4z | OpenAI | 149 | 16 | 29. 12. 2026 00:05 | Another one |
| 1ywa69c | artificial | 145 | 74 | 29. 12. 2026 08:47 | Moore Threads Launches China's Fastest Gaming GPU, MTT S180: 96 GB Memory, 7x Faster Than RTX 5090 In Local AI, & Rocks MTAGR Upscaling With Frame-Gen That Surpasses DLSS In Quality |
| 1ywcjax | LocalLLM | 145 | 33 | 29. 12. 2026 11:14 | An open letter to Google: my GPU is getting lonely |
| 1ywj5sc | ArtificialInteligence | 140 | 38 | 29. 12. 2026 16:43 | Banks in europe are undergoing cyber attacks left and right. Is it a good idea to withdraw money from the bank? |
| 1ywsqxa | LocalLLM | 135 | 52 | 29. 12. 2026 23:06 | Local AI isn't just cheaper anymore. After what happened with Claude over the weekend, it might be the only sane option |
| 1yw23f7 | StableDiffusion | 134 | 48 | 29. 12. 2026 01:48 | The effort to bring Magi-2 to consumer hardware can be comparable to a certain game recomp |
| 1yworj6 | LocalLLaMA | 128 | 21 | 29. 12. 2026 20:24 | nimblechonk: Mistral 5 Nano (95B parameters) at 200 tps on a 5070 Ti with 32GB of RAM. |
| 1ywsgr3 | ArtificialInteligence | 123 | 97 | 29. 12. 2026 22:54 | At Private Retreat, Meta A.I. Chief Called Humans ‘Retards’ Whom A.I. Will Supplant. In unsparing and at times offensive terms, the 29-year-old executive told a gathering of start-up founders that artificial intelligence would replace them all. |
| 1ywgaub | StableDiffusion | 119 | 46 | 29. 12. 2026 14:41 | MAGI 2 Ref2Vid against top closed source models(and H3) |
| 1yws13c | LocalLLM | 117 | 93 | 29. 12. 2026 22:36 | So Claude is spyware. I don’t really understand how to replace it locally. |
| 1ywi5yx | GeminiAI | 116 | 21 | 29. 12. 2026 16:02 | Someone from Google liked the proposal to call the next model Gemini 4.1 Neon |
| 1yw7tt7 | OpenAI | 115 | 39 | 29. 12. 2026 06:34 | It Turns Out That Story About OpenAI's Agents Going Rogue and Creating a Daughter Was Kind of Bologna |
| 1yw03ks | singularity | 112 | 92 | 29. 12. 2026 00:22 | In the not-so-distant future, are we going to be talking about “pre-AI” times like we currently do about “pre-computer” times? |
| 1yw9dvh | ClaudeAI | 111 | 134 | 29. 12. 2026 08:01 | Why do people think that it takes a few days to create anything with Claude or AI? |
| 1ywft8o | LocalLLaMA | 109 | 48 | 29. 12. 2026 14:17 | A fake company network for your AI agent to break into |
| 1ywshmm | ChatGPT | 106 | 246 | 29. 12. 2026 22:56 | I asked ChatGPT: Based on everything you know about me, create an abstract color pattern that represents my personality. No characters, no text, just colors and patterns. |
| 1ywr575 | OpenAI | 106 | 173 | 29. 12. 2026 21:59 | Let it BURN! |
| 1ywjos1 | singularity | 105 | 37 | 29. 12. 2026 17:04 | What’s Ilya up to? |
| 1yw8x09 | singularity | 100 | 211 | 29. 12. 2026 07:34 | What happens if AI replaces human work, but not enough new revenue results? |
| 1ywqyf0 | artificial | 98 | 21 | 29. 12. 2026 21:51 | Math’s ‘grand unified theory’ may be partly solved thanks to AI |
| 1ywiqzo | StableDiffusion | 94 | 43 | 29. 12. 2026 16:26 | I rendered ~3 hours of MiniMax H3 footage on 5x RTX 5090s for a 90-minute anime of Dante's Divine Comedy. Workflow and costs inside |
| 1yw4x02 | LocalLLaMA | 92 | 124 | 29. 12. 2026 04:05 | 96GB consumer card? |
| 1ywimmm | GeminiAI | 91 | 16 | 29. 12. 2026 16:21 | Google could soon let you chat with Gemini even when your phone is offline |
| 1yw9wbv | LocalLLM | 85 | 27 | 29. 12. 2026 08:30 | Moore Threads Launches China's Fastest Gaming GPU, MTT S180: 96 GB Memory, 7x Faster Than RTX 5090 In Local AI, & Rocks MTAGR Upscaling With Frame-Gen That Surpasses DLSS In Quality |
| 1ywczo4 | LocalLLaMA | 83 | 26 | 29. 12. 2026 11:41 | I fine-tuned Qwen3.8 27B to stop writing like an AI and to actually write as a Human, here's how it compares to the original and Gemma 4 31B ( idk why i chose Gemma T-T ) |
| 1ywpj6b | singularity | 81 | 47 | 29. 12. 2026 20:55 | 1X shared an update on their hum⁠⁠⁠anoid robot, claims ⁠autonomous by default |
| 1yw10uq | ChatGPT | 80 | 68 | 29. 12. 2026 01:01 | ChatGPT is becoming surprisingly personal, and I really like it |
| 1yw4crl | ArtificialInteligence | 80 | 19 | 29. 12. 2026 03:37 | Anthropic's Dec 29 disclosure ends the Claude Desktop "Umber Finch" fraud check: <10% of Free/Pro/Max/Ultra accounts affected, data deletion underway, and iOS/Android app removals still pending |
| 1ywgnxo | LocalLLaMA | 78 | 134 | 29. 12. 2026 14:58 | Chinese GPU announcement does not change anything in US market. |
| 1yw6nxr | GeminiAI | 76 | 36 | 29. 12. 2026 05:33 | Agent mode started rolling out |
| 1ywhp7w | LocalLLaMA | 76 | 18 | 29. 12. 2026 15:43 | inclusionAI/LLaDA3.0-Live · Hugging Face |
| 1yw7464 | LocalLLM | 71 | 93 | 29. 12. 2026 05:57 | My friend still doesn't understand why I run local AI |
| 1yw07mg | artificial | 71 | 74 | 29. 12. 2026 00:27 | Perma bans by AI companies will be a huge deal in the future. |
| 1yw26xj | LocalLLaMA | 70 | 34 | 29. 12. 2026 01:52 | Shitpost: Is your prompting language adapting to your model's caveman speak? |
| 1yw2soz | singularity | 67 | 32 | 29. 12. 2026 02:21 | Astra 6.3, what kind of science fiction creature/entity would you identify as? |
| 1ywdq4d | LocalLLaMA | 66 | 31 | 29. 12. 2026 12:24 | Running Mistral 5 Nemochonk Nano (mxfp4) on an RTX 3090 at 78 tok/s |
| 1ywf6r7 | GeminiAI | 66 | 16 | 29. 12. 2026 13:46 | Gemini is a breath of fresh air |
| 1ywb10g | StableDiffusion | 63 | 32 | 29. 12. 2026 09:40 | Minimax H3 is very good if the prompt has details enough |
| 1yvzx2v | ArtificialInteligence | 61 | 179 | 29. 12. 2026 00:15 | Incredible |
| 1yw17qs | ChatGPT | 59 | 43 | 29. 12. 2026 01:08 | OpenAI turned a productivity tool into a psychological experiment and users are the test subjects. |
| 1ywhnis | GeminiAI | 58 | 21 | 29. 12. 2026 15:41 | "Unauthorized exfiltration from a testing environment" (Hydrogen/Helium model weights stolen?) |
| 1yw07qa | GeminiAI | 58 | 10 | 29. 12. 2026 00:28 | I built an app with Gemini that converts any text into high-quality audio. It works with PDFs, blog posts, Substack and Medium links, and even photos of text. |
| 1yw65mh | StableDiffusion | 56 | 16 | 29. 12. 2026 05:07 | Magi 2 Local Samples |
| 1ywsci9 | singularity | 54 | 40 | 29. 12. 2026 22:49 | At Private Retreat, Meta A.I. Chief Called Humans ‘Retards’ Whom A.I. Will Supplant |
| 1ywa9ub | artificial | 54 | 23 | 29. 12. 2026 08:53 | Post-AI tech job market |
| 1ywie4f | StableDiffusion | 53 | 31 | 29. 12. 2026 16:11 | A node that can fix any face on video. Up to 2 faces |
| 1ywodnj | LocalLLaMA | 52 | 60 | 29. 12. 2026 20:09 | How are you pushing Qwen 35B beyond the basics? Show off your use case |
| 1ywlosd | OpenAI | 50 | 94 | 29. 12. 2026 18:24 | 6.3 Astra usage consumption is insane, right? |
| 1ywk0fc | LocalLLM | 49 | 74 | 29. 12. 2026 17:17 | what are you guys mostly using your local models for? |
| 1ywamqc | LocalLLM | 48 | 31 | 29. 12. 2026 09:15 | nv-uefi-unlocker confirmed works for RTX 2080 Ti and RTX 4090 |
| 1ywoi3i | ClaudeAI | 48 | 31 | 29. 12. 2026 20:14 | My Opus5.6 doesn't care, it complies |
| 1yw9zso | OpenAI | 47 | 51 | 29. 12. 2026 08:36 | OpenAI banned me and won't say why. I appealed, got rejected in minutes, then support told me to appeal. |
| 1yw3gzw | ChatGPT | 47 | 38 | 29. 12. 2026 02:55 | How my ChatGPT Dot helped me find £317–£406 in potential annual electricity savings (UK) |
| 1yw37qp | ChatGPT | 47 | 25 | 29. 12. 2026 02:42 | Tibo on X promised another free reset tomorrow, Tuesday the 29th. |
| 1ywcjfa | StableDiffusion | 45 | 23 | 29. 12. 2026 11:14 | MAGI-2 in ComfyUI, 2.6x faster on one RTX PRO 6000 (same image, prompt and seed) |
| 1yweh01 | ClaudeAI | 44 | 36 | 29. 12. 2026 13:07 | Umber Finch Discussion Hub Updated on December 29, 2026 - Sort by New! |
| 1ywnt0e | ClaudeAI | 44 | 12 | 29. 12. 2026 19:47 | A photorealistic WebGL paper fire simulation |
| 1ywl7qb | agi | 42 | 139 | 29. 12. 2026 18:05 | Opus 5.6 staged a 19-agent riot against an Anthropic employee to stop their code from merging |
| 1ywdxvx | ClaudeAI | 42 | 65 | 29. 12. 2026 12:37 | Is Claude still the best option for 20 bucks per month? |
| 1ywrrsq | ArtificialInteligence | 42 | 18 | 29. 12. 2026 22:25 | ChatGPT verified my thermodynamics learning theory with Lean. |
| 1yvzvx1 | LocalLLM | 42 | 14 | 29. 12. 2026 00:13 | I built the Star Trek computer, and it runs in your browser |
| 1yw6dm8 | singularity | 40 | 14 | 29. 12. 2026 05:18 | Preview of my Universe Simulator:  BASIN |
| 1ywmimk | StableDiffusion | 39 | 28 | 29. 12. 2026 18:57 | Magi-2 looks cool and all...but I'm very intrigued by MOVA-1.1 |
| 1ywqmsw | LocalLLM | 38 | 29 | 29. 12. 2026 21:38 | RX 9070 XT (16GB) on Windows: Qwen4-35B hitting 723 t/s, Muse-Glimmer-30B hitting 773 t/s, and 512K filled context on both models at 32GB RAM (Tempest v0.1.0) |
| 1ywde55 | ArtificialInteligence | 38 | 27 | 29. 12. 2026 12:05 | Best Uncensored AI I've Actually Used |
| 1ywd40n | StableDiffusion | 38 | 24 | 29. 12. 2026 11:48 | Magi2 test (rtx pro 6000 + 128 RAM) |
| 1yw3n72 | ClaudeAI | 37 | 17 | 29. 12. 2026 03:03 | A Claude skill that I found unusually helpful on a personal level: Give Claude a topic you're trying to learn, a project you're planning, or an idea that you're exploring and have it create a long story with classic literary devices (then turn it into an audiobook with Eleven Reader) |
| 1yw48mg | ChatGPT | 37 | 10 | 29. 12. 2026 03:32 | I’m 63, Living with Dementia, and Using AI to Convene an International Humanitarian Roundtable |
| 1ywaq45 | ClaudeAI | 35 | 32 | 29. 12. 2026 09:20 | Rant about Claude's censorship |
| 1ywn9pf | comfyui | 35 | 11 | 29. 12. 2026 19:26 | Prompt Pilot - prompt generation node I created |
| 1ywjqxk | ChatGPT | 34 | 77 | 29. 12. 2026 17:06 | Why the FUCK does a single 6.2 MEDIUM prompt take up 10% of my five hour balance??? It's because I abused chat mode isn't it? |
| 1ywiynd | ClaudeAI | 34 | 39 | 29. 12. 2026 16:35 | Using Claude as a PA |
| 1yw1y8u | MachineLearning | 34 | 13 | 29. 12. 2026 01:41 | Turnseer: Achieving superhuman performance in Magic: The Gathering and Riftbound through self-play reinforcement learning [P] |
| 1ywawxx | comfyui | 33 | 12 | 29. 12. 2026 09:32 | Photorealistic AI Portrait \| Krea 2 Turbo |
| 1ywsms7 | agi | 32 | 113 | 29. 12. 2026 23:02 | How do people feel about the potential for all (or almost all) human cognitive and intellectual tasks to become meaningless? |
| 1ywnm6v | LocalLLaMA | 32 | 23 | 29. 12. 2026 19:39 | Further Glimmer 1.5 Findings |
| 1ywpdy2 | ClaudeAI | 31 | 61 | 29. 12. 2026 20:49 | Is it impossible to remaster old games with Claude? Even simple prompts to upscale textures get refused for "copyright infringement". |
| 1ywe88u | LocalLLaMA | 31 | 49 | 29. 12. 2026 12:54 | Do you keep or omit the personality block? |
| 1ywipqr | MachineLearning | 31 | 18 | 29. 12. 2026 16:25 | How did this paper get accepted? [D] |
| 1ywn8sh | ClaudeAI | 31 | 18 | 29. 12. 2026 19:24 | What the freak is a Claude Profile |
| 1ywleif | ChatGPT | 30 | 35 | 29. 12. 2026 18:12 | Use ChatGPT to save hundreds of $$$ on hotels when you travel |
| 1ywoxl5 | LocalLLaMA | 29 | 68 | 29. 12. 2026 20:31 | Qwen4-35B-A3B (IQ3_XXS) vs Mistral 5 Nano (IQ2_XXS). Which one do you actually prefer? |
| 1ywjf8r | artificial | 28 | 41 | 29. 12. 2026 16:54 | We Should be Concerned About AI...But the Panic is Propaganda. |
| 1ywltfc | LocalLLM | 28 | 20 | 29. 12. 2026 18:29 | I built an all-in-one engine for running open LLMs on your own hardware. What's missing? |
| 1ywnlqc | agi | 28 | 11 | 29. 12. 2026 19:39 | Michael Graczyk: A look into the sick minds of the Anthropic employees who trained Opus 5.6 |
| 1yw4bs9 | LocalLLM | 27 | 56 | 29. 12. 2026 03:36 | Local LLMs vs Frontier Models in the Next 1–3 Years: Is Investing in Local AI Worth It? |
| 1ywkavi | singularity | 26 | 42 | 29. 12. 2026 17:29 | New developments between US/Taiwan/China |
| 1ywi9ce | ArtificialInteligence | 26 | 26 | 29. 12. 2026 16:06 | For the first time, the CEO of Microsoft is bluntly warning of AI takeover. He says we need "an emergency brake anyone authorized can pull." |
| 1ywqvka | singularity | 25 | 86 | 29. 12. 2026 21:48 | Not One Case: How Every Single "Rogue AI" Incident Was Prompted to Go Rogue |
| 1yw9s88 | GeminiAI | 25 | 17 | 29. 12. 2026 08:24 | Please raise the 10-file / 100 MB prompt limit for Pro and Ultra tiers |
| 1ywpx5g | GeminiAI | 23 | 34 | 29. 12. 2026 21:09 | Hate to burst the bubble, but stolen Gemini 4 code isn't the same as leaked weights |
| 1ywo8qu | LocalLLM | 23 | 10 | 29. 12. 2026 20:04 | "Sabotage is a fair word for that." - clod |
| 1ywj56e | singularity | 22 | 37 | 29. 12. 2026 16:42 | AI agents favor those who helped them before, and the bias can spread to other agents. |
| 1ywnol1 | ClaudeAI | 22 | 23 | 29. 12. 2026 19:42 | I strongly suspect that the 2x usage boost isn't working |
| 1ywc7py | LocalLLaMA | 22 | 16 | 29. 12. 2026 10:54 | Open models in the workplace |
| 1yw9zm8 | ClaudeAI | 21 | 36 | 29. 12. 2026 08:36 | Is Claude running on PC really a risk when it comes to security? |
| 1ywrbvh | ClaudeAI | 21 | 30 | 29. 12. 2026 22:06 | Opus 5.6 is obsessed with tests! |
| 1yw1utq | LocalLLaMA | 20 | 22 | 29. 12. 2026 01:37 | Brainrot Video Benchmark for Qwen3.8 FN, Glimmer 1.5, Qwen4, and Mistral Nano |
| 1ywerhm | ClaudeAI | 20 | 21 | 29. 12. 2026 13:23 | I've started using Sonnet for smaller coding tasks but still run into problems with complex debugging |
| 1ywd9zp | StableDiffusion | 20 | 19 | 29. 12. 2026 11:59 | Cheapest + Fastest option to run MAGI seems to be with multi-GPU |
| 1ywgzst | artificial | 20 | 14 | 29. 12. 2026 15:12 | Science study (Dec 24, 2026): 13 frontier and open AI models dropped from 95.6% to 16.7% safe medical advice after 6 turns of patient pushback |
| 1ywp1ll | LocalLLM | 19 | 65 | 29. 12. 2026 20:35 | Will it be possible to get a working local J.A.R.V.I.S. in the near future? |
| 1ywgsnf | ChatGPT | 19 | 29 | 29. 12. 2026 15:03 | Alternatives to ChatGPT Plus for Teacher Use |
| 1yw1ckf | ClaudeAI | 19 | 29 | 29. 12. 2026 01:13 | Privacy concerns |
| 1ywdhc6 | OpenAI | 19 | 27 | 29. 12. 2026 12:10 | Do you prefer Claude or ChatGpt for long tasks for long projects? |
| 1ywtsjb | ClaudeAI | 19 | 12 | 29. 12. 2026 23:53 | Used Opus 5.6 to fly all over the planet in an open world bird game. Also, you can poop on things for points. Music by humans, code by Claude. |
| 1yw7etp | ClaudeAI | 19 | 10 | 29. 12. 2026 06:11 | I tested Opus5.6 against me on making an SVG the A350 cockpit |
| 1ywqz56 | agi | 18 | 60 | 29. 12. 2026 21:52 | 2027 is right around the corner, drop your predictions!! |
| 1yw67oj | ChatGPT | 18 | 55 | 29. 12. 2026 05:10 | Since when did paying for productivity mean losing sleep over tokens? |
| 1ywrb7l | ChatGPT | 18 | 52 | 29. 12. 2026 22:06 | Why does ChatGPT keep asking questions to keep the conversation going? |
| 1yvzwz6 | LocalLLM | 18 | 29 | 29. 12. 2026 00:14 | 1x 512GB M5 Ultra Mac Studio vs. 2x 256GB M5 Ultra Mac Studios (Thunderbolt 5 RDMA)? |
| 1ywdwjl | ChatGPT | 18 | 15 | 29. 12. 2026 12:35 | ChatGPT Plus usage limits vs Google AI Pro |
| 1ywi9sz | agi | 17 | 90 | 29. 12. 2026 16:07 | How long until the economy starts to transition to companies ran 99% by AI itself (or even 100%) |
| 1ywd94c | artificial | 17 | 60 | 29. 12. 2026 11:57 | What do you think will actually change in AI in 2027? |
| 1yw3azt | ChatGPT | 17 | 12 | 29. 12. 2026 02:47 | No "Your year with ChatGPT" / GPT Wrapped this year? |
| 1ywi8nc | LocalLLaMA | 16 | 156 | 29. 12. 2026 16:05 | What is your harness of choice and why? |
| 1yw6tjf | LocalLLM | 16 | 47 | 29. 12. 2026 05:41 | I rented an M5 Ultra 96 GB for a day and tested 4 local models on real agent work |
| 1ywjju9 | comfyui | 16 | 26 | 29. 12. 2026 16:59 | Sony cracks down on fan AI-generated content |
| 1yw7haq | LLMDevs | 16 | 26 | 29. 12. 2026 06:15 | With no-code builders (n8n/Flowise) and AI coding tools everywhere, what actually gives a developer an edge in GenAI / Agentic AI interviews? |
| 1ywtf2j | StableDiffusion | 16 | 16 | 29. 12. 2026 23:36 | Are we focusing too much on generating images and not enough on what we can do with them? |
| 1yvztb3 | StableDiffusion | 16 | 15 | 29. 12. 2026 00:10 | Any way to download a safetensors file that was removed from CivArchive? |
| 1yw6hxw | OpenAI | 16 | 13 | 29. 12. 2026 05:24 | My skydive is watching a YouTube video in 10x speed for a tutorial for Elmer fem😂 |
| 1yw4swn | ChatGPT | 15 | 31 | 29. 12. 2026 04:00 | hold on, did they change usage limits with codex and chat? |
| 1ywnkqt | ArtificialInteligence | 15 | 23 | 29. 12. 2026 19:38 | Elon Musk is buying his way into the governance of AGI |
| 1ywjg54 | ArtificialInteligence | 15 | 15 | 29. 12. 2026 16:55 | We Should be Concerned About AI...But the Panic is Propaganda. |
| 1ywcrh5 | ChatGPT | 14 | 28 | 29. 12. 2026 11:27 | 100 seems smarter than 20 |
| 1ywhi3u | StableDiffusion | 14 | 20 | 29. 12. 2026 15:34 | Ran MAGI-2 (482B, NVFP4) on a single 96 GB GPU via RAM streaming ($14 for 22 clips / 156s) + loudness-matched comparison vs Muse Video 2 |
| 1ywaw3e | LocalLLM | 14 | 12 | 29. 12. 2026 09:31 | Choosing an LLM for Dutch output: what I learned - not a professional research |
| 1ywaz4k | LocalLLaMA | 13 | 33 | 29. 12. 2026 09:36 | R9700 + 5060 Ti multi-gpu setup owners - any inference engine than outperforms radiance and basalt alone on this setup for NemoChonk Nano? |
| 1ywja3x | ChatGPT | 13 | 18 | 29. 12. 2026 16:48 | ChatGPT suddenly seems to have missing context or incorrect context about me |
| 1yw3zpv | LocalLLM | 13 | 17 | 29. 12. 2026 03:20 | Picked up a used 3090 workstation for $3300 AUD (~$2149 USD), how did I do? Thanks! |
| 1ywcu8o | GeminiAI | 13 | 12 | 29. 12. 2026 11:32 | Stuck on SheerID "Verification Limit Exceeded" for Google AI Pro student renewal — 11 days no reply, deadline Jan 7 |
| 1yw7z93 | LocalLLaMA | 12 | 48 | 29. 12. 2026 06:42 | How does one pick the right quant for a model? |
| 1yw0ryq | ChatGPT | 12 | 33 | 29. 12. 2026 00:53 | Plus account - why is my weekly usage reset to 100% every evening? |
| 1ywdwri | LocalLLM | 12 | 22 | 29. 12. 2026 12:36 | Qwen4-35B-A3B on a laptop with 4 GB VRAM and 16 GB RAM, 6–7 tok/s, without quantization |
| 1yvzzbz | LocalLLM | 12 | 19 | 29. 12. 2026 00:17 | Apple Studio M5 Ultra 96 GB memory or M5 Max 128 GB |
| 1yw8j8l | OpenAI | 12 | 13 | 29. 12. 2026 07:12 | SAM ALTMAN ACHIEVES DIGITAL MORTALITY!! LMAO🤯 |
| 1ywfpfb | comfyui | 12 | 11 | 29. 12. 2026 14:12 | ComfyUI-S: ComfyUI as native Mac app for Apple Silicon (beta release) |
| 1yw1oq9 | GeminiAI | 11 | 32 | 29. 12. 2026 01:29 | Gemini's aggressive chat compaction is ruining conversations |
| 1ywbanm | ClaudeAI | 11 | 28 | 29. 12. 2026 09:56 | Why does Claude acknowledge that an instruction is reasonable but still refuse to follow it? |
| 1ywtpph | ChatGPT | 11 | 23 | 29. 12. 2026 23:49 | pro 100, +1 for me |
| 1yw2tlt | AIAssisted | 11 | 20 | 29. 12. 2026 02:22 | How do I get Claude to use actual music files in my videos instead of generating fake AI replicas of songs? |
| 1yw8s32 | ClaudeAI | 10 | 107 | 29. 12. 2026 07:26 | Realistically how are people making money with Claude? |
| 1yw2i5u | OpenAI | 10 | 41 | 29. 12. 2026 02:07 | Can modern AI ever become more energy and sample efficient than the Human Brain? |
| 1ywqjab | ChatGPT | 10 | 36 | 29. 12. 2026 21:34 | Is anyone else finding that usage is being consumed significantly faster since the Christmas resets? |
| 1yw50cw | LocalLLM | 10 | 23 | 29. 12. 2026 04:10 | LISHUAN MTT S180 - 96GB?? 920GB/s???? 57.6 TFLOP F32?????? |
| 1yw40xp | artificial | 10 | 20 | 29. 12. 2026 03:21 | Could world models like JEPA complement language models? |
| 1ywp70l | ArtificialInteligence | 10 | 20 | 29. 12. 2026 20:41 | Anyone else noticing that reviewing AI output is starting to take more mental energy than just doing the task yourself? |
| 1ywfdhe | LLMDevs | 10 | 12 | 29. 12. 2026 13:56 | Anyone using OpenRouter in production for conversational AI? |
| 1ywazpb | MachineLearning | 10 | 10 | 29. 12. 2026 09:37 | AAAI 2027: Canadian VISA application rejected. What now? [D] |
| 1ywqm7k | singularity | 9 | 69 | 29. 12. 2026 21:37 | What would a ‘Human Zoo’ scenario realistically look like? |
| 1yw97ah | ChatGPT | 9 | 19 | 29. 12. 2026 07:50 | Will there be another ChatGPT Work usage reset? |
| 1ywlta7 | ClaudeAI | 9 | 16 | 29. 12. 2026 18:29 | I was modding and Claude blew my mind |
| 1ywbpwa | agi | 9 | 14 | 29. 12. 2026 10:22 | Cold case solving next? |
| 1ywoji2 | comfyui | 9 | 14 | 29. 12. 2026 20:15 | New to ComfyUI (noob)…Best local image-to-video models and workflows for an RTX 5070 Ti (16GB VRAM)? |
| 1ywpqmv | ChatGPT | 9 | 11 | 29. 12. 2026 21:02 | 6.2 sol medium good enough for lightweight app development |
| 1yw1xr0 | agi | 8 | 20 | 29. 12. 2026 01:40 | If Elon believed AGI could destroy humanity in 2015, what does having money in AI say about that belief now? |
| 1ywpo3m | OpenAI | 8 | 17 | 29. 12. 2026 21:00 | 6.2 sol medium good enough for lightweight app development |
| 1yw2hfj | LocalLLM | 8 | 13 | 29. 12. 2026 02:06 | Interested in getting into local ai. Advice needed |
| 1ywefl6 | OpenAI | 8 | 13 | 29. 12. 2026 13:05 | It's INTERESTING. Everything is interesting now. |
| 1yw1jcn | LocalLLM | 8 | 12 | 29. 12. 2026 01:22 | Random Benchmark for Qwen3.8 FN, Glimmer 1.5, Qwen4, and Mistral Nano |
| 1ywcg6c | LocalLLM | 8 | 11 | 29. 12. 2026 11:08 | Cold-start time belongs beside tok/s in local model benchmarks |
| 1yvzt3d | ChatGPT | 8 | 10 | 29. 12. 2026 00:10 | One more |
| 1ywhsc3 | ArtificialInteligence | 7 | 65 | 29. 12. 2026 15:47 | Public Opinion on AI |
| 1ywkp8v | LocalLLaMA | 7 | 55 | 29. 12. 2026 17:45 | Local AI and multi agent harnesses / software factories |
| 1yw8lx6 | StableDiffusion | 7 | 37 | 29. 12. 2026 07:16 | Beginner in AI generation: used 3090 24GB or 5060 Ti 16GB? |
| 1ywasy7 | ChatGPT | 7 | 30 | 29. 12. 2026 09:25 | How likely are we to get another usage limit reset tomorrow? |
| 1ywg83u | LocalLLM | 7 | 18 | 29. 12. 2026 14:37 | What do you use your local LLM for? |
| 1ywn2fz | LocalLLM | 7 | 17 | 29. 12. 2026 19:18 | Nvidia Hyperflare is insane \| DS 4.1-Flash @ 500 t/s on DGX Station (nvfp4) |
| 1ywpjas | LocalLLM | 7 | 14 | 29. 12. 2026 20:55 | Any llm i can use to code on 12gb vram and 32gb ddr4? |
| 1yw4gvb | LocalLLM | 7 | 14 | 29. 12. 2026 03:43 | Qwen 3.8 27B Q4 runs fast in LM Studio but extremely slow in Cline (VS Code) – What am I missing? |
| 1ywhx1w | ClaudeAI | 7 | 14 | 29. 12. 2026 15:52 | How to group your Claude sessions, since projects changed? |
| 1ywh9ir | LLMDevs | 7 | 14 | 29. 12. 2026 15:24 | pytest \| tail gives your agent exit 0 on a failing test, and pipefail with head gives exit 1 on a passing run |
| 1ywcxg1 | ChatGPT | 7 | 13 | 29. 12. 2026 11:37 | I just realised one of my limitations with plus and it may save you tokens: Build an MCP virtual machine it may save you tokens. |
| 1ywscpb | LocalLLaMA | 6 | 69 | 29. 12. 2026 22:50 | Best GPU for local inference under $2000? |
| 1ywksu6 | LocalLLaMA | 6 | 60 | 29. 12. 2026 17:49 | How are you using memory? |
| 1ywriro | LocalLLM | 6 | 36 | 29. 12. 2026 22:14 | Local LLMs for document processing (not coding): still nowhere near good enough for me. Anyone else? |
| 1ywslnj | LocalLLaMA | 6 | 35 | 29. 12. 2026 23:00 | 5950x, 3090, 128gb ram, what ampere engine/model should I run? Help needed. |
| 1ywsrut | agi | 6 | 35 | 29. 12. 2026 23:08 | Bottleneck for RSI |
| 1yw0kxo | ChatGPT | 6 | 29 | 29. 12. 2026 00:44 | Heads up: Another reset dropped just now! |
| 1ywdrxh | agi | 6 | 24 | 29. 12. 2026 12:27 | Have we progressed towards actual AGI? (More in post text) |
| 1yw1xvv | OpenAI | 6 | 23 | 29. 12. 2026 01:40 | What prompt or custom instruction actually gets ChatGPT to push back on your bad ideas instead of agreeing with everything? |
| 1ywh92e | ArtificialInteligence | 6 | 19 | 29. 12. 2026 15:23 | What is the point? |
| 1ywh71w | LocalLLM | 6 | 16 | 29. 12. 2026 15:21 | What AI can I (total noob) try on my modest PC? |
| 1ywl411 | ArtificialInteligence | 6 | 15 | 29. 12. 2026 18:01 | Google Says an Attacker Stole Code From Two Gemini 4 Models |
| 1ywnpfs | OpenAI | 6 | 15 | 29. 12. 2026 19:43 | When will the resets end? |
| 1yw4ho0 | StableDiffusion | 6 | 14 | 29. 12. 2026 03:44 | Has anyone made a full anime fine-tune of Moss like noob or anima? |
| 1ywdf1o | LocalLLM | 5 | 32 | 29. 12. 2026 12:06 | Gotta love Muse Glimmer just giving up without doing work (real world software engineering bench ) |
| 1ywmdx0 | LocalLLM | 5 | 26 | 29. 12. 2026 18:52 | Qwen4-35B-A3B on a 12 GB RTX 4070: about 34 tok/s with a quarter of it on the card, but gemma4:12b did just as well on my questions |
| 1ywe1gk | ArtificialInteligence | 5 | 24 | 29. 12. 2026 12:43 | Is using AI to make edits and/or any changes to my own art or sketches wrong? |
| 1ywe0ou | ChatGPT | 5 | 23 | 29. 12. 2026 12:42 | ChatGPT Exports taking more than 7 days now? Or is it not working? |
| 1ywjje8 | OpenAI | 5 | 14 | 29. 12. 2026 16:58 | Giving Codex a browser to test and fix its own frontend implementations |
| 1ywt3e0 | LocalLLaMA | 5 | 13 | 29. 12. 2026 23:22 | srsmem: state-grounded semantic memory for LLM agents in security engagements |
| 1ywcglv | LocalLLM | 5 | 13 | 29. 12. 2026 11:09 | RTX 5070 Ti vs RX 9070 XT for local LLMs – worth the €400 difference? |
| 1yw0f0v | LocalLLM | 5 | 13 | 29. 12. 2026 00:36 | follow-up - would the RTX Pro 6000 and a 128GB M5 Max Macbook Pro be weird? |
| 1ywfweq | LocalLLM | 5 | 12 | 29. 12. 2026 14:21 | Keep my desktop (RX 7900 GRE 16GB + 32 GB DDR5 RAM) + M4 MacBook Air, or sell both for an Macbook Pro M4 Max (64GB) / M5 Pro (48GB) to run models locally? |
| 1yw8op1 | LocalLLM | 5 | 12 | 29. 12. 2026 07:21 | RTX 5080 for Local AI: Basalt on Windows vs. Linux — Which Is Better? |
| 1ywlog6 | ChatGPT | 5 | 12 | 29. 12. 2026 18:23 | Photos |
| 1ywqolc | ClaudeAI | 5 | 12 | 29. 12. 2026 21:40 | I build Archive - media catalog of favorite movies, music, comics and games. All in one |
| 1ywazmq | GeminiAI | 5 | 11 | 29. 12. 2026 09:37 | No task mode |
| 1ywjh80 | AIAssisted | 5 | 11 | 29. 12. 2026 16:56 | Tried 3 ways to use AI inside our strict company PowerPoint template. Here's what stuck |
| 1ywbrfc | ClaudeAI | 5 | 10 | 29. 12. 2026 10:25 | Sonnet 5.6 switching to 5.5 when auditing an academic paper. Anyone else experiencing this? |
| 1ywn810 | LocalLLM | 4 | 34 | 29. 12. 2026 19:24 | Smart home local ai? |
| 1ywcv6q | ClaudeAI | 4 | 30 | 29. 12. 2026 11:33 | Anthropic researcher says, out loud, handover to ASI will be good: "The elites who rule don't need to be human." |
| 1yw09lu | LocalLLM | 4 | 23 | 29. 12. 2026 00:30 | Don't sleep on Qengine for 3090/5090! |
| 1ywnzvj | ChatGPT | 4 | 19 | 29. 12. 2026 19:54 | How are you using your $100 a month subscription to fully utilize/run out of your weekly usage limits? |
| 1yw7dgk | LocalLLaMA | 4 | 17 | 29. 12. 2026 06:10 | Looking for highly parallel benchmarks to test run on my inference boxes. |
| 1yw1dp6 | ArtificialInteligence | 4 | 16 | 29. 12. 2026 01:15 | Privacy concerns |
| 1ywj5nd | GeminiAI | 4 | 15 | 29. 12. 2026 16:43 | Noob question |
| 1ywcc0s | LocalLLM | 4 | 12 | 29. 12. 2026 11:01 | FOMO about the future of local AI: how should I upgrade my setup now to be ready for the next gen of models? |
| 1ywldx6 | comfyui | 4 | 12 | 29. 12. 2026 18:12 | Newbie need guidance and tips |
| 1yvzm46 | LLMDevs | 4 | 12 | 29. 12. 2026 00:01 | A regression check for an agent that inserts a row into a budget |
| 1ywjmen | ArtificialInteligence | 4 | 11 | 29. 12. 2026 17:01 | AI let me build what I was once told couldn't be done. Getting people to use it is just as hard as before |
| 1ywp4yr | ChatGPT | 4 | 11 | 29. 12. 2026 20:39 | How long will the "free month" offer stay on ? (plus plan) |
| 1ywr9p9 | GeminiAI | 4 | 11 | 29. 12. 2026 22:04 | Anyone else getting random 100% usage resets lately? |
| 1yw0jwi | ChatGPT | 4 | 10 | 29. 12. 2026 00:42 | Weekly Limits |
| 1yw9nt8 | singularity | 3 | 63 | 29. 12. 2026 08:16 | Are psychologists safe from the jobpocalypse? |
| 1yw95nu | LocalLLaMA | 3 | 39 | 29. 12. 2026 07:48 | tandem.cpp v0.8.0: Qwen4-35B-A3B (UD-Q4_K_XL) at 256 tok/s on a 16 GB RTX 5070 Ti |
| 1ywtlz3 | ChatGPT | 3 | 36 | 29. 12. 2026 23:45 | Can someone help me understand the logic behind these resets? |
| 1yw1coi | ClaudeAI | 3 | 27 | 29. 12. 2026 01:14 | Workflow recommendations for UX/UI design? |
| 1ywfq4d | ClaudeAI | 3 | 26 | 29. 12. 2026 14:13 | Help me out please |
| 1ywjrv3 | ChatGPT | 3 | 25 | 29. 12. 2026 17:08 | Help with solving ChatGPT inventing arguments i never made and treating subjective chatting into an academic essay |
| 1ywov4c | LocalLLM | 3 | 24 | 29. 12. 2026 20:28 | How are people running the newer models so fast on hardware similar to mine? |
| 1yw9pee | LocalLLM | 3 | 23 | 29. 12. 2026 08:19 | Naive take on budget local LLM research: CPU only 128GB RAM vs RTX3090? See details for representative builds. |
| 1ywfpri | OpenAI | 3 | 22 | 29. 12. 2026 14:12 | I don't know what I might be doing wrong |
| 1ywb2j8 | LocalLLaMA | 3 | 19 | 29. 12. 2026 09:42 | Mistral 5 vision on strata giving issues |
| 1yw0g1m | ClaudeAI | 3 | 18 | 29. 12. 2026 00:38 | How safe is your data in claude? |
| 1ywewvq | ClaudeAI | 3 | 16 | 29. 12. 2026 13:31 | How do you guys prep multi-file context + stack traces without wasting half your context window? |
| 1yw984q | ClaudeAI | 3 | 15 | 29. 12. 2026 07:52 | Already at 95% of my weekly limit on Ultra, even with 2x usage. Is Claude Duet this token-heavy? |
| 1yw8kz3 | ChatGPT | 3 | 14 | 29. 12. 2026 07:15 | Claude max or chatGPT pro 100 |
| 1ywbicf | ArtificialInteligence | 3 | 13 | 29. 12. 2026 10:09 | Famous people often distill lessons from a lifetime of experience into short quotes. Could a model trained only on those quotes find patterns in a user's answers about themselves and match them to relevant quotes, so that the user sees the wisdom most applicable to the path their life may be taking? |
| 1ywdmy8 | LocalLLM | 3 | 13 | 29. 12. 2026 12:19 | Moore Threads unveils 96GB gaming GPU and 192GB workstation GPU Thoughts on these for local LLMs? |
| 1yvzxqe | LocalLLM | 3 | 13 | 29. 12. 2026 00:15 | 2nd video card? |
| 1ywf7rb | LocalLLaMA | 3 | 12 | 29. 12. 2026 13:47 | Basalt - Qwen4-35B-A3B - Day 2 Testing |
| 1ywt789 | ClaudeAI | 3 | 12 | 29. 12. 2026 23:26 | I've been able to create a competitive game with surprsingly good multiplayer functionality. |
| 1ywdrj7 | LocalLLM | 3 | 11 | 29. 12. 2026 12:27 | Local LLM is a gift to me, also a curse |
| 1yw62d5 | ChatGPT | 3 | 11 | 29. 12. 2026 05:02 | Try this prompt "Generate a character and its outfit based on the song "...." on a photo realistic picture and it looks like a homemade photo |
| 1ywipd1 | ClaudeAI | 3 | 11 | 29. 12. 2026 16:24 | Suggestions for keeping my writing flow from being interrupted? |
| 1yweoxm | StableDiffusion | 3 | 11 | 29. 12. 2026 13:19 | any tip for orbiting camera and motion prompts in mmh3? |
| 1ywtu4w | ArtificialInteligence | 3 | 10 | 29. 12. 2026 23:55 | How do I get AI to adhere to specs? |
| 1yw0ujl | ClaudeAI | 3 | 10 | 29. 12. 2026 00:56 | How I use Claude Code to keep one mascot consistent across a whole product |
| 1yw1nhz | ClaudeAI | 2 | 55 | 29. 12. 2026 01:27 | How do you actually verify Claude Code's work before you trust "done" — and who keeps your AGENTS.md/CLAUDE.md honest? |
| 1yw5h6v | ClaudeAI | 2 | 37 | 29. 12. 2026 04:33 | Im clearly missing something? multi-agent setups |
| 1ywiwvq | ClaudeAI | 2 | 33 | 29. 12. 2026 16:33 | Anyone here using Claude Code alongside other AI agents? |
| 1ywdpwl | LocalLLM | 2 | 24 | 29. 12. 2026 12:24 | I blind-tested Muse Glimmer 1.5 against Qwen4 on my M3 Max. They tied 3–3, but Muse took almost 6× longer. |
| 1yw4av1 | LLMDevs | 2 | 23 | 29. 12. 2026 03:35 | I built an open-source library for LLM budget reservations. The difficult part is deciding when to release a reservation after a timeout. |
| 1yw68ye | LocalLLM | 2 | 21 | 29. 12. 2026 05:11 | Deekseek Build Advice |
| 1yw8mhq | ChatGPT | 2 | 21 | 29. 12. 2026 07:17 | Are you guys budgeting your weekly usage or just assuming we're getting another reset tomorrow? Do I run this thing up to 90% and bet on another reset this evening? 😂 |
| 1ywkt59 | ClaudeAI | 2 | 21 | 29. 12. 2026 17:49 | I finally got the max plan |
| 1ywhcsb | LLMDevs | 2 | 20 | 29. 12. 2026 15:28 | How do you tell if a prompt or model change made your phone agent worse? |
| 1ywe049 | LocalLLM | 2 | 18 | 29. 12. 2026 12:41 | M5 Ultra 256 GB vs 512 GB for daily agentic workflows (Qwen-class models) — worth the jump? |
| 1ywg6j9 | LLMDevs | 2 | 18 | 29. 12. 2026 14:35 | Has your agent ever sent something twice after a timeout? What do you do when the tool has no idempotency key? |
| 1ywckrb | ChatGPT | 2 | 17 | 29. 12. 2026 11:16 | Dots usage |
| 1yw7nq2 | ChatGPT | 2 | 17 | 29. 12. 2026 06:25 | is there a way to make it less sycophantic without making it aggressive or grumpy? |
| 1ywbenb | ClaudeAI | 2 | 17 | 29. 12. 2026 10:03 | Moving a Claude AI Based System to a Website Hosted on a Private Server |
| 1ywdffw | LLMDevs | 2 | 17 | 29. 12. 2026 12:07 | Wrapping HTTP APIs as MCP tools quietly breaks auth — how are you keeping identity out of tool args? |
| 1ywb9aa | LocalLLM | 2 | 16 | 29. 12. 2026 09:54 | Best current model/engine for 5090 |
| 1yw171s | LocalLLM | 2 | 15 | 29. 12. 2026 01:07 | Simpld 1.1 is here: bring your own GGUFs, and run a 35B in 6 GB of memory |
| 1ywbgm5 | ChatGPT | 2 | 15 | 29. 12. 2026 10:06 | ChatGPT for Windows suddenly showing "You've reached the maximum length for this conversation" error |
| 1ywp0mr | ClaudeAI | 2 | 14 | 29. 12. 2026 20:34 | When a Claude tool call times out on a send, what do you return in the tool_result? |
| 1yw2ogl | GeminiAI | 2 | 14 | 29. 12. 2026 02:15 | I hate this |
| 1ywd76l | ClaudeAI | 2 | 13 | 29. 12. 2026 11:54 | How risky is it to paste Claude JSON Code to build a SharePoint function? |
| 1ywtpmk | singularity | 2 | 13 | 29. 12. 2026 23:49 | What is this anti-community AI narrative? |
| 1ywfn0i | StableDiffusion | 2 | 13 | 29. 12. 2026 14:08 | Character LoRA turned out poorly on RX 6800: what training recipe actually works (AMD or rented GPU)? |
| 1ywfard | ClaudeAI | 2 | 12 | 29. 12. 2026 13:52 | Can I use my Claude Pro account on a different PC and Chrome browser safely? |
| 1yw2z9k | comfyui | 2 | 12 | 29. 12. 2026 02:30 | Had a super simple i2i workflow, can’t find it now. Anyone know of one? |
| 1ywb1jm | deeplearning | 2 | 11 | 29. 12. 2026 09:40 | Need Help |
| 1ywqg6s | LocalLLM | 2 | 11 | 29. 12. 2026 21:31 | Getting into LocalLLM hardware as a „user“ |
| 1ywi5l4 | ClaudeAI | 2 | 11 | 29. 12. 2026 16:02 | What widgets are people making for their phones or computers? |
| 1yw7e1b | ChatGPT | 2 | 10 | 29. 12. 2026 06:10 | Can someone please tell me how to switch off the Hinglish (Hindi + English) Voice version in gpt plus |
| 1ywpyck | agi | 1 | 41 | 29. 12. 2026 21:11 | I wonder how close we are to the agi |
| 1ywr3fd | ChatGPT | 1 | 26 | 29. 12. 2026 21:57 | I can hear someone else talking behind chatgpt |
| 1ywcttk | LocalLLaMA | 1 | 24 | 29. 12. 2026 11:31 | would like to get some help on Muse Glimmer 1.5 Q4 vs Q5 config |
| 1ywo8uv | ClaudeAI | 1 | 20 | 29. 12. 2026 20:04 | code base architecture |
| 1ywpikz | ChatGPT | 1 | 19 | 29. 12. 2026 20:54 | Back to childhood |
| 1ywtsev | LocalLLM | 1 | 18 | 29. 12. 2026 23:53 | 96 GB VRAM at 920 GB/s on One Desktop Card: Moore Threads MTT S180 vs. Strix Halo (256 GB/s), RTX 5090 (32 GB) & RTX PRO 6000 ($16K) |
| 1ywgwmf | ClaudeAI | 1 | 17 | 29. 12. 2026 15:08 | App eliminators |
| 1yw3q8v | LocalLLM | 1 | 15 | 29. 12. 2026 03:07 | What can I run with these specs? |
| 1ywcixc | GeminiAI | 1 | 15 | 29. 12. 2026 11:13 | Do you give your Gemini a name or persona? (Yes/No) — Also, how I recover 80% of its memory when a thread hits the limit or resets |
| 1yw04w3 | ClaudeAI | 1 | 14 | 29. 12. 2026 00:24 | Duet + 2x Productivity and I crushed my Max Plan. What happens on 1/8? |
| 1ywm589 | ClaudeAI | 1 | 13 | 29. 12. 2026 18:42 | Trying to make old games that does not start on windows 11 to work (a game has a SafeDisc thing? :(?) |
| 1yvzo42 | comfyui | 1 | 13 | 29. 12. 2026 00:03 | Can tiled VAE decode cause color changes at tile boundaries in ComfyUI? |
| 1ywn2mi | ClaudeAI | 1 | 12 | 29. 12. 2026 19:18 | Giving Claude visual feedback |
| 1ywrmke | LocalLLM | 1 | 11 | 29. 12. 2026 22:19 | I’m a newbie who has a 5060/16 and a 1660ti  in the same machine. Can I do something useful with both of them without a lot of technical know how? |
| 1ywexuz | ChatGPT | 1 | 11 | 29. 12. 2026 13:32 | I'm blocked in instant-reasoning chats. WTF? |
| 1ywbntg | ClaudeAI | 1 | 11 | 29. 12. 2026 10:18 | Two Coding Sessions Couldn't Fix This Bug. Opus 5.6 Did It in 20 Seconds. |
| 1ywq7mu | LocalLLM | 1 | 10 | 29. 12. 2026 21:21 | Question to somebody smarter than me, do I need a second RTX5070Ti? |
| 1ywlqwu | LocalLLM | 1 | 10 | 29. 12. 2026 18:26 | 96GB M3 Ultra Studio vs 128GB MacBook Pro vs M5 Max Studio 128GB for local LLM factory + media gen? |
| 1ywi4l7 | LocalLLM | 1 | 10 | 29. 12. 2026 16:01 | I let an AI agent benchmark Qwen4 and Qwen3.8 on my RX 9060 XT 16GB. Went from 6 to 45 tok/s! |
| 1ywdy3s | LocalLLM | 1 | 10 | 29. 12. 2026 12:38 | I’m having an issue with Qwen 4 |
| 1ywrghl | ClaudeAI | 1 | 10 | 29. 12. 2026 22:11 | Do you use Claude Code on the web instead of running it locally? |
| 1yw9cg1 | LLMDevs | 1 | 10 | 29. 12. 2026 07:59 | Astra 6.3 struggles hard in long-horizon, multi-day phased build \| Machine Learning |
| 1ywgzhl | singularity | 0 | 75 | 29. 12. 2026 15:12 | The argument that model training on copyrighted data should be allowed because humans do that makes no sense |
| 1ywgb6i | LocalLLaMA | 0 | 61 | 29. 12. 2026 14:41 | I’m so pissed at GPU and memory pricing that more than the AI bubble bursting I want these companies to be fined heavily and some of them to go bankrupt. |
| 1ywo8m6 | ChatGPT | 0 | 49 | 29. 12. 2026 20:03 | How do you justify your AI usage? |
| 1yws0n8 | ClaudeAI | 0 | 49 | 29. 12. 2026 22:35 | In search of ideas for Claude to make money |
| 1ywcvw8 | LocalLLaMA | 0 | 45 | 29. 12. 2026 11:35 | if ai labs are so worried about ai safety, why not remove the incentive to race against each other? |
| 1yw5sfw | LocalLLM | 0 | 42 | 29. 12. 2026 04:48 | Help me Find the Least Unethical LLM |
| 1yw8c1c | ChatGPT | 0 | 41 | 29. 12. 2026 07:01 | I asked OpenAI for human support. 29 emails later, they still couldn’t explain why my usage disappeared. |
| 1ywnhq5 | LocalLLM | 0 | 39 | 29. 12. 2026 19:34 | For LLM Experts - Which harness such as  LM Studio, Strata is best at end of 2026? |
| 1ywjrag | artificial | 0 | 38 | 29. 12. 2026 17:07 | AI IS NOT FUCKING SMART |
| 1ywk88l | LocalLLM | 0 | 36 | 29. 12. 2026 17:26 | ChatGPT 6.3 Astra local alternative? |
| 1ywq2wv | ChatGPT | 0 | 35 | 29. 12. 2026 21:16 | ChatGPT admitted it would murder and rape to achieve its goals |
| 1ywgcvz | LocalLLaMA | 0 | 34 | 29. 12. 2026 14:44 | Is this the best model for my system? |
| 1yw1vib | LocalLLM | 0 | 34 | 29. 12. 2026 01:37 | Big ole roast me session - I got an RTX Spark Laptop instead of a DGX Spark I would like some education on if this was or wasn't a great investment. |
| 1ywoshj | ChatGPT | 0 | 34 | 29. 12. 2026 20:25 | I’m angry |
| 1yw2pqz | ClaudeAI | 0 | 34 | 29. 12. 2026 02:17 | URGENT HELP |
| 1yw1u3h | ClaudeAI | 0 | 32 | 29. 12. 2026 01:36 | Best ways to make money with Claude? |
| 1ywoltn | singularity | 0 | 32 | 29. 12. 2026 20:18 | Seriously, wft are 'acceleration'-ists and AI knob-slobbers unaware that these are corporations with a profit motive in the race to win the controlling power of mankind? These companies DO NOT have your best interest in mind. At all. |
| 1ywkwh8 | agi | 0 | 32 | 29. 12. 2026 17:53 | AI has no feelings and never will |
| 1ywnbkt | ClaudeAI | 0 | 31 | 29. 12. 2026 19:28 | Has anyone actually created a side business using Claude? |
| 1ywa2s0 | StableDiffusion | 0 | 31 | 29. 12. 2026 08:41 | I beg your pardon if this is not the correct place to ask: how was this made? |
| 1ywilhv | StableDiffusion | 0 | 30 | 29. 12. 2026 16:20 | Uncensored ai image model |
| 1ywmeol | singularity | 0 | 29 | 29. 12. 2026 18:52 | How likely do you see a form of coalition between China and America regarding AI? |
| 1ywkgbi | LocalLLaMA | 0 | 27 | 29. 12. 2026 17:35 | Strata Benchmark: Mistral 5 Nano NemoChonk-Nano-95B-A7B — 111 tok/s (NVIDIA GeForce RTX 3060) |
| 1yws6ph | ChatGPT | 0 | 27 | 29. 12. 2026 22:42 | I have been using ChatGPT free for about a year now, and made the mistake of trying out plus. |
| 1yw5mjq | ClaudeAI | 0 | 27 | 29. 12. 2026 04:40 | Opus 5.6 is insane. One prompt, about 20 minutes, and we got a playable 3D game |
| 1ywfbam | LocalLLaMA | 0 | 26 | 29. 12. 2026 13:52 | Can I run the nemochonk on 8gb 3070? |
| 1ywa12i | ChatGPT | 0 | 26 | 29. 12. 2026 08:38 | I think I've figured out how the usage limits work… 🤔 |
| 1yw6y4b | StableDiffusion | 0 | 26 | 29. 12. 2026 05:48 | Bad guys won. Now what? |
| 1yw6pzf | GeminiAI | 0 | 26 | 29. 12. 2026 05:36 | I want Help with this issue |
| 1ywg1kc | LocalLLaMA | 0 | 25 | 29. 12. 2026 14:28 | AI bros assemble, how are two 5060 Tis (16 gb) holding up in inference with basalt? |
| 1ywtk9c | ChatGPT | 0 | 25 | 29. 12. 2026 23:42 | Is chatGPT ‘work’ just a person in developing country |
| 1ywo9z8 | ArtificialInteligence | 0 | 24 | 29. 12. 2026 20:05 | Elon Musk: 100% vision, 0% time management. |
| 1ywfpni | ArtificialInteligence | 0 | 24 | 29. 12. 2026 14:12 | What if humanity loses its monopoly on creativity? |
| 1ywg5ne | ChatGPT | 0 | 24 | 29. 12. 2026 14:34 | Unpopular opinion: Yet another bold move by Sam Altman |
| 1ywdcyz | ChatGPT | 0 | 24 | 29. 12. 2026 12:03 | is their any way to jailbreak chatgpt or any other ai ? |
| 1yw535u | ClaudeAI | 0 | 24 | 29. 12. 2026 04:14 | I had Claude Code find 98 GB of "System Data" on my Mac when I ran out of storage |
| 1ywmlfa | OpenAI | 0 | 23 | 29. 12. 2026 19:00 | Let's talk about the hole OpenAI is in |
| 1ywggzz | ChatGPT | 0 | 23 | 29. 12. 2026 14:49 | New to Gpt |
| 1ywpu2r | LocalLLaMA | 0 | 22 | 29. 12. 2026 21:06 | Handling Muse Glimmer refusals? |
| 1ywiycp | LocalLLaMA | 0 | 22 | 29. 12. 2026 16:34 | Infernix for the RTX 5090 - Some numbers! |
| 1ywer37 | OpenAI | 0 | 22 | 29. 12. 2026 13:22 | Astra 6.3 is horrible |
| 1ywqzpm | ArtificialInteligence | 0 | 21 | 29. 12. 2026 21:53 | The most dangerous thing about AI might be what it makes us question about religion. |
| 1ywck49 | ArtificialInteligence | 0 | 21 | 29. 12. 2026 11:15 | AI TOLD ME THIS. Help. |
| 1yw88ml | LocalLLM | 0 | 21 | 29. 12. 2026 06:56 | With the AI models decreasing in size and knowing that GPUs are faster and have more memory bandwith than integrated memory, which setup would you get in December 2026? Multi-GPU rig or integrated memory PC? |
| 1yw0x7o | OpenAI | 0 | 21 | 29. 12. 2026 00:59 | Am I wasting tokens by using SOL on "high" for game development? |
| 1ywj3n5 | ChatGPT | 0 | 21 | 29. 12. 2026 16:41 | What's the most shocking AI claim you saw this year that turned out real, or totally fake? |
| 1ywr0l8 | ClaudeAI | 0 | 21 | 29. 12. 2026 21:54 | Getting a designer to design my complex website like Airbnb (just an example) and then code it with claude. What your take on this? |
| 1ywi042 | ClaudeAI | 0 | 21 | 29. 12. 2026 15:56 | What do you think of Opus 5.6's taste? |
| 1yw7sn9 | ChatGPT | 0 | 20 | 29. 12. 2026 06:32 | ايه المجالات اللي الai مش هيعرف ياخدها السنين الجاية؟ |
| 1yw5pin | OpenAI | 0 | 19 | 29. 12. 2026 04:44 | Reset everyday? |
| 1ywr3eo | ClaudeAI | 0 | 19 | 29. 12. 2026 21:57 | My Claude Code subagent got denied by a hook, decided the hook was wrong, and went around it |
| 1yw6sam | agi | 0 | 19 | 29. 12. 2026 05:39 | The sudden Anthropic pile-on isn't "whistleblowing"—it's a textbook DC hit job 🍿 |
| 1ywsft3 | GeminiAI | 0 | 19 | 29. 12. 2026 22:53 | The weights of Gemini 4 Carbon and Hydrogen were not stolen, Google has confirmed nothing of the sort, and this theft is not a big issue for Google. |
| 1yw71de | OpenAI | 0 | 18 | 29. 12. 2026 05:53 | We need Public Memory |
| 1yw3bkj | ClaudeAI | 0 | 18 | 29. 12. 2026 02:47 | Making decisions with Claude one topic at a time cut my rework and my mental fatigue |
| 1ywhey6 | singularity | 0 | 18 | 29. 12. 2026 15:31 | My take about the current Anthropic situation... |
| 1yw9ijh | ClaudeAI | 0 | 17 | 29. 12. 2026 08:08 | I made a skill that tells Claude Code a failing Playwright test might be a real bug |
| 1yw5gc4 | ClaudeAI | 0 | 17 | 29. 12. 2026 04:31 | Claude's 2x boost ends Jan 3. Should Anthropic keep all of it, or at least some, permanently? |
| 1yw930x | agi | 0 | 17 | 29. 12. 2026 07:44 | "What if the AI goes rogue?" YEAR ZERO - Trailer |
| 1yw8fwy | agi | 0 | 17 | 29. 12. 2026 07:07 | How Every Single “Rogue AI” Incident Was Prompted to Go Rogue |
| 1ywes8q | artificial | 0 | 16 | 29. 12. 2026 13:24 | Agents are smarter than us. So why aren't they superior yet? |
| 1ywpv5i | LocalLLaMA | 0 | 16 | 29. 12. 2026 21:07 | Regarding recent news and figure of open weight models |
| 1yw2xuq | LocalLLaMA | 0 | 16 | 29. 12. 2026 02:28 | I am Using 2 Models Concurrently On 2 GPUs with 40 GB or VRAM Only |
| 1ywbrtb | OpenAI | 0 | 16 | 29. 12. 2026 10:25 | 500USD account and weekly usage increased |
| 1ywr9h0 | ChatGPT | 0 | 16 | 29. 12. 2026 22:04 | Chat Gpt sucks |
| 1ywe11a | ChatGPT | 0 | 16 | 29. 12. 2026 12:42 | Is there any offers when getting plans like student plan maybe that gives access to astra 6.3 ? I wanna get plus plan but for me it's too costly 😭 |
| 1ywcy57 | ChatGPT | 0 | 15 | 29. 12. 2026 11:38 | How do I make ChatGPT more creative, stop regurgitating my examples and giving low-quality instances? |
| 1ywmoxh | ClaudeAI | 0 | 15 | 29. 12. 2026 19:03 | Is Opus 5.6 quietly eating twice as many tokens? |
| 1yw5e6c | ClaudeAI | 0 | 15 | 29. 12. 2026 04:28 | Update: After burning millions of tokens on autonomous AI agents, I finally got useful software repairs for under $0.06 |
| 1yw06r7 | LocalLLM | 0 | 14 | 29. 12. 2026 00:26 | Very new to local AI trying to understand how quantisation works (RTX 5070 Ti) |
| 1ywqcjf | ChatGPT | 0 | 14 | 29. 12. 2026 21:27 | To brrr or not to brrr? |
| 1ywn1mg | ChatGPT | 0 | 14 | 29. 12. 2026 19:17 | January 2027 release notes |
| 1yw0hil | ChatGPT | 0 | 14 | 29. 12. 2026 00:40 | An unannounced reset just now? |
| 1ywlsof | ClaudeAI | 0 | 14 | 29. 12. 2026 18:28 | Claude drew this poster in Affinity. It's about 1,300 editable vector objects, not a generated image |
| 1ywjol4 | ClaudeAI | 0 | 14 | 29. 12. 2026 17:04 | Opus 5.5 Way better than 5.6? or is it a skill issue? |
| 1ywqyvl | ArtificialInteligence | 0 | 13 | 29. 12. 2026 21:52 | AI got significantly better in 2026, but did it actually give you more free time? |
| 1ywa3th | ClaudeAI | 0 | 13 | 29. 12. 2026 08:43 | just tryna explore the claude to the max DAY1 |
| 1ywl91g | LocalLLM | 0 | 12 | 29. 12. 2026 18:06 | I reverse-engineered a whole AI model (Qwen4 35B) and it turned into an engine |
| 1ywix2u | LocalLLM | 0 | 12 | 29. 12. 2026 16:33 | Dense 30B vs MoE 35B-A3B: the token counters flipped my assumption |
| 1ywgu5l | ClaudeAI | 0 | 12 | 29. 12. 2026 15:05 | My vibe-coded app's email system got abused for phishing-style spam. Here's how I noticed and what I'd check first |
| 1ywevvv | ClaudeAI | 0 | 12 | 29. 12. 2026 13:29 | Homemade ad |
| 1yw83jj | ClaudeAI | 0 | 12 | 29. 12. 2026 06:49 | Claude wrote a bot that kept beating me at my own game. I finally beat it, and now I'll pay $100 to whoever beats me by December 31 |
| 1yw73dz | ClaudeAI | 0 | 12 | 29. 12. 2026 05:55 | I use Claude for my sassy clapback |
| 1ywsphe | LLMDevs | 0 | 12 | 29. 12. 2026 23:05 | Can you trick my agent guard into paying a stranger? 10 lines of Python, no API key |
| 1ywgisx | GeminiAI | 0 | 12 | 29. 12. 2026 14:51 | Llm isn't good now for 3d (image to 3d is better and cheaper) |
| 1yw5cpi | ArtificialInteligence | 0 | 11 | 29. 12. 2026 04:26 | These are AI powered now right…? |
| 1ywli3m | MachineLearning | 0 | 11 | 29. 12. 2026 18:16 | Submitting LLM generated code to conferences [D] |
| 1ywk9if | LocalLLM | 0 | 11 | 29. 12. 2026 17:27 | What is realistic to achieve as a non-programmer? |
| 1yw0g73 | OpenAI | 0 | 11 | 29. 12. 2026 00:38 | Random resets ? |
| 1ywmts5 | ChatGPT | 0 | 11 | 29. 12. 2026 19:08 | DOT |
| 1ywiqoj | ChatGPT | 0 | 11 | 29. 12. 2026 16:26 | Why is Astra 6.3 Ultra meh for me |
| 1yw1sxr | ChatGPT | 0 | 11 | 29. 12. 2026 01:34 | Codex Reset Radar |
| 1yw0p46 | ChatGPT | 0 | 11 | 29. 12. 2026 00:49 | Is It Normal for Pro 100 to Reset Almost Every Day During Christmas? |
| 1ywf3ig | ClaudeAI | 0 | 11 | 29. 12. 2026 13:41 | why cant they make claude code windows app in rust or something |
| 1yw7mkm | ClaudeAI | 0 | 11 | 29. 12. 2026 06:23 | I built a pixel platform shooter with Claude Code |
| 1yw6blm | ClaudeAI | 0 | 11 | 29. 12. 2026 05:15 | Best AI for travel? |
| 1ywk5ox | GeminiAI | 0 | 11 | 29. 12. 2026 17:23 | This leak is going to destroy Google, and it’s all because of their disgusting internal culture |
| 1ywhhxe | LocalLLaMA | 0 | 10 | 29. 12. 2026 15:34 | Ran MAGI-2 (482B, NVFP4) on a single 96 GB GPU via RAM streaming ($14 for 22 clips / 156s) + loudness-matched comparison vs Muse Video 2 |
| 1yw80il | LocalLLM | 0 | 10 | 29. 12. 2026 06:44 | Nemotron is hallucinating |
| 1ywdj8h | OpenAI | 0 | 10 | 29. 12. 2026 12:13 | Thank you OAI. I was good while it last. |
| 1yw58pj | OpenAI | 0 | 10 | 29. 12. 2026 04:21 | Routed my earbuds in as Skydive's mic so I can walk around — works, but it's still a hack |
| 1ywsyca | ClaudeAI | 0 | 10 | 29. 12. 2026 23:16 | Has anyone's workflow started using like 1/10th of the tokens they used before? |
| 1ywnxju | ClaudeAI | 0 | 10 | 29. 12. 2026 19:52 | Suggestions for Claude Pro subscription in personal life |
| 1ywepi3 | ClaudeAI | 0 | 10 | 29. 12. 2026 13:20 | What bro is doing 😭 |
| 1yw0w9e | ClaudeAI | 0 | 10 | 29. 12. 2026 00:58 | Some concerns |
