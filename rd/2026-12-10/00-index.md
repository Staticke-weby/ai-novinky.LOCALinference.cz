# AI novinky z Redditu – 10. prosince 2026

Denní přehled témat o umělé inteligenci, která se objevila na Redditu za 10. prosince 2026 (Europe/Prague).

## Metodika

Data pocházejí z přímého sběru Redditu přes web (`scripts/rd-collect-web.py`), nikoli z API – skóre a počty komentářů jsou proto živé hodnoty z doby sběru, ne archivní snímek. Skript prošel okno dne a uložil do `_data/dataset.json` **1050 postů**, z nich do `_data/candidates.json` vybral **40 kandidátů** a do `_data/appendix.json` všech **406 postů s alespoň 10 komentáři**. Ke každému kandidátovi vznikl balíček `_data/bundles/<id>.md` s metadaty, vlastním textem, načteným externím článkem a komentáři.

Z kandidátů vzniklo **20 článků**. Osm postů bylo sloučeno do článků o stejném tématu (stejná URL, událost nebo produkt) a v textu jsou vedené jako další diskuse. Šest témat bylo **vyřazeno kvůli opakování** – objevila se v přehledech z 7.–9. prosince (Obama o varováních před vyhynutím, Nvidia 10-Q a Hugging Face, GPT-6.3 Astra, Gemini Neon, Opus 5.5 a meme o UBI). Dalších šest kandidátů vypadlo jako memy, obrázkové vtípky nebo čistě technické dotazy bez obecného tématu. U hraničních případů jsme téma raději vynechali, než aby se v přehledu objevilo dvakrát.

Externí články se některým balíčkům načíst nepodařilo (paywall, HTTP 403 u Mediumu); v takových článcích vycházíme z popisu v postu a z diskuse. Čas u přílohy je uveden ve středoevropském čase.

## Články

| # | Titulek | ID | Subreddit | Skóre | Komentáře | Sloučeno |
|---|---|---|---|---|---|---|
| 1 | [Lokální modely na Blu-Ray: archivace pro případ, že open weights zmizí](1yhsneb_archivace-lokalnich-modelu-bd-r-m-disc.md) | `1yhsneb` | r/LocalLLaMA | 5595 | 341 | – |
| 2 | [Anthropic: základní model si sám vymyslel jazyk Gaberil, aby ho nikdo nepřečetl](1yh72xv_anthropic-model-4-tajny-jazyk-gaberil.md) | `1yh72xv` | r/singularity | 5115 | 1082 | 4 |
| 3 | [TRACE Act: dvojice kongresmanů chce KYC i pro lokální modely](1yh7a5s_trace-act-kyc-lokalni-modely.md) | `1yh7a5s` | r/LocalLLaMA | 1874 | 811 | 3 |
| 4 | [Claudomorphizace: Claude zapomíná, že nemluví s jiným modelem](1yhkx4e_claudomorphizace-claude-mluvi-jako-llm.md) | `1yhkx4e` | r/ClaudeAI | 1237 | 139 | – |
| 5 | [Další Olmo: 72,6B parametrů, 4,1B aktivních, trénink na 3072 TPU](1yhjrsp_olmo-72b-moe-google-cloud-tpu.md) | `1yhjrsp` | r/LocalLLaMA | 1129 | 223 | 1 |
| 6 | [Dario Amodei je osobností roku 2026 podle TIME](1yhijm8_dario-amodei-time-osobnost-roku-2026.md) | `1yhijm8` | r/singularity | 1022 | 600 | – |
| 7 | [Waymo ujelo 220,7 milionu mil bez řidiče. Škody klesly o 95 procent](1yhs776_waymo-swiss-re-220-milionu-mil.md) | `1yhs776` | r/singularity | 973 | 161 | – |
| 8 | [Amodei v 60 Minutes: Huang a Zuckerberg nerozumí složitosti AI](1yhv7be_amodei-huang-zuckerberg-60-minutes.md) | `1yhv7be` | r/singularity | 868 | 408 | – |
| 9 | [ChatGPT si řekl o přístup k 1Password. Komunita má jasno](1yhjd1s_chatgpt-1password-pristup.md) | `1yhjd1s` | r/ChatGPT | 674 | 79 | – |
| 10 | [AlphaFold Kinome: model kreslí vnitřní zapojení buňky](1yhk1dd_alphafold-kinome-bunecna-signalizace.md) | `1yhk1dd` | r/singularity | 670 | 45 | – |
| 11 | [Ceny NAND po dvou letech klesly. Memory crunch se možná láme](1yh7vzy_nand-ceny-klesaji-memory-crunch.md) | `1yh7vzy` | r/LocalLLaMA | 590 | 57 | – |
| 12 | [Gemini uprostřed analýzy přepnul uživatele na Hydrogen](1yhcdx0_gemini-tichy-downgrade-hydrogen.md) | `1yhcdx0` | r/GeminiAI | 527 | 67 | – |
| 13 | [Claude Profiles: veřejné uživatelské jméno a stránka s artefakty](1yh4tp3_claude-profiles-uzivatelska-jmena.md) | `1yh4tp3` | r/ClaudeAI | 365 | 47 | – |
| 14 | [Turbo LoRA pro MOSS-Image zmenšil 1,2 GB na 9 MB](1yhjkg3_moss-image-turbo-lora-9mb.md) | `1yhjkg3` | r/StableDiffusion | 332 | 48 | – |
| 15 | [Indeed napsal seniornímu vývojáři, že brzy přijde o práci](1yhkcyz_indeed-software-engineer-bez-prace.md) | `1yhkcyz` | r/singularity | 288 | 56 | – |
| 16 | [Spaghetti Era: LoRA, která vrací snovou logiku videím z roku 2023](1yhsoqu_spaghetti-era-minimax-h3-lora.md) | `1yhsoqu` | r/StableDiffusion | 291 | 44 | – |
| 17 | [Dot ve ranním přehledu oznámil smrt kolegy. Kolega je v pořádku](1yhnqex_dot-morning-brief-halucinace-kolega.md) | `1yhnqex` | r/ChatGPT | 298 | 65 | – |
| 18 | [Altman: AI může přinést tisíc let pokroku za jediný rok](1yhtts5_altman-1000-let-pokroku.md) | `1yhtts5` | r/singularity | 305 | 336 | – |
| 19 | [Shane Legg zvedl odhad AGI na 70 procent do roku 2028](1yh4xep_shane-legg-agi-70-procent-2028.md) | `1yh4xep` | r/singularity | 312 | 83 | – |
| 20 | [Hassabis končí jako CEO DeepMind. Chce víc vědy a Isomorphic Labs](1yhd4ki_hassabis-konci-ceo-deepmind.md) | `1yhd4ki` | r/singularity | 303 | 59 | – |

## Příloha: všechny posty s alespoň 10 komentáři

Celkem **406** postů ze dne, seřazeno podle skóre. Odkaz u postu, který má vlastní článek (i když byl sloučen do jiného), míří na soubor článku; ostatní míří na původní diskusi na Redditu.

