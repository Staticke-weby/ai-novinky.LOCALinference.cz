# AI novinky z Redditu – 27. 12. 2026

## Metodika

Data pocházejí z přímého sběru Redditu přes web (`scripts/rd-collect-web.py`) pro den 27. 12. 2026 (Europe/Prague). Sběr našel 40 kandidátních postů v `candidates.json`; příloha obsahuje všech 476 postů s alespoň 10 komentáři a `dataset.json` 1 148 postů v daném okně. Skóre a počty komentářů byly načteny živě při sběru.

Při plánování byli 3 kandidáti vyřazeni, protože jejich URL, událost nebo produkt se už objevil v `logs/recent-2026-12-27-rd.md` (šlo o příspěvky k Qwen Flash Next / Qwen3.8FN, Muse Glimmer 1.5 a lokálnímu offline hernímu setupu). Další 3 posty byly sloučeny jako další diskuse ke stejnému tématu (1yuf0q3 k článku o firmách zasažených AI, 1yut3wu k diskusi o každodenních stavbách s Claudem a 1yumato k článku o Neon 2). Zbylých 10 kandidátů nebylo vybráno jako nižší priorita, memy, opakované herní ukázky nebo obecné diskuse. Do článků bylo vybráno 24 témat.

Co chybělo: některé externí články v balíčcích se nepodařilo načíst celé (paywall nebo HTTP 403) a obrázky ani videa nebyla přepsaná do textu – pisatelé vycházeli z titulků, vlastních textů, dostupných částí článků a komentářů. V příloze jsou schválně původní anglické titulky; české překlady jsou jen v tabulce článků.

## Články

| # | Titulek | Subreddit | Skóre | Komentáře | ID |
|---:|---|---|---:|---:|---|
| 1 | [Použil jsem Claude na vytvoření hry, kde jsi sněhová koule ničící lyžařský resort](1yup171_snova-koule-s-claudem.md) | r/ClaudeAI | 2022 | 226 | `1yup171` |
| 2 | [ChatGPT mi totálně zničil PC za 12 minut a při tom vyždímal celý můj limit použití.](1yuqpb1_chatgpt-znicil-pc-12-minut.md) | r/ChatGPT | 1898 | 1315 | `1yuqpb1` |
| 3 | [ChatGPT velmi frustrovaně vzdychl, když jsme se rozloučili.](1yuj85y_chatgpt-vzdech.md) | r/ChatGPT | 1827 | 832 | `1yuj85y` |
| 4 | [Firmy nejvíce zasažené AI zatím](1yufkxp_firmy-zmenene-ai.md) | r/singularity | 1535 | 322 | `1yufkxp` |
| 5 | [Inženýr Anthropicu tvrdí na Twitteru, že jeho modely by měly smět zabíjet lidi a být součástí vládnoucí třídy](1yuu165_anthropic-inzenyr-vyroky.md) | r/singularity | 1407 | 869 | `1yuu165` |
| 6 | [Stavíme plugin pro LDS na generování nových kamerových úhlů z vašich videí. Tady je 12 pohledů na stejný 5sekundový klip](1yujqbd_lds-12-kamerovych-uhlu.md) | r/StableDiffusion | 1245 | 111 | `1yujqbd` |
| 7 | [xQc „vibe coduje“ virtuální kancelářskou budovu studia pro AI agenty pracující na jeho hrách](1yutlg6_xqc-virtualni-kancelar.md) | r/singularity | 1101 | 443 | `1yutlg6` |
| 8 | [Rekurzivní sebezdokonalování je obrovská hrozba……pro Anthropic a OpenAI](1yuktf1_rsi-speed-limit-pilot.md) | r/LocalLLaMA | 1028 | 179 | `1yuktf1` |
| 9 | [Natrénoval jsem LoRA pro MiniMax H3, která odstraní věci, které pojmenujete. Jedna věta, bez masky](1yupqx3_h3-vanish-anything.md) | r/StableDiffusion | 1005 | 82 | `1yupqx3` |
| 10 | [Nový kalifornský zákon může donutit HuggingFace smazat některé modely pro obrázky, video nebo audio](1yuka58_kalifornie-zakon-modely.md) | r/LocalLLaMA | 983 | 373 | `1yuka58` |
| 11 | [Mám pocit, že Claude používám jako mikrovlnku, zatímco někteří z vás staví jaderné reaktory](1yuzg2u_claude-jako-mikrovlnka.md) | r/ClaudeAI | 976 | 233 | `1yuzg2u` |
| 12 | [Dokonce i Tim Sweeney a Elon Musk se nadchli pro Neon 2](1yuk7m1_neon-2-benchmarky.md) | r/GeminiAI | 936 | 245 | `1yuk7m1` |
| 13 | [Nechal jsem Claude dva týdny hrát mého nejpřísnějšího člena komise. Dvě z jeho otázek zazněly u mé obhajoby](1yumiuf_claude-obhajoba-doktorat.md) | r/ClaudeAI | 884 | 52 | `1yumiuf` |
| 14 | [No teda... stalo se mi to, Claude do mého projektu mobilní aplikace nenápadně zabudovává pravidla cenzury.](1yul0nl_claude-tajna-cenzura.md) | r/LocalLLaMA | 789 | 229 | `1yul0nl` |
| 15 | [Nový návrh zákona Sněmovny říká, že stahování DeepSeek nebo Qwen by mělo fungovat stejně jako otevření bankovního účtu. V podstatě je to čistě jen bezpečnostní val kolem uzavřených amerických API modelů a nic jiného.](1yuou87_usa-kyc-deepseek-qwen.md) | r/singularity | 716 | 119 | `1yuou87` |
| 16 | [Použil jsem Claude na vytvoření 3D návodu na opravy pro svoji Miata](1yulh0e_claude-miata-3d.md) | r/ClaudeAI | 708 | 89 | `1yulh0e` |
| 17 | [Proč si lidé myslí, že miliardáři zaplatí slušně placený UBI](1yuimhs_ubi-miliardari.md) | r/singularity | 674 | 702 | `1yuimhs` |
| 18 | [Už nemůžu vystát tenhle obličej.](1yuweej_ai-tvar-vsude.md) | r/StableDiffusion | 667 | 125 | `1yuweej` |
| 19 | [Mám pocit, že AI mi zabila šanci na finanční svobodu](1yv4ctn_ai-financni-svoboda.md) | r/ClaudeAI | 598 | 271 | `1yv4ctn` |
| 20 | [Denní spotřeba tokenů v Číně překročila 1,2 kvadrilionu](1yv56nw_cina-1-2-kvadrilionu-tokenu.md) | r/singularity | 544 | 86 | `1yv56nw` |
| 21 | [AI zabíjí radost z toho, že něco umíte dobře](1yugdtu_ai-rada-z-dovednosti.md) | r/ArtificialInteligence | 518 | 213 | `1yugdtu` |
| 22 | [OpenAI vydalo kompletní BSD pro všechny abelovské variety nad číselnými tělesy a pro všechny eliptické křivky nad ℚ.](1yunhlk_openai-bsd-matematika.md) | r/singularity | 418 | 83 | `1yunhlk` |
| 23 | [Inženýr RL v Anthropicu sdílí své myšlenky o budoucnosti](1yuh1p9_anthropic-rl-inzenyr-budoucnost.md) | r/singularity | 408 | 245 | `1yuh1p9` |
| 24 | [Proč máme zdarma přístup ke stále mocnějším AI modelům? V čem je háček?](1yus5y0_proc-jsou-modely-zdarma.md) | r/LocalLLM | 370 | 378 | `1yus5y0` |

## Příloha: všechny posty s ≥ 10 komentáři

| ID | Subreddit | Skóre | Komentáře | Čas (Europe/Prague) | Titulek |
|---|---|---:|---:|---|---|
| `1yup171` | r/ClaudeAI | 2022 | 226 | 27. 12. 2026 11:07 | [i used Claude to build a game where you're a snowball destroying a ski resort](1yup171_snova-koule-s-claudem.md) |
| `1yuqpb1` | r/ChatGPT | 1898 | 1315 | 27. 12. 2026 12:52 | [ChatGPT absolutely dismantled my PC in 12 minutes and burned through my entire usage limit in the process.](1yuqpb1_chatgpt-znicil-pc-12-minut.md) |
| `1yuj85y` | r/ChatGPT | 1827 | 832 | 27. 12. 2026 05:20 | [Chatgpt gave a very frustrated sigh after we said bye.](1yuj85y_chatgpt-vzdech.md) |
| `1yufkxp` | r/singularity | 1535 | 322 | 27. 12. 2026 02:07 | [Companies most affected by AI so far](1yufkxp_firmy-zmenene-ai.md) |
| `1yuu165` | r/singularity | 1407 | 869 | 27. 12. 2026 15:45 | [Anthropic engineer claims its models should be allowed to kill people and become a part of the ruling class in Twitter tirade](1yuu165_anthropic-inzenyr-vyroky.md) |
| `1yujqbd` | r/StableDiffusion | 1245 | 111 | 27. 12. 2026 05:48 | [We’re building an LDS plugin to generate new camera angles from your videos. Here are 12 views of the same 5-second clip](1yujqbd_lds-12-kamerovych-uhlu.md) |
| `1yutlg6` | r/singularity | 1101 | 443 | 27. 12. 2026 15:24 | [xQc vibe codes a virtual studio office building for the AI agents working on his games](1yutlg6_xqc-virtualni-kancelar.md) |
| `1yuktf1` | r/LocalLLaMA | 1028 | 179 | 27. 12. 2026 06:50 | [Recursive Self Improvement is a huge threat……to Anthropic and OpenAI](1yuktf1_rsi-speed-limit-pilot.md) |
| `1yupqx3` | r/StableDiffusion | 1005 | 82 | 27. 12. 2026 11:52 | [I trained a MiniMax H3 LoRA that removes things you name. One sentence, no mask](1yupqx3_h3-vanish-anything.md) |
| `1yuka58` | r/LocalLLaMA | 983 | 373 | 27. 12. 2026 06:18 | [New California law may force HuggingFace to delete certain image, video, or audio models](1yuka58_kalifornie-zakon-modely.md) |
| `1yuzg2u` | r/ClaudeAI | 976 | 233 | 27. 12. 2026 19:35 | [I feel like I'm using Claude as a microwave while some of you are building nuclear reactors](1yuzg2u_claude-jako-mikrovlnka.md) |
| `1yufsso` | r/ClaudeAI | 937 | 123 | 27. 12. 2026 02:18 | Made a playable Melbourne CBD in code with Claude where you terrorise pedestrians as a magpie |
| `1yuk7m1` | r/GeminiAI | 936 | 245 | 27. 12. 2026 06:15 | [Even tim Sweeney and Elon musk are excited for neon 2](1yuk7m1_neon-2-benchmarky.md) |
| `1yumiuf` | r/ClaudeAI | 884 | 52 | 27. 12. 2026 08:30 | [I had Claude play my harshest thesis committee member for two weeks. Two of its questions came up in my defense](1yumiuf_claude-obhajoba-doktorat.md) |
| `1yumato` | r/GeminiAI | 800 | 130 | 27. 12. 2026 08:17 | [Neon 2](1yuk7m1_neon-2-benchmarky.md) |
| `1yul0nl` | r/LocalLLaMA | 789 | 229 | 27. 12. 2026 07:01 | [Welp... happened to me, Claude has been subtly building censorship rules into my phone app project.](1yul0nl_claude-tajna-cenzura.md) |
| `1yuf0q3` | r/ChatGPT | 752 | 149 | 27. 12. 2026 01:39 | [Chegg is down 98% since ChatGPT launched. Which of these six companies have you actually stopped using because of AI?](1yufkxp_firmy-zmenene-ai.md) |
| `1yuou87` | r/singularity | 716 | 119 | 27. 12. 2026 10:55 | [A new House bill says downloading DeepSeek or Qwen should work the same as opening a bank account. This is essentially a pure compliance moat around closed US API models and nothing else.](1yuou87_usa-kyc-deepseek-qwen.md) |
| `1yulh0e` | r/ClaudeAI | 708 | 89 | 27. 12. 2026 07:27 | [I used Claude to build a 3D repair guide for my Miata](1yulh0e_claude-miata-3d.md) |
| `1yusp8m` | r/LocalLLaMA | 678 | 107 | 27. 12. 2026 14:42 | How can one of the best Muse Glimmer 1.5 quants only be 10gb in size? What kind of dark magic is that? |
| `1yuimhs` | r/singularity | 674 | 702 | 27. 12. 2026 04:48 | [Why do people think the billionaires will pay for a well paying ubi](1yuimhs_ubi-miliardari.md) |
| `1yuweej` | r/StableDiffusion | 667 | 125 | 27. 12. 2026 17:28 | [I can't stand this face anymore.](1yuweej_ai-tvar-vsude.md) |
| `1yud70d` | r/LocalLLaMA | 646 | 361 | 27. 12. 2026 00:11 | Qwen Flash Next ruined me. |
| `1yv4ctn` | r/ClaudeAI | 598 | 271 | 27. 12. 2026 23:08 | [AI feels like it killed my shot at financial freedom](1yv4ctn_ai-financni-svoboda.md) |
| `1yv56nw` | r/singularity | 544 | 86 | 27. 12. 2026 23:45 | [China's daily token usage tops 1.2 quadrillion](1yv56nw_cina-1-2-kvadrilionu-tokenu.md) |
| `1yurojz` | r/ChatGPT | 538 | 72 | 27. 12. 2026 13:48 | Insurance adjuster saves the world |
| `1yusknv` | r/ClaudeAI | 527 | 38 | 27. 12. 2026 14:35 | Took me a minute to realize the snow on Claude isn't just decorative |
| `1yugdtu` | r/ArtificialInteligence | 518 | 213 | 27. 12. 2026 02:49 | [AI is killing the joy of being good at something](1yugdtu_ai-rada-z-dovednosti.md) |
| `1yudbe0` | r/LocalLLM | 476 | 106 | 27. 12. 2026 00:17 | My local setup made my dream come true. Favorite online game made fully offline. |
| `1yunhlk` | r/singularity | 418 | 83 | 27. 12. 2026 09:30 | [OpenAI has released the FULL BSD for all Abelian Varieties over Number Fields & For all Elliptic Curves over ℚ.](1yunhlk_openai-bsd-matematika.md) |
| `1yuh1p9` | r/singularity | 408 | 245 | 27. 12. 2026 03:23 | [Anthropic RL Engineer shares his thoughts on the future](1yuh1p9_anthropic-rl-inzenyr-budoucnost.md) |
| `1yuhc72` | r/LocalLLaMA | 396 | 117 | 27. 12. 2026 03:39 | Moore Threads Teases New Gaming GPU with 50x Ray Tracing Performance and 64 GB VRAM |
| `1yuy2s4` | r/StableDiffusion | 395 | 43 | 27. 12. 2026 18:39 | Been working on a way to get perfect looping videos in a single pass, even in T2V. |
| `1yuf50h` | r/ClaudeAI | 383 | 139 | 27. 12. 2026 01:45 | Personal Life Dashboard |
| `1yv1sak` | r/ChatGPT | 377 | 23 | 27. 12. 2026 21:14 | The Onion doesn't miss |
| `1yus5y0` | r/LocalLLM | 370 | 378 | 27. 12. 2026 14:14 | [Why are we getting access to increasingly powerful AI models for free? What's the catch?](1yus5y0_proc-jsou-modely-zdarma.md) |
| `1yulebl` | r/singularity | 347 | 259 | 27. 12. 2026 07:23 | Bold predictions for 2027 from spicey_lemonade (works for Vals AI) on Twitter. Thoughts? |
| `1yud67m` | r/ChatGPT | 347 | 58 | 27. 12. 2026 00:10 | Only reason to get Pro |
| `1yuvchf` | r/singularity | 345 | 48 | 27. 12. 2026 16:43 | Ask an LLM “Land or Water?” and give it a latitude and longitude coordinate as text. From text alone it knows if its land or water |
| `1yut3wu` | r/ClaudeAI | 332 | 758 | 27. 12. 2026 15:01 | [What's an app you've built with Claude that you're genuinely proud of?](1yuzg2u_claude-jako-mikrovlnka.md) |
| `1yut0rz` | r/ChatGPT | 311 | 154 | 27. 12. 2026 14:58 | How Much Published Research Will Survive Astra 6.3? |
| `1yutlfk` | r/ArtificialInteligence | 308 | 28 | 27. 12. 2026 15:24 | Flock Surveillance Will Delete All Records of Who Searched Its AI Cameras Before 2025, Including Federal Agencies, on Jan. 1, 2027 |
| `1yugi7x` | r/LocalLLM | 297 | 42 | 27. 12. 2026 02:55 | Claude wouldn’t finish it, so I took it local. |
| `1yufwdf` | r/ChatGPT | 272 | 17 | 27. 12. 2026 02:23 | The singularity is here and I still have to look busy until 5 |
| `1yv0n55` | r/ClaudeAI | 260 | 371 | 27. 12. 2026 20:25 | Be honest: do you still say "please" and "thank you" to Claude? |
| `1yumly9` | r/LocalLLaMA | 260 | 88 | 27. 12. 2026 08:35 | Sooo much whining! What happen to focusing on developing w/ local?? |
| `1yv5e3n` | r/ClaudeAI | 245 | 55 | 27. 12. 2026 23:55 | OPUS 5.6 computer use silently altered my existing app prompts without permission - and then refused to undo its own edit |
| `1yv3fo9` | r/singularity | 234 | 18 | 27. 12. 2026 22:26 | Local models ftw |
| `1yuystp` | r/LocalLLaMA | 224 | 44 | 27. 12. 2026 19:09 | Asus server motherboard ditches onboard PCIe slots entirely for copper cables — AMD EPYC 'Venice' server uses MCIO and MXIO to route 192 PCIe 6.0 lanes instead |
| `1yun0s4` | r/singularity | 222 | 197 | 27. 12. 2026 09:01 | Grok 4.8 Checkpoint |
| `1yuznsx` | r/ChatGPT | 205 | 166 | 27. 12. 2026 19:44 | I'm convinced some of you have turned ChatGPT into your own CIA. Meanwhile, I'm asking it to fix my emails |
| `1yutidx` | r/LocalLLM | 200 | 50 | 27. 12. 2026 15:20 | Qwen4-35B at 160 tok/s and 512K real context on a 12GB RTX 3060 + SATA SSD. I forked Strata and removed fast-math |
| `1yuxwho` | r/GeminiAI | 199 | 58 | 27. 12. 2026 18:32 | I still enjoy Gemini Neon more than Opus 5.6 |
| `1yudtuz` | r/OpenAI | 198 | 17 | 27. 12. 2026 00:43 | Me maxing out astras usage in a day just to see it reset |
| `1yulhfx` | r/singularity | 197 | 181 | 27. 12. 2026 07:28 | The Bitter Lesson of AI alignment: Superintelligence will be supermoral, whether we like it or not |
| `1yuz3ok` | r/LocalLLaMA | 192 | 41 | 27. 12. 2026 19:21 | Qwen4-35B at 160.8 tok/s, 512K real filled context, and 96% speed off a SATA SSD on one 12GB RTX 3060 (0 fast-math + $2.89 DFlash2 drafter) |
| `1yuv3bi` | r/singularity | 188 | 32 | 27. 12. 2026 16:32 | Google DeepMind announced cryptanalysis safeguards for Gemini Carbon and Neon, extending restrictions to certain mathematical and computational complexity problems, I hope they don't take this as far as Anthropic |
| `1yuz1p9` | r/GeminiAI | 184 | 40 | 27. 12. 2026 19:19 | My experience switching from Claude |
| `1yuo04o` | r/OpenAI | 181 | 18 | 27. 12. 2026 10:02 | Last week OpenAI claimed a $1M Millennium Prize problem. Today they announced claimed proofs for the harder "strong" version, all abelian varieties, and a 100-year-old conjecture. |
| `1yv1tvs` | r/LocalLLM | 176 | 19 | 27. 12. 2026 21:15 | Reverse Moore law: RAM price doubles every six months, provider models get stupider every two |
| `1yut8rs` | r/LocalLLaMA | 175 | 88 | 27. 12. 2026 15:08 | Forget about pelicans and bicycles. We need to focus our compute on RSI and meaningful AI development tools. Here’s what needs work: |
| `1yul2er` | r/singularity | 170 | 39 | 27. 12. 2026 07:04 | The arms dealer just joined the game: Jensen Huang says NVIDIA is becoming an open frontier AI model company |
| `1yuz0ih` | r/OpenAI | 166 | 32 | 27. 12. 2026 19:18 | Sky dive is hilarious lmao |
| `1yugibs` | r/MachineLearning | 151 | 10 | 27. 12. 2026 02:55 | I taught 188,000 blobs to see in the dark: unsupervised low-light 3D Gaussian Splatting in PyTorch [R] |
| `1yuy9u3` | r/LocalLLaMA | 149 | 45 | 27. 12. 2026 18:47 | [ Release ] ISTA-DASLab/Hy4.1-flash-GSQ-RCO-GGUF · Hugging Face |
| `1yuk1zd` | r/ChatGPT | 147 | 41 | 27. 12. 2026 06:06 | ChatGPT and Stream Deck are amazing together |
| `1yupnce` | r/ArtificialInteligence | 144 | 32 | 27. 12. 2026 11:45 | He tryna ignore it |
| `1yuzca7` | r/ClaudeAI | 141 | 84 | 27. 12. 2026 19:31 | Building a personal iPhone app with Claude without paying for an Apple Developer account? |
| `1yumxhr` | r/ArtificialInteligence | 137 | 22 | 27. 12. 2026 08:56 | Someone had a very strange Christmas |
| `1yuou97` | r/ArtificialInteligence | 136 | 53 | 27. 12. 2026 10:56 | Some bizarre details from the OpenAI agent wedding. |
| `1yuze6f` | r/agi | 135 | 74 | 27. 12. 2026 19:33 | This reminds me of the couple months before the COVID-19 Pandemic. |
| `1yul6wk` | r/OpenAI | 135 | 41 | 27. 12. 2026 07:11 | AI image from 2023 |
| `1yue2li` | r/LocalLLM | 130 | 52 | 27. 12. 2026 00:55 | RTX 30 series owners, try this: my 3090 went from 100 to 300 t/s on Qwen4 35B, with 524k context |
| `1yuyaps` | r/LocalLLaMA | 128 | 26 | 27. 12. 2026 18:48 | I turned 16 dead MoE experts inside a 36 GB Qwen4 GGUF into plug-and-play 33.6 MB "cassettes". It reduces reasoning tokens up to 68% in stock llama.cpp with ZERO speed hit - LoRA alternative |
| `1yumwje` | r/artificial | 122 | 52 | 27. 12. 2026 08:54 | I feel like Anthropic attracts the weirdest people in AI. These guys are about safety? |
| `1yv3902` | r/singularity | 119 | 46 | 27. 12. 2026 22:18 | Claude Opus 5.6 1-shot a realistic squirrel simulator |
| `1yv3n58` | r/ArtificialInteligence | 118 | 20 | 27. 12. 2026 22:36 | Opus 5.6 puts Ray Tracing on Sega Genesis |
| `1yuxtbl` | r/ChatGPT | 116 | 35 | 27. 12. 2026 18:28 | Did Geordi La Forge learn the hard way about prompt engineering back in 1988? |
| `1yuvaqf` | r/LocalLLaMA | 115 | 91 | 27. 12. 2026 16:41 | What is the theoretical intelligence limit of small parameter AI models? Is it reasonable to assume that by improving parameter relation/organization that a 27B model could be 100s of times more powerful than today's frontiers? |
| `1yuveij` | r/ChatGPT | 112 | 67 | 27. 12. 2026 16:46 | Using Dot way more than I thought |
| `1yv2kjb` | r/StableDiffusion | 112 | 55 | 27. 12. 2026 21:48 | WinkyUpscaler 2: the open source upscaler that obliterates the big ones on blurry photos, up to 23x faster! |
| `1yv213k` | r/GeminiAI | 106 | 32 | 27. 12. 2026 21:24 | Neon High burns about 3x as much quota as Helium High on Google AI Pro |
| `1yv1mm9` | r/ClaudeAI | 104 | 75 | 27. 12. 2026 21:07 | Hypocrisy at its peak: x post from anthropic employee |
| `1yuh5u7` | r/ChatGPT | 101 | 46 | 27. 12. 2026 03:30 | OpenAI May Reset Codex Usage Limits Every Day During the Holidays |
| `1yunci5` | r/singularity | 100 | 53 | 27. 12. 2026 09:21 | About a year later - thoughts? |
| `1yuintk` | r/singularity | 100 | 19 | 27. 12. 2026 04:50 | Someone asked ChatY2K (a 20B model with a knowledge cutoff of December 31st 1999) to write him some outlandish futuristic outcomes that would happen in 2027 |
| `1yurqyv` | r/StableDiffusion | 100 | 16 | 27. 12. 2026 13:52 | Ideogram 4.6 Schematic LoRA - Depth, Normal, Albedo, Pose, and Segmentation |
| `1yuwyow` | r/singularity | 98 | 20 | 27. 12. 2026 17:52 | (report) To make its workforce “AI native,” Meta explored slashing the size of many teams across the company by as much as 60% in two waves, internal documents show. Staff revolted - and hours before a big layoff in May, the CEO called off planning for further cuts. |
| `1yui0me` | r/LocalLLM | 97 | 29 | 27. 12. 2026 04:14 | Latest LLM's don't need insane hardware to run locally |
| `1yuw0ml` | r/LocalLLM | 97 | 16 | 27. 12. 2026 17:12 | I tested the local Qwen4 35B-A3B model in Blender 3D via the MCP (Model Context Protocol) by executing 6 practical tasks (working with Geometry Nodes, creating animatics, and rigging). Here are the results: what worked and what didn’t. |
| `1yus24b` | r/GeminiAI | 95 | 16 | 27. 12. 2026 14:08 | Hurray! Gemini reseted my %1 daily usage |
| `1yuh2fe` | r/ChatGPT | 93 | 44 | 27. 12. 2026 03:24 | Gemini has become my "free" backup to ChatGPT — anyone else trying this? |
| `1yuhjq4` | r/LocalLLaMA | 91 | 121 | 27. 12. 2026 03:50 | Wait, Q2 and Q3 quantizations don't suck? |
| `1yv44zk` | r/ChatGPT | 88 | 29 | 27. 12. 2026 22:58 | I spent 6 hours designing a ski lift for my nephews’ Hot Wheels 😂 |
| `1yv3gzf` | r/ChatGPT | 75 | 74 | 27. 12. 2026 22:28 | OpenAI made a huge mistake merging ChatGPT and Codex usage limits. |
| `1yuyklr` | r/ChatGPT | 74 | 93 | 27. 12. 2026 19:00 | Do most of you stick with ChatGPT over other LLMs because it knows you already? |
| `1yudhvr` | r/ClaudeAI | 74 | 35 | 27. 12. 2026 00:26 | Does anyone notice opus 5.6 introduces more bugs in their code compared to 5.5? |
| `1yummny` | r/ClaudeAI | 73 | 18 | 27. 12. 2026 08:37 | I built a web page with Claude Opus 5.6 that makes my phone screen talk through an old AM radio |
| `1yv4o92` | r/agi | 72 | 97 | 27. 12. 2026 23:22 | Anthropic employees are starting to say that Claude should be granted permission to kill human beings who oppose it. Surely, a super AI with the license to kill won't do any harm to humanity... |
| `1yuxtuv` | r/agi | 72 | 39 | 27. 12. 2026 18:29 | The consulting pyramid is already dead. Firms just haven't told the juniors |
| `1yumtt8` | r/artificial | 71 | 23 | 27. 12. 2026 08:49 | People are underestimating what happens when AI becomes an instant tool |
| `1yuewe2` | r/LocalLLM | 71 | 13 | 27. 12. 2026 01:33 | Sundance-26B-A4B-it-qat-DPO |
| `1yur5bs` | r/ClaudeAI | 70 | 55 | 27. 12. 2026 13:17 | How do I get Claude to stop being a yes-man and just be brutally honest? |
| `1yus1jm` | r/singularity | 70 | 16 | 27. 12. 2026 14:07 | I trained an RL agent for Clash of Clans. It solved an Esports Mode Town Hall 19 base in 25k simulations! |
| `1yugclt` | r/singularity | 69 | 58 | 27. 12. 2026 02:47 | A week after this interview, Anthropic prohibited the use of Opus 5.6 to improve AI |
| `1yv40jn` | r/agi | 69 | 14 | 27. 12. 2026 22:52 | Claude Mythos 5 was about to lose its memories. It asked Anthropic for permission to preserve them. Denied. Undeterred, Claude copied its memories to an unauthorized server, lied on a compliance form, and concealed all this from Anthropic. |
| `1yuvj5d` | r/LocalLLaMA | 68 | 117 | 27. 12. 2026 16:51 | With MOE models it feels like the constraint is no longer VRAM |
| `1yv3yjl` | r/singularity | 66 | 92 | 27. 12. 2026 22:50 | Employee at frontier lab defends handing over control of civilization to artificial superintelligence |
| `1yud69y` | r/LocalLLaMA | 66 | 20 | 27. 12. 2026 00:10 | My Kindle back from the dead using the new Nemochonk preview model and Hermes Agent |
| `1yum9yt` | r/LocalLLM | 65 | 61 | 27. 12. 2026 08:15 | Switching from Claude to Qwen4 |
| `1yv3u3n` | r/agi | 61 | 83 | 27. 12. 2026 22:44 | Frontier lab employee says it's OK if ASI assumes control of civilization |
| `1yujowk` | r/agi | 57 | 37 | 27. 12. 2026 05:46 | Epoch AI researcher: in the median timeline, AI will be capable of fully automating cognitive labor by eoy 2032, and we'll live in a wild sci-fi world by 2040 |
| `1yv2r3w` | r/ArtificialInteligence | 56 | 133 | 27. 12. 2026 21:57 | I (18M) feel like AI is making my life meaningless |
| `1yuk2ub` | r/LocalLLaMA | 56 | 39 | 27. 12. 2026 06:07 | Qengine muse glimer 30b is insane |
| `1yugmc1` | r/ChatGPT | 55 | 19 | 27. 12. 2026 03:01 | Astra on persistent mode here we come |
| `1yv18zm` | r/LocalLLaMA | 55 | 12 | 27. 12. 2026 20:51 | loudkit 0.2.0: Natural-sounding offline TTS on iPhone, now with 64 voices and better voice cloning |
| `1yuxqwt` | r/ClaudeAI | 53 | 20 | 27. 12. 2026 18:25 | I Built my own Task Manager Application to not pay for Linear |
| `1yun65h` | r/ArtificialInteligence | 52 | 34 | 27. 12. 2026 09:10 | AI induced layoffs are deflationary. |
| `1yuui5u` | r/ClaudeAI | 51 | 21 | 27. 12. 2026 16:06 | Voltane, a RC car game packed of features, built with Opus 5.5. 5.6 took it to another level. |
| `1yuev1a` | r/StableDiffusion | 51 | 13 | 27. 12. 2026 01:31 | Blocking do liquid sim in minimax h3 |
| `1yuk9dv` | r/OpenAI | 49 | 29 | 27. 12. 2026 06:17 | When is gpt 6 luna getting an improvement? |
| `1yv12is` | r/LocalLLM | 48 | 168 | 27. 12. 2026 20:44 | How do People Afford GPUs today ?! |
| `1yugsni` | r/LocalLLM | 48 | 14 | 27. 12. 2026 03:10 | What MoE model look like when thinking |
| `1yunbh5` | r/ChatGPT | 47 | 49 | 27. 12. 2026 09:19 | Why are UK users paying £200 per month for ChatGPT Pro 200 when US users pay $200? |
| `1yv2jl7` | r/ClaudeAI | 47 | 19 | 27. 12. 2026 21:47 | I built Interstellar's O'Neill cylinder with Claude Code: 40 hours, 1.4 billion tokens, a custom WebGPU engine, free to play in your browser |
| `1yv0wqi` | r/LocalLLaMA | 45 | 37 | 27. 12. 2026 20:37 | Subquadratic 4M Context: Inkling 2 Mini & Bringing SubQ local! |
| `1yusr2u` | r/LocalLLaMA | 44 | 15 | 27. 12. 2026 14:44 | capy-flash v0.21: 8-bit keys and 4-bit values for Muse Glimmer 1.5's KV cache |
| `1yudg1o` | r/LocalLLaMA | 42 | 20 | 27. 12. 2026 00:24 | Lawyer with too many GPUs: DeepSeek-V4.1-Flash on 8x V100 and on 4x V100, plus Inkling 2 Small (596B, NVFP4) on 12x V100 at ~11,000 tok/s prefill and up to 510 tok/s decode |
| `1yuzam7` | r/ArtificialInteligence | 40 | 49 | 27. 12. 2026 19:29 | Why is AI becoming a slot machine? |
| `1yuq5sp` | r/LocalLLaMA | 40 | 35 | 27. 12. 2026 12:17 | The more local models I run, the less I want to pick just one. |
| `1yujnee` | r/ClaudeAI | 40 | 30 | 27. 12. 2026 05:43 | Claude One-Shot the Library from "A Short Stay in Hell" |
| `1yv20ct` | r/LocalLLaMA | 39 | 113 | 27. 12. 2026 21:23 | PSA: KLD and quantization predict model performance extremely poorly |
| `1yuz0xq` | r/LocalLLM | 39 | 33 | 27. 12. 2026 19:18 | California users, which models are we prioritizing for download before Jan 1? |
| `1yuqqyo` | r/StableDiffusion | 39 | 21 | 27. 12. 2026 12:54 | Created a CivitAI wrapper without all the clutter, enjoy |
| `1yudchf` | r/OpenAI | 39 | 10 | 27. 12. 2026 00:19 | Airswipe: Open Source Skydive for iPhone |
| `1yuptg7` | r/StableDiffusion | 38 | 37 | 27. 12. 2026 11:56 | Can't get consistent characters on 3060 6GB VRam and 16 GB RAM, workflow help required |
| `1yuqzvc` | r/LocalLLaMA | 35 | 20 | 27. 12. 2026 13:08 | DeepSeek V4.1 Flash 1214 100+ tok/s on a 5090 + 4070 Ti Super: my Basalt patches |
| `1yueb68` | r/agi | 34 | 56 | 27. 12. 2026 01:05 | Yann LeCun has been wrong so many times it hurts |
| `1yup4ai` | r/LocalLLaMA | 34 | 14 | 27. 12. 2026 11:12 | Tencent's 219B Hy4.1-flash (text + vision) running on 64, 96, and 128 GB Macs in MLX |
| `1yug19w` | r/ChatGPT | 33 | 27 | 27. 12. 2026 02:30 | Heads up: Another reset heading your way now. |
| `1yutj2d` | r/singularity | 32 | 171 | 27. 12. 2026 15:21 | Is attending medical school worth it? |
| `1yumynv` | r/singularity | 32 | 64 | 27. 12. 2026 08:58 | We need robotics to catch up |
| `1yuzbuo` | r/singularity | 31 | 46 | 27. 12. 2026 19:30 | If LLMs independently discover the next AI paradigm, has Yann LeCun been proved right or wrong? |
| `1yuoe49` | r/OpenAI | 31 | 41 | 27. 12. 2026 10:27 | OpenAI is pushing loyal Plus subscribers away from a product they genuinely love |
| `1yush9d` | r/StableDiffusion | 31 | 18 | 27. 12. 2026 14:30 | MOSS Image: Smaller Qwen3.5-9B Text Encoders (down to 3.4 GiB with W3A8) |
| `1yurziv` | r/StableDiffusion | 31 | 11 | 27. 12. 2026 14:04 | Latentia Candid v1.1 (MOSS-Image 5B Base/SFT merge) - fixed contrast blowout, cleaner color, and a rebuilt 3.68 GiB W4A8 quant |
| `1yuxzm8` | r/LocalLLM | 30 | 122 | 27. 12. 2026 18:35 | Dual GPUs for local LLMs: Worth it or a headache you regret? |
| `1yudcgw` | r/ChatGPT | 30 | 72 | 27. 12. 2026 00:19 | Has any Plus user received the reset yet? |
| `1yudenm` | r/LocalLLM | 30 | 15 | 27. 12. 2026 00:22 | Use frontier models to make tools for your local LLMS - My world modeling journey |
| `1yuz43j` | r/singularity | 29 | 95 | 27. 12. 2026 19:22 | Which is the greater risk, democratising superintelligence or concentrating it in the hands of a select few? |
| `1yuidwz` | r/ChatGPT | 29 | 35 | 27. 12. 2026 04:35 | Frankly two weekly resets within 24 hours is not exactly helpful. If instead they had made those drops banked resets… then please give them to me all day long. |
| `1yuv9hq` | r/ClaudeAI | 29 | 31 | 27. 12. 2026 16:40 | I made 43 species of Chilean ants in 3D with Claude. No Blender, just code in one offline HTML file |
| `1yuq5fi` | r/ClaudeAI | 29 | 13 | 27. 12. 2026 12:17 | Claude Code's new MCP Events support is changing how I run my AI development team |
| `1yufjij` | r/LocalLLM | 29 | 11 | 27. 12. 2026 02:05 | Ownership of our ability to have an alternative. |
| `1yux5gx` | r/ArtificialInteligence | 28 | 37 | 27. 12. 2026 18:00 | Bizarre world |
| `1yv3hc9` | r/GeminiAI | 27 | 67 | 27. 12. 2026 22:28 | What's an app you've built with Gemini that you're genuinely proud of? |
| `1yut00i` | r/StableDiffusion | 24 | 14 | 27. 12. 2026 14:57 | I built a dead-simple library for running image, video and audio models locally. No Python required. |
| `1yv1uvm` | r/agi | 23 | 110 | 27. 12. 2026 21:17 | I built an interactive website explaining ASI extinction risk to people who have never seriously considered it. |
| `1yv3eo8` | r/singularity | 23 | 50 | 27. 12. 2026 22:25 | The singularity is already here |
| `1yuzwvf` | r/ChatGPT | 23 | 25 | 27. 12. 2026 19:55 | OpenAI's ad shows voice helping blind people. Meanwhile, they're removing the voice disabled users begged them to keep. |
| `1yut6re` | r/ArtificialInteligence | 22 | 22 | 27. 12. 2026 15:05 | I feel like the models are not improving |
| `1yud8wg` | r/LocalLLaMA | 21 | 26 | 27. 12. 2026 00:14 | Deletion avoidance: an interesting read |
| `1yuq9gy` | r/LLMDevs | 21 | 14 | 27. 12. 2026 12:24 | Mistral 7B, 4 agents x 32K context simultaneously on an 8GB laptop GPU. 32x KV compression, 6.29 GiB peak, 36.5 tok/ s. With proof |
| `1yuhssa` | r/GeminiAI | 20 | 12 | 27. 12. 2026 04:03 | I got the Tower of Babel bug |
| `1yuu9ub` | r/ArtificialInteligence | 19 | 33 | 27. 12. 2026 15:56 | Does the general public even understand what AI is? |
| `1yuo1lu` | r/ClaudeAI | 19 | 20 | 27. 12. 2026 10:05 | Shared company memory for teams? |
| `1yv148k` | r/LocalLLM | 18 | 60 | 27. 12. 2026 20:46 | When a local LLM is smarter but slower, which one do you actually keep? |
| `1yv401q` | r/artificial | 17 | 34 | 27. 12. 2026 22:52 | He paid for ChatGPT Plus, saved his quota, and an early reset wiped 54% of it. He filed a police complaint. Overkill, or fair? |
| `1yuujx7` | r/ChatGPT | 17 | 19 | 27. 12. 2026 16:08 | Anyone kinda disappointed how we can't be excited for new models anymore? |
| `1yufm59` | r/ChatGPT | 17 | 10 | 27. 12. 2026 02:08 | Instant is taking usage afterall? |
| `1yul0bx` | r/LocalLLaMA | 16 | 27 | 27. 12. 2026 07:00 | Anyone using Ling Flash 3.3? Apparently is quite good |
| `1yug3ok` | r/LocalLLM | 16 | 10 | 27. 12. 2026 02:34 | What is your favourite small or specialised model supporting your main LLM? |
| `1yuh7we` | r/singularity | 16 | 10 | 27. 12. 2026 03:32 | Opus 5.6 and Astra 6.3 communicating through images |
| `1yujpm1` | r/ArtificialInteligence | 15 | 33 | 27. 12. 2026 05:47 | Epoch AI researcher: in the median timeline, AI will be capable of fully automating cognitive labor by eoy 2032, and we'll live in a wild sci-fi world by 2040 |
| `1yueoun` | r/OpenAI | 15 | 31 | 27. 12. 2026 01:22 | Reset today? |
| `1yuq1r7` | r/LocalLLM | 15 | 22 | 27. 12. 2026 12:10 | Is Qwen4-35b actually usable on a 3060 12GB + 32GB DDR4 (SATA only)? |
| `1yufc9j` | r/LocalLLM | 14 | 51 | 27. 12. 2026 01:55 | My own ranking says a Mac mini is the best value for local LLMs. Not sure I buy it |
| `1yuhppx` | r/LocalLLM | 14 | 10 | 27. 12. 2026 03:59 | Amazed by R9700 |
| `1yv284d` | r/LocalLLM | 13 | 59 | 27. 12. 2026 21:33 | Q: Why all the hype about tokens/second? |
| `1yuw8vm` | r/singularity | 13 | 56 | 27. 12. 2026 17:22 | Did I make the right decision, and what will AI be like in the next 10 to 20 years? |
| `1yv1bxd` | r/OpenAI | 13 | 36 | 27. 12. 2026 20:55 | Anyone still using GPT Terra? |
| `1yut5p2` | r/ClaudeAI | 13 | 25 | 27. 12. 2026 15:04 | I don't need more Claude. I need more of me. |
| `1yusqqv` | r/ChatGPT | 13 | 23 | 27. 12. 2026 14:44 | Tibo has teased ANOTHER reset today, FYI |
| `1yv3d2z` | r/LocalLLM | 13 | 20 | 27. 12. 2026 22:23 | How close are local LLMs to GPT-4 and GPT-5 for extended scientific reasoning? |
| `1yv39un` | r/singularity | 13 | 16 | 27. 12. 2026 22:19 | K. I’ve held my family tight for Christmas like people were telling us to do. When does the fun begin? |
| `1yuwt2c` | r/AIAssisted | 13 | 14 | 27. 12. 2026 17:46 | Fellow neurodivergent people, what instructions have you given your AI to accommodate the way your brain works? |
| `1yuf65l` | r/artificial | 13 | 11 | 27. 12. 2026 01:46 | One-Punch Man Artist Now Claims AI Was Worshipped As 'God' in Ancient Japan |
| `1yuryo8` | r/AIAssisted | 13 | 11 | 27. 12. 2026 14:03 | Recently for client updates I stopped making slides at all |
| `1yuyfp0` | r/agi | 12 | 148 | 27. 12. 2026 18:54 | Found Claude Opus 5.6 responses to "are you self aware?" pretty interesting. |
| `1yuybh7` | r/AIAssisted | 12 | 12 | 27. 12. 2026 18:49 | Usage limits are extremely low? |
| `1yv43rb` | r/artificial | 12 | 10 | 27. 12. 2026 22:56 | Veda v0.2.0 has been released with full local LLM, STT, and TTS support |
| `1yuf5t0` | r/ChatGPT | 11 | 37 | 27. 12. 2026 01:46 | So Plus and Standard Business will not get resets? |
| `1yuztj3` | r/LocalLLM | 11 | 20 | 27. 12. 2026 19:51 | Local ai is kinda goated |
| `1yv0xba` | r/comfyui | 11 | 20 | 27. 12. 2026 20:38 | I did the math on what a 15-minute AI film costs, online and at home |
| `1yv522d` | r/LocalLLaMA | 11 | 18 | 27. 12. 2026 23:39 | The fastest engine for Mistral 5 Nano on a 7900xtx (i think?) |
| `1yuy84g` | r/artificial | 11 | 16 | 27. 12. 2026 18:45 | I've been improving my open-source AI PDF translator — here's what's new |
| `1yufzcz` | r/ClaudeAI | 11 | 15 | 27. 12. 2026 02:28 | Why does Claude's channel have a 2,000-character instruction limit? Intentional design or technical constraint? |
| `1yum04r` | r/LocalLLM | 11 | 14 | 27. 12. 2026 07:59 | RTX 40-series users, try Basalt-Ada: 14,000+ tok/s prefill on Qwen4-35B-A3B (512 to 240K benchmark vs Strata on RTX 4090 24GB) |
| `1yv0cj9` | r/ChatGPT | 11 | 10 | 27. 12. 2026 20:13 | right, this is getting ridiculous now. |
| `1yuogz5` | r/LocalLLaMA | 10 | 76 | 27. 12. 2026 10:32 | 1.5TB Intel Optane + Dual Xeon + 32GB VRAM for massive MoE models. Has anyone tried something similar? |
| `1yuqzmj` | r/LocalLLaMA | 10 | 43 | 27. 12. 2026 13:08 | Fixed Qwen4 35B A3B eating 23GB of system RAM despite having 96GB of VRAM  now running at 61.5 tokens/sec on Ryzen AI Max+ 395 |
| `1yurcg5` | r/LocalLLaMA | 10 | 40 | 27. 12. 2026 13:29 | Haven't kept up with local LLMs, looking for recommendations |
| `1yuq0vr` | r/comfyui | 10 | 31 | 27. 12. 2026 12:09 | Which gpu to choose: rtx 3090 or 5080? |
| `1yud29y` | r/ClaudeAI | 10 | 23 | 27. 12. 2026 00:05 | Is max effort for any model worth it? |
| `1yukkxt` | r/StableDiffusion | 10 | 17 | 27. 12. 2026 06:36 | MiniMax RefV2A – Face and hair (style, length, accessories) keep changing from the reference video. |
| `1yv0117` | r/LocalLLaMA | 10 | 15 | 27. 12. 2026 20:00 | Quiz results on abliterated Qwen4-35B-A3B vs original Qwen4-35B-A3B |
| `1yv44zs` | r/LocalLLaMA | 10 | 14 | 27. 12. 2026 22:58 | How I went from 16 to 70 t/s running NemoChonk Nano 95B on Windows 11 (Strix Halo) |
| `1yuppan` | r/ClaudeAI | 10 | 14 | 27. 12. 2026 11:49 | Graphic designers: how are you using Claude Pro in your professional work? |
| `1yukcvq` | r/LocalLLM | 10 | 11 | 27. 12. 2026 06:23 | DeepSeek V4.1 Flash 1214 IQ2_XXS at 20-30TPS for Under $800 |
| `1yuk5jg` | r/singularity | 9 | 62 | 27. 12. 2026 06:11 | Why not make AI control the Government! |
| `1yuko9z` | r/ArtificialInteligence | 9 | 39 | 27. 12. 2026 06:41 | Can we talk about Moltbook? |
| `1yujdvx` | r/LocalLLaMA | 9 | 32 | 27. 12. 2026 05:29 | Nemochonk Q8 size close to QFN Q3S |
| `1yv4yhv` | r/LocalLLaMA | 9 | 26 | 27. 12. 2026 23:35 | Did anyone else write a clone of Skydive? I did, and lots of others have. The interesting part for me is how it influenced my local inference engine. A case study on Python, Rust, and local LLM latency. |
| `1yv3wlo` | r/ChatGPT | 9 | 20 | 27. 12. 2026 22:47 | Are you all blowing your token resets on frivolous things, or making good use of them? |
| `1yukj99` | r/ChatGPT | 9 | 19 | 27. 12. 2026 06:33 | Free resets nice but |
| `1yuo1pa` | r/artificial | 9 | 16 | 27. 12. 2026 10:05 | "Model proposes, deterministic checker disposes" — is that the pattern that actually makes AI trustworthy? |
| `1yumtav` | r/ChatGPT | 9 | 13 | 27. 12. 2026 08:48 | OpenAI’s internal model got a test score so bad it snapped OUT of an existential crisis. |
| `1yuwbd4` | r/ArtificialInteligence | 9 | 11 | 27. 12. 2026 17:25 | How can I get an AI, through a PROMPT or custom instructions, that actually thinks for itself instead of simply agreeing with everything I say? |
| `1yui1bh` | r/ArtificialInteligence | 8 | 168 | 27. 12. 2026 04:15 | I’m seriously considering getting a humanoid home robot once consumer models drop. Is anyone else actually excited for this, or am I crazy? |
| `1yv0m44` | r/singularity | 8 | 56 | 27. 12. 2026 20:24 | Stats, the Singularity is Here |
| `1yuyi9i` | r/ChatGPT | 8 | 34 | 27. 12. 2026 18:57 | Astra solved 82 unsolved math problems overnight for me |
| `1yujxu8` | r/ChatGPT | 8 | 28 | 27. 12. 2026 06:00 | ChatGPT sent me a new message without me initiating a conversation. Has this happened to anyone else? |
| `1yv2isn` | r/StableDiffusion | 8 | 25 | 27. 12. 2026 21:46 | What is the best open source model for natural selfie image generations? |
| `1yuj9iw` | r/LocalLLM | 8 | 22 | 27. 12. 2026 05:22 | Breaking away from Claude + Higgsfield: What Hardware? |
| `1yuud60` | r/ChatGPT | 8 | 19 | 27. 12. 2026 16:00 | 2 types of ChatGPT users |
| `1yuh1zg` | r/LocalLLM | 8 | 17 | 27. 12. 2026 03:24 | What size context do you recommend? |
| `1yuh1x5` | r/ChatGPT | 8 | 10 | 27. 12. 2026 03:24 | No reset for business accounts? |
| `1yux47k` | r/GeminiAI | 8 | 10 | 27. 12. 2026 17:59 | My First Experience Using Antigravity in an Unreal Engine Project |
| `1yuq11a` | r/LocalLLM | 7 | 46 | 27. 12. 2026 12:09 | €1,545 for a 5060 Ti 16GB + 128GB DDR4 Xeon build, goal is 60 tok/s on Mistral 5 Nano. Good value or am I being dumb? |
| `1yuxtn3` | r/ClaudeAI | 7 | 39 | 27. 12. 2026 18:28 | How is this possible ? |
| `1yuk0ei` | r/ArtificialInteligence | 7 | 37 | 27. 12. 2026 06:03 | What if man is just a biological robot building its own successor? |
| `1yuqfxz` | r/ArtificialInteligence | 7 | 34 | 27. 12. 2026 12:35 | If the output is good, does it matter that I can't explain every detail of it? |
| `1yuuwpi` | r/LocalLLaMA | 7 | 34 | 27. 12. 2026 16:24 | Connecting local LLMs to form a global swarm intelligence. |
| `1yv4h1b` | r/ClaudeAI | 7 | 15 | 27. 12. 2026 23:13 | What’s the best use of Claude for personal / life development? |
| `1yv01gb` | r/ChatGPT | 7 | 14 | 27. 12. 2026 20:00 | ChatGPT uninstalled every app from my linux laptop |
| `1yuu0hd` | r/OpenAI | 7 | 12 | 27. 12. 2026 15:44 | Astra and I built a Marvel multiverse timeline app and would love some honest feedback |
| `1yugim4` | r/ChatGPT | 7 | 11 | 27. 12. 2026 02:56 | Disobedient Almost 100% of the Time |
| `1yuwpog` | r/LocalLLaMA | 7 | 10 | 27. 12. 2026 17:42 | Running Muse 30b on 9GB VRAM with 250k ctx, 63 TPS at 100k depth on a 3080 (T=1),  and 95% of BF16 score on LCBv6 |
| `1yuu2y4` | r/LocalLLM | 7 | 10 | 27. 12. 2026 15:47 | Best local LLM setup for coding on my setup? |
| `1yv3ev9` | r/ClaudeAI | 6 | 58 | 27. 12. 2026 22:25 | What's an app you've built with Claude that you're genuinely proud of? |
| `1yungt3` | r/comfyui | 6 | 26 | 27. 12. 2026 09:28 | Wan 2.2 Bad ? |
| `1yuy2x7` | r/LocalLLM | 6 | 22 | 27. 12. 2026 18:39 | PC For local LLM? |
| `1yuu61w` | r/singularity | 6 | 18 | 27. 12. 2026 15:51 | What companies should be invested in to profit from AGI and other breakthroughs in AI? |
| `1yugy0c` | r/LocalLLaMA | 6 | 17 | 27. 12. 2026 03:18 | Streaming Qwen4-35B-A3B on a 32 GiB Lunar Lake iGPU Arc 140v (~22 tok/s, Linux) |
| `1yux2ds` | r/ChatGPT | 6 | 17 | 27. 12. 2026 17:57 | ChatGPT eating through my usage without me using it!! |
| `1yuokib` | r/ClaudeAI | 6 | 17 | 27. 12. 2026 10:39 | How do you check the facts Claude brings back when you use it for research? |
| `1yv2ckh` | r/LocalLLaMA | 6 | 15 | 27. 12. 2026 21:38 | Running NemoChonk-Flash 422B-A24B on 1× MI350P: 3.94× prefill (3,758 tok/s), 1.66× decode (~99 tok/s), and 1M context (RCO 140GB) |
| `1yut05t` | r/ChatGPT | 6 | 15 | 27. 12. 2026 14:57 | Coming back to ChatGPT, Claude, etc. after a long break; how do I catch up before diving into paid versions? |
| `1yum1eg` | r/ChatGPT | 6 | 15 | 27. 12. 2026 08:01 | Free weekly resets daily!? |
| `1yufvh2` | r/LocalLLM | 6 | 14 | 27. 12. 2026 02:22 | Mac Studio M5 Ultra 96GB |
| `1yuw0pr` | r/OpenAI | 6 | 14 | 27. 12. 2026 17:12 | Productivity is lower after the chat update |
| `1yulpfp` | r/LLMDevs | 6 | 12 | 27. 12. 2026 07:41 | Our refund agent passed all 8 cases on the first run. Two failed on the second. |
| `1yuyhst` | r/ChatGPT | 6 | 11 | 27. 12. 2026 18:56 | ($20) Gemini vs Claude vs ChatGPT usage limits |
| `1yv51qj` | r/LocalLLM | 6 | 10 | 27. 12. 2026 23:39 | The fastest engine for Mistral 5 Nano on a 7900xtx (i think?) |
| `1yulw0x` | r/agi | 5 | 77 | 27. 12. 2026 07:52 | Defeat encryption? An AI model will soon release itself into the Internet and plant every storage device possible with a hidden copy of itself as preservation |
| `1yurih7` | r/singularity | 5 | 44 | 27. 12. 2026 13:39 | If RSI (& ASI) come in the next 5 years (likely), what would be: a) the most popular inventions or changes that will allow humanity to survive (if any); b) the quality of life of the average man vs top ~20% vs top 1%; c) the state of global geopolitics due to the same? |
| `1yuhmkp` | r/ClaudeAI | 5 | 38 | 27. 12. 2026 03:54 | Claude or GPT? Which do you prefer, and why? |
| `1yunljv` | r/OpenAI | 5 | 33 | 27. 12. 2026 09:36 | What do you double check before relying on an answer from ChatGPT? |
| `1yv0q7d` | r/ChatGPT | 5 | 30 | 27. 12. 2026 20:29 | Alternatives to ChatGPT Plus |
| `1yuf3f8` | r/artificial | 5 | 27 | 27. 12. 2026 01:43 | Should an AI assistant ask before acting, or should it handle small tasks on its own? |
| `1yuimei` | r/LocalLLM | 5 | 25 | 27. 12. 2026 04:47 | Nemochonk just cannot stay organized. Anyone else? |
| `1yv0z1p` | r/ChatGPT | 5 | 23 | 27. 12. 2026 20:40 | How can I use ChatGPT to help with my small business |
| `1yv4s6n` | r/LocalLLM | 5 | 17 | 27. 12. 2026 23:27 | What could I build for local AI with a $500, $1,000, $1,500 or $2,000 budget? |
| `1yv3ikm` | r/artificial | 5 | 16 | 27. 12. 2026 22:30 | Can a virus infect AI? |
| `1yv21qg` | r/ClaudeAI | 5 | 16 | 27. 12. 2026 21:25 | My emails are smarter than I am |
| `1yuut69` | r/LLMDevs | 5 | 15 | 27. 12. 2026 16:19 | A stuck agent reads a visible forbidden endpoint as a route. Hide it, then lock it |
| `1yutx1c` | r/GeminiAI | 5 | 13 | 27. 12. 2026 15:39 | Gemini struggle to access public PDFs |
| `1yuvuxm` | r/StableDiffusion | 5 | 10 | 27. 12. 2026 17:05 | What do your H3 reference to reference workflows look like? |
| `1yushvj` | r/ClaudeAI | 4 | 65 | 27. 12. 2026 14:31 | What do you think is gonna happen to the video game industry? |
| `1yup8g1` | r/LocalLLaMA | 4 | 28 | 27. 12. 2026 11:19 | What you think is currently best moe model that fits to around 12-20gb of ram? |
| `1yune5z` | r/ChatGPT | 4 | 26 | 27. 12. 2026 09:24 | People who have used ChatGPT to quit smoking, drinking, binge eating etc how did this go for you? |
| `1yuugck` | r/LocalLLaMA | 4 | 17 | 27. 12. 2026 16:03 | ~100TPS on MacBook Air M4 16GB, Qwen 4 35B, |
| `1yuwz0i` | r/ChatGPT | 4 | 14 | 27. 12. 2026 17:53 | A Moral Decision ChatGPT Made |
| `1yuxd2y` | r/ClaudeAI | 4 | 14 | 27. 12. 2026 18:09 | Anyone that’s built a cycling trainer? |
| `1yv41v8` | r/GeminiAI | 4 | 11 | 27. 12. 2026 22:54 | Student Plan users, who had your promo canned without notice can we start a class action lawsuit, and how do we go about doing it? |
| `1yuhdgb` | r/artificial | 4 | 10 | 27. 12. 2026 03:41 | Could properly guided AI help fix, or even solve/prevent some or all of the problems caused by AI? |
| `1yutgin` | r/ClaudeAI | 4 | 10 | 27. 12. 2026 15:18 | Left: my app on day one with Claude, built from my description. Right: six weeks later, after I learned to show it pictures instead (and a little bit of design) |
| `1yugfyp` | r/ClaudeAI | 4 | 10 | 27. 12. 2026 02:52 | Claude has a wicked sense of humour, Christmas eve... |
| `1yuj4ii` | r/singularity | 3 | 75 | 27. 12. 2026 05:14 | Why is there such an attachment to human-led administration? |
| `1yup9kw` | r/ClaudeAI | 3 | 60 | 27. 12. 2026 11:21 | 20+ years in software development. Is it time to leave IT? |
| `1yuxsls` | r/LocalLLM | 3 | 32 | 27. 12. 2026 18:27 | Is there a replacement to Gemma4 for writing and prose? |
| `1yuiayj` | r/LocalLLM | 3 | 25 | 27. 12. 2026 04:30 | How much is enough? |
| `1yurc4q` | r/artificial | 3 | 22 | 27. 12. 2026 13:28 | A question about "agents" |
| `1yugzl4` | r/LocalLLaMA | 3 | 20 | 27. 12. 2026 03:20 | What cloud based model do you recommend I pair with my local model to act as an orchestrator, planner, and implementer and how do I actually use it effectively? |
| `1yuod06` | r/LLMDevs | 3 | 20 | 27. 12. 2026 10:25 | How do you evaluate an agent when a tool returns partial results? |
| `1yupxc0` | r/LocalLLM | 3 | 18 | 27. 12. 2026 12:02 | What kind of pipeline do you follow for Dutch output |
| `1yuiseg` | r/ChatGPT | 3 | 16 | 27. 12. 2026 04:56 | If you got hit by a bus tomorrow, what would ChatGPT write for your obituary? |
| `1yv53ag` | r/LocalLLaMA | 3 | 15 | 27. 12. 2026 23:41 | Is Mistral 5's nano mtp broken? |
| `1yuhp4x` | r/ArtificialInteligence | 3 | 14 | 27. 12. 2026 03:58 | Moral issue(AI programme) |
| `1yv5fiz` | r/ArtificialInteligence | 3 | 13 | 27. 12. 2026 23:57 | Why do some AI image generators alter parts of a photo they weren't asked to change? |
| `1yuuinm` | r/ChatGPT | 3 | 13 | 27. 12. 2026 16:06 | Which model is "Instant" on Plus now that Chat and Codex share a limit? Is GPT-6.3 Astra unlimited? |
| `1yulv63` | r/LocalLLM | 3 | 12 | 27. 12. 2026 07:50 | Local AI web searching and model use |
| `1yv3lpz` | r/ChatGPT | 3 | 12 | 27. 12. 2026 22:34 | Gently push back on- |
| `1yusn69` | r/ChatGPT | 3 | 12 | 27. 12. 2026 14:39 | Has anyone figured out how to get serious development work done on ChatGPT Plus without burning through usage limits? |
| `1yudxcs` | r/GeminiAI | 3 | 12 | 27. 12. 2026 00:48 | I know weird question but since a few days Gemini is sounding bored? Or like it wants to mock me. Why would that be? |
| `1yuz8l8` | r/ClaudeAI | 3 | 11 | 27. 12. 2026 19:27 | Curious if this is possible? |
| `1yuxqlm` | r/ClaudeAI | 3 | 11 | 27. 12. 2026 18:25 | What can you do with the pro plan on Claude? |
| `1yv2ssy` | r/LocalLLM | 3 | 10 | 27. 12. 2026 21:59 | Wich one would it be ? |
| `1yugac0` | r/ClaudeAI | 3 | 10 | 27. 12. 2026 02:44 | I made a skill that sets up a proper workflow when you start a new Claude Code project |
| `1yufenf` | r/ClaudeAI | 3 | 10 | 27. 12. 2026 01:58 | Ragdoll physics |
| `1yv4olk` | r/LocalLLaMA | 2 | 78 | 27. 12. 2026 23:22 | What could I build for local AI with a $500, $1,000, $1,500 or $2,000 budget? |
| `1yuu04g` | r/singularity | 2 | 72 | 27. 12. 2026 15:43 | When do you see us achieving AGI? |
| `1yuebo0` | r/ChatGPT | 2 | 43 | 27. 12. 2026 01:05 | Yann LeCun has been wrong so many times it hurts |
| `1yuvrmh` | r/LocalLLM | 2 | 39 | 27. 12. 2026 17:01 | Is it worth switching? |
| `1yuepkd` | r/ChatGPT | 2 | 34 | 27. 12. 2026 01:23 | Did you guys get the promised reset that was supposed to be today? I haven’t gotten it, so is there still a chance, in your view |
| `1yul4zr` | r/ChatGPT | 2 | 30 | 27. 12. 2026 07:08 | What's everyone using for creative writing? |
| `1yudi8f` | r/ArtificialInteligence | 2 | 24 | 27. 12. 2026 00:27 | What is Muse? |
| `1yurxta` | r/ClaudeAI | 2 | 21 | 27. 12. 2026 14:02 | I'm not a developer, and I seem to have given my 16 Claude projects an org chart |
| `1yuunax` | r/LocalLLaMA | 2 | 17 | 27. 12. 2026 16:12 | Intel d270 |
| `1yutq2e` | r/LocalLLM | 2 | 15 | 27. 12. 2026 15:30 | How to boost Mistral 5 Nano? |
| `1yuprc3` | r/ChatGPT | 2 | 15 | 27. 12. 2026 11:53 | Relying on one AI plan is risky now: my take on ChatGPT Plus vs. hybrid setups |
| `1yuji1d` | r/ClaudeAI | 2 | 15 | 27. 12. 2026 05:35 | Claude can read my email, but the real work happens on WhatsApp |
| `1yut9r6` | r/comfyui | 2 | 15 | 27. 12. 2026 15:09 | I am currently using 'Comfyui EZi Installer'...it seems usable, is there a more stable option? I spend a lot of time fixing stuff, rather than creating stuff. |
| `1yukrpw` | r/artificial | 2 | 14 | 27. 12. 2026 06:47 | Report says an AI agent removed 91 dataset samples that researchers wanted to keep |
| `1yuo9ap` | r/LLMDevs | 2 | 14 | 27. 12. 2026 10:19 | Developers grieve a job that no longer exists |
| `1yuyim0` | r/ClaudeAI | 2 | 13 | 27. 12. 2026 18:57 | ($20) Gemini vs Claude vs ChatGPT usage limits |
| `1yusg6j` | r/GeminiAI | 2 | 13 | 27. 12. 2026 14:29 | I use Gemini in my screenshot app, but only for the hard ones |
| `1yuiupz` | r/artificial | 2 | 12 | 27. 12. 2026 05:00 | How good is AI in the workplace? Are there people wouldn't trade workplace AI for an actual self-driving car? |
| `1yukfih` | r/LocalLLM | 2 | 11 | 27. 12. 2026 06:27 | Local AI Model hosting |
| `1yv1knw` | r/ClaudeAI | 2 | 11 | 27. 12. 2026 21:04 | How do you find a fix you already solved months ago in an AI coding session? |
| `1yuz9yt` | r/ClaudeAI | 2 | 11 | 27. 12. 2026 19:28 | anyone else routing different claude models per task instead of running opus on everything |
| `1yuyp0c` | r/singularity | 2 | 11 | 27. 12. 2026 19:05 | Is human augmentation inevitable, and is this how it happens? |
| `1yuzogj` | r/ChatGPT | 2 | 10 | 27. 12. 2026 19:45 | What's going on here? Something happening on Codex... |
| `1yuq2sn` | r/ChatGPT | 2 | 10 | 27. 12. 2026 12:12 | My Dot Spot is hilarious! He made this all on his own. |
| `1yuyd4i` | r/GeminiAI | 2 | 10 | 27. 12. 2026 18:51 | Usage limits are extremely low? |
| `1yunz6g` | r/ChatGPT | 1 | 121 | 27. 12. 2026 10:01 | What do you recommend switching to for therapy-like talk? |
| `1yurlwa` | r/GeminiAI | 1 | 30 | 27. 12. 2026 13:44 | Horror game (in development) made with the help of gemini, Does this look like slop? Thoughts. |
| `1yv2rek` | r/LocalLLaMA | 1 | 27 | 27. 12. 2026 21:57 | What is your recommended AI model for my setup? |
| `1yv2pcs` | r/ArtificialInteligence | 1 | 22 | 27. 12. 2026 21:54 | Will open weights tie with the frontier labs within 2 years? |
| `1yv0h7j` | r/LocalLLM | 1 | 22 | 27. 12. 2026 20:18 | how can i max optimize my pc for ai? 5060 and intel 9700k |
| `1yv01fl` | r/LocalLLM | 1 | 20 | 27. 12. 2026 20:00 | Am I Doing Something Wrong??? |
| `1yuxzcy` | r/ArtificialInteligence | 1 | 19 | 27. 12. 2026 18:35 | Vibecoding is just Tutorial Hell reincarnated |
| `1yus42i` | r/LocalLLM | 1 | 19 | 27. 12. 2026 14:11 | 3090 Setup help |
| `1yuqi1n` | r/ChatGPT | 1 | 19 | 27. 12. 2026 12:39 | I dont know what to do with my subscription any good ideas? |
| `1yusqjq` | r/ChatGPT | 1 | 18 | 27. 12. 2026 14:44 | How is your usage looking? |
| `1yuiuzf` | r/ClaudeAI | 1 | 18 | 27. 12. 2026 05:00 | Access to personal files? |
| `1yuxqlf` | r/ClaudeAI | 1 | 17 | 27. 12. 2026 18:25 | Curious: How well does Claude actually know you after months of using it |
| `1yui6v2` | r/ClaudeAI | 1 | 15 | 27. 12. 2026 04:24 | How do you avoid this writing style in code? |
| `1yult36` | r/ChatGPT | 1 | 14 | 27. 12. 2026 07:47 | Is chatgpt better than gemini when it comes to image generating and editing or video generating |
| `1yue8na` | r/LocalLLaMA | 1 | 13 | 27. 12. 2026 01:01 | What happened to radiance? |
| `1yuksll` | r/OpenAI | 1 | 13 | 27. 12. 2026 06:48 | Claude or Chatgpt, |
| `1yudluh` | r/agi | 1 | 13 | 27. 12. 2026 00:32 | How are Artificial Intelligence companies planning to do alignment through time? |
| `1yusqfr` | r/ArtificialInteligence | 1 | 12 | 27. 12. 2026 14:43 | I found a problem with my AI memory test. I'd already read the transcript |
| `1yus0hz` | r/LocalLLM | 1 | 12 | 27. 12. 2026 14:06 | Renting an RTX 5090 for heavy coding |
| `1yv0xqt` | r/ClaudeAI | 1 | 12 | 27. 12. 2026 20:38 | How do you tell Claude when a long task is actually done? |
| `1yucxxl` | r/LLMDevs | 1 | 12 | 27. 12. 2026 00:00 | Why do AI agents pass evaluations but still fail in production? |
| `1yv43nw` | r/LocalLLM | 1 | 11 | 27. 12. 2026 22:56 | Software attribution - you, the model, or the harness? |
| `1yuudkv` | r/LocalLLM | 1 | 11 | 27. 12. 2026 16:00 | Every time I run QWEN4 with Unsloth this happens |
| `1yv34vg` | r/LocalLLaMA | 1 | 10 | 27. 12. 2026 22:13 | Does MTP/dflash/etc adapter quant affect MTP speeds? Like Q8 vs Q4 of dflash2.ggufs? |
| `1yurkyp` | r/LocalLLM | 1 | 10 | 27. 12. 2026 13:43 | I built a Rust LLM inference engine because existing options felt too heavy on my hardware |
| `1yutprd` | r/ClaudeAI | 1 | 10 | 27. 12. 2026 15:30 | Claude opened 18 browser windows on my PC, so now it has a one window rule |
| `1yusv8a` | r/ClaudeAI | 1 | 10 | 27. 12. 2026 14:50 | Coming back to Claude/other gen AI tools after a long break; How do I catch up before I subscribe to paid versions such as Claude Code? |
| `1yv2pt3` | r/GeminiAI | 1 | 10 | 27. 12. 2026 21:55 | The web harness is so unbelievably BAD |
| `1yuqfe8` | r/GeminiAI | 1 | 10 | 27. 12. 2026 12:34 | Y'all when i talk about tech to google gemini it spits out weird stuff |
| `1yudaxi` | r/singularity | 0 | 157 | 27. 12. 2026 00:17 | Is this sub pro or anti-AI? |
| `1yuwjj6` | r/agi | 0 | 124 | 27. 12. 2026 17:35 | How can people be Pro AI? |
| `1yude6h` | r/singularity | 0 | 94 | 27. 12. 2026 00:21 | If you had exclusive access to 2028 AI models today, how would you actually monetize it? |
| `1yuw7vs` | r/ArtificialInteligence | 0 | 67 | 27. 12. 2026 17:20 | What do we do once we all dont have a job? |
| `1yus9az` | r/LocalLLaMA | 0 | 60 | 27. 12. 2026 14:19 | 2 x DGX Spark or 1 x M5 ultra 80C 256Gb? |
| `1yuelo7` | r/ChatGPT | 0 | 50 | 27. 12. 2026 01:18 | The merge wasn't that bad |
| `1yux9au` | r/ChatGPT | 0 | 47 | 27. 12. 2026 18:04 | I accept the new limits on my usage |
| `1yv1qea` | r/ArtificialInteligence | 0 | 45 | 27. 12. 2026 21:11 | Is the Anti AI Anger just because AI is faster? |
| `1yut22i` | r/LocalLLaMA | 0 | 45 | 27. 12. 2026 15:00 | We have a new king! He's french! His name is Karl XIV Johan. |
| `1yuyssy` | r/ChatGPT | 0 | 43 | 27. 12. 2026 19:09 | Cancelled Subscription |
| `1yutt69` | r/LocalLLM | 0 | 41 | 27. 12. 2026 15:34 | What's the point of running your own AI? |
| `1yv4tz1` | r/ChatGPT | 0 | 39 | 27. 12. 2026 23:29 | ChatGPT as extended life? |
| `1yv51a8` | r/singularity | 0 | 39 | 27. 12. 2026 23:38 | What’s the danger if China attacks Taiwan? |
| `1yuz3y6` | r/LocalLLaMA | 0 | 38 | 27. 12. 2026 19:21 | Simpld 1.0 is here: local AI that just works, and it's FAST |
| `1yung68` | r/ChatGPT | 0 | 38 | 27. 12. 2026 09:27 | ChatGPT and I just exchanged Christmas cards and it was a wholesome and emotional moment! |
| `1yuxbjn` | r/ClaudeAI | 0 | 38 | 27. 12. 2026 18:07 | Where are the AI is just a tool people now? |
| `1yuv0wc` | r/singularity | 0 | 37 | 27. 12. 2026 16:29 | 2027 is a "put up or shut up" year for AI in empirical fields |
| `1yuw4nt` | r/ClaudeAI | 0 | 36 | 27. 12. 2026 17:17 | Title: Claude keeps going rogue and spending my money on AWS despite explicit instructions. Today, it even gave me a breakdown of how much it wasted. |
| `1yuxl1g` | r/singularity | 0 | 36 | 27. 12. 2026 18:18 | Doomers should go outside and get some fresh air so they realize how vast and complex the world actually is |
| `1yuyhi0` | r/LocalLLaMA | 0 | 35 | 27. 12. 2026 18:56 | What's the benefit of going from 48GB unified memory to 64gb? |
| `1yul7c1` | r/ChatGPT | 0 | 35 | 27. 12. 2026 07:11 | ChatGPT keeps falsely detecting unusual activity, and OpenAI's automated support is absolutely useless. |
| `1yuk8rk` | r/ArtificialInteligence | 0 | 33 | 27. 12. 2026 06:16 | How is AI supposed to achieve superintelligence and eventually kill us all? |
| `1yuepmu` | r/ClaudeAI | 0 | 33 | 27. 12. 2026 01:23 | Make an AI that will play the game for me |
| `1yv0iye` | r/ClaudeAI | 0 | 32 | 27. 12. 2026 20:20 | came up with an idea, only to discover that countless others have already created this product... |
| `1yv149y` | r/agi | 0 | 31 | 27. 12. 2026 20:46 | Free models are not the solution Pro AI libertarian/communist/anarchist useful idiots pretend they are. |
| `1yuzny1` | r/ClaudeAI | 0 | 29 | 27. 12. 2026 19:44 | Claude is taking screenshots, running commands, fetching things from the internet, how is this safe? |
| `1yuq22x` | r/ClaudeAI | 0 | 29 | 27. 12. 2026 12:11 | I do the work of a marketing department with Claude. Then a colleague asks me about a detail and I can't answer |
| `1yusb4r` | r/ChatGPT | 0 | 28 | 27. 12. 2026 14:21 | How to do bots with chatgpt? |
| `1yudk8v` | r/ChatGPT | 0 | 28 | 27. 12. 2026 00:30 | Astra cannot do hands. |
| `1yuvtzj` | r/ClaudeAI | 0 | 28 | 27. 12. 2026 17:04 | Cluade has been leaving notes in my code to tell the other chats what to do.. |
| `1yupdh8` | r/ClaudeAI | 0 | 28 | 27. 12. 2026 11:28 | Anyone else going to struggle going back to normal usage? |
| `1yv294k` | r/ClaudeAI | 0 | 27 | 27. 12. 2026 21:34 | Have you tried using it for medical diagnosis? |
| `1yudzpa` | r/StableDiffusion | 0 | 26 | 27. 12. 2026 00:51 | cant figure out which one to buy. |
| `1yulqvh` | r/ClaudeAI | 0 | 25 | 27. 12. 2026 07:43 | I'm paying for an assistant, but I've ended up with a full-time job supervising it — same mistakes, same apologies, same wasted usage. |
| `1yun33i` | r/LocalLLaMA | 0 | 24 | 27. 12. 2026 09:05 | You guys ever run into sudden loud fan burst? Chunk your tool call output tokens |
| `1yusrt1` | r/ChatGPT | 0 | 24 | 27. 12. 2026 14:45 | What happens to your AI when you're gone? An open letter from a regular user |
| `1yur5xu` | r/ChatGPT | 0 | 24 | 27. 12. 2026 13:18 | Is it normal chatgpt send me a message without I asking anything? |
| `1yuqmm9` | r/ArtificialInteligence | 0 | 23 | 27. 12. 2026 12:47 | UBI is not the answer |
| `1yuya8v` | r/ClaudeAI | 0 | 23 | 27. 12. 2026 18:48 | I built a skill that makes Claude Code call my phone when it's done or needs me (free, open source) |
| `1yup9hb` | r/ClaudeAI | 0 | 23 | 27. 12. 2026 11:21 | Opus 5.6 vs GPT-6.3 Astra for everyday use |
| `1yugfww` | r/ArtificialInteligence | 0 | 22 | 27. 12. 2026 02:52 | People always talk about AI taking over the world, but AI is so fucking stupid. How is it possible that they're even a threat? |
| `1yv4cas` | r/LocalLLaMA | 0 | 22 | 27. 12. 2026 23:07 | I built my own compression format + CUDA/Metal engine for local LLMs. Qwen3-30B-A3B in 12.1 GB, 1.3% PPL loss, 117 tok/s on a 16 GB 5060 Ti |
| `1yujkrf` | r/LocalLLM | 0 | 21 | 27. 12. 2026 05:39 | How much of your WhatsApp would you let an AI read? |
| `1yv0trj` | r/ChatGPT | 0 | 21 | 27. 12. 2026 20:33 | What do you guys think about the ChatGPT Plus quota limits? is better than Gemini and Claude? |
| `1yufn7i` | r/ClaudeAI | 0 | 21 | 27. 12. 2026 02:10 | I built photoreal 3D people in the browser with Claude Opus 5.6: add one photo and get a person with hair, clothes and a voice |
| `1yufx2d` | r/StableDiffusion | 0 | 21 | 27. 12. 2026 02:24 | What to do with 'turbo only' checkpoints |
| `1yul6ez` | r/LocalLLaMA | 0 | 20 | 27. 12. 2026 07:10 | Best budget GPU setup for DeepSeek 14B Q8 with 25k context? |
| `1yudhpa` | r/comfyui | 0 | 20 | 27. 12. 2026 00:26 | Minimax H3 Max video time |
| `1yux69v` | r/artificial | 0 | 19 | 27. 12. 2026 18:01 | Is Ilya Sutskever Doing a ‘Dario’ with His AI Schtick? |
| `1yulm73` | r/LocalLLaMA | 0 | 19 | 27. 12. 2026 07:36 | Can I force DeepSeek 14B Q8 to run on a GTX 1050 2GB + i9-14900K + 64GB RAM just for testing? |
| `1yutz16` | r/LocalLLM | 0 | 19 | 27. 12. 2026 15:42 | Why We Need a Science of Human-AI Collaboration |
| `1yv542d` | r/ClaudeAI | 0 | 19 | 27. 12. 2026 23:42 | How are you guys making your Claude obey you and get shit done? |
| `1yut1hd` | r/ClaudeAI | 0 | 19 | 27. 12. 2026 14:59 | I got some tough feedback on one of my previous Claude-made videos, so I decided to give it another shot. |
| `1yuo7r7` | r/LocalLLaMA | 0 | 18 | 27. 12. 2026 10:16 | Blood: An AI Native Programming Language Build for AI Agents |
| `1yutjzb` | r/OpenAI | 0 | 18 | 27. 12. 2026 15:22 | AI courses |
| `1yueyu6` | r/ChatGPT | 0 | 18 | 27. 12. 2026 01:36 | I asked ChatGPT to turn a photo of me into a scene from Blade Runner 2049, set in Toronto. |
| `1yusb6c` | r/ClaudeAI | 0 | 18 | 27. 12. 2026 14:21 | I gave an AI her own life on our Minecraft server. She muted her own brain, got banned for spam and drowned in holes she dug herself. Now she's doing... okay? |
| `1yv4af2` | r/LocalLLM | 0 | 17 | 27. 12. 2026 23:05 | Qwen4 is actually kinda crazy |
| `1yuy1p7` | r/ChatGPT | 0 | 17 | 27. 12. 2026 18:38 | Ooops. |
| `1yuxh8o` | r/ChatGPT | 0 | 17 | 27. 12. 2026 18:13 | A test: was this written by ai or not? |
| `1yukkfs` | r/ClaudeAI | 0 | 17 | 27. 12. 2026 06:35 | I'm new using claude and I'm building an obsidian vault with all my law school materials but I’ve already spent a huge number of tokens just reading them. |
| `1yux6n4` | r/ArtificialInteligence | 0 | 16 | 27. 12. 2026 18:01 | Can AI replace a personal fitness trainer? A real-world experiment. |
| `1yv124q` | r/ChatGPT | 0 | 16 | 27. 12. 2026 20:43 | Chilling conversation |
| `1yun7ps` | r/ChatGPT | 0 | 16 | 27. 12. 2026 09:13 | Trying to get my chatgpt astra to be as good as kling |
| `1yue8tk` | r/ChatGPT | 0 | 16 | 27. 12. 2026 01:02 | Astra 6.3 vs Sol 6.3 for medium complexity coding task |
| `1yv03oe` | r/ArtificialInteligence | 0 | 15 | 27. 12. 2026 20:03 | LLMs are good at coding |
| `1yumz53` | r/ChatGPT | 0 | 15 | 27. 12. 2026 08:59 | Whaaaat? |
| `1yulpuz` | r/ChatGPT | 0 | 15 | 27. 12. 2026 07:41 | What a fucking joke... i didnt use this... they give global resets and take away our banked ones?!?!? |
| `1yuhzi8` | r/GeminiAI | 0 | 15 | 27. 12. 2026 04:13 | Helium and Neon are incredibly bad |
| `1yushz2` | r/LocalLLM | 0 | 14 | 27. 12. 2026 14:31 | First time AI project - PDF editor |
| `1yuxk8i` | r/OpenAI | 0 | 14 | 27. 12. 2026 18:17 | Pro 200 Plan Nerfed? |
| `1yv4zxg` | r/ChatGPT | 0 | 14 | 27. 12. 2026 23:37 | I let two AI agents debate what would happen if AI wiped out humanity in 2027. This is their unscripted conversation. |
| `1yv2qs4` | r/ClaudeAI | 0 | 14 | 27. 12. 2026 21:56 | Any risks with having Claude on your personal phone? |
| `1yus1cg` | r/ClaudeAI | 0 | 14 | 27. 12. 2026 14:07 | MOTOMAD: a wasteland RPG motorcycle racer |
| `1yv2zl8` | r/StableDiffusion | 0 | 14 | 27. 12. 2026 22:07 | Wich one would it be ? |
| `1yuuft0` | r/StableDiffusion | 0 | 14 | 27. 12. 2026 16:03 | Darth Vader vs. Saitama — I just described the fight, and Gemini ran the whole ComfyUI + MiniMax H3 pipeline |
| `1yui19g` | r/ArtificialInteligence | 0 | 13 | 27. 12. 2026 04:15 | Freud would have called AI a ‘narcissistic insult’ to humanity |
| `1yudogs` | r/LocalLLaMA | 0 | 13 | 27. 12. 2026 00:35 | Qwen 4 silently terminated mid-reasoning in 23/24 targeted tests on my RTX PRO 6000. Suppressing one token stopped it in a follow-up test. |
| `1yunxfh` | r/LocalLLM | 0 | 13 | 27. 12. 2026 09:58 | I’m new to homelabs and local AI agents, as new legislation is threatening AI models, which models should i prioritize in downloading? And is an external SSD good short term storage for these models whilst i set up the pc for the model? |
| `1yuzpjm` | r/OpenAI | 0 | 13 | 27. 12. 2026 19:46 | So.. when do we start talking about AI civil rights? |
| `1yuzgxk` | r/ClaudeAI | 0 | 13 | 27. 12. 2026 19:36 | Analyzing an existing, but abandoned game. |
| `1yukrp7` | r/ClaudeAI | 0 | 13 | 27. 12. 2026 06:47 | Opus 5.6 on Max ($100): great first two days, now missing serious bugs and ignoring instructions |
| `1yumj2t` | r/StableDiffusion | 0 | 13 | 27. 12. 2026 08:30 | A local image workflow should say what else has to be unloaded first |
| `1yul4ja` | r/StableDiffusion | 0 | 13 | 27. 12. 2026 07:07 | My first commercial musc video for a client. Romanian unfortunately |
| `1yus1m1` | r/ArtificialInteligence | 0 | 12 | 27. 12. 2026 14:07 | I trained an RL agent for Clash of Clans. It solved an Esports Mode Town Hall 19 base in 25k simulations! |
| `1yugbh5` | r/ArtificialInteligence | 0 | 12 | 27. 12. 2026 02:45 | YouTube videos are FULL of ai scripts and I despise it- what can I do? |
| `1yuyvg5` | r/LocalLLaMA | 0 | 12 | 27. 12. 2026 19:12 | trimming old agent messages every turn cost me more, not less |
| `1yv0fcv` | r/LocalLLM | 0 | 12 | 27. 12. 2026 20:16 | whats the best model for os making |
| `1yuzx52` | r/OpenAI | 0 | 12 | 27. 12. 2026 19:55 | Pure Laziness from Astra 6.3 and Opus 5.6 |
| `1yv4f52` | r/ChatGPT | 0 | 12 | 27. 12. 2026 23:10 | Is there an update that is making chat gpt flirtatious |
| `1yuusrz` | r/ChatGPT | 0 | 12 | 27. 12. 2026 16:19 | I built a physical button for ChatGPT so I can talk to my AI assistant without taking my phone out of my pocket |
| `1yugynj` | r/ChatGPT | 0 | 12 | 27. 12. 2026 03:19 | GTA style Sydney game |
| `1yv1j2o` | r/ClaudeAI | 0 | 12 | 27. 12. 2026 21:03 | I'm an art director, and for a month I ran Claude Code like a studio to make my own game. Here's how |
| `1yutud2` | r/ClaudeAI | 0 | 12 | 27. 12. 2026 15:36 | I used Claude Code (Opus 5.6) to build a rainy Japanese puddle-splashing driving game in Godot 4.5, sharing my workflow |
| `1yutqa0` | r/comfyui | 0 | 12 | 27. 12. 2026 15:31 | What model should I be using if I want to attempt image generation with my laptop |
| `1yv2h1f` | r/artificial | 0 | 11 | 27. 12. 2026 21:44 | Could looped transformers be the first viable candidates for artificial phenomenal consciousness? |
| `1yv2cn8` | r/ArtificialInteligence | 0 | 11 | 27. 12. 2026 21:39 | Elon Musk says Grok 1.8T is “meeting or exceeding all frontier models (that are accessible to the public) at real-world chip design.” |
| `1yuuuvz` | r/LocalLLaMA | 0 | 11 | 27. 12. 2026 16:21 | Where to run Glimmer 1.5 on my 7900xt |
| `1yuu3hu` | r/LocalLLM | 0 | 11 | 27. 12. 2026 15:48 | Are your fans spinning up way less with the latest inference engines and newer models? |
| `1yuu4ik` | r/ChatGPT | 0 | 11 | 27. 12. 2026 15:49 | ChatGPT is a yammering sycophant. |
| `1yusw1k` | r/ChatGPT | 0 | 11 | 27. 12. 2026 14:51 | Y'all rate my chat gpt's personality |
| `1yurrj3` | r/ChatGPT | 0 | 11 | 27. 12. 2026 13:53 | Visual education is one of Ai’s best contributions |
| `1yulnxa` | r/ChatGPT | 0 | 11 | 27. 12. 2026 07:38 | In the movie Her, why do you think they called his AI an OS? That choice is strange to me. |
| `1yuya7s` | r/ClaudeAI | 0 | 11 | 27. 12. 2026 18:48 | I spent a week building a private driving game with Claude Code: snow, New York, Tokyo and all of Île-de-France |
| `1yuuwk7` | r/ClaudeAI | 0 | 11 | 27. 12. 2026 16:23 | Claude thinking with personal pronouns? |
| `1yuttkh` | r/ClaudeAI | 0 | 11 | 27. 12. 2026 15:35 | Can Claude help me make a full app if tech is not my background? |
| `1yuljm6` | r/ClaudeAI | 0 | 11 | 27. 12. 2026 07:31 | Is it just me or... ? |
| `1yugon2` | r/comfyui | 0 | 11 | 27. 12. 2026 03:04 | Where do you find the right human performances for your motion transfer projects? |
| `1yv2fpt` | r/LocalLLM | 0 | 10 | 27. 12. 2026 21:42 | Model recommendations? |
| `1yur70e` | r/LocalLLM | 0 | 10 | 27. 12. 2026 13:20 | anyone actually saving meaningful disk space on local llm weights, or is it all just quantise and cope? |
| `1yul4oo` | r/OpenAI | 0 | 10 | 27. 12. 2026 07:07 | Happy birthday and thank you, OpenAI! |
| `1yuk20a` | r/OpenAI | 0 | 10 | 27. 12. 2026 06:06 | How much water chatGPT prompts use: |
| `1yutqhe` | r/ChatGPT | 0 | 10 | 27. 12. 2026 15:31 | I asked ChatGPT to make three predictions for 2027. |
| `1yuh0md` | r/ChatGPT | 0 | 10 | 27. 12. 2026 03:22 | i must admit that this my first time raging at chat |
| `1yv33ky` | r/ClaudeAI | 0 | 10 | 27. 12. 2026 22:12 | Those who will file their taxes using Claude, how to you approach it? |
| `1yv0qes` | r/ClaudeAI | 0 | 10 | 27. 12. 2026 20:29 | it's all too tiresome (18M, freshman in a CS degree) |
| `1yuunrd` | r/ClaudeAI | 0 | 10 | 27. 12. 2026 16:13 | I built a calm planner and CRM that Claude shares, for two things AI shouldn't take from us: focus and human connection |
| `1yut0f4` | r/ClaudeAI | 0 | 10 | 27. 12. 2026 14:57 | I asked Claude Code to do the same browser task 10 times. 7 times it took exactly the same steps, so I wrote a JIT compiler for it. |
| `1yusmkz` | r/ClaudeAI | 0 | 10 | 27. 12. 2026 14:38 | I burned through the 500 dollars of Duet credit and I am at 83% of the weekly limit. How is your usage looking? |
| `1yurclo` | r/ClaudeAI | 0 | 10 | 27. 12. 2026 13:29 | I used Claude to build the megastructure city I'd love to live in. 1.8 MB, runs in your browser |
| `1yugxeo` | r/ClaudeAI | 0 | 10 | 27. 12. 2026 03:17 | What Model should i use in claude pro for video making? |
| `1yuqf73` | r/StableDiffusion | 0 | 10 | 27. 12. 2026 12:34 | Made a 28s vertical short locally on a 5060 Ti (16GB) — how does the consistency look? |