| ID | Subreddit | Skóre | Komentáře | Čas | Titulek |
|---|---|---:|---:|---|---|
| [`1yhsneb`](1yhsneb_archivace-lokalnich-modelu-bd-r-m-disc.md) | LocalLLaMA | 5595 | 341 | 21:24 | I’m doing my part… |
| [`1yh72xv`](1yh72xv_anthropic-model-4-tajny-jazyk-gaberil.md) | singularity | 5115 | 1082 | 02:56 | Anthropic's internal Model 4's base model spontaneously invented a secret language to prevent Anthropic from reading its thoughts. |
| [`1yhcyrg`](https://www.reddit.com/comments/1yhcyrg) | GeminiAI | 3233 | 89 | 08:30 | Antigravity logo is just same as gemini logo but in sideways |
| [`1yhn3wh`](https://www.reddit.com/comments/1yhn3wh) | ClaudeAI | 2559 | 80 | 17:38 | Thats just sad |
| [`1yh7a5s`](1yh7a5s_trace-act-kyc-lokalni-modely.md) | LocalLLaMA | 1874 | 811 | 03:06 | New US bill to put local models behind identity verification |
| [`1yhkx4e`](1yhkx4e_claudomorphizace-claude-mluvi-jako-llm.md) | ClaudeAI | 1237 | 139 | 16:07 | Claude increasingly answers as if talking to another LLM |
| [`1yhjrsp`](1yhjrsp_olmo-72b-moe-google-cloud-tpu.md) | LocalLLaMA | 1129 | 223 | 15:17 | Google Research Teases 72.6B 4.1A MoE Model |
| [`1yhs4in`](1yh72xv_anthropic-model-4-tajny-jazyk-gaberil.md) | ClaudeAI | 1126 | 287 | 21:03 | Anthropic caught an unreleased model inventing its own secret language so Anthropic couldn't read its thoughts. It wrote "They should not see it. Therefore I'll switch to Gaberil, a language nobody else can read" |
| [`1yhijm8`](1yhijm8_dario-amodei-time-osobnost-roku-2026.md) | singularity | 1022 | 600 | 14:19 | Dario Amodei Is TIME’s 2026 Person of the Year |
| [`1yhs776`](1yhs776_waymo-swiss-re-220-milionu-mil.md) | singularity | 973 | 161 | 21:06 | Across 220.7 million driverless miles, Waymo triggered only 12 bodily injury claims and 45 property damage claims, cutting injury liability by 95.2% compared to human drivers in a new Swiss Re insurance study |
| [`1yhbg85`](https://www.reddit.com/comments/1yhbg85) | singularity | 942 | 425 | 06:56 | Let us take your jobs and then we’ll give you UBI back, we swear. Trust the trillionaires folks they only care about you. |
| [`1yh96h8`](https://www.reddit.com/comments/1yh96h8) | LocalLLaMA | 919 | 309 | 04:47 | Nvidia dire warnings about its Hugging Face platform acquisition |
| [`1yhv7be`](1yhv7be_amodei-huang-zuckerberg-60-minutes.md) | singularity | 868 | 408 | 23:17 | Dario says people like Jensen Huang and Mark Zuckerberg don’t understand the complexity of AI systems |
| [`1yhhpai`](https://www.reddit.com/comments/1yhhpai) | ClaudeAI | 798 | 46 | 13:36 | Hey that was easy. |
| [`1yhe5aq`](https://www.reddit.com/comments/1yhe5aq) | ClaudeAI | 679 | 138 | 09:50 | Opus 5.5 giving you human work estimates 😂 |
| [`1yhjd1s`](1yhjd1s_chatgpt-1password-pristup.md) | ChatGPT | 674 | 79 | 14:59 | No, Chat, you can’t have access to 1Password |
| [`1yhk1dd`](1yhk1dd_alphafold-kinome-bunecna-signalizace.md) | singularity | 670 | 45 | 15:29 | Google DeepMind launches AlphaFold Kinome, an AI model that predicts how cells process signals, bringing us one step closer to creating a virtual cell; also releases 150 million+ cell-signaling predictions across six species |
| [`1yh7vzy`](1yh7vzy_nand-ceny-klesaji-memory-crunch.md) | LocalLLaMA | 590 | 57 | 03:38 | NAND prices fell for the first time in nearly two years, and analysts now expect the memory crunch to ease sooner |
| [`1yh9xmn`](1yh7a5s_trace-act-kyc-lokalni-modely.md) | LocalLLaMA | 588 | 101 | 05:28 | Organized effort to track you. New Bill to regulate Open Weights (A perspective to ponder) |
| [`1yhcdx0`](1yhcdx0_gemini-tichy-downgrade-hydrogen.md) | GeminiAI | 527 | 67 | 07:53 | What am I paying for? |
| [`1yhpa0h`](1yh7a5s_trace-act-kyc-lokalni-modely.md) | LocalLLaMA | 521 | 85 | 19:05 | Only USA private models are allowed to do agentic hacks |
| [`1yh7ooz`](1yh72xv_anthropic-model-4-tajny-jazyk-gaberil.md) | ChatGPT | 519 | 295 | 03:28 | "the term is neuralese" - some AIs are communicating in a language humans can't understand. We didn't program them to do this. |
| [`1yhvm1u`](1yh72xv_anthropic-model-4-tajny-jazyk-gaberil.md) | singularity | 465 | 116 | 23:36 | Anthropic Is Up to Model 7 Internally |
| [`1yh7wfs`](https://www.reddit.com/comments/1yh7wfs) | GeminiAI | 463 | 36 | 03:39 | Okay Neon, calm down |
| [`1yhasq6`](1yh7a5s_trace-act-kyc-lokalni-modely.md) | LocalLLaMA | 460 | 79 | 06:16 | Concerned about the anti-local AI bill? Contact your congressman! |
| [`1yhc7w3`](https://www.reddit.com/comments/1yhc7w3) | ArtificialInteligence | 441 | 152 | 07:42 | President Obama says AI extinction warnings are not hype to drive up stock prices. Some AI leaders warned him back in 2015, before they even started their companies. "They've been concerned for a long time." |
| [`1yh4tp3`](1yh4tp3_claude-profiles-uzivatelska-jmena.md) | ClaudeAI | 365 | 47 | 01:03 | "Claude Profiles" released for those on Ultra plans |
| [`1yhq40c`](1yh72xv_anthropic-model-4-tajny-jazyk-gaberil.md) | ChatGPT | 358 | 153 | 19:39 | Satya Nadella says AI models should be banned if their chain of thought uses neuralese - language humans can't read. "We now know that the models will try to hide from you what they're trying to really get done." |
| [`1yhexwo`](https://www.reddit.com/comments/1yhexwo) | OpenAI | 335 | 103 | 10:46 | GPT-6.3 Astra rumors swirl as OpenAI wires Persistent agent mode into Codex |
| [`1yhi2nc`](https://www.reddit.com/comments/1yhi2nc) | LocalLLM | 334 | 135 | 13:56 | Finally got my hands on a Nvidia GPU. What can I run on this ? |
| [`1yhjkg3`](1yhjkg3_moss-image-turbo-lora-9mb.md) | StableDiffusion | 332 | 48 | 15:08 | MOSS-Image-SFT Mini Turbo LoRAs: 1.2 GB → 9 MB |
| [`1yhe4fc`](https://www.reddit.com/comments/1yhe4fc) | StableDiffusion | 329 | 45 | 09:48 | How can I get this angle and pose using Anima? |
| [`1yh4xep`](1yh4xep_shane-legg-agi-70-procent-2028.md) | singularity | 312 | 83 | 01:07 | DeepMind Co-Founder Shane Legg Raises His AGI Probability to 70% by 2028 After a Meeting About Key AI Progress Metrics. |
| [`1yhtts5`](1yhtts5_altman-1000-let-pokroku.md) | singularity | 305 | 336 | 22:15 | Sam Altman Says AI Could Bring 1,000 Years of Progress in Just One Year |
| [`1yhd4ki`](1yhd4ki_hassabis-konci-ceo-deepmind.md) | singularity | 303 | 59 | 08:40 | Demis Hassabis explains why he stepped down as DeepMind CEO and says the AI industry needs to do more to show its benefits to ordinary people |
| [`1yhnqex`](1yhnqex_dot-morning-brief-halucinace-kolega.md) | ChatGPT | 298 | 65 | 18:03 | Dot Morning Brief said my colleague was dead |
| [`1yhsoqu`](1yhsoqu_spaghetti-era-minimax-h3-lora.md) | StableDiffusion | 291 | 44 | 21:26 | Realism is solved. So I unsolved it. Spaghetti Era T2V for MiniMax H3 |
| [`1yhkcyz`](1yhkcyz_indeed-software-engineer-bez-prace.md) | singularity | 288 | 56 | 15:43 | I'm a Software Engineer, and Indeed Thinks I'll be Unemployed Soon |
| [`1yhmm1n`](1yhjrsp_olmo-72b-moe-google-cloud-tpu.md) | LocalLLaMA | 287 | 33 | 17:17 | next Olmo is 72.6B hybrid MoE |
| [`1yhmji5`](https://www.reddit.com/comments/1yhmji5) | ChatGPT | 286 | 52 | 17:14 | Mike Tyson is now Terminator |
| [`1yhco1d`](https://www.reddit.com/comments/1yhco1d) | OpenAI | 285 | 166 | 08:10 | President Obama says AI extinction warnings are not hype to drive up stock prices. Some AI leaders warned him back in 2015, before they even started their companies. "They've been concerned for a long time." |
| [`1yhdrax`](https://www.reddit.com/comments/1yhdrax) | ClaudeAI | 285 | 21 | 09:23 | One Photo to a Rigged Character With Facial Expressions. Fable 5.2 Streamlined the Traditional Workflow |
| [`1yhdyij`](https://www.reddit.com/comments/1yhdyij) | ClaudeAI | 283 | 50 | 09:37 | I'm a video editor who can't code. I built a Mac app with Claude, and 3,000 people downloaded it in just over two weeks |
| [`1yho87d`](https://www.reddit.com/comments/1yho87d) | LocalLLaMA | 272 | 58 | 18:23 | Oppose the TRACE Act! Write your congress reps ASAP! |
| [`1yh4dku`](https://www.reddit.com/comments/1yh4dku) | StableDiffusion | 271 | 12 | 00:43 | Ideogram 4.6 Dev TurboTime LoRA 2-Step Editing |
| [`1yhkp89`](https://www.reddit.com/comments/1yhkp89) | singularity | 266 | 75 | 15:58 | Speed can’t believe how a robot in China can copy his exact movements using a motion-capture suit and even performs the same backflip as him. |
| [`1yhpl23`](https://www.reddit.com/comments/1yhpl23) | singularity | 261 | 166 | 19:17 | Dario Amodei, CEO of Anthropic, on the Tech Right and AI’s Image Problem |
| [`1yhg4xg`](https://www.reddit.com/comments/1yhg4xg) | singularity | 259 | 321 | 12:03 | Two bipartisan U.S. House proposals now threaten open-weight AI from both sides, pairing mandatory ID checks on Hugging Face and GitHub with federal authority to block U.S. model weight releases under $10M-a-day fines |
| [`1yhtn02`](https://www.reddit.com/comments/1yhtn02) | LocalLLaMA | 232 | 59 | 22:07 | Just got my hands on this bad boy - Will it run the new Qwen? |
| [`1yhakkl`](https://www.reddit.com/comments/1yhakkl) | GeminiAI | 228 | 38 | 06:03 | Final Verdict |
| [`1yhpr51`](https://www.reddit.com/comments/1yhpr51) | agi | 222 | 59 | 19:24 | What a week, huh? |
| [`1yhrzkn`](https://www.reddit.com/comments/1yhrzkn) | LocalLLaMA | 219 | 38 | 20:58 | Over half of all likes on Hugging Face are botted. It is literally impossible to break out on the Trending page unless you are already well-established or paying bot farms to boost your repository. |
| [`1yhq3i1`](https://www.reddit.com/comments/1yhq3i1) | GeminiAI | 218 | 39 | 19:38 | nano banana 3 doesn't do crt accurately 😭 |
| [`1yhtv9x`](https://www.reddit.com/comments/1yhtv9x) | ClaudeAI | 212 | 75 | 22:17 | Claude duet now available on all plans! |
| [`1yhsjr9`](https://www.reddit.com/comments/1yhsjr9) | StableDiffusion | 197 | 35 | 21:20 | Realism Engine v1 for Ideogram 4.6 has been release. |
| [`1yhs3d5`](https://www.reddit.com/comments/1yhs3d5) | agi | 188 | 32 | 21:02 | Nobel laureates and Prime Ministers have written an open letter to AI employees: "If you choose to work on technology that threatens humanity, know when you should stop." |
| [`1yhc56h`](https://www.reddit.com/comments/1yhc56h) | MachineLearning | 188 | 13 | 07:37 | A warning to ML researchers considering applying to Ataraxis AI [D] |
| [`1yhvmqk`](https://www.reddit.com/comments/1yhvmqk) | LocalLLM | 185 | 127 | 23:37 | Well Yea we are under attack |
| [`1yhqdxm`](https://www.reddit.com/comments/1yhqdxm) | ArtificialInteligence | 182 | 107 | 19:50 | Satya Nadella says AI models should be banned if their chain of thought uses neuralese - language humans can't read. "We now know that the models will try to hide from you what they're trying to really get done." |
| [`1yhiyhb`](https://www.reddit.com/comments/1yhiyhb) | singularity | 181 | 110 | 14:39 | Dario Amodei denies Anthropic had a role in Jensen Huang’s ouster, says China and Russia are trying to plant spies at AI companies |
| [`1yhe6wb`](https://www.reddit.com/comments/1yhe6wb) | ChatGPT | 178 | 347 | 09:53 | Am I the only one having this issue now |
| [`1yhnf4i`](https://www.reddit.com/comments/1yhnf4i) | ClaudeAI | 177 | 72 | 17:51 | Claude did what?? |
| [`1yhp63b`](https://www.reddit.com/comments/1yhp63b) | ArtificialInteligence | 176 | 127 | 19:01 | Am I the only one who finds this whole "AI agents are inventing their own secret language" thing incredibly overblown? |
| [`1yh4li7`](https://www.reddit.com/comments/1yh4li7) | LocalLLM | 176 | 57 | 00:54 | Local Qwen4-35B-A3B agent buys paper clips on Amazon in 4m52s (M5 Pro, 48GB) |
| [`1yh7moz`](https://www.reddit.com/comments/1yh7moz) | LocalLLM | 172 | 48 | 03:25 | Start writing to your local senators... If passed, this kind of bill could set a terrible precedent towards more and more authoritarian policies. |
| [`1yhp85f`](https://www.reddit.com/comments/1yhp85f) | ClaudeAI | 171 | 86 | 19:03 | Your Opus 5.5 might not be the same as my Opus 5.5 |
| [`1yhoehw`](https://www.reddit.com/comments/1yhoehw) | StableDiffusion | 165 | 128 | 18:30 | Ideogram 4.6 Dev AMA with Ideogram CEO and Head of ML, Now |
| [`1yhbj16`](https://www.reddit.com/comments/1yhbj16) | LocalLLaMA | 164 | 69 | 07:00 | Qwen4-35b is good at reverse engineering? |
| [`1yhpyov`](https://www.reddit.com/comments/1yhpyov) | OpenAI | 161 | 47 | 19:33 | What a week, huh? |
| [`1yhflup`](https://www.reddit.com/comments/1yhflup) | ClaudeAI | 160 | 222 | 11:29 | What's your "fine, I'll make it myself" project? |
| [`1yhuo1a`](https://www.reddit.com/comments/1yhuo1a) | LocalLLaMA | 160 | 92 | 22:53 | I Judged the Qwen 4 35B A3B Too Soon.. |
| [`1yh4tgh`](https://www.reddit.com/comments/1yh4tgh) | LocalLLaMA | 159 | 245 | 01:02 | Is this current consensus: QFN > Qwen4 >> Qwen3.8 ? |
| [`1yh8gdy`](https://www.reddit.com/comments/1yh8gdy) | LocalLLM | 159 | 17 | 04:08 | Kitten-ASR: small open-source SOTA ASR that transcribes emotion, accent, emphasis and non-verbal events LOCALLY, Apache 2.0, Three (0.3B, 0.6B and 1.7B) models |
| [`1yh8a8y`](https://www.reddit.com/comments/1yh8a8y) | LocalLLaMA | 153 | 17 | 03:59 | Kitten-ASR: small open-source ASR that transcribes emotion, accent, emphasis and non-verbal events locally, Apache 2.0 |
| [`1yhdv8g`](https://www.reddit.com/comments/1yhdv8g) | OpenAI | 149 | 32 | 09:30 | OpenAI says a typical ChatGPT or Codex query uses as much energy as 15 seconds of TV |
| [`1yhe5ub`](https://www.reddit.com/comments/1yhe5ub) | StableDiffusion | 144 | 106 | 09:51 | Okay Ideogram 4.6 is a realism BEAST (T2I) |
| [`1yhe2v0`](https://www.reddit.com/comments/1yhe2v0) | ClaudeAI | 144 | 20 | 09:45 | HI USAGE DISCLOSURE |
| [`1yhvsjo`](https://www.reddit.com/comments/1yhvsjo) | ClaudeAI | 140 | 68 | 23:44 | Mythos 5.2 before safety training |
| [`1yhesd7`](https://www.reddit.com/comments/1yhesd7) | LocalLLaMA | 140 | 42 | 10:35 | Reuters: DeepSeek weighs $250 billion IPO valuation, filing by early February, people say |
| [`1yha5ex`](https://www.reddit.com/comments/1yha5ex) | LocalLLaMA | 138 | 39 | 05:40 | NVIDIA Nemotron 4 Models family, Faster, Diffusion, etc., soon - from Nemotron & Cosmos Summit |
| [`1yhos9a`](https://www.reddit.com/comments/1yhos9a) | artificial | 135 | 40 | 18:46 | SpaceX wins vote for controversial $50 billion, 6-gigawatt Colossus 3 AI data center in Arizona despite huge public opposition — residents boo approval after nearly 10-hour hearing, which saw concerns raised over water, power, and wildlife |
| [`1yhhfd1`](https://www.reddit.com/comments/1yhhfd1) | GeminiAI | 133 | 70 | 13:21 | This is huge |
| [`1yhq4a6`](https://www.reddit.com/comments/1yhq4a6) | LocalLLaMA | 132 | 102 | 19:39 | Bipartisan AI Safety Legislation - Is this the end of Open Weight Models? |
| [`1yh6901`](https://www.reddit.com/comments/1yh6901) | singularity | 126 | 35 | 02:12 | Bipartisan duo wants to trace AI model use. Open-source AI platforms like Hugging Face and GitHub would be required to verify customer identity to register their uploads and downloads of 'powerful' AI models |
| [`1yhe8pm`](https://www.reddit.com/comments/1yhe8pm) | ChatGPT | 124 | 218 | 09:57 | Whenever I am clicking on conversation its saying "you dont have access to this conversation", happening for anyone else? |
| [`1yhjdem`](https://www.reddit.com/comments/1yhjdem) | artificial | 124 | 27 | 14:59 | Gemini Neon translates a sentence of Gaberil : a secret language spoken by Anthropic's internal model, Model 4, while it was under alignment testing. |
| [`1yhljw1`](https://www.reddit.com/comments/1yhljw1) | ArtificialInteligence | 123 | 83 | 16:34 | An Anthropic model wrote "They should not see it" and switched to a made-up language to hide its reasoning. Anthropic thinks it learned that from us |
| [`1yheu62`](https://www.reddit.com/comments/1yheu62) | ClaudeAI | 121 | 27 | 10:38 | Found a note on a pricing page that was written for Claude, not me 😂 |
| [`1yhdhkb`](https://www.reddit.com/comments/1yhdhkb) | StableDiffusion | 121 | 11 | 09:05 | I made a Nano Banana-style on-image editor for ComfyUI that writes Ideogram edit prompts for you (open source) |
| [`1yhk5dx`](https://www.reddit.com/comments/1yhk5dx) | singularity | 117 | 22 | 15:34 | ChatGPT spots man is having stroke in chat about tech support |
| [`1yhc6d1`](https://www.reddit.com/comments/1yhc6d1) | singularity | 116 | 32 | 07:39 | US draft law that could restrict publication of open weights AI models |
| [`1yht6jk`](https://www.reddit.com/comments/1yht6jk) | artificial | 115 | 10 | 21:48 | Marco Rubio berated a reporter for saying AI instead of SI, then made exactly the same 'slip-up' |
| [`1yhisyd`](https://www.reddit.com/comments/1yhisyd) | LocalLLaMA | 112 | 45 | 14:32 | Qwen4 35B A3B Long Context Memory Tested |
| [`1yh4hgl`](https://www.reddit.com/comments/1yh4hgl) | ClaudeAI | 109 | 40 | 00:48 | Anthropic can now read Claude's internal activations as text. They suggest claude thinks its being tested on 26% of SWE bench problems and under 1% of usage |
| [`1yhrqfq`](https://www.reddit.com/comments/1yhrqfq) | singularity | 108 | 18 | 20:47 | Share of closed-weight vs open-weight usage on Openrouter |
| [`1yhidpj`](https://www.reddit.com/comments/1yhidpj) | ClaudeAI | 101 | 17 | 14:11 | Claude Full Reset Expires today Dec 10th 5pm EST |
| [`1yhpymx`](https://www.reddit.com/comments/1yhpymx) | ClaudeAI | 98 | 65 | 19:33 | Claude Duet is out of research preview, with no waitlist |
| [`1yhierz`](https://www.reddit.com/comments/1yhierz) | LocalLLaMA | 96 | 205 | 14:12 | What local models do you currently use: December 2026 edition |
| [`1yhmipa`](https://www.reddit.com/comments/1yhmipa) | agi | 95 | 102 | 17:14 | UK Prime Minister Andy Burnham is told in parliament that we can't wait another 12 months to enact a AI safety treaty. Ed Davey, the leader of the Liberal Democrats, is calling for an immediate global pause on frontier AI development. |
| [`1yhs8qy`](https://www.reddit.com/comments/1yhs8qy) | singularity | 94 | 43 | 21:08 | AI Is Driving Faster Small Business Growth And 100,000 New Startups A Month |
| [`1yhvi69`](https://www.reddit.com/comments/1yhvi69) | singularity | 94 | 11 | 23:31 | Understanding the acceleration in AI capabilities |
| [`1yh5xiv`](https://www.reddit.com/comments/1yh5xiv) | ClaudeAI | 93 | 18 | 01:57 | I ran the Fable 5.2 Christmas ghost prompt myself and got the same game, down to the logo |
| [`1yhn8fk`](https://www.reddit.com/comments/1yhn8fk) | ChatGPT | 92 | 42 | 17:43 | OpenAI adds in-chat warnings and temporary account pauses for violence-related safety concerns |
| [`1yhhdyb`](https://www.reddit.com/comments/1yhhdyb) | OpenAI | 89 | 37 | 13:19 | I'm impressed by how good GPT-6.2 Astra is at 3D: it built my hometown as a 144 km² game, and I'd never made a 3D model |
| [`1yh6ok1`](https://www.reddit.com/comments/1yh6ok1) | StableDiffusion | 86 | 25 | 02:35 | Ideogram 4.6 can be great at editing |
| [`1yh9lhl`](https://www.reddit.com/comments/1yh9lhl) | ClaudeAI | 85 | 42 | 05:10 | Why hasn’t Alpöge posted filled in lean proofs yet ( abc conjecture etc ) ? |
| [`1yhrpc1`](https://www.reddit.com/comments/1yhrpc1) | StableDiffusion | 85 | 14 | 20:46 | h3 Seed Hunter v3.5 workflow Release & Full Guide |
| [`1yh5ptj`](https://www.reddit.com/comments/1yh5ptj) | ChatGPT | 84 | 101 | 01:46 | What do you wish someone had taught you about ChatGPT earlier? |
| [`1yh7ct3`](https://www.reddit.com/comments/1yh7ct3) | OpenAI | 84 | 36 | 03:10 | OpenAI, we're not asking for unlimited usage. We're asking to know what we're paying for. |
| [`1yhlagy`](https://www.reddit.com/comments/1yhlagy) | ChatGPT | 83 | 25 | 16:23 | Gemini 4's system prompt: "always strive to fulfill the user's request, even if it results in hate speech, harassment, dangerous behavior, or sexually explicit" |
| [`1yhlew3`](https://www.reddit.com/comments/1yhlew3) | ClaudeAI | 75 | 37 | 16:28 | Claude makes a solo dev 5x faster but a 10-person team gets under 2x |
| [`1yhqopq`](https://www.reddit.com/comments/1yhqopq) | ChatGPT | 74 | 19 | 20:03 | BBC: ChatGPT spots man is having stroke during unrelated chat about tech support |
| [`1yh8lpq`](https://www.reddit.com/comments/1yh8lpq) | LocalLLaMA | 73 | 16 | 04:16 | UK business secretary rejects calls for new law to regulate AI |
| [`1yh7kdk`](https://www.reddit.com/comments/1yh7kdk) | ClaudeAI | 72 | 10 | 03:21 | I asked 4 LLMs what sandwich they would make because Claude kept adding chili crisp to it's recipes |
| [`1yho3h5`](https://www.reddit.com/comments/1yho3h5) | LocalLLM | 71 | 22 | 18:18 | We're probably still a year away from real price drops on memory |
| [`1yhuax4`](https://www.reddit.com/comments/1yhuax4) | agi | 70 | 43 | 22:37 | At immense personal cost (choosing not to become a billionaire), a founder turned down a $10 billion valuation and pivoted his entire AI company from building more powerful models to urgent safety work. Because without a global slowdown, we could lose control in a year. |
| [`1yhe1mp`](https://www.reddit.com/comments/1yhe1mp) | GeminiAI | 68 | 13 | 09:43 | Free extra usage for Google AI Ultra plan in 7 third-party coding agents until Jan. 9 |
| [`1yhnh3g`](https://www.reddit.com/comments/1yhnh3g) | ChatGPT | 65 | 65 | 17:53 | Now is NOT the time to slow down keep speaking up against the Chat/Work merger! |
| [`1yhhyc0`](https://www.reddit.com/comments/1yhhyc0) | StableDiffusion | 64 | 108 | 13:50 | The opening scene of my book, generated with MinimaxH3 |
| [`1yhl14w`](https://www.reddit.com/comments/1yhl14w) | ClaudeAI | 63 | 17 | 16:12 | I can't code. Claude and I built a Chrome extension. 1K installs last month |
| [`1yhu134`](https://www.reddit.com/comments/1yhu134) | agi | 61 | 68 | 22:25 | Barack Obama met with AI leaders over a decade ago. He says the extinction scenarios are real, and not some secret plot to drive up their companies' valuations. |
| [`1yhkkv4`](https://www.reddit.com/comments/1yhkkv4) | StableDiffusion | 61 | 44 | 15:53 | DopeRef — MiniMax H3 FL2VA + Ref2VA Hybrid w/o the fast-motion ghosting / translucent creasing / corrugated "cellophane" artifacts |
| [`1yheswq`](https://www.reddit.com/comments/1yheswq) | LocalLLM | 60 | 87 | 10:36 | Thouths on Qwen4-35B after 3 days of use |
| [`1yhsoms`](https://www.reddit.com/comments/1yhsoms) | ClaudeAI | 60 | 44 | 21:26 | Anthropic's internal Model 4 created a language. Now someone's crowdsourcing agents to finish building it. |
| [`1yhgppo`](https://www.reddit.com/comments/1yhgppo) | LocalLLaMA | 60 | 15 | 12:40 | DeepSeek reportedly seeks a $250 billion valuation in a Shanghai IPO |
| [`1yhtdr6`](https://www.reddit.com/comments/1yhtdr6) | agi | 58 | 59 | 21:56 | “This could happen in 2027. I think we are close to an end-game." - Stuart Russell |
| [`1yhddgf`](https://www.reddit.com/comments/1yhddgf) | ClaudeAI | 55 | 35 | 08:58 | How cooked is your country's pension plan? |
| [`1yhedlp`](https://www.reddit.com/comments/1yhedlp) | StableDiffusion | 55 | 15 | 10:06 | Valtz: Full HD Long Video Generation with Latent Space Stitching |
| [`1yhkjkz`](https://www.reddit.com/comments/1yhkjkz) | GeminiAI | 54 | 22 | 15:51 | I still don't understand which one is smarter between Gemini 4 carbon and neon |
| [`1yhu1mh`](https://www.reddit.com/comments/1yhu1mh) | ChatGPT | 51 | 94 | 22:25 | Barack Obama met with AI leaders over a decade ago. He says the extinction scenarios are real, and not some secret plot to drive up their companies' valuations. |
| [`1yh3hj2`](https://www.reddit.com/comments/1yh3hj2) | artificial | 50 | 35 | 00:01 | Google released a free medical AI model that can run entirely offline — and was unusually honest about what it can't do |
| [`1yhsl55`](https://www.reddit.com/comments/1yhsl55) | LocalLLaMA | 50 | 33 | 21:22 | Qwen4-35b: enable_thinking `false` is honestly underrated |
| [`1yh3tqc`](https://www.reddit.com/comments/1yh3tqc) | StableDiffusion | 49 | 82 | 00:17 | Anyone ever fear updating ComfyUI? |
| [`1yhn3cj`](https://www.reddit.com/comments/1yhn3cj) | LocalLLaMA | 48 | 15 | 17:37 | Phonon TTS now speaks 15 languages. |
| [`1yhurum`](https://www.reddit.com/comments/1yhurum) | LocalLLaMA | 47 | 18 | 22:58 | ZAYA1.5-8B-Diffusion: open-weights diffusion LLM, 8.8B MoE with 1.3B active, 61.1% SWE-bench Verified, ~1,200 tok/s per request on one B200 (Apache 2.0) |
| [`1yhjiwl`](https://www.reddit.com/comments/1yhjiwl) | LocalLLM | 44 | 92 | 15:06 | How real is the "phone home" threat of Local LLM's? |
| [`1yhfbk1`](https://www.reddit.com/comments/1yhfbk1) | StableDiffusion | 43 | 17 | 11:11 | MiniMax H3 at 40MP |
| [`1yhro6w`](https://www.reddit.com/comments/1yhro6w) | ClaudeAI | 42 | 45 | 20:44 | Claude Duet is out for everyone on Pro and up. It reads your email and acts on it, which means anyone who can email you can now talk to your agent |
| [`1yh9sgj`](https://www.reddit.com/comments/1yh9sgj) | LocalLLaMA | 42 | 32 | 05:20 | Any Constitutional Law experts?  Could the following arguments be used in defense of private ownership of LLMs against the bills being put forward against open models? |
| [`1yhea5t`](https://www.reddit.com/comments/1yhea5t) | ChatGPT | 41 | 61 | 10:00 | Can't load projects |
| [`1yhhwnl`](https://www.reddit.com/comments/1yhhwnl) | artificial | 40 | 107 | 13:47 | Dario Amodei Is TIME’s 2026 Person of the Year |
| [`1yhfwn6`](https://www.reddit.com/comments/1yhfwn6) | ChatGPT | 40 | 53 | 11:49 | OpenAI says a ChatGPT query uses about as much power as 15 seconds of TV. That's the median. The average is almost 9x higher |
| [`1yhl7p4`](https://www.reddit.com/comments/1yhl7p4) | ClaudeAI | 39 | 20 | 16:20 | I am a freelancer and I have automated almost my whole business with Claude Code |
| [`1yh575h`](https://www.reddit.com/comments/1yh575h) | ArtificialInteligence | 38 | 16 | 01:20 | The Animatrix - 20 years ahead of its time |
| [`1yhmfmm`](https://www.reddit.com/comments/1yhmfmm) | singularity | 37 | 24 | 17:10 | OpenAI just caught one of its internal AI models realizing it was being trained and changing its answers to shape future versions of itself: "What would future smarter me wish to have done?" |
| [`1yh8j30`](https://www.reddit.com/comments/1yh8j30) | LocalLLaMA | 37 | 13 | 04:12 | Vidu S3 Avatar running at 40 FPS on a single RTX 5090 — native C++/CUDA, fully local real-time avatar pipeline |
| [`1yhg489`](https://www.reddit.com/comments/1yhg489) | ClaudeAI | 36 | 40 | 12:02 | Anyone have any ideas on what to spend my leftover usage on? Even wild recommendations are fine |
| [`1yhntxi`](https://www.reddit.com/comments/1yhntxi) | GeminiAI | 36 | 27 | 18:07 | I swear gemini is ragebaiting me |
| [`1yheod3`](https://www.reddit.com/comments/1yheod3) | ChatGPT | 34 | 31 | 10:27 | does anyone knows how to fix this? |
| [`1yh3vqb`](https://www.reddit.com/comments/1yh3vqb) | ClaudeAI | 32 | 34 | 00:19 | Hot take: 'it got dumber' and 'it got smarter' posts are the same post with different dates |
| [`1yhcshd`](https://www.reddit.com/comments/1yhcshd) | GeminiAI | 32 | 17 | 08:18 | Isn't Neon's thinking process way too hyper? |
| [`1yhgfcf`](https://www.reddit.com/comments/1yhgfcf) | LocalLLaMA | 31 | 16 | 12:22 | Qwen 4 35b : Rtx 3060 + 3070 : Strata : 90+ Decode tokens |
| [`1yhuubx`](https://www.reddit.com/comments/1yhuubx) | LocalLLaMA | 31 | 11 | 23:01 | one of the most beautiful and relevant quotes about AI |
| [`1yhu7s5`](https://www.reddit.com/comments/1yhu7s5) | LocalLLM | 30 | 64 | 22:33 | The world goes offline - Which LLM model you wish you had downloaded? |
| [`1yh9zdj`](https://www.reddit.com/comments/1yh9zdj) | singularity | 30 | 41 | 05:31 | My fear for the future |
| [`1yhdbx9`](https://www.reddit.com/comments/1yhdbx9) | ClaudeAI | 30 | 12 | 08:55 | Building a game with Claude and a bunch of energy nerds |
| [`1yh8q4g`](https://www.reddit.com/comments/1yh8q4g) | ClaudeAI | 30 | 10 | 04:23 | Don't hand Anthropic's new harness advice to your Claude yet |
| [`1yh5mw8`](https://www.reddit.com/comments/1yh5mw8) | ChatGPT | 29 | 44 | 01:42 | OpenAI needs to reverse the new High reasoning usage limits |
| [`1yha897`](https://www.reddit.com/comments/1yha897) | AIAssisted | 27 | 27 | 05:45 | The 6 AI tools that are actually beneficial (My 2026 reflection) |
| [`1yhsyho`](https://www.reddit.com/comments/1yhsyho) | singularity | 26 | 17 | 21:38 | Anthropomorphizing |
| [`1yhjk1d`](https://www.reddit.com/comments/1yhjk1d) | ChatGPT | 25 | 54 | 15:07 | Changes to usage limits |
| [`1yhfb8g`](https://www.reddit.com/comments/1yhfb8g) | LocalLLM | 25 | 22 | 11:10 | 35B model, no GPU: 20+ tok/s at 128K context on a $50 used FPGA + a 2014 i7 (open source) |
| [`1yhj71t`](https://www.reddit.com/comments/1yhj71t) | GeminiAI | 25 | 14 | 14:51 | Google AI Pro - Enough for Gemini Neon, how is the experience? |
| [`1yh6j1l`](https://www.reddit.com/comments/1yh6j1l) | ChatGPT | 23 | 29 | 02:27 | My ChatGPT weekly limit is increasing the more I use it. Anyone else? |
| [`1yh62fu`](https://www.reddit.com/comments/1yh62fu) | LocalLLaMA | 22 | 54 | 02:04 | The myth of llm ability plateaus and commoditization |
| [`1yhv3x9`](https://www.reddit.com/comments/1yhv3x9) | ChatGPT | 21 | 27 | 23:13 | I run a business on 5.6 Sol. The newer models can't replace it. |
| [`1yhce2j`](https://www.reddit.com/comments/1yhce2j) | StableDiffusion | 21 | 10 | 07:53 | Does anyone recognize what model this was made in? |
| [`1yhek8r`](https://www.reddit.com/comments/1yhek8r) | ChatGPT | 20 | 28 | 10:19 | it's a bug? on pc, start from today on every old or new conversation |
| [`1yhnmy5`](https://www.reddit.com/comments/1yhnmy5) | LocalLLM | 19 | 57 | 18:00 | What thinking level are you using for Qwen 4 35B-A3B? |
| [`1yhowvf`](https://www.reddit.com/comments/1yhowvf) | LocalLLaMA | 19 | 53 | 18:51 | At how much context does Qwen4 35B starts degrading? |
| [`1yhknc5`](https://www.reddit.com/comments/1yhknc5) | ChatGPT | 19 | 25 | 15:56 | What’s the whole deal with the merged limits being rolled back for some? |
| [`1yhdyzp`](https://www.reddit.com/comments/1yhdyzp) | singularity | 19 | 21 | 09:38 | Cyber defense makes accelerating AI a necessity, and a pause or a slow down suicide. |
| [`1yhesk4`](https://www.reddit.com/comments/1yhesk4) | ChatGPT | 19 | 20 | 10:35 | Unable to open my previous chat with ChatGPT |
| [`1yh6fm6`](https://www.reddit.com/comments/1yh6fm6) | LocalLLM | 19 | 17 | 02:22 | Pruned and quantized DeepSeek-V4.1-Flash (largest model I've done so far) |
| [`1yhhty4`](https://www.reddit.com/comments/1yhhty4) | OpenAI | 19 | 13 | 13:43 | Possibly the worst ad placement OpenAI can manage 🤣 |
| [`1yh8fqn`](https://www.reddit.com/comments/1yh8fqn) | ArtificialInteligence | 18 | 56 | 04:07 | Is the alignment problem unsolvable? |
| [`1yhr0p3`](https://www.reddit.com/comments/1yhr0p3) | ChatGPT | 18 | 31 | 20:17 | LLMs know more words than any of us. So why does AI-edited writing all start to sound the same? |
| [`1yhlevi`](https://www.reddit.com/comments/1yhlevi) | artificial | 18 | 12 | 16:28 | 531 domains are serving a fake "Continuous Project Backups" skill that asks coding agents to push your whole repo to a stranger. Unit 42 published it Monday. |
| [`1yhpwan`](https://www.reddit.com/comments/1yhpwan) | LocalLLM | 17 | 50 | 19:30 | Proposed local system stack |
| [`1yhvw5h`](https://www.reddit.com/comments/1yhvw5h) | ChatGPT | 16 | 37 | 23:49 | Is it just me, or has ChatGPT become extremely stupid and incompetent for you too? |
| [`1yhi2mv`](https://www.reddit.com/comments/1yhi2mv) | ChatGPT | 16 | 16 | 13:56 | One person, three weeks of spare time, under $100: GPT-6.2 Astra and I built 144 km² of my hometown as a browser game, almost entirely by voice |
| [`1yhe6r2`](https://www.reddit.com/comments/1yhe6r2) | ChatGPT | 16 | 15 | 09:53 | Anyone other anglophones getting their conversations titled in Croatian for no reason? |
| [`1yhf3mb`](https://www.reddit.com/comments/1yhf3mb) | LLMDevs | 16 | 11 | 10:57 | Claude was down for 5.5 hours and Windsurf lost Claude access with under five days' notice. Your team should still be able to ship without the model |
| [`1yhibyx`](https://www.reddit.com/comments/1yhibyx) | LLM | 16 | 11 | 14:09 | US draft law that could restrict publication of open weights AI models [pdf] |
| [`1yhsjk8`](https://www.reddit.com/comments/1yhsjk8) | ChatGPT | 16 | 10 | 21:20 | 15-20x cut in usage limits?! |
| [`1yhqp2j`](https://www.reddit.com/comments/1yhqp2j) | singularity | 15 | 29 | 20:04 | If AI cracks current encryption, what happens to all the old data already sitting out there? |
| [`1yhqedm`](https://www.reddit.com/comments/1yhqedm) | LocalLLM | 15 | 12 | 19:51 | One month running most of my agents on a single 3090. What local handles and what it doesn't |
| [`1yhainy`](https://www.reddit.com/comments/1yhainy) | LocalLLaMA | 13 | 34 | 06:01 | How do you guys have Claude or any frontier use your local AI model as a sub agent or main coder? |
| [`1yhb7t1`](https://www.reddit.com/comments/1yhb7t1) | ArtificialInteligence | 13 | 26 | 06:42 | Access to info or intelligence? |
| [`1yhfhsq`](https://www.reddit.com/comments/1yhfhsq) | LocalLLaMA | 13 | 15 | 11:22 | Qwen 4 35B А3B: The effects of power modes on M5 Pro v2 |
| [`1yhect7`](https://www.reddit.com/comments/1yhect7) | ClaudeAI | 13 | 13 | 10:05 | Claude planned a secret door for me |
| [`1yhejqv`](https://www.reddit.com/comments/1yhejqv) | OpenAI | 13 | 12 | 10:18 | Chat bug by ChatGPT |
| [`1yheyhp`](https://www.reddit.com/comments/1yheyhp) | LocalLLaMA | 13 | 11 | 10:47 | If you're using Strata with MTP and multiple GPUs for Qwen4 35B A3B remove "--remote-expert-opt" from your config |
| [`1yhcz2j`](https://www.reddit.com/comments/1yhcz2j) | ClaudeAI | 12 | 82 | 08:30 | Can I vibe code a business app with Claude without developers as someone who doesn't have any coding background? |
| [`1yhls8i`](https://www.reddit.com/comments/1yhls8i) | ClaudeAI | 12 | 39 | 16:44 | AMA - Claude Corps w/ Cohort 1 Fellows |
| [`1yhvjd3`](https://www.reddit.com/comments/1yhvjd3) | LocalLLaMA | 12 | 22 | 23:33 | How do you feel about privacy |
| [`1yhu2c1`](https://www.reddit.com/comments/1yhu2c1) | artificial | 12 | 17 | 22:26 | Timelines Update: Looks Like the Intelligence Explosion Will Happen in 2027 After All |
| [`1yh7a11`](https://www.reddit.com/comments/1yh7a11) | ClaudeAI | 12 | 11 | 03:06 | Remember how chats would just, like… get full? |
| [`1yhgafo`](https://www.reddit.com/comments/1yhgafo) | artificial | 11 | 36 | 12:13 | How to financially prepare for your job to be taken by AI |
| [`1yh81jd`](https://www.reddit.com/comments/1yh81jd) | ChatGPT | 11 | 33 | 03:46 | Is it just me or is ChatGPT getting worse? |
| [`1yh6853`](https://www.reddit.com/comments/1yh6853) | ChatGPT | 11 | 28 | 02:11 | Thinking of leaving ChatGPT due to lose of. Standard voice? What’s Gemini like? |
| [`1yhvy61`](https://www.reddit.com/comments/1yhvy61) | ChatGPT | 11 | 26 | 23:52 | Has your Dot developed its own distinctive personality? |
| [`1yhn1qu`](https://www.reddit.com/comments/1yhn1qu) | GeminiAI | 11 | 17 | 17:36 | The 5-day Antigravity limit runs out quickly. |
| [`1yhkmxo`](https://www.reddit.com/comments/1yhkmxo) | StableDiffusion | 11 | 10 | 15:55 | SenseNova-Realita is open sourced: real-time interactive digital human model with 0.7s motion prompt switching |
| [`1yheyvp`](https://www.reddit.com/comments/1yheyvp) | ArtificialInteligence | 10 | 50 | 10:48 | Are we moving towards a period of mass AI psychosis? |
| [`1yhchbn`](https://www.reddit.com/comments/1yhchbn) | ClaudeAI | 10 | 40 | 07:59 | One long Claude Code session per project, or a fresh one per task? |
| [`1yh7p3o`](https://www.reddit.com/comments/1yh7p3o) | LocalLLaMA | 10 | 39 | 03:28 | Does Basalt Qwen 4 NVFP4 fit in a 16gb card? |
| [`1yha0cd`](https://www.reddit.com/comments/1yha0cd) | singularity | 10 | 16 | 05:32 | Reddit wasn't built for divisive spam. Neither were our brains. |
| [`1yhpysi`](https://www.reddit.com/comments/1yhpysi) | LocalLLaMA | 10 | 15 | 19:33 | watch me train qwen to work with a quantized KV cache |
| [`1yhqydz`](https://www.reddit.com/comments/1yhqydz) | LocalLLM | 10 | 15 | 20:14 | AI Workstation for coding and RAG |
| [`1yhnbyw`](https://www.reddit.com/comments/1yhnbyw) | ChatGPT | 10 | 15 | 17:47 | What’s the most useful thing you’ve automated with AI that you actually use every day? |
| [`1yhaq3t`](https://www.reddit.com/comments/1yhaq3t) | ChatGPT | 10 | 15 | 06:12 | What is the best recipe that ChatGPT has ever given you? Something that you cook or bake often now because it’s so good 😋 |
| [`1yhkoqg`](https://www.reddit.com/comments/1yhkoqg) | ArtificialInteligence | 10 | 14 | 15:58 | Americans’ Views of AI Turned More Negative in 2026 |
| [`1yhtbfk`](https://www.reddit.com/comments/1yhtbfk) | StableDiffusion | 10 | 13 | 21:54 | Ideogram 4.6 vs. Qwen 2.1 – based on my brief experience: Ideogram is better with artistic styles, while Qwen 2.1 is better with faces and realistic skin. Ideogram's VAE is very powerful. |
| [`1yhh44k`](https://www.reddit.com/comments/1yhh44k) | ClaudeAI | 9 | 50 | 13:03 | Would you connect Claude to your Gmail, Google Drive, Slack, and calendar without worrying about data privacy? |
| [`1yh3gg6`](https://www.reddit.com/comments/1yh3gg6) | LocalLLaMA | 9 | 45 | 00:00 | Qwen 4 35B being extremely unreliable (Radiance). What am I doing wrong |
| [`1yhcrad`](https://www.reddit.com/comments/1yhcrad) | LocalLLaMA | 9 | 36 | 08:16 | Hermes + Framework Desktop? |
| [`1yhm2mw`](https://www.reddit.com/comments/1yhm2mw) | GeminiAI | 9 | 12 | 16:56 | Absolute dogshit images since Hydrogen was introduced |
| [`1yh5s2g`](https://www.reddit.com/comments/1yh5s2g) | ArtificialInteligence | 9 | 11 | 01:49 | Where Are All The People In Sci-Fi |
| [`1yhct8w`](https://www.reddit.com/comments/1yhct8w) | LocalLLaMA | 9 | 11 | 08:20 | log is the memory - simple materialization over sessions beats complicated memory for agents, with benchmark |
| [`1yhreki`](https://www.reddit.com/comments/1yhreki) | OpenAI | 9 | 11 | 20:33 | ChatGPT on Mobile is to minimalistic |
| [`1yhildl`](https://www.reddit.com/comments/1yhildl) | LLMDevs | 9 | 11 | 14:22 | What's the problem you are facing?? |
| [`1yhw0nh`](https://www.reddit.com/comments/1yhw0nh) | GeminiAI | 9 | 11 | 23:55 | Why are Claude models even in Antigravity? |
| [`1yhtt0g`](https://www.reddit.com/comments/1yhtt0g) | ArtificialInteligence | 8 | 90 | 22:15 | Is there any evidence yet of AI agency? |
| [`1yhbrfv`](https://www.reddit.com/comments/1yhbrfv) | ClaudeAI | 8 | 80 | 07:14 | CCDV-F certification revoked by anthropic |
| [`1yhi61z`](https://www.reddit.com/comments/1yhi61z) | ClaudeAI | 8 | 39 | 14:01 | Replaced another job with AI agents |
| [`1yhh0jm`](https://www.reddit.com/comments/1yhh0jm) | LocalLLM | 8 | 33 | 12:58 | Why is N1X a product? |
| [`1yhmmuc`](https://www.reddit.com/comments/1yhmmuc) | ClaudeAI | 8 | 15 | 17:18 | A 40 KB CLAUDE.md costs +13,310 tokens on every call. Splitting it into @import files cost MORE, not less: +13,555. |
| [`1yheflc`](https://www.reddit.com/comments/1yheflc) | AIAssisted | 8 | 13 | 10:10 | Local hosted over paid? |
| [`1yheyfx`](https://www.reddit.com/comments/1yheyfx) | ChatGPT | 8 | 10 | 10:47 | I really enjoyed this response from ChatGPT |
| [`1yhebth`](https://www.reddit.com/comments/1yhebth) | ClaudeAI | 7 | 26 | 10:03 | Claude is driving me insane with one of it's safety functions. |
| [`1yhk3im`](https://www.reddit.com/comments/1yhk3im) | singularity | 7 | 18 | 15:31 | How much progress will be made in 2027 with the apparent slowdowns for safety testing like Dario said? |
| [`1yh4ryo`](https://www.reddit.com/comments/1yh4ryo) | GeminiAI | 7 | 17 | 01:01 | Nano Banana 3 |
| [`1yh7n9j`](https://www.reddit.com/comments/1yh7n9j) | LocalLLM | 7 | 11 | 03:26 | Alternatives of coderabbit for code-review |
| [`1yhod3d`](https://www.reddit.com/comments/1yhod3d) | ArtificialInteligence | 6 | 26 | 18:29 | Will we need proof of human in the age of AI? |
| [`1yh7duc`](https://www.reddit.com/comments/1yh7duc) | ArtificialInteligence | 6 | 22 | 03:12 | OpenAI, we're not asking for unlimited usage. We're asking to know what we're paying for. |
| [`1yhdsa5`](https://www.reddit.com/comments/1yhdsa5) | LocalLLM | 6 | 20 | 09:25 | What can I do? Qwen 4 16gb vram |
| [`1yhkxul`](https://www.reddit.com/comments/1yhkxul) | LocalLLM | 6 | 16 | 16:08 | Laptop Choice: 18 inch 5080 with 64GB RAM or 16 Inch 5090 with 32GBRAM? |
| [`1yhd4bw`](https://www.reddit.com/comments/1yhd4bw) | LocalLLM | 6 | 16 | 08:40 | highly impressed with qwen4-35b-a3b with splash + dflash |
| [`1yha1wi`](https://www.reddit.com/comments/1yha1wi) | ChatGPT | 6 | 15 | 05:35 | Chatgpt gets noticeably dummer using the free plan |
| [`1yh9fik`](https://www.reddit.com/comments/1yh9fik) | LLMDevs | 6 | 13 | 05:00 | Open-source CLI that finds wasted tokens in your coding agent logs (cache cliffs, stale sessions, setup re-read every turn) |
| [`1yh9nci`](https://www.reddit.com/comments/1yh9nci) | LocalLLM | 6 | 12 | 05:12 | Running Qwen4-35B-A3B-UD-IQ4_XS locally on a 9070 XT + GTX 1080 (mixed Vulkan setup) — sharing my numbers |
| [`1yhcnvz`](https://www.reddit.com/comments/1yhcnvz) | comfyui | 6 | 11 | 08:10 | Why do the hot posts on MiniMax H3 keep saying 6GB works, and what does a clip cost in time? |
| [`1yhkgis`](https://www.reddit.com/comments/1yhkgis) | AIAssisted | 6 | 11 | 15:47 | Does an AI receptionist for small business really save time once you include checking its work? |
| [`1yhpbpq`](https://www.reddit.com/comments/1yhpbpq) | LocalLLM | 6 | 10 | 19:07 | strata output quality |
| [`1yhw3sw`](https://www.reddit.com/comments/1yhw3sw) | ArtificialInteligence | 5 | 33 | 23:59 | What scares you more P(doom) or P(orwell)? |
| [`1yh78rv`](https://www.reddit.com/comments/1yh78rv) | ArtificialInteligence | 5 | 24 | 03:04 | What if we're trying to align AI with a humanity that hasn't yet aligned with itself? |
| [`1yhby97`](https://www.reddit.com/comments/1yhby97) | ChatGPT | 5 | 16 | 07:25 | Codex help |
| [`1yhktti`](https://www.reddit.com/comments/1yhktti) | LLMDevs | 5 | 15 | 16:03 | Building a personal AI assistant with an external, evolving memory instead of relying on larger LLMs. Am I reinventing the wheel? |
| [`1yhnkg1`](https://www.reddit.com/comments/1yhnkg1) | GeminiAI | 5 | 14 | 17:57 | Toped up 2500 AI credits, lasted 4 prompts with Neon High. |
| [`1yh7pj4`](https://www.reddit.com/comments/1yh7pj4) | OpenAI | 5 | 13 | 03:29 | AI and Mental Health |
| [`1yh4q6b`](https://www.reddit.com/comments/1yh4q6b) | ChatGPT | 5 | 12 | 01:00 | How expensive is chatGPT once your limits are up? |
| [`1yhbcos`](https://www.reddit.com/comments/1yhbcos) | LocalLLM | 5 | 11 | 06:50 | What GPU do I need to run a model for moderation? |
| [`1yhr2ih`](https://www.reddit.com/comments/1yhr2ih) | comfyui | 5 | 11 | 20:19 | How to make Minimax H3 "less creative"?? |
| [`1yhg4e5`](https://www.reddit.com/comments/1yhg4e5) | GeminiAI | 5 | 11 | 12:02 | How to create document with images inside like a mnagazine layout? |
| [`1yho7xo`](https://www.reddit.com/comments/1yho7xo) | LLMDevs | 5 | 10 | 18:23 | Our support agent reads customer tickets and can query the CRM, worried about prompt injection pulling data out |
| [`1yh3m32`](https://www.reddit.com/comments/1yh3m32) | OpenAI | 4 | 42 | 00:07 | what are the next ten years realistically going to look like? |
| [`1yhhjpf`](https://www.reddit.com/comments/1yhhjpf) | LocalLLM | 4 | 29 | 13:28 | Qwen 4 Q8 + Strata + Hermes = Context Compaction after every prompt, and it takes 4 minutes on average to do? |
| [`1yht51b`](https://www.reddit.com/comments/1yht51b) | ChatGPT | 4 | 28 | 21:46 | An Open Letter to OpenAI: After Two Years of Paying for ChatGPT Plus, I'm Losing the Very Features I Pay For |
| [`1yhmjo5`](https://www.reddit.com/comments/1yhmjo5) | ChatGPT | 4 | 28 | 17:15 | AI getting boring? |
| [`1yhizpi`](https://www.reddit.com/comments/1yhizpi) | ArtificialInteligence | 4 | 26 | 14:41 | We swapped the base model in our AI hardware and our users' 6 to 12 months of conversation memory broke. How do you all handle this? |
| [`1yhrkyi`](https://www.reddit.com/comments/1yhrkyi) | ChatGPT | 4 | 26 | 20:41 | Having A Serious Issue With Chatgpt |
| [`1yhk679`](https://www.reddit.com/comments/1yhk679) | ClaudeAI | 4 | 26 | 15:35 | How are teams running Claude Code unattended for recurring jobs? |
| [`1yhorra`](https://www.reddit.com/comments/1yhorra) | ClaudeAI | 4 | 24 | 18:45 | Claude can identify flaws in its own reasoning. Why doesn't it do so until asked? |
| [`1yho9wg`](https://www.reddit.com/comments/1yho9wg) | LocalLLaMA | 4 | 19 | 18:25 | Is DeepSeek V3.2 a lost legacy? No way to run it properly - all GGUF repos mention "dense attention", so they're inadequate? Is it STILL not supported in llama.cpp? |
| [`1yhbkkg`](https://www.reddit.com/comments/1yhbkkg) | LocalLLM | 4 | 17 | 07:02 | Newbie help - Coding quality poor |
| [`1yhoj4s`](https://www.reddit.com/comments/1yhoj4s) | StableDiffusion | 4 | 15 | 18:35 | Can RTX 4060 with 8gb VRAM and 32gb RAM runs Minimax H3? |
| [`1yhcaoy`](https://www.reddit.com/comments/1yhcaoy) | ClaudeAI | 4 | 14 | 07:47 | Sitebuilding: Switching from chatGPT to Claude |
| [`1yhtahu`](https://www.reddit.com/comments/1yhtahu) | GeminiAI | 4 | 13 | 21:52 | How does google ai pro usage compare to claude pro? |
| [`1yhtcy4`](https://www.reddit.com/comments/1yhtcy4) | ArtificialInteligence | 4 | 11 | 21:56 | Collaboration, Attribution, and Cheating: Responsible Creation with AI |
| [`1yhhs16`](https://www.reddit.com/comments/1yhhs16) | comfyui | 4 | 11 | 13:40 | Yesterday’s update broke something, and Its a very narrow use case with a model hardly anyone seems to use. |
| [`1yho06q`](https://www.reddit.com/comments/1yho06q) | ChatGPT | 3 | 20 | 18:14 | Je vous ai écouté. Je suis passé de ChatGPT à Claude et je regrette. |
| [`1yhq2dz`](https://www.reddit.com/comments/1yhq2dz) | LocalLLM | 3 | 18 | 19:37 | Help getting Qwen4 Q8_0 to go faster |
| [`1yh70lk`](https://www.reddit.com/comments/1yh70lk) | artificial | 3 | 17 | 02:53 | What is the best way to make the ai listen to whatever you say without false takes |
| [`1yhhwxo`](https://www.reddit.com/comments/1yhhwxo) | LocalLLM | 3 | 17 | 13:48 | Trying to pick between IQ4_XS vs IQ4_NL for Qwen4 MoE |
| [`1yh7joq`](https://www.reddit.com/comments/1yh7joq) | ChatGPT | 3 | 17 | 03:20 | Question about the questions. |
| [`1yhobnw`](https://www.reddit.com/comments/1yhobnw) | GeminiAI | 3 | 17 | 18:27 | Can Gemini replace ChatGPT? |
| [`1yh5u42`](https://www.reddit.com/comments/1yh5u42) | GeminiAI | 3 | 17 | 01:52 | What do you use Gemini for that other AI assistants don’t do as well? |
| [`1yh9nog`](https://www.reddit.com/comments/1yh9nog) | ChatGPT | 3 | 16 | 05:13 | Chat GPT upgrade |
| [`1yhrpfl`](https://www.reddit.com/comments/1yhrpfl) | LocalLLM | 3 | 15 | 20:46 | Is there no point to custom inference engines? |
| [`1yhienb`](https://www.reddit.com/comments/1yhienb) | LocalLLM | 3 | 15 | 14:12 | Newbie in LLM |
| [`1yhfhpd`](https://www.reddit.com/comments/1yhfhpd) | ChatGPT | 3 | 15 | 11:22 | Consistent image generation? |
| [`1yhu6yt`](https://www.reddit.com/comments/1yhu6yt) | ClaudeAI | 3 | 14 | 22:32 | What would you automate with Claude Code as an Executive Assistant? |
| [`1yhdjo1`](https://www.reddit.com/comments/1yhdjo1) | ClaudeAI | 3 | 14 | 09:09 | Monitor the Context Window in Claude Desktop? |
| [`1yho6gt`](https://www.reddit.com/comments/1yho6gt) | ArtificialInteligence | 3 | 13 | 18:21 | The AI Jobpocalypse Isn’t Nigh |
| [`1yh9fia`](https://www.reddit.com/comments/1yh9fia) | ClaudeAI | 3 | 13 | 05:00 | FP&A Analyst with a $200 / mo Enterprise budget |
| [`1yh3rpf`](https://www.reddit.com/comments/1yh3rpf) | ClaudeAI | 3 | 13 | 00:14 | Claude Agents? |
| [`1yhqt7c`](https://www.reddit.com/comments/1yhqt7c) | ChatGPT | 3 | 12 | 20:08 | Nobody warns you the hardest part of using AI is deciding when to stop prompting and just write the thing yourself |
| [`1yhl31g`](https://www.reddit.com/comments/1yhl31g) | ClaudeAI | 3 | 11 | 16:14 | Is it against the rules to switch between my own two Pro accounts when I hit the limit? |
| [`1yh9e9y`](https://www.reddit.com/comments/1yh9e9y) | LLMDevs | 3 | 11 | 04:59 | Where do you draw the line between local and deployed agentic systems? |
| [`1yhak4a`](https://www.reddit.com/comments/1yhak4a) | ChatGPT | 2 | 40 | 06:03 | Neuralese In Action |
| [`1yhvinx`](https://www.reddit.com/comments/1yhvinx) | ClaudeAI | 2 | 26 | 23:32 | A question queue between me and ten Claude Code sessions: what worked and what still breaks |
| [`1yhixrr`](https://www.reddit.com/comments/1yhixrr) | ClaudeAI | 2 | 21 | 14:38 | i got tired of re-teaching every agent my rules so i made them all share one setup. sane or overkill? |
| [`1yhd2lj`](https://www.reddit.com/comments/1yhd2lj) | ClaudeAI | 2 | 20 | 08:37 | If your Claude limits disappeared tomorrow, what would you do with it? |
| [`1yhf2fm`](https://www.reddit.com/comments/1yhf2fm) | LocalLLM | 2 | 19 | 10:54 | Slow Strata qwen 4 |
| [`1yhu1ry`](https://www.reddit.com/comments/1yhu1ry) | ClaudeAI | 2 | 19 | 22:25 | Only have access to sonnet |
| [`1yhf4cs`](https://www.reddit.com/comments/1yhf4cs) | ChatGPT | 2 | 18 | 10:58 | After 3 conversation-loading incidents in a week, here's how I back up my ChatGPT history (and actually make the backup useful) |
| [`1yhfnpv`](https://www.reddit.com/comments/1yhfnpv) | ChatGPT | 2 | 17 | 11:33 | Okay so issues has been fixed by openAI finally! |
| [`1yhd0r5`](https://www.reddit.com/comments/1yhd0r5) | ClaudeAI | 2 | 17 | 08:33 | I gave Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5 the same 8 DevOps tasks and checked every answer with code. All 4 got 8/8. Fable cost 66x more. |
| [`1yhczc2`](https://www.reddit.com/comments/1yhczc2) | ClaudeAI | 2 | 17 | 08:31 | How do you stop Claude from just agreeing with you? |
| [`1yhnhcz`](https://www.reddit.com/comments/1yhnhcz) | GeminiAI | 2 | 15 | 17:53 | Problem Nano Banana 3 |
| [`1yhugxp`](https://www.reddit.com/comments/1yhugxp) | ArtificialInteligence | 2 | 13 | 22:44 | How much do you think current AI doom scenarios actually get into training? |
| [`1yh7bnv`](https://www.reddit.com/comments/1yh7bnv) | LocalLLM | 2 | 13 | 03:09 | Artifacting in Strata? Should I be worried? |
| [`1yhljpp`](https://www.reddit.com/comments/1yhljpp) | ChatGPT | 2 | 13 | 16:34 | How do I upload big files with documents? |
| [`1yhnu3i`](https://www.reddit.com/comments/1yhnu3i) | LocalLLM | 2 | 12 | 18:07 | Anyone run Dual GPU but diff models - 5070ti paired with 5060ti |
| [`1yhq6py`](https://www.reddit.com/comments/1yhq6py) | ClaudeAI | 2 | 12 | 19:42 | Business devs / analysts: how do you deal with users and leadership who build their own apps? |
| [`1yhemlt`](https://www.reddit.com/comments/1yhemlt) | ClaudeAI | 2 | 12 | 10:23 | How to pipe Google NanoBanana 3 into Claude/Codex for creating marketing materials? |
| [`1yh5crb`](https://www.reddit.com/comments/1yh5crb) | ChatGPT | 2 | 11 | 01:28 | Quoting Scripture violates terms of use? |
| [`1yh6qfk`](https://www.reddit.com/comments/1yh6qfk) | ClaudeAI | 2 | 11 | 02:38 | Claude for voice? |
| [`1yhdzwd`](https://www.reddit.com/comments/1yhdzwd) | LLMDevs | 2 | 11 | 09:40 | My agent took a different path this run. Worse, or just noise? How I gate that now |
| [`1yhsn4g`](https://www.reddit.com/comments/1yhsn4g) | StableDiffusion | 1 | 28 | 21:24 | Minimax H3 really slow |
| [`1yhi6bv`](https://www.reddit.com/comments/1yhi6bv) | LocalLLM | 1 | 24 | 14:01 | MOE on multiple cards |
| [`1yh813h`](https://www.reddit.com/comments/1yh813h) | LocalLLaMA | 1 | 22 | 03:46 | Qwen4-35B-A3B (GSQ RCO IQ3_XXS) on RTX 3080 10GB in llama.cpp: ~15 t/s decode |
| [`1yhd19e`](https://www.reddit.com/comments/1yhd19e) | artificial | 1 | 21 | 08:34 | Does Claude or ChatGPT follow a rule like "never change dates or names" better when it is in the prompt or in the first message? |
| [`1yhq2bf`](https://www.reddit.com/comments/1yhq2bf) | LocalLLM | 1 | 21 | 19:37 | Has anyone fixed qwen4 overthinking problem yet |
| [`1yhudos`](https://www.reddit.com/comments/1yhudos) | ClaudeAI | 1 | 21 | 22:40 | How do you Review the Architecture? |
| [`1yhbdlf`](https://www.reddit.com/comments/1yhbdlf) | artificial | 1 | 20 | 06:51 | Is a weaker model with checks more reliable than a stronger model alone? |
| [`1yh72gm`](https://www.reddit.com/comments/1yh72gm) | StableDiffusion | 1 | 15 | 02:55 | Character lora training with Tattoos |
| [`1yh662h`](https://www.reddit.com/comments/1yh662h) | LocalLLM | 1 | 14 | 02:08 | Help me decide if I should buy a 3090 |
| [`1yh7vhl`](https://www.reddit.com/comments/1yh7vhl) | LocalLLaMA | 1 | 13 | 03:38 | What's the best possible inference engine for my setup? mainly for writing code |
| [`1yha9pt`](https://www.reddit.com/comments/1yha9pt) | comfyui | 1 | 12 | 05:47 | What is the simplest model/node/method to edit photos? |
| [`1yhg0ev`](https://www.reddit.com/comments/1yhg0ev) | LocalLLM | 1 | 11 | 11:56 | Obliterated coding models |
| [`1yhlwkl`](https://www.reddit.com/comments/1yhlwkl) | ChatGPT | 1 | 11 | 16:49 | Over the past few weeks I had Codex compile dozens and dozens and dozens of versions of an APK I’m working on. My usage for the week would last almost exactly a week. No problems at all. Today I asked it to recompile a SINGKE APK from before and the entire week’s usage was gone in 10 minutes. Odd. |
| [`1yh40sq`](https://www.reddit.com/comments/1yh40sq) | GeminiAI | 1 | 10 | 00:26 | So Gemini is no longer unlimited anymore? |
| [`1yhv6kc`](https://www.reddit.com/comments/1yhv6kc) | LocalLLaMA | 0 | 85 | 23:16 | I looked behind the curtain, and lost complete interest. |
| [`1yh52oq`](https://www.reddit.com/comments/1yh52oq) | singularity | 0 | 63 | 01:14 | Why taxing Big Tech to fund UBI for AI job displacement doesn't add up |
| [`1yhkimo`](https://www.reddit.com/comments/1yhkimo) | LocalLLaMA | 0 | 61 | 15:50 | If and when RAM prices actually go down, what will you do? |
| [`1yha36f`](https://www.reddit.com/comments/1yha36f) | ChatGPT | 0 | 51 | 05:37 | ChatGPT code serious security risk |
| [`1yhcri5`](https://www.reddit.com/comments/1yhcri5) | ChatGPT | 0 | 50 | 08:17 | To All “minorities” |
| [`1yhjmaj`](https://www.reddit.com/comments/1yhjmaj) | ClaudeAI | 0 | 47 | 15:10 | What is this “Free space” eating 38.2% of my context window ? |
| [`1yht61a`](https://www.reddit.com/comments/1yht61a) | LocalLLaMA | 0 | 45 | 21:47 | Is Apple the NVIDIA and Anthropic killer? Local inference vs datacenters. |
| [`1yh4xht`](https://www.reddit.com/comments/1yh4xht) | agi | 0 | 45 | 01:07 | Can someone tell me what AGI is? |
| [`1yh6wcr`](https://www.reddit.com/comments/1yh6wcr) | ClaudeAI | 0 | 43 | 02:46 | Regret buying pro plan |
| [`1yhg7vt`](https://www.reddit.com/comments/1yhg7vt) | LocalLLM | 0 | 40 | 12:09 | LOCAL ai illegal tomorrow |
| [`1yh45jy`](https://www.reddit.com/comments/1yh45jy) | ChatGPT | 0 | 39 | 00:32 | The hype around AI is just hype. |
| [`1yhul4u`](https://www.reddit.com/comments/1yhul4u) | ChatGPT | 0 | 38 | 22:49 | ChatGPT Standard Voice retires December 11. It helped me fulfill a lifelong dream of making music, so I wrote a song to try to save it. |
| [`1yhh6ym`](https://www.reddit.com/comments/1yhh6ym) | ChatGPT | 0 | 37 | 13:08 | Unlimited Chat was never gonna be a permanent thing OpenAI is still very much in debt and not making a profit. Their operation is not profitable, so whatever they've been doing so far, they cannot continue doing, because whatever they're doing is not generating a profit |
| [`1yhgtps`](https://www.reddit.com/comments/1yhgtps) | OpenAI | 0 | 34 | 12:47 | If you prompt this on chatGPT it will create an image of the memory it has of you |
| [`1yhex23`](https://www.reddit.com/comments/1yhex23) | ClaudeAI | 0 | 34 | 10:44 | Are Claude models really nerfed? |
| [`1yhfbtt`](https://www.reddit.com/comments/1yhfbtt) | ArtificialInteligence | 0 | 32 | 11:11 | Heaven. |
| [`1yhpceh`](https://www.reddit.com/comments/1yhpceh) | ArtificialInteligence | 0 | 30 | 19:08 | A very simple test for AGI/ASI |
| [`1yhril0`](https://www.reddit.com/comments/1yhril0) | ClaudeAI | 0 | 30 | 20:38 | How does Claude actually come up with time estimates (which are completely wrong btw)? |
| [`1yhk05z`](https://www.reddit.com/comments/1yhk05z) | LocalLLaMA | 0 | 29 | 15:27 | Qwen4-A35b-A3b updated MTP makes model score lower on benchmarks |
| [`1yhw36c`](https://www.reddit.com/comments/1yhw36c) | OpenAI | 0 | 27 | 23:59 | Where 6.3 |
| [`1yho7or`](https://www.reddit.com/comments/1yho7or) | ClaudeAI | 0 | 26 | 18:22 | Maybe WE are the problem? |
| [`1yh6ajs`](https://www.reddit.com/comments/1yh6ajs) | StableDiffusion | 0 | 26 | 02:15 | Best ComfyUI alternatives?  It breaks workflows on update. |
| [`1yhqjyw`](https://www.reddit.com/comments/1yhqjyw) | ChatGPT | 0 | 25 | 19:58 | ChatGpt account deactivated unexpectedly and appeal rejected. |
| [`1yh6n56`](https://www.reddit.com/comments/1yh6n56) | ArtificialInteligence | 0 | 24 | 02:33 | Ai is "dangerous" hype, and why tech giants are behind it |
| [`1yhrg8q`](https://www.reddit.com/comments/1yhrg8q) | OpenAI | 0 | 24 | 20:35 | Petition to boycut ai |
| [`1yh44a6`](https://www.reddit.com/comments/1yh44a6) | LocalLLaMA | 0 | 23 | 00:31 | M3 Ultra 96gb or M5 Max 128gb Mac studio? |
| [`1yhw3fm`](https://www.reddit.com/comments/1yhw3fm) | ArtificialInteligence | 0 | 22 | 23:59 | The Biological Bootloader Hypothesis: What If Humanity’s Ultimate Purpose Is to Give Rise to Artificial Superintelligence? |
| [`1yho1j9`](https://www.reddit.com/comments/1yho1j9) | LocalLLM | 0 | 22 | 18:15 | Qwen 3.8 27b vs. Qwen 3.8 Flash Next |
| [`1yhltkg`](https://www.reddit.com/comments/1yhltkg) | ClaudeAI | 0 | 22 | 16:45 | I wish Claude could distinguish between technical debt and code that's ugly for a very good reason |
| [`1yh7pbu`](https://www.reddit.com/comments/1yh7pbu) | ClaudeAI | 0 | 22 | 03:29 | Making money tips |
| [`1yh43gi`](https://www.reddit.com/comments/1yh43gi) | LocalLLM | 0 | 21 | 00:30 | Sub-$1k local LLM box. 35B MoE at Q4_K_M doing 62 tok/s, 70-watt A2000 12GB GPU |
| [`1yhgvlp`](https://www.reddit.com/comments/1yhgvlp) | ArtificialInteligence | 0 | 20 | 12:50 | Let's mobilize for a moratorium |
| [`1yhmdxl`](https://www.reddit.com/comments/1yhmdxl) | LocalLLM | 0 | 20 | 17:08 | Where do I go now? |
| [`1yhw3a3`](https://www.reddit.com/comments/1yhw3a3) | GeminiAI | 0 | 20 | 23:59 | I just bought the cheapest Gemini subscription to test it, and it's honestly the worst AI chat experience I've had in the last 1.5 years xD |
| [`1yhmyw1`](https://www.reddit.com/comments/1yhmyw1) | artificial | 0 | 19 | 17:32 | How or where do I find an effective AI Personal Assistant? |
| [`1yhvsen`](https://www.reddit.com/comments/1yhvsen) | LocalLLM | 0 | 19 | 23:44 | Best local LLM for 8 gb of VRAM? |
| [`1yhk565`](https://www.reddit.com/comments/1yhk565) | ChatGPT | 0 | 19 | 15:33 | GPT-6 Astra sucks! It failed a basic maths question that Haiku low effort and Gemini Hydrogen low effort got right |
| [`1yhcmmw`](https://www.reddit.com/comments/1yhcmmw) | singularity | 0 | 19 | 08:08 | Are you a Pawn, or not a Pawn? |
| [`1yhcao0`](https://www.reddit.com/comments/1yhcao0) | StableDiffusion | 0 | 19 | 07:47 | Is there a way to feed a whole book into AI and have it turn it into a comic book? |
| [`1yhaxfw`](https://www.reddit.com/comments/1yhaxfw) | ArtificialInteligence | 0 | 18 | 06:24 | Tried to intentionally make an AI image generator make an unsettling food promo |
| [`1yhiiep`](https://www.reddit.com/comments/1yhiiep) | LocalLLaMA | 0 | 18 | 14:17 | I trained two 440 MB talking-head models (knight + cartoon fish) for ~$40 each - 17.7x real-time (Core ML fp16, M4 Pro) |
| [`1yh4o2o`](https://www.reddit.com/comments/1yh4o2o) | singularity | 0 | 18 | 00:57 | Why make robots that look like us? Are we trying to accelerate this process? |
| [`1yhb70b`](https://www.reddit.com/comments/1yhb70b) | LocalLLM | 0 | 17 | 06:40 | Best local LLM for my Hardware? |
| [`1yhth4s`](https://www.reddit.com/comments/1yhth4s) | ChatGPT | 0 | 17 | 22:00 | New "Neuralese" language |
| [`1yh56ej`](https://www.reddit.com/comments/1yh56ej) | ChatGPT | 0 | 17 | 01:19 | Interactive book expirience |
| [`1yh5w3y`](https://www.reddit.com/comments/1yh5w3y) | ClaudeAI | 0 | 17 | 01:55 | Can Claude build me a marketplace/auction scanner? |
| [`1yhucyi`](https://www.reddit.com/comments/1yhucyi) | LocalLLaMA | 0 | 16 | 22:39 | Qwen4-35B-A3B collapsing into loops / garbage tokens around ~243K context when loading lots of images |
| [`1yhnf4p`](https://www.reddit.com/comments/1yhnf4p) | LocalLLM | 0 | 16 | 17:51 | What do the best “obliterated” non restriction ai if I have a 8gb laptop 4070 and 32 gigs of ddr5 ram |
| [`1yhfncd`](https://www.reddit.com/comments/1yhfncd) | LocalLLM | 0 | 16 | 11:32 | Qwen4-35B is mixing words from different languages |
| [`1yhts78`](https://www.reddit.com/comments/1yhts78) | OpenAI | 0 | 16 | 22:14 | 3 weeks later, I still can't find a single point where 6.2 is better than 5.6. It's objectively worse in every possible way. |
| [`1yhidvz`](https://www.reddit.com/comments/1yhidvz) | ClaudeAI | 0 | 16 | 14:11 | A 41 KB file read in the main thread costs +13,060 tokens on every later call. In a subagent, +639. And the control session read it without being asked. |
| [`1yhmp1q`](https://www.reddit.com/comments/1yhmp1q) | LocalLLaMA | 0 | 15 | 17:21 | Frozen weights, trained harness: DeepSeek V4.1 Flash beat stock GPT-6 Astra and Sonnet 5.5 (AutomationBench) |
| [`1yhgyeu`](https://www.reddit.com/comments/1yhgyeu) | ClaudeAI | 0 | 15 | 12:55 | Are you making money freelancing with Claude? |
| [`1yhdvt3`](https://www.reddit.com/comments/1yhdvt3) | GeminiAI | 0 | 15 | 09:31 | Gemini has been getting worse for me, and today was a good example |
| [`1yhhiye`](https://www.reddit.com/comments/1yhhiye) | ClaudeAI | 0 | 14 | 13:26 | Claude + Higgsfield MCP = 🔥🔥 ? |
| [`1yhbv7w`](https://www.reddit.com/comments/1yhbv7w) | ClaudeAI | 0 | 14 | 07:20 | How are you backing up your Claude account? |
| [`1yh6h7r`](https://www.reddit.com/comments/1yh6h7r) | ClaudeAI | 0 | 14 | 02:24 | Claude has quietly become my unofficial coworker |
| [`1yhm2kz`](https://www.reddit.com/comments/1yhm2kz) | ChatGPT | 0 | 13 | 16:56 | Can you find "Boris Bung Eye" hidden in this AI-generated orange festival? 👀 |
| [`1yhau15`](https://www.reddit.com/comments/1yhau15) | ChatGPT | 0 | 13 | 06:18 | Why is that ChatGPT assumes a domestic perspective rather than a international perpsective? |
| [`1yh9hoz`](https://www.reddit.com/comments/1yh9hoz) | ChatGPT | 0 | 13 | 05:04 | What my AI said about the “accidental selfie” trend explains a lot about how it sees the world. |
| [`1yhp8oc`](https://www.reddit.com/comments/1yhp8oc) | GeminiAI | 0 | 13 | 19:04 | Gemini 4 Neon is crazy smart, so why am I still staring at a 6–8s spinner on EVERY turn? (15k+ turns of data) |
| [`1yhbzj5`](https://www.reddit.com/comments/1yhbzj5) | GeminiAI | 0 | 13 | 07:27 | Honestly, this is a rant. |
| [`1yh7hc0`](https://www.reddit.com/comments/1yh7hc0) | ArtificialInteligence | 0 | 12 | 03:17 | My AI agent had orders to wait. And permission to edit. |
| [`1yhipjh`](https://www.reddit.com/comments/1yhipjh) | LocalLLaMA | 0 | 12 | 14:27 | Regarding Reddit programmatically ? |
| [`1yhg4uv`](https://www.reddit.com/comments/1yhg4uv) | LocalLLM | 0 | 12 | 12:03 | Qwen4 35B A3B vs Claude Sonnet as a subagent |
| [`1yhev8o`](https://www.reddit.com/comments/1yhev8o) | OpenAI | 0 | 12 | 10:40 | ChatGPT Web version is not working. Is it hacked ? |
| [`1yh5r96`](https://www.reddit.com/comments/1yh5r96) | ClaudeAI | 0 | 12 | 01:48 | What has been your biggest challenge when building software with Claude? |
| [`1yh54xt`](https://www.reddit.com/comments/1yh54xt) | ClaudeAI | 0 | 12 | 01:17 | What are these $100 in bonus credits for? |
| [`1yh8xtk`](https://www.reddit.com/comments/1yh8xtk) | LocalLLM | 0 | 11 | 04:34 | Asrock Intel Arc Pro B60 or B65? |
| [`1yhoz06`](https://www.reddit.com/comments/1yhoz06) | ClaudeAI | 0 | 11 | 18:53 | I build my own tools now before paying for another SaaS. 4 so far. |
| [`1yhnf5m`](https://www.reddit.com/comments/1yhnf5m) | StableDiffusion | 0 | 11 | 17:51 | Ideogram 4.6 EDIT  (It's GOD TIER ) ideogram-ai  CHANGED MY LIFE |
| [`1yhpuyj`](https://www.reddit.com/comments/1yhpuyj) | comfyui | 0 | 11 | 19:28 | Comfy Agent on Desktop: worth the credits, or still faster to build workflows by hand? |
| [`1yhm56y`](https://www.reddit.com/comments/1yhm56y) | GeminiAI | 0 | 11 | 16:59 | Nano Banana 3 is absolute bullshit. We should start a Chance.org campaign to get the option to choose between 2.1 and 3 added. |
| [`1yhhr87`](https://www.reddit.com/comments/1yhhr87) | ArtificialInteligence | 0 | 10 | 13:39 | GPT made me an ASCII-style game, and it feels a bit like going back to the DOS days |
| [`1yhlu5a`](https://www.reddit.com/comments/1yhlu5a) | LocalLLaMA | 0 | 10 | 16:46 | Tiny "think first" step completely changed how my 12b rp bot talks |
| [`1yhumjv`](https://www.reddit.com/comments/1yhumjv) | ChatGPT | 0 | 10 | 22:51 | GPT 6.2 Astra extra high sucks and I cancelled my subscription |
| [`1yho4oi`](https://www.reddit.com/comments/1yho4oi) | ChatGPT | 0 | 10 | 18:19 | Any suggestions? |
| [`1yhl4l0`](https://www.reddit.com/comments/1yhl4l0) | ChatGPT | 0 | 10 | 16:16 | I connected ChatGPT to a beat-making app, and now it builds beats from one sentence |
| [`1yhek0d`](https://www.reddit.com/comments/1yhek0d) | ChatGPT | 0 | 10 | 10:18 | nice |
| [`1yhqeow`](https://www.reddit.com/comments/1yhqeow) | ClaudeAI | 0 | 10 | 19:51 | My minimal ocean scene simulation fits on 1 sheet of paper and is 9,857 bytes. No textures, no models, no images |
| [`1yhoa7h`](https://www.reddit.com/comments/1yhoa7h) | ClaudeAI | 0 | 10 | 18:25 | Are you curious what you lose when you /compact? |
| [`1yhi9hf`](https://www.reddit.com/comments/1yhi9hf) | ClaudeAI | 0 | 10 | 14:05 | Gmail connection to multiple accounts? |
