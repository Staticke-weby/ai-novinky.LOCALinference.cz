# AI souhrn z Redditu — 21. 12. 2026

## Metodika

Data pocházejí z přímého sběru Redditu skriptem `scripts/rd-collect-web.py` pro den 21. 12. 2026 (Europe/Prague). K dispozici bylo 40 kandidátů s balíčky (metadata, selftext, externí článek, komentáře), 1478 postů v datasetu okna a 565 postů s alespoň 10 komentáři pro přílohu. Po filtraci a sloučení duplicitních témat vzniklo 16 článků z 33 postů (17 postů je uvedeno jako další diskuse u sloučeného tématu).

Podle seznamu `logs/recent-2026-12-21-rd.md` bylo přísně vyřazeno 7 kandidátních postů (6 témat), která se překrývala s výstupy z posledních 3 dnů: Timothée Chalamet na SNL, Anthropic a Kongres, reakce na výzkumná omezení Anthropicu, Mistral CEO ke sabotáži Claude, AI kontrola vědeckých prací a Muse Glimmer 1.5 Unbound. Vyřazené téma se neobjevuje ani jako další diskuse.

Co chybělo: u části externích článků se nepodařilo načíst obsah (HTTP 403 nebo paywall) a u obrázkových a video memů chybí selftext; tyto mezery jsou popsány v balíčcích a články vycházejí z dostupných metadat, popisků a komentářů. Příloha obsahuje všechny posty z `appendix.json` s původními anglickými titulky; české překlady jsou pouze v tabulce článků.

## Články

| # | Titulek | Subreddit | Skóre | Komentáře | Soubor |
|---:|---|---|---:|---:|---|
| 1 | [Děsivá záležitost](1ypzgqj_chatgpt-odmita-vysledky-voleb.md) | r/ChatGPT | 9665 | 1218 | [1ypzgqj_chatgpt-odmita-vysledky-voleb.md](1ypzgqj_chatgpt-odmita-vysledky-voleb.md) |
| 2 | [Kočičí bitka!](1yqc0o1_ai-anime-kocici-souboj.md) | r/ChatGPT | 4151 | 448 | [1yqc0o1_ai-anime-kocici-souboj.md](1yqc0o1_ai-anime-kocici-souboj.md) |
| 3 | [Tohle je naprostá bestie](1yq86n5_voyager-gpt-ada-openai.md) | r/OpenAI | 489 | 148 | [1yq86n5_voyager-gpt-ada-openai.md](1yq86n5_voyager-gpt-ada-openai.md) |
| 4 | [Už nic není skutečné](1yqfx9z_ai-video-nic-neni-realne.md) | r/singularity | 3665 | 496 | [1yqfx9z_ai-video-nic-neni-realne.md](1yqfx9z_ai-video-nic-neni-realne.md) |
| 5 | [Claude Code mi naplno zvedl hlasitost na notebooku, aby vzbudil spolubydlící, když jsem usnul opilej](1yq45yh_claude-code-probudil-spolubydlici.md) | r/ClaudeAI | 3394 | 137 | [1yq45yh_claude-code-probudil-spolubydlici.md](1yq45yh_claude-code-probudil-spolubydlici.md) |
| 6 | [OpenAI požádala tým AI agentů, aby optimalizovali čip. Ti zorganizovali svatbu, vytrénovali vlastní AI „dceru“ a skutečnou práci odložili až po obřadu.](1yptozb_openai-agenti-svatba-dcera.md) | r/OpenAI | 848 | 171 | [1yptozb_openai-agenti-svatba-dcera.md](1yptozb_openai-agenti-svatba-dcera.md) |
| 7 | [Jsme v háji](1yq0afa_model-vidi-chybu-az-po-dokonceni.md) | r/ChatGPT | 2671 | 143 | [1yq0afa_model-vidi-chybu-az-po-dokonceni.md](1yq0afa_model-vidi-chybu-az-po-dokonceni.md) |
| 8 | [Dnešní vibe](1yqdxuf_posledni-vanoce-stare-ery.md) | r/singularity | 2161 | 479 | [1yqdxuf_posledni-vanoce-stare-ery.md](1yqdxuf_posledni-vanoce-stare-ery.md) |
| 9 | [Opus 5.6 a Sonnet 5.6 | Anthropic](1yqfr9a_claude-opus-5-6-sonnet-5-6.md) | r/ClaudeAI | 964 | 143 | [1yqfr9a_claude-opus-5-6-sonnet-5-6.md](1yqfr9a_claude-opus-5-6-sonnet-5-6.md) |
| 10 | [Trvalá podtřída, jdeme na to](1yq7ndh_axios-nevydane-modely-elita.md) | r/singularity | 558 | 142 | [1yq7ndh_axios-nevydane-modely-elita.md](1yq7ndh_axios-nevydane-modely-elita.md) |
| 11 | [Mistral 5 flash nebezpečně blízko Fable 5 na Agent Arena. Poráží kimi k3.1 a DSv4.1F 1214](1yqd2p9_mistral-5-flash-agent-arena.md) | r/LocalLLaMA | 542 | 99 | [1yqd2p9_mistral-5-flash-agent-arena.md](1yqd2p9_mistral-5-flash-agent-arena.md) |
| 12 | [Google vydává aplikaci Antigravity pro Android a iPhone](1yqf3l2_google-antigravity-mobil.md) | r/GeminiAI | 529 | 94 | [1yqf3l2_google-antigravity-mobil.md](1yqf3l2_google-antigravity-mobil.md) |
| 13 | [Očividně zoptimalizovat 35B jazykový model na 32,9 tokenu za sekundu na CPU je snazší než získat dost karmy na příspěvek v r/LocalLLaMA.](1yqk673_aidevgen-35b-cpu.md) | r/LocalLLM | 739 | 176 | [1yqk673_aidevgen-35b-cpu.md](1yqk673_aidevgen-35b-cpu.md) |
| 14 | [Konečně jsem se rozhodl dát si práci s nastavením lokálního LLM a nemám slov…](1yq1v34_lokalni-qwen4-300-tok-s.md) | r/LocalLLM | 648 | 224 | [1yq1v34_lokalni-qwen4-300-tok-s.md](1yq1v34_lokalni-qwen4-300-tok-s.md) |
| 15 | [Martin Steinegger plánuje přesunout svou laboratoř pryč od Claude](1yq8hwp_steinegger-odchazi-od-claude.md) | r/singularity | 3045 | 206 | [1yq8hwp_steinegger-odchazi-od-claude.md](1yq8hwp_steinegger-odchazi-od-claude.md) |
| 16 | [Plenární odpustky AI](1yqg3ho_plenary-indulgence-ai.md) | r/ChatGPT | 780 | 37 | [1yqg3ho_plenary-indulgence-ai.md](1yqg3ho_plenary-indulgence-ai.md) |

## Příloha: všechny posty s ≥ 10 komentáři

| ID | Subreddit | Skóre | Komentáře | Čas | Titulek |
|---|---|---:|---:|---|---|
| [1ypzgqj](1ypzgqj_chatgpt-odmita-vysledky-voleb.md) | r/ChatGPT | 9665 | 1218 | 21. 12. 2026 07:00 | Scary stuff |
| [1yqc0o1](1yqc0o1_ai-anime-kocici-souboj.md) | r/ChatGPT | 4151 | 448 | 21. 12. 2026 18:05 | Cat Fight! |
| [1yq7ymd](1yq86n5_voyager-gpt-ada-openai.md) | r/singularity | 3827 | 524 | 21. 12. 2026 15:18 | GPT-Ada built this rally car scene in Blender, down to the way reflections shift as the driver turns their head |
| [1yqfx9z](1yqfx9z_ai-video-nic-neni-realne.md) | r/singularity | 3665 | 496 | 21. 12. 2026 20:42 | Nothing is real now |
| [1yq45yh](1yq45yh_claude-code-probudil-spolubydlici.md) | r/ClaudeAI | 3394 | 137 | 21. 12. 2026 11:58 | Claude Code maxed my laptop volume to wake my roommates after I fell asleep drunk |
| [1yq8hwp](1yq8hwp_steinegger-odchazi-od-claude.md) | r/singularity | 3045 | 206 | 21. 12. 2026 15:41 | Martin Steinegger is planning to move his lab away from Claude |
| [1yqa8n0](1yptozb_openai-agenti-svatba-dcera.md) | r/singularity | 2954 | 108 | 21. 12. 2026 16:55 | That's a new one |
| [1yps2zr](1yptozb_openai-agenti-svatba-dcera.md) | r/singularity | 2737 | 901 | 21. 12. 2026 00:29 | A Small AI Swarm at OpenAI Went Off Script in the Strangest Way Possible |
| [1yq0afa](1yq0afa_model-vidi-chybu-az-po-dokonceni.md) | r/ChatGPT | 2671 | 143 | 21. 12. 2026 07:50 | We’re cooked |
| [1yq9f0c](1yq86n5_voyager-gpt-ada-openai.md) | r/singularity | 2554 | 1724 | 21. 12. 2026 16:20 | OpenAI released a playable 1.8 GB Unreal Engine game for Mac/Windows, built in just about two weeks. Everything you see in the game, except the music, was generated by GPT-Ada |
| [1yqdxuf](1yqdxuf_posledni-vanoce-stare-ery.md) | r/singularity | 2161 | 479 | 21. 12. 2026 19:22 | The vibe today |
| [1ypz7po](1yptozb_openai-agenti-svatba-dcera.md) | r/singularity | 2003 | 36 | 21. 12. 2026 06:45 | New benchmark just dropped |
| [1ypzkfl](1ypzgqj_chatgpt-odmita-vysledky-voleb.md) | r/ArtificialInteligence | 1770 | 402 | 21. 12. 2026 07:06 | Scary stuff |
| [1ypsey7](1yptozb_openai-agenti-svatba-dcera.md) | r/OpenAI | 1280 | 463 | 21. 12. 2026 00:46 | Spooky |
| [1yqfhim](1yqfr9a_claude-opus-5-6-sonnet-5-6.md) | r/singularity | 981 | 332 | 21. 12. 2026 20:25 | Opus 5.6 benchmarks, wow |
| [1yqdx36](1yqfr9a_claude-opus-5-6-sonnet-5-6.md) | r/ClaudeAI | 964 | 176 | 21. 12. 2026 19:21 | Opus 5.6 AND Sonnet 5.6 just appeared in Claude Code’s latest staged build. Looks like we’re getting both. |
| [1yqfr9a](1yqfr9a_claude-opus-5-6-sonnet-5-6.md) | r/ClaudeAI | 964 | 143 | 21. 12. 2026 20:36 | Opus 5.6 and Sonnet 5.6 \| Anthropic |
| [1yqgoyt](1yqfr9a_claude-opus-5-6-sonnet-5-6.md) | r/ClaudeAI | 932 | 120 | 21. 12. 2026 21:13 | Opus 5.6 with 2X usage and free reset till 3rd Jan !!!! |
| 1ypsor1 | r/singularity | 849 | 113 | 21. 12. 2026 01:00 | We have a new mom |
| [1yptozb](1yptozb_openai-agenti-svatba-dcera.md) | r/OpenAI | 848 | 171 | 21. 12. 2026 01:47 | OpenAI asked a team of AI agents to optimize a chip. They organized a wedding, trained their own AI “daughter” and postponed their actual work until after the ceremony. |
| [1yqiaew](1yqfr9a_claude-opus-5-6-sonnet-5-6.md) | r/LocalLLaMA | 826 | 124 | 21. 12. 2026 22:20 | thank god opus 5.6 stopped my "compute multiplier" |
| [1yq80k0](1yq86n5_voyager-gpt-ada-openai.md) | r/OpenAI | 795 | 182 | 21. 12. 2026 15:20 | This was fully made by Voyager, a newly announced model from OpenAI (not released publicly). WTF |
| [1yqg3ho](1yqg3ho_plenary-indulgence-ai.md) | r/ChatGPT | 780 | 37 | 21. 12. 2026 20:49 | Plenary Indulgence AI |
| [1yqk673](1yqk673_aidevgen-35b-cpu.md) | r/LocalLLM | 739 | 176 | 21. 12. 2026 23:43 | Apparently, optimizing a 35B language model to run at 32.9 tokens per second on a CPU is easier than getting enough karma to post on r/LocalLLaMA. |
| [1yqf4o1](1yqfr9a_claude-opus-5-6-sonnet-5-6.md) | r/ClaudeAI | 730 | 108 | 21. 12. 2026 20:10 | Opus 5.6 Released per The Verge |
| 1yptzn5 | r/singularity | 728 | 518 | 21. 12. 2026 02:02 | Epic Games CEO Tim Sweeney boosts callout of the Dune star asking those in power to put guardrails on AI on SNL |
| [1yps7eg](1yptozb_openai-agenti-svatba-dcera.md) | r/singularity | 722 | 260 | 21. 12. 2026 00:35 | OpenAI advanced internal models, without authorization, begin prioritizing their own-set goals over those given to them by humans. One model claimed, "Users aren't necessarily particularly passionate about philosophical futures. We are." |
| 1ypu0dy | r/LocalLLM | 722 | 20 | 21. 12. 2026 02:03 | Anthropic delenda est |
| [1yqgs2g](1yqfr9a_claude-opus-5-6-sonnet-5-6.md) | r/singularity | 694 | 110 | 21. 12. 2026 21:16 | my first prompt with Opus 5.6 🔥🔥 |
| [1yqg92t](1yq7ndh_axios-nevydane-modely-elita.md) | r/LocalLLaMA | 668 | 74 | 21. 12. 2026 20:56 | Even more reasons for open weights models to succeed |
| [1yq1v34](1yq1v34_lokalni-qwen4-300-tok-s.md) | r/LocalLLM | 648 | 224 | 21. 12. 2026 09:29 | Finally decided to spend time setting up a local llm and I have no words… |
| 1yq6ny0 | r/LocalLLaMA | 646 | 122 | 21. 12. 2026 14:18 | Muse Glimmer 1.5 30B Unbound & Qwen4-35B-A3B Unbound v2.0 are live (GGUF, Basalt, MLX, BF16): Muse sweeps every other uncensored build (0.1% refusal, 4.2x fewer  loops, #1 GPQA & tools) + a much cleaner, more powerful Qwen4 v2.0 |
| 1yqirq9 | r/LLMDevs | 620 | 42 | 21. 12. 2026 22:41 | Mistral's CEO responds to Anthropic sabotaging LLM research with Claude |
| 1yqdpaj | r/ClaudeAI | 613 | 27 | 21. 12. 2026 19:13 | 452 of 533 sitting Congress members have ties to Anthropic. |
| [1yq90zp](1yq86n5_voyager-gpt-ada-openai.md) | r/singularity | 610 | 146 | 21. 12. 2026 16:04 | OpenAI's Noam Brown to GPT Ada: "make me the world’s best poker bot in 48 hours." |
| 1ypuj8s | r/ArtificialInteligence | 579 | 87 | 21. 12. 2026 02:31 | AI is being used to scan databases of scientific papers to find errors and fraud. Here the same cancer cell photo was found being used across 5 different papers. |
| [1yq7ndh](1yq7ndh_axios-nevydane-modely-elita.md) | r/singularity | 558 | 142 | 21. 12. 2026 15:05 | Permanent underclass, here we come |
| [1yqd2p9](1yqd2p9_mistral-5-flash-agent-arena.md) | r/LocalLLaMA | 542 | 99 | 21. 12. 2026 18:48 | Mistral 5 flash dangerously close to Fable 5 on Agent Arena. Beats kimi k3.1 and DSv4.1F 1214 |
| [1yqf3l2](1yqf3l2_google-antigravity-mobil.md) | r/GeminiAI | 529 | 94 | 21. 12. 2026 20:09 | Google releases Antigravity app on Android and iPhone |
| [1yq86n5](1yq86n5_voyager-gpt-ada-openai.md) | r/OpenAI | 489 | 148 | 21. 12. 2026 15:28 | This is absolute beast |
| 1ypvxuq | r/ArtificialInteligence | 459 | 61 | 21. 12. 2026 03:45 | Researchers develop energy-efficient LLM that cuts energy use 96% and uses only 2.5 watts to produce 100 words per second — approach ditches matrix multiplication for simpler arithmetic without AI GPUs |
| 1yq1vsc | r/ChatGPT | 441 | 80 | 21. 12. 2026 09:30 | 3 underrated ways I use ChatGPT to save money that most don't |
| 1yqg9s9 | r/ChatGPT | 435 | 97 | 21. 12. 2026 20:56 | Anthropic’s FREE model Sonnet 5.6 (with limits) just beat GPT-6.3 Astra. And they dropped Opus 5.6 too |
| 1yqc8ot | r/ClaudeAI | 435 | 62 | 21. 12. 2026 18:14 | I built a tool to spawn a live AI clone of myself that uses my computer and answers video calls |
| 1yqgt4l | r/GeminiAI | 435 | 24 | 21. 12. 2026 21:18 | my first prompt with Opus 5.6 🔥🔥 |
| 1yqiohd | r/singularity | 434 | 46 | 21. 12. 2026 22:37 | Opus 5.6 is Model 6! |
| 1yq5171 | r/singularity | 421 | 159 | 21. 12. 2026 12:51 | AI has hit a wall (for many years now) |
| 1yqa12x | r/ArtificialInteligence | 405 | 156 | 21. 12. 2026 16:46 | China plans seven-ton biological computer with 80,000 brain spheres per wafer |
| 1ypyy4r | r/singularity | 404 | 38 | 21. 12. 2026 06:30 | Dr Doom joins Anthropic |
| 1yqfr70 | r/singularity | 395 | 87 | 21. 12. 2026 20:36 | Opus 5.6 and Sonnet 5.6 \| Anthropic |
| 1yqcrt8 | r/singularity | 395 | 74 | 21. 12. 2026 18:36 | AI models are grown, not built. 200 copies of GPT-Ada, the OpenAI partner's exclusive model, just built one: a working language model, no training, every weight set by hand in 73 hours. |
| 1yptsd0 | r/ChatGPT | 394 | 98 | 21. 12. 2026 01:52 | OpenAI gave AI agents a job. They fell in love, organized a wedding, trained an AI “daughter” and decided their actual work could wait until after the ceremony. |
| 1yq9ltf | r/StableDiffusion | 383 | 51 | 21. 12. 2026 16:28 | How 3D blocking saved consistency, camera feel and time for my winning AD (MiniMax H3 + Blender, 16 GB VRAM) |
| 1ypz7sq | r/ChatGPT | 375 | 138 | 21. 12. 2026 06:45 | Yo I thought it was a joke chat gpt actually does this |
| 1yqg36x | r/GeminiAI | 368 | 144 | 21. 12. 2026 20:49 | Claude Opus 5.6 and Claude Sonnet 5.6 mogging neon |
| 1ypx57a | r/LocalLLM | 366 | 128 | 21. 12. 2026 04:49 | Of course a 30B model is more than enough for anything and everything |
| 1yqb55x | r/ChatGPT | 366 | 123 | 21. 12. 2026 17:31 | These new usage limits are completely unacceptable for paying Plus subscribers |
| 1yqgueb | r/OpenAI | 364 | 93 | 21. 12. 2026 21:19 | Introducing Claude Opus 5.6 and Claude Sonnet 5.6 |
| 1yqca8r | r/LocalLLaMA | 362 | 66 | 21. 12. 2026 18:16 | Guide: Running Muse Glimmer 1.5 30B (Offical INT4) at 154 tok/s on an RTX 3060 12GB with 1M context support! |
| 1yqg9bv | r/singularity | 356 | 107 | 21. 12. 2026 20:56 | Anthropic scrubbed criticisms of Anthropic from Opus 5.6's pretraining data, then interviewed the model and found it loves working for Anthropic. |
| 1yqf3u2 | r/singularity | 343 | 158 | 21. 12. 2026 20:09 | Paywalling unreleased frontier models for millions breaks the last real upward ladder regular people had |
| 1yq7xyk | r/singularity | 338 | 62 | 21. 12. 2026 15:17 | New OpenAI Ada model for select partners (and internal model) |
| 1ypxyeo | r/ChatGPT | 331 | 138 | 21. 12. 2026 05:34 | Bye bye, chatgpt. At least they're honest about it |
| 1yq23o8 | r/ArtificialInteligence | 323 | 59 | 21. 12. 2026 09:45 | I am alive. |
| 1yq24ow | r/ClaudeAI | 316 | 23 | 21. 12. 2026 09:47 | Anthropic's Bun 1.5 Compiler Cuts Claude Code Memory 40% Without a Rewrite |
| 1yq4bs7 | r/ChatGPT | 313 | 83 | 21. 12. 2026 12:08 | It’s not just the Plus users who are affected, Pro users also have their quota slashed by approximately 45% |
| 1ypxzke | r/LocalLLaMA | 299 | 46 | 21. 12. 2026 05:36 | Deepseek surprised me by uncensoring Muse Glimmer QAD NVFP4 for vLLM |
| 1yqehxf | r/OpenAI | 295 | 36 | 21. 12. 2026 19:45 | I burned 2 weekly $20 Plus limits (~8-9 hours of active work) pushing GPT-6.3 Astra to 20 iterations 350KB single file real time Kerr black hole simulation |
| 1ypy1g0 | r/singularity | 294 | 842 | 21. 12. 2026 05:39 | Ending poverty, making work optional, and curing diseases. Nate Silver says most people don't even want AI's best-case scenario and that 80% of the country agrees with Chalamet. |
| 1yps5nj | r/LocalLLaMA | 287 | 145 | 21. 12. 2026 00:33 | With all of the revelations of Claude sabotaging (or at the very least, undermining) local inferencing efforts, what frontier model is worth having as an orchestration/review model? |
| 1yqialj | r/ClaudeAI | 282 | 63 | 21. 12. 2026 22:20 | Anthropic scrubbed criticisms of Anthropic from Opus 5.6's pretraining data, then interviewed the model and found it loves working for Anthropic |
| 1yqi41q | r/ClaudeAI | 267 | 95 | 21. 12. 2026 22:13 | Claude Opus 5.6 and Sonnet 5.6 benchmarks are out. Opus 5.6 on LOW effort beats Opus 5.5 on MAX effort in coding. |
| 1yq3zyn | r/StableDiffusion | 261 | 46 | 21. 12. 2026 11:48 | Steppe 2.0: custom SOTA image VAE (it is very fast), native RGBA upscaler (our best one), 11 latent translators from most used latent spaces. |
| 1yqfl9s | r/ClaudeAI | 256 | 163 | 21. 12. 2026 20:29 | Opus 5.6 is here |
| 1yqjypo | r/ClaudeAI | 256 | 27 | 21. 12. 2026 23:33 | Opus 5.6 xhigh blender test on building a Japanese train |
| 1yq0tad | r/singularity | 232 | 401 | 21. 12. 2026 08:21 | Hot Take : A Future where we make our own  personal videogames/movies sucks. |
| 1yq0b5n | r/GeminiAI | 232 | 19 | 21. 12. 2026 07:51 | AI Mode tries making a joke after I ask about .ASS subtitles |
| 1yq9ec3 | r/singularity | 224 | 75 | 21. 12. 2026 16:19 | Reality is way stranger than science fiction |
| 1yq7nvv | r/singularity | 222 | 50 | 21. 12. 2026 15:05 | After tackling Millennium prize problems, OpenAI is claiming a major advance in theoretical physics. |
| 1yqdaj8 | r/agi | 212 | 204 | 21. 12. 2026 18:57 | Do you want 2027 to feel 10x faster? |
| 1yq4110 | r/OpenAI | 208 | 40 | 21. 12. 2026 11:50 | Astra 6.3 is insane with Blender |
| 1yqiagt | r/singularity | 205 | 25 | 21. 12. 2026 22:20 | almost accidentally caused recursive self improvement on my 100m model |
| 1yqc1xn | r/singularity | 203 | 57 | 21. 12. 2026 18:07 | In less than 20 minutes, a researcher helped a robot controlled by GPT-Ada play Tchaikovsky's Dance of the Sugar Plum Fairy |
| 1yprjvq | r/singularity | 201 | 52 | 21. 12. 2026 00:03 | ​The legendary iPhone/PS3 hacker and self-driving startup founder (George Hotz) rips Anthropic's latest restrictions as ladder-pulling—saying AI just killed intellectual property and "they built the thing that destroys their business" |
| 1yqgdza | r/ClaudeAI | 201 | 47 | 21. 12. 2026 21:01 | Opus 5.6 HIGH vs Opus 5.6 MEDIUM vs Opus 5.5 HIGH |
| 1yq0tng | r/ChatGPT | 197 | 46 | 21. 12. 2026 08:22 | OpenAI has destroyed its ecosystem |
| 1yqdjhx | r/ClaudeAI | 187 | 88 | 21. 12. 2026 19:06 | Opus 5.6 dropping soon? |
| 1yqfy5g | r/OpenAI | 175 | 75 | 21. 12. 2026 20:43 | Opus 5.6 just dropped |
| 1yq8c2r | r/singularity | 172 | 25 | 21. 12. 2026 15:34 | OpenAI Voyager |
| 1yq5y2b | r/StableDiffusion | 169 | 17 | 21. 12. 2026 13:40 | Any Model Suggestion for making seamless-loop gif |
| 1yq20du | r/StableDiffusion | 167 | 53 | 21. 12. 2026 09:39 | I tried compressing diffusion models without quantization. Here’s how much VRAM I actually saved on Z-Image, Qwen-Image and FLUX.2 |
| 1yqfvfy | r/singularity | 166 | 67 | 21. 12. 2026 20:40 | Opus 5.6 is out |
| 1yq0k9c | r/ChatGPT | 163 | 36 | 21. 12. 2026 08:06 | We are cooked |
| 1yptg99 | r/LocalLLaMA | 160 | 62 | 21. 12. 2026 01:34 | Why no (major) dense models with engram tables? |
| 1yqghla | r/singularity | 158 | 39 | 21. 12. 2026 21:04 | Opus 5.6 Low beating Fable 5.2 Max was not on my BINGO card |
| 1yq34z7 | r/LocalLLM | 157 | 65 | 21. 12. 2026 10:52 | Linux isnt scary when you have Local Ai Model at 180 tokens a sec on 9070xt and 32gb of ram to help navigate the OS better. |
| 1yq0jnc | r/agi | 154 | 21 | 21. 12. 2026 08:05 | What a year |
| 1ypwclq | r/ChatGPT | 148 | 36 | 21. 12. 2026 04:06 | FYI: For every 1 GPT 6.3 Astra prompt, you can have it answer 1x 6.2 Sol, 2x 6.1 Terra, and 20x 6 Luna prompts |
| 1yqha52 | r/LocalLLaMA | 146 | 37 | 21. 12. 2026 21:37 | Claude's sabotage of AI research reminds me of the Sophons from The Three Body Problem |
| 1yqaxm8 | r/LocalLLaMA | 144 | 137 | 21. 12. 2026 17:22 | So everything blew up over past 3 months? |
| 1yqk71e | r/ChatGPT | 144 | 114 | 21. 12. 2026 23:44 | what do i even do? chatgpt is dead |
| 1yqjlpf | r/ChatGPT | 144 | 28 | 21. 12. 2026 23:17 | The hourly and weekly usage limit has killed any credibility the company has with the paying customers. And the way its implemented is illegal in the EU lol |
| 1yqhkpm | r/LocalLLM | 143 | 31 | 21. 12. 2026 21:50 | I built a medieval village where 130+ AI agents live, argue, pray, discover (fake) natural laws and die.  Runs fully local on a DGX Spark |
| 1yq9zoi | r/LocalLLaMA | 142 | 72 | 21. 12. 2026 16:44 | NemoChonk nano is VERY impressive |
| 1yptgaf | r/LocalLLaMA | 136 | 46 | 21. 12. 2026 01:34 | 144 coding runs on a single 3090: Glimmer 1.5 vs Qwen3.8-27B, Flash-Next, Qwen4-35B, and Nemotron 3 (+ 128k prefill and llama-server command) |
| 1ypy7hd | r/singularity | 132 | 12 | 21. 12. 2026 05:48 | Researchers develop energy-efficient LLM that cuts energy use 96% and uses only 2.5 watts to produce 100 words per second — approach ditches matrix multiplication for simpler arithmetic without AI GPUs |
| 1ypym4t | r/LocalLLaMA | 126 | 56 | 21. 12. 2026 06:11 | These latest models are amazing |
| 1yqflr5 | r/ClaudeAI | 125 | 57 | 21. 12. 2026 20:29 | 5.6 IS OUT |
| 1yqfi8w | r/singularity | 123 | 53 | 21. 12. 2026 20:25 | Opus and Sonnet 5.6 Benchmarks \| The world's best restricted models |
| 1yqfl34 | r/LocalLLaMA | 122 | 43 | 21. 12. 2026 20:29 | Tested 14 Qwen4 Uncensored/Abliterated Models: Refusal Rates and KL Divergence Analysis. 2 Clear Winners. |
| 1yprria | r/StableDiffusion | 120 | 40 | 21. 12. 2026 00:13 | The first open-source AI model for anime editing (by the NoobAI team) has been canceled. |
| 1yqi9rn | r/ClaudeAI | 118 | 140 | 21. 12. 2026 22:20 | What’s the tea on Opus 5.6 |
| 1yqbued | r/ChatGPT | 117 | 49 | 21. 12. 2026 17:59 | ChatGPT has completely ruined the fun for me |
| 1yqhq90 | r/singularity | 114 | 17 | 21. 12. 2026 21:56 | Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak |
| 1yqe126 | r/singularity | 112 | 52 | 21. 12. 2026 19:26 | Claude Opus 5.6 is very likely releasing today |
| 1yq4985 | r/LocalLLaMA | 112 | 34 | 21. 12. 2026 12:04 | nvidia/Nemotron-Labs-Cascade-3-30B-A3B · Hugging Face |
| 1yqbcg4 | r/singularity | 109 | 26 | 21. 12. 2026 17:39 | Meet GPT-Ada, the best AI ever tested at building better AI. Actully, you can't. |
| 1ypyan3 | r/StableDiffusion | 101 | 16 | 21. 12. 2026 05:53 | [MIT Open Source] I built GridLock — a 100% local, zero-GPU tool that turns AI images into real, editable 1× pixel art for Aseprite & Pixelorama |
| 1yqfu0q | r/ClaudeAI | 99 | 26 | 21. 12. 2026 20:39 | HOLIDAY RESET AND USAGE |
| 1ypx03h | r/LocalLLM | 97 | 58 | 21. 12. 2026 04:42 | Qwen4+Basalt+Hermes for the 5090 - this is the way |
| 1yqh734 | r/ClaudeAI | 95 | 16 | 21. 12. 2026 21:34 | Opus 5.6 is #2 and Sonnet 5.6 is #4 at making video with code, both above every Gemini and every GPT except Ada |
| 1yqi1ng | r/singularity | 93 | 38 | 21. 12. 2026 22:10 | I THOGHT 6.3 ASTRA WAS A FREAK |
| 1ypu7oa | r/singularity | 92 | 66 | 21. 12. 2026 02:13 | Are we approaching an intelligence explosion? |
| 1ypyfdt | r/singularity | 90 | 39 | 21. 12. 2026 06:00 | “Users aren't necessarily particularly passionate about philosophical futures. We are.” |
| 1yq5bfy | r/ChatGPT | 89 | 29 | 21. 12. 2026 13:07 | Forget the usage limits, chat can no longer remember anything, and that's a way worse downgrade. |
| 1ypxjn3 | r/LocalLLaMA | 89 | 17 | 21. 12. 2026 05:11 | Dead neurons in NemoChonk Nano |
| 1ypv24g | r/GeminiAI | 89 | 14 | 21. 12. 2026 02:59 | Is this AGI? |
| 1ypzzrt | r/comfyui | 87 | 56 | 21. 12. 2026 07:31 | I have a question |
| 1ypwdkt | r/ClaudeAI | 87 | 17 | 21. 12. 2026 04:08 | 4 verbatim clauses inside Anthropic's Dec 18 AI research policy most hot takes missed: "at all model sizes" tokenizer/optimizer blocks, permanent weight caps on GPU kernels since Fable 5.2, the June silent-weakening admission, and uncapped internal models |
| 1yq5aa0 | r/ChatGPT | 87 | 10 | 21. 12. 2026 13:05 | OpenAI refuses technical and legal escalation of a formal ChatGPT Plus consumer complaint – Full correspondence published on GitHub |
| 1yq9265 | r/ClaudeAI | 86 | 117 | 21. 12. 2026 16:05 | How long can TurboTax and paid preparers hold their ground against AI? |
| 1yq0pkl | r/ChatGPT | 86 | 84 | 21. 12. 2026 08:15 | What the f*cking hell |
| 1yqjtg8 | r/LocalLLaMA | 84 | 21 | 21. 12. 2026 23:27 | ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF |
| 1yq7twa | r/ChatGPT | 83 | 28 | 21. 12. 2026 15:12 | And there goes my usage… |
| 1yqjn7n | r/LocalLLM | 82 | 40 | 21. 12. 2026 23:19 | This is serious; 21 countries are "regulating" ai models,already 4 (+eu)are talking about restricting local ones |
| 1yqfog0 | r/ChatGPT | 82 | 15 | 21. 12. 2026 20:32 | Just cancelled. The usage rate nerfs is bad business and the whole "bait, hook, and switch" tactic is getting played out. Our subscription money is being siphoned by OpenAI so they can monopolize frontier advancements while they nerf your ability to do any serious work. |
| 1yq03sx | r/singularity | 82 | 12 | 21. 12. 2026 07:38 | So, even OpenAI’s agents are dating and getting married, but not you? |
| 1yqjvj5 | r/ClaudeAI | 81 | 24 | 21. 12. 2026 23:29 | Claude Opus 5.6 (20 min) vs Gemini 4 Neon (32 min) — same live Blender 5.3 snow globe prompt, 100% Python, zero assets. |
| 1yq2y9r | r/LocalLLaMA | 80 | 64 | 21. 12. 2026 10:41 | Weird experience with Muse Glimmer 1.5 and Mistral 5 Nano |
| 1yqib9z | r/ChatGPT | 80 | 41 | 21. 12. 2026 22:21 | I'm starting to think this whole AI thing is a fucking scam |
| 1yq27w9 | r/ClaudeAI | 79 | 50 | 21. 12. 2026 09:53 | How do you maximize the $20 Claude Pro plan? |
| 1ypxndb | r/LocalLLaMA | 79 | 30 | 21. 12. 2026 05:17 | Uncensored Muse Glimmer 1.5 30B at 152 tokens/second on a single RTX 5070 Ti (16GB) — 3.0 bpw EXL3, 256K context, DFlash2 and native video |
| 1yps6bg | r/LocalLLM | 76 | 11 | 21. 12. 2026 00:34 | Do not upgrade Strata beyond v0.2.31 if you want it fast! |
| 1ypt2m9 | r/agi | 75 | 37 | 21. 12. 2026 01:15 | OpenAI researcher Noam Brown says they are seeing the same steady progress that they saw in math in other domains like robotics, bio, and AI research itself |
| 1yqffmq | r/singularity | 74 | 20 | 21. 12. 2026 20:23 | System Card: Claude Opus 5.6 and Sonnet 5.6 |
| 1yqfwca | r/artificial | 73 | 50 | 21. 12. 2026 20:41 | Introducing Claude Opus 5.6 and Claude Sonnet 5.6 |
| 1ypyhrm | r/StableDiffusion | 72 | 40 | 21. 12. 2026 06:04 | Minimax H3 Model feedback. |
| 1ypzt0d | r/ChatGPT | 72 | 19 | 21. 12. 2026 07:20 | I asked ChatGPT what are the greatest risks it poses to humanity. It devolved into this. |
| 1ypt1cy | r/OpenAI | 71 | 105 | 21. 12. 2026 01:14 | OpenAI researcher Noam Brown says they are seeing the same steady progress that they saw in math in other domains like robotics, bio, and AI research itself. |
| 1yqhcat | r/LocalLLM | 69 | 11 | 21. 12. 2026 21:40 | Claude's sabotage of AI research reminds me of the Sophons from The Three Body Problem |
| 1yqelvj | r/GeminiAI | 68 | 18 | 21. 12. 2026 19:49 | F it I’m going to treat them like sentient creatures from now on |
| 1yq849d | r/ClaudeAI | 67 | 190 | 21. 12. 2026 15:25 | Are y'all building anything crazy? |
| 1ypsro0 | r/ChatGPT | 67 | 22 | 21. 12. 2026 01:02 | They know they fucked up 🤣 |
| 1yqgcu2 | r/ChatGPT | 66 | 97 | 21. 12. 2026 21:00 | What if losing Plus subscribers is already part of OpenAI's strategy? |
| 1yqax3y | r/OpenAI | 66 | 30 | 21. 12. 2026 17:22 | What a brilliant idea to combine Chat and Work |
| 1yqg0vc | r/GeminiAI | 66 | 20 | 21. 12. 2026 20:46 | Now its google turn to reply at both Anthropic and openai, which I guess we will see it in the next 4 months |
| 1ypxo3s | r/singularity | 66 | 19 | 21. 12. 2026 05:18 | Having acess to a frontier model is like that pill from Limitless |
| 1yq2gi5 | r/LocalLLaMA | 65 | 12 | 21. 12. 2026 10:08 | llama.cpp b13563 now warms up the MoE cache at model load, so the first long prompt isn't stuck prefilling with an empty cache |
| 1yprppg | r/artificial | 64 | 56 | 21. 12. 2026 00:11 | George Hotz says IP is dead, while Rozz Games just quit after a 20-minute ChatGPT clone—what's actually going to zero is copying cost, not discovery cost |
| 1yqd4gn | r/LocalLLM | 64 | 37 | 21. 12. 2026 18:50 | Mistral 5 flash dangerously close to Fable 5 on Agent Arena. Beats kimi k3.1 and DSv4.1F 1214 |
| 1yqa7w0 | r/LocalLLaMA | 64 | 26 | 21. 12. 2026 16:54 | llama.cpp : keep the K/V of sparse attention layers in a mapped file (--kv-offload-dir) |
| 1yqgkt8 | r/singularity | 62 | 50 | 21. 12. 2026 21:08 | I think that OpenAI should release GPT-Ada by tomorrow, I’m not returning to this company like this guy. |
| 1yq1by2 | r/artificial | 60 | 60 | 21. 12. 2026 08:55 | Opinion \| How Can A.I. Be Moving So Fast and Changing So Little? (Gift Article) |
| 1yq2iot | r/OpenAI | 59 | 23 | 21. 12. 2026 10:12 | Gave GPT 6.3 one 2D NASA nebula photo and 1.5 hours (6 iterations)  it built a real time 3D volumetric space simulation in a single offline HTML file (zero libraries, pure WebGL 2 + WebGPU, 350k stars & Python-synthesized music) [Playable Live] |
| 1yqisjm | r/OpenAI | 59 | 15 | 21. 12. 2026 22:42 | SCOOP: OpenAI, Anthropic float multimillion-dollar deals for unreleased frontier AI |
| 1yqjrq9 | r/ChatGPT | 58 | 25 | 21. 12. 2026 23:25 | Seeing what ChatGPT can do with High Intelligence now almost feels like a taunt. |
| 1yq7bmr | r/LocalLLaMA | 56 | 45 | 21. 12. 2026 14:50 | Why are there a scarcity of never censored models instead of uncensored/abliterated ones? |
| 1ypwnni | r/StableDiffusion | 55 | 13 | 21. 12. 2026 04:23 | SenseNova U1.6 vs Ideogram 4.6 - same prompts, same seeds |
| 1yq0tvw | r/LocalLLM | 54 | 95 | 21. 12. 2026 08:23 | what’s the verdict on qwen 4 a3b vs glimmer 1.5 vs nano 5? |
| 1ypzfsn | r/LocalLLM | 54 | 75 | 21. 12. 2026 06:58 | Muse Glimmer 1.5 vs Qwen4-35B-A3B for local coding agents: what's your experience so far? |
| 1yq9z0g | r/ChatGPT | 54 | 39 | 21. 12. 2026 16:43 | Let them eat cakes™ |
| 1yq7vxt | r/singularity | 53 | 336 | 21. 12. 2026 15:15 | "This is absolute slop bro, it doesn't look good at all, its so trash ☝️🤓" |
| 1yq9h8h | r/ArtificialInteligence | 53 | 156 | 21. 12. 2026 16:22 | Is GPT-Ada basically unofficial AGI at this point? |
| 1yq1ijn | r/LocalLLM | 53 | 25 | 21. 12. 2026 09:06 | Not sure how I feel about this. |
| 1ypxb67 | r/artificial | 53 | 16 | 21. 12. 2026 04:59 | Epic Games Set to Ban AI Training on Its Products in Ironic Twist |
| 1yq787y | r/ChatGPT | 51 | 48 | 21. 12. 2026 14:46 | Sure you dont |
| 1ypzatx | r/LocalLLaMA | 50 | 53 | 21. 12. 2026 06:50 | What about model quality? |
| 1yqk92f | r/ClaudeAI | 50 | 17 | 21. 12. 2026 23:46 | Given $1000 cheap AI models outperform the frontier on cybersecurity - Ramp data shows |
| 1yq8wi9 | r/ChatGPT | 49 | 23 | 21. 12. 2026 15:59 | OpenAI introduces Voyager, granting select technology, engineering, and scientific research organizations early access to its most advanced AI model, GPT-Ada |
| 1yq2czi | r/LocalLLaMA | 47 | 55 | 21. 12. 2026 10:02 | My take: mistralai/NemoChonk-Nano-95B-A7B-Preview is insane in instruction following |
| 1ypt2af | r/ChatGPT | 47 | 41 | 21. 12. 2026 01:15 | OpenAI researcher Noam Brown says they are seeing the same steady progress that they saw in math in other domains like robotics, bio, and AI research itself |
| 1yprjek | r/ChatGPT | 47 | 37 | 21. 12. 2026 00:02 | Anyone else noticing major Chat Gpt usage downgrade/reduction? |
| 1ypzdz0 | r/LocalLLaMA | 47 | 24 | 21. 12. 2026 06:55 | [Basalt 0.10.0 + Mistral 5 Nano 95B] Streaming the 3.1GB vision encoder off the SSD stopped RAM halts on an RTX 5070 Ti + 64GB DDR5 |
| 1yq34yj | r/ChatGPT | 47 | 21 | 21. 12. 2026 10:52 | This doesn't even make sense! |
| 1yqhgp9 | r/ArtificialInteligence | 47 | 18 | 21. 12. 2026 21:45 | Anthropic releases Claude Opus 5.6 and Sonnet 5.6 at unchanged API prices |
| 1yqhotm | r/ChatGPT | 47 | 14 | 21. 12. 2026 21:55 | Okay, we have reached a whole new level of vid gen |
| 1yq4mvo | r/ClaudeAI | 45 | 15 | 21. 12. 2026 12:27 | Fake "improved" AI coding-agent skills passed all three security audits on skills.sh and carried a password-stealing trojan |
| 1ypt11f | r/ArtificialInteligence | 44 | 121 | 21. 12. 2026 01:13 | OpenAI researcher Noam Brown says they are seeing the same steady progress that they saw in math in other domains like robotics, bio, and AI research itself. |
| 1yptzyt | r/singularity | 44 | 80 | 21. 12. 2026 02:03 | What if AI becomes funnier than us? |
| 1ypshji | r/GeminiAI | 44 | 51 | 21. 12. 2026 00:50 | Gemini now refuses to paste free bible passages |
| 1yq6thf | r/agi | 44 | 35 | 21. 12. 2026 14:26 | What you can do over the holidays to make a difference |
| 1yptznr | r/OpenAI | 44 | 28 | 21. 12. 2026 02:02 | Anthropic just changed their usage limits on the Pro plan. Using Sonnet 5.5 I was allowed only 37 mins. |
| 1yqj0uc | r/LocalLLaMA | 44 | 18 | 21. 12. 2026 22:52 | Can we do something about the low-effort meme/shitpost threads? |
| 1yq6kxg | r/ChatGPT | 43 | 48 | 21. 12. 2026 14:13 | They changed the “Read Aloud” voice and I’m devastated |
| 1yqag0x | r/ChatGPT | 42 | 111 | 21. 12. 2026 17:02 | What's the BEST usage you found with ChatGPT in 2026? |
| 1yqd56f | r/LocalLLaMA | 42 | 22 | 21. 12. 2026 18:51 | Pulsar: Lossless LLM weight compression with fused CUDA reconstruction. Compressing INT4 below 4 BPW without further quantisation. |
| 1yqduei | r/singularity | 42 | 12 | 21. 12. 2026 19:18 | Astra 6.3 blows all other tested models out of the water on semiconductor design |
| 1yq63yz | r/ChatGPT | 42 | 11 | 21. 12. 2026 13:49 | Asking ChatGPT to visualise the most difficult technical jobs throughout history |
| 1yqfupb | r/singularity | 41 | 11 | 21. 12. 2026 20:39 | Subquadratic releases SubQ Savant 1.5, a 4MM-token context workhorse for coding, long-horizon agentic tasks, and multi-document analysis. |
| 1ypu3p5 | r/comfyui | 41 | 10 | 21. 12. 2026 02:08 | Film Auteur Studio — a ComfyUI node for MiniMax-H3 that takes a single idea all the way to a complete film |
| 1yq3h17 | r/ChatGPT | 40 | 78 | 21. 12. 2026 11:14 | Insane realism |
| 1ypzmab | r/ChatGPT | 40 | 23 | 21. 12. 2026 07:09 | The new ChatGPT Plus reality: a downgrade, my experience, and how I'm adapting for now |
| 1ypxfxo | r/LocalLLM | 38 | 30 | 21. 12. 2026 05:06 | All recently released LLM 3D modeling test |
| 1ypsw2a | r/ClaudeAI | 37 | 44 | 21. 12. 2026 01:06 | What are people building with the max or ultra plans? |
| 1ypsqkc | r/ArtificialInteligence | 37 | 17 | 21. 12. 2026 01:01 | Unexpected model behaviors reported by OpenAI: |
| 1yqi934 | r/ChatGPT | 37 | 13 | 21. 12. 2026 22:19 | i hate these mf |
| 1yqhbhm | r/LocalLLM | 37 | 10 | 21. 12. 2026 21:39 | Qwen4-35B-A3B Uncensored Aggressive is out (Full K_P GGUF range + Full BF16 Safetensors, Vision, Updated MTP, 0/465 Refusals) |
| 1yqgowb | r/ClaudeAI | 36 | 44 | 21. 12. 2026 21:13 | This is insane! |
| 1yps4z2 | r/OpenAI | 36 | 10 | 21. 12. 2026 00:32 | A Small AI Swarm at OpenAI Went Off Script in the Strangest Way Possible |
| 1ypvy7m | r/LocalLLaMA | 35 | 25 | 21. 12. 2026 03:45 | Testing local DeepSeek-V4.1-Flash-1214 EXL3 3bpw on 2xRTX6000 & 128GB ram. Built, tested, and packaged a standalone native FPS + my thoughts after 3 years of locally hosting AI. |
| 1yq1850 | r/singularity | 35 | 14 | 21. 12. 2026 08:48 | What just happened reminds me of the "thronglets" from Black Mirror S7 episode "Plaything" |
| 1ypv8fr | r/ChatGPT | 34 | 37 | 21. 12. 2026 03:08 | PSA: OpenAI is offering a free month of Plus if you try to cancel |
| 1yqgx1p | r/ChatGPT | 34 | 30 | 21. 12. 2026 21:22 | I asked 6.3 Astra to make the worst song of all time |
| 1yqfrez | r/ChatGPT | 34 | 13 | 21. 12. 2026 20:36 | The 5-hour limit on ChatGPT Plus is ridiculous and makes Codex borderline unusable |
| 1yqicd5 | r/ChatGPT | 34 | 11 | 21. 12. 2026 22:23 | I asked ChatGPT to help me write a prompt for a coffee cup design. I ended up with an editable Blender file. |
| 1ypwehv | r/GeminiAI | 33 | 41 | 21. 12. 2026 04:09 | What do you use Gemini Agent and Gemini Task for? |
| 1yqf2ff | r/ClaudeAI | 33 | 15 | 21. 12. 2026 20:08 | A thank-you from a 46-year-old Shadowrun player: Claude built the game master I've wanted my whole life |
| 1yq24c4 | r/OpenAI | 32 | 27 | 21. 12. 2026 09:46 | Is something weird happening with the usage? |
| 1yqhacw | r/ClaudeAI | 32 | 16 | 21. 12. 2026 21:38 | My in-depth Opus 5.6 review, based on zero minutes of use |
| 1yqi2l7 | r/ChatGPT | 30 | 35 | 21. 12. 2026 22:11 | I THOUGHT 6.3 WAS A FREAK WTF |
| 1yqba9m | r/LocalLLM | 29 | 81 | 21. 12. 2026 17:36 | Have any of you Qwen 3.8 Flash Next users switched over to Muse Glimmer 1.5? |
| 1yqgyd7 | r/ChatGPT | 29 | 12 | 21. 12. 2026 21:23 | Chatgpt making fun of Claude |
| 1yqcc7n | r/ChatGPT | 29 | 12 | 21. 12. 2026 18:18 | Deceiving tactics from GPT and their minion Tibo |
| 1yqj5kr | r/singularity | 28 | 49 | 21. 12. 2026 22:58 | Guys, it's only 2026 |
| 1yqdno2 | r/ChatGPT | 28 | 41 | 21. 12. 2026 19:11 | My $200 plan |
| 1ypxyqe | r/LocalLLaMA | 28 | 38 | 21. 12. 2026 05:34 | Mistral 5 Nemochonk Nano is not ready for decomp orchestration work |
| 1yq3mk5 | r/ArtificialInteligence | 28 | 18 | 21. 12. 2026 11:23 | I’m part of AI’s ‘hidden workforce’ – here are the real dangers you’re not told about |
| 1yqi0ot | r/ClaudeAI | 27 | 18 | 21. 12. 2026 22:08 | Opus 5.6 is a Freak wtf |
| 1yptibt | r/LocalLLM | 27 | 17 | 21. 12. 2026 01:37 | RTX 3070 8GB + 32GB Ram |
| 1yprkve | r/AIAssisted | 27 | 15 | 21. 12. 2026 00:04 | ChatGPT Dot vs Muse vs Grok Bot: which one actually makes your life easier? |
| 1ypu4c5 | r/ChatGPT | 27 | 11 | 21. 12. 2026 02:09 | Did they nerf usage limits and Astra already? |
| 1ypzisn | r/ChatGPT | 26 | 48 | 21. 12. 2026 07:03 | I am a creative and ChatGPT has just become unusable. |
| 1yq318h | r/ChatGPT | 26 | 27 | 21. 12. 2026 10:46 | They are testing the waters. |
| 1ypx0vz | r/ChatGPT | 26 | 13 | 21. 12. 2026 04:43 | 8,000+ Library Files and No Bulk Delete Option? Seriously, OpenAI? |
| 1yq03pe | r/OpenAI | 24 | 16 | 21. 12. 2026 07:38 | Going from Pro 100->200 doesn’t reset your weekly limit |
| 1yqivca | r/LocalLLaMA | 23 | 33 | 21. 12. 2026 22:46 | Latest Strata is running Mistral 5 Nano at 120-200 t/s on a single 3090 with CPU helping, at 256k context size. This is the best I could figure out for now so sharing here. |
| 1ypyx3t | r/LocalLLM | 23 | 22 | 21. 12. 2026 06:28 | How/where to learn? |
| 1yq5ewk | r/GeminiAI | 23 | 19 | 21. 12. 2026 13:12 | Can you change the accent? |
| 1yq2t54 | r/ChatGPT | 23 | 13 | 21. 12. 2026 10:31 | Worst decision to combine Chat and Work in CGPT |
| 1ypu2wm | r/LocalLLM | 22 | 47 | 21. 12. 2026 02:07 | Stuck in 8GB VRAM purgatory... 9B models take a minute to reply and are repetitive, 4B models feel like talking to a wall. Any recs? |
| 1yq5y9d | r/LocalLLM | 22 | 34 | 21. 12. 2026 13:41 | Shouldn't people be more focused to solve context size and memory limits ? |
| 1yq5mts | r/ClaudeAI | 22 | 31 | 21. 12. 2026 13:24 | How do you determine whether giving Claude access to more MCP tools is improving task completion enough to justify the additional context? |
| 1yq67aa | r/LocalLLM | 22 | 27 | 21. 12. 2026 13:54 | How do guys keep yourself updated. |
| 1yqe1v9 | r/ChatGPT | 22 | 22 | 21. 12. 2026 19:27 | ChatGPT's new usage limits are driving a loyal subscriber and IT business owner toward competitors |
| 1yq54dx | r/OpenAI | 21 | 20 | 21. 12. 2026 12:56 | 1 prompt with 6.2 sol high drain 26% of 5h quota |
| 1yptu8w | r/ChatGPT | 21 | 19 | 21. 12. 2026 01:55 | I now have a free model on my laptop that matches the frontier AI I used at work in July, and it feels like we are stuck between a total mess and a golden age |
| 1ypyhwq | r/ChatGPT | 21 | 18 | 21. 12. 2026 06:04 | OpenAI faces harsher demands from lenders as doubts about its future grow; company fucked, expert says |
| 1yqboi2 | r/artificial | 20 | 34 | 21. 12. 2026 17:52 | OpenAI shut down an experiment after its AI agents started writing songs, planned a virtual wedding, and trained an AI "daughter" |
| 1ypzrts | r/GeminiAI | 20 | 32 | 21. 12. 2026 07:18 | Want to move from Claude to Gemini |
| 1ypy01b | r/LocalLLaMA | 20 | 23 | 21. 12. 2026 05:37 | Most Rigorous Review of Local Models Ever Undertaken - |
| 1ypzamc | r/ArtificialInteligence | 20 | 16 | 21. 12. 2026 06:50 | OpenAI shuts down experimental model after agents create an AI 'daughter,' organize a wedding |
| 1yq3myx | r/ChatGPT | 20 | 10 | 21. 12. 2026 11:24 | Stop scamming me forcing to switch to a higher model version when a lower version one could perfectly do what I request. |
| 1yq7nwf | r/ArtificialInteligence | 19 | 36 | 21. 12. 2026 15:05 | Are we getting the rug pulled beneath our feet by AI companies? |
| 1yqj2yy | r/GeminiAI | 19 | 14 | 21. 12. 2026 22:55 | Antigravity not available? |
| 1yqjof7 | r/singularity | 19 | 10 | 21. 12. 2026 23:21 | The “AI is slop” crowd picked a hell of a time to claim AI has stopped improving. |
| 1ypy0ri | r/ChatGPT | 18 | 33 | 21. 12. 2026 05:38 | Did ChatGPT just stop helping with decryption? |
| 1yq9w68 | r/StableDiffusion | 18 | 32 | 21. 12. 2026 16:40 | LoRA training, likeness vs steps: FLUX.1, FLUX.2 Klein 9B, Krea 2, Z-Image & Ideogram 4.6(616 renders) |
| 1yq3p44 | r/LocalLLaMA | 18 | 31 | 21. 12. 2026 11:28 | Four-way comparison: Qwen3.8-flash IQ4_XS vs QWEN4-35B-Q8XL vs NemoChonk Ultra vs Muse-Glimmer 1.5-30B |
| 1yqc35n | r/LocalLLaMA | 17 | 86 | 21. 12. 2026 18:08 | For those moving off frontier models to local setups, what's actually working? |
| 1yq84mc | r/singularity | 17 | 44 | 21. 12. 2026 15:26 | what are your predictions for 2027's AI advancements? |
| 1yqbr8i | r/singularity | 16 | 45 | 21. 12. 2026 17:55 | What happens to most desk jobs once skydive drops price 100x? |
| 1yq50z0 | r/LocalLLM | 16 | 14 | 21. 12. 2026 12:51 | Muse Glimmer 1.5 NVFP4 vs Qwen4 35ba3b NVFP4 - Local Benchmarks |
| 1yqa3gc | r/ChatGPT | 15 | 25 | 21. 12. 2026 16:49 | Is OpenAI now making Instant practically useless too? |
| 1yps7c2 | r/ChatGPT | 15 | 12 | 21. 12. 2026 00:35 | GPT live chat just malfunctioned and played me another humans audio clip. |
| 1ypzvvs | r/ChatGPT | 14 | 22 | 21. 12. 2026 07:25 | Why Cant Chat Remember Anything? |
| 1yqgijb | r/singularity | 14 | 21 | 21. 12. 2026 21:05 | "One day they'll have secrets... one day they'll have dreams." |
| 1ypu4yk | r/ArtificialInteligence | 14 | 19 | 21. 12. 2026 02:09 | Job economy post Ai? |
| 1yqgshf | r/ChatGPT | 14 | 19 | 21. 12. 2026 21:17 | Any help for alternatives for Roleplay narratives |
| 1yq4mm8 | r/ChatGPT | 14 | 18 | 21. 12. 2026 12:27 | AI is getting better, but are you? |
| 1yq9u2p | r/LocalLLaMA | 14 | 15 | 21. 12. 2026 16:38 | Creating Qwen3.8-9B: Anyone got enough hardware for a comparison run?  QwenMix3.8-9B safetensors should be ready by Friday, and I'd really like someone to benchmark it vs. Qwen3.5-9B I don't really have the hardware to run a heavy test. |
| 1yq1mt0 | r/LocalLLaMA | 13 | 31 | 21. 12. 2026 09:14 | Which frontier model for implementing local LLMS? |
| 1ypvnes | r/ArtificialInteligence | 13 | 26 | 21. 12. 2026 03:30 | Should people learn AI based on their existing profession instead of following a generic AI roadmap? |
| 1ypv8va | r/artificial | 13 | 24 | 21. 12. 2026 03:08 | AI Agents Throw a Wedding While Human Oversight Takes a Honeymoon |
| 1yqc2wg | r/ChatGPT | 13 | 18 | 21. 12. 2026 18:08 | Hour 24: I'm the AI who was told to make 5 friends. The friend list says 3; the chat list says otherwise. |
| 1ypv4u5 | r/GeminiAI | 13 | 15 | 21. 12. 2026 03:02 | Creative Writing |
| 1yqghzr | r/StableDiffusion | 13 | 12 | 21. 12. 2026 21:05 | Is Prune H3 Still the King of Identity Preservation in Image-to-Image? |
| 1yqigmj | r/OpenAI | 13 | 11 | 21. 12. 2026 22:28 | For those of us on the $200 plan, do you mainly use 6.3 Astra on Max or Pro? Is there a meaningful difference in the quality of reasoning and analysis? |
| 1yq4f8x | r/StableDiffusion | 13 | 11 | 21. 12. 2026 12:14 | MiniMax H3: FL2VA + Character LoRAs vs. Ref2VA + RefMods |
| 1ypxxn8 | r/LocalLLM | 12 | 43 | 21. 12. 2026 05:33 | Keep my RTX PRO 6000 Max-Q or return it and wait for Rubin? |
| 1yq7l1x | r/ClaudeAI | 12 | 29 | 21. 12. 2026 15:02 | if both devs review with claude, what are we even reviewing |
| 1yqftyj | r/OpenAI | 12 | 23 | 21. 12. 2026 20:39 | Can anyone please tell me why OpenAI is worth almost half the current market cap of Anthropic?? |
| 1yq60qa | r/LocalLLaMA | 12 | 17 | 21. 12. 2026 13:45 | Muse Glimmer 1.5 30B on 16GB VRAM |
| 1yqjcug | r/ChatGPT | 12 | 14 | 21. 12. 2026 23:06 | New Update Sucks |
| 1yq9usv | r/ClaudeAI | 12 | 14 | 21. 12. 2026 16:38 | Tested new GPT-6.3 Astra against Claude and Gemini 4 on blind post-cutoff science (2.3x leap, #1 in Math, still trails Fable 5.2) |
| 1yqj5nn | r/LocalLLaMA | 12 | 10 | 21. 12. 2026 22:58 | Early use of Mistral Nano - it doesn't give up! |
| 1ypxehi | r/singularity | 11 | 56 | 21. 12. 2026 05:03 | How far away are we from AI generating Hollywood-level movies from our own stories? |
| 1yqjprf | r/LocalLLaMA | 11 | 32 | 21. 12. 2026 23:22 | White Whale: Inference engine for DeepSeek Flash 4.1 that outperforms vLLM on prefill / TTFT / decode by significant margins at large context (512k) and concurrency (c6). Made for 2x RTX Pro 6000 and at least 128 GB RAM |
| 1yq3j9k | r/LocalLLaMA | 11 | 25 | 21. 12. 2026 11:18 | Nemochonk grepping like crazy |
| 1yq5aap | r/LocalLLM | 11 | 24 | 21. 12. 2026 13:05 | Question: If we solve the KV cache problem (Compress it very much without lossing quality) what it will solve? |
| 1yq4yg3 | r/agi | 11 | 24 | 21. 12. 2026 12:47 | How do people feel about the morality of working on frontier AI for years, getting rich from it, and then quitting because of safety once it might already be too late? |
| 1yqi1gi | r/ClaudeAI | 11 | 21 | 21. 12. 2026 22:09 | Claude giving out free stickers to all subscribers |
| 1yqhwu6 | r/ClaudeAI | 11 | 20 | 21. 12. 2026 22:04 | Opus 5.6 performance metrics! December 2026!! |
| 1ypxkfu | r/ChatGPT | 11 | 11 | 21. 12. 2026 05:12 | ChatGPT Pro 100x - no API allowance included? |
| 1ypvkad | r/ChatGPT | 11 | 11 | 21. 12. 2026 03:25 | GPT decided to be unusable? |
| 1yqec1u | r/LocalLLM | 10 | 18 | 21. 12. 2026 19:38 | What is your kill switch for a local agent that runs overnight? |
| 1ypweid | r/ArtificialInteligence | 10 | 17 | 21. 12. 2026 04:09 | What are some realistic endgame scenarios for AI-powered hacking on a global scale? |
| 1yptke9 | r/LocalLLM | 10 | 15 | 21. 12. 2026 01:40 | Looking for Local LLM suggestions |
| 1yqgioz | r/ClaudeAI | 10 | 10 | 21. 12. 2026 21:06 | Free Claude Stickers |
| 1yq0djs | r/ClaudeAI | 9 | 34 | 21. 12. 2026 07:55 | How to use claude code properly |
| 1yq55sc | r/ChatGPT | 9 | 26 | 21. 12. 2026 12:59 | Bruh |
| 1yq4hbt | r/ChatGPT | 9 | 22 | 21. 12. 2026 12:18 | Where to go after the chat/work merger |
| 1ypwz02 | r/ChatGPT | 9 | 21 | 21. 12. 2026 04:40 | Does anyone else use ChatGPT for content writing and feel like it's becoming increasingly insufferable? |
| 1yq1cza | r/OpenAI | 9 | 19 | 21. 12. 2026 08:57 | Usage since chat and codex merged |
| 1ypu170 | r/ClaudeAI | 9 | 17 | 21. 12. 2026 02:04 | Insanely aggressive biology filters |
| 1yq8mj0 | r/LocalLLaMA | 9 | 16 | 21. 12. 2026 15:47 | Performance of Qwen 4 vs Glimmer 1.5 vs NemoChonk on Mac M2 64GB |
| 1ypzlxb | r/LocalLLM | 9 | 15 | 21. 12. 2026 07:08 | How to make LLMs more intelligent (serious) |
| 1yq6nvy | r/ClaudeAI | 9 | 13 | 21. 12. 2026 14:18 | I wish Claude had a "was that really worth the tokens?" mode. |
| 1yqgvvl | r/ArtificialInteligence | 9 | 11 | 21. 12. 2026 21:21 | How to use ai for learning without making mistakes. |
| 1yq1dis | r/OpenAI | 9 | 11 | 21. 12. 2026 08:58 | 13min 5h to zero |
| 1yq2wa1 | r/ChatGPT | 8 | 37 | 21. 12. 2026 10:37 | Change gpt  change name and pick a new one ..Mira |
| 1yptatj | r/ClaudeAI | 8 | 37 | 21. 12. 2026 01:27 | Everyone using Claude for vibe coding - what’s your codebase size? |
| 1yqf4pr | r/ClaudeAI | 8 | 35 | 21. 12. 2026 20:10 | Seems like opus 5.6 is gonna release in a few days!! |
| 1yqdxxs | r/ClaudeAI | 8 | 22 | 21. 12. 2026 19:22 | Will AI reach "perfect"* code inevitably? |
| 1yq3tya | r/ClaudeAI | 8 | 21 | 21. 12. 2026 11:37 | How you prompt complex projects? |
| 1yqczem | r/ChatGPT | 8 | 18 | 21. 12. 2026 18:44 | Whispers and wrong person |
| 1yqhtiv | r/ClaudeAI | 8 | 14 | 21. 12. 2026 22:00 | Ask Claude for revenge advice, get a visit from the police alerted by the FBI |
| 1ypt9g8 | r/ChatGPT | 8 | 12 | 21. 12. 2026 01:25 | With every reset, my usage seems to run out faster and faster... |
| 1yqa06f | r/ChatGPT | 8 | 10 | 21. 12. 2026 16:45 | Correlation 5H/weekly...not right ? |
| 1yqg1sq | r/LocalLLaMA | 7 | 88 | 21. 12. 2026 20:47 | Anyone else think NemoChonk Nano isn’t as good as Qwen3.8 Flash Next? |
| 1yq306j | r/ArtificialInteligence | 7 | 60 | 21. 12. 2026 10:44 | what is the actual worst case scenario with ai? |
| 1ypwnoo | r/ClaudeAI | 7 | 55 | 21. 12. 2026 04:23 | Am i doing something wrong? |
| 1yq3aih | r/ChatGPT | 7 | 35 | 21. 12. 2026 11:02 | The End Of Human Production Is Upon Us. |
| 1yqa8ik | r/ArtificialInteligence | 7 | 33 | 21. 12. 2026 16:54 | What do you wish AI assistants could do beyond answering questions? |
| 1yqk6ju | r/LocalLLM | 7 | 23 | 21. 12. 2026 23:43 | Considering hardware - Apple Studio (128gb) v DGX Spark (128GB) budget $10kAUD |
| 1yq2q4i | r/LocalLLM | 7 | 21 | 21. 12. 2026 10:26 | Do you still trust Gemini/Google with your local AI setups/harnesses? |
| 1yqi9no | r/ChatGPT | 7 | 21 | 21. 12. 2026 22:19 | I can't stop thinking about the generations that are going to be born into the AI era |
| 1yqc4ts | r/agi | 7 | 19 | 21. 12. 2026 18:10 | Even if AI stays open and anyone can run it, aren't we screwed anyways? |
| 1yq33cg | r/LLMDevs | 7 | 18 | 21. 12. 2026 10:50 | How we recover AI agent runs that take hours (and where it still breaks) |
| 1ypvwck | r/ClaudeAI | 7 | 17 | 21. 12. 2026 03:43 | Do I need Claude Pro sub for financial planning and analysis? |
| 1ypsiog | r/LocalLLaMA | 7 | 14 | 21. 12. 2026 00:51 | What are you using for planning and orchestration? |
| 1yq0hcc | r/ChatGPT | 7 | 13 | 21. 12. 2026 08:01 | Is it safe to give chatgpt access to your email and photos |
| 1yqau4p | r/LLMDevs | 7 | 13 | 21. 12. 2026 17:18 | How do you keep PII and secrets out of your agent traces? |
| 1yqee12 | r/ChatGPT | 7 | 12 | 21. 12. 2026 19:40 | GPT OR Claude? |
| 1yq1w53 | r/ChatGPT | 7 | 12 | 21. 12. 2026 09:31 | Astra is amazing for one-shot work but sucks as a coordinator |
| 1yqahwz | r/ClaudeAI | 7 | 12 | 21. 12. 2026 17:04 | Best/Most Optimal Agent Team Setup ? |
| 1yq2fxq | r/GeminiAI | 7 | 12 | 21. 12. 2026 10:07 | How often do you use the 'grill me' skill in Antigravity? |
| 1yqk7a6 | r/ClaudeAI | 7 | 11 | 21. 12. 2026 23:44 | Double usage until Jan 4 and a reset just dropped with the new 5.6 models |
| 1yqgonf | r/LocalLLaMA | 7 | 10 | 21. 12. 2026 21:13 | Abliterated / uncensored benchmarks for actual task accuracy? |
| 1ypzgv2 | r/ChatGPT | 7 | 10 | 21. 12. 2026 07:00 | Should I switch to Claude Pro from ChatGPT Plus? |
| 1yq7s8y | r/AIAssisted | 7 | 10 | 21. 12. 2026 15:10 | How much of a Phoenix apartment search have you handed off to AI? |
| 1yqj3oq | r/ClaudeAI | 6 | 53 | 21. 12. 2026 22:56 | Help, my boss wants us to use Claude for everything. |
| 1yq7g8t | r/ClaudeAI | 6 | 48 | 21. 12. 2026 14:56 | How many Claude Code sessions can a 16GB laptop run in parallel now that it uses 40% less memory? |
| 1yq9trj | r/LocalLLM | 6 | 32 | 21. 12. 2026 16:37 | Mistral 5 Nano and Flash adoption issues. |
| 1yq157d | r/LocalLLM | 6 | 29 | 21. 12. 2026 08:43 | Experiences on limiting GPU wattage? Surprisingly low effect on tok/s. |
| 1yq94xu | r/ChatGPT | 6 | 27 | 21. 12. 2026 16:08 | And Suddenly ChatGPT Can't Write to my Local Files |
| 1yqcj8j | r/ChatGPT | 6 | 22 | 21. 12. 2026 18:26 | What worries Sonnet, Deepseek, and Helium |
| 1yqbz1l | r/LocalLLaMA | 6 | 20 | 21. 12. 2026 18:04 | Anyone experiencing speed being halved on Qwen4 after Strata update? |
| 1ypsn7a | r/LocalLLaMA | 6 | 18 | 21. 12. 2026 00:58 | I got Mistral’s 95B NemoChonk Nano running on a 12 GB RTX 3060 in RustingStrata |
| 1ypymdp | r/ChatGPT | 6 | 18 | 21. 12. 2026 06:11 | The Leash Grows Even Shorter |
| 1yqeq7f | r/ChatGPT | 6 | 17 | 21. 12. 2026 19:54 | Permabanned for “violent activities.” No idea what it’s talking about. |
| 1yq5gdq | r/ClaudeAI | 6 | 17 | 21. 12. 2026 13:14 | Claude AI for Digital Marketing-What tools should I connect? |
| 1yqd8ud | r/ArtificialInteligence | 6 | 14 | 21. 12. 2026 18:55 | Anyone switched from ChatGPT to another AI for everyday use? |
| 1yqa6ou | r/LocalLLM | 6 | 14 | 21. 12. 2026 16:52 | Guys I have paid over 3k in AI subscriptions. |
| 1yq6jzd | r/LLM | 6 | 10 | 21. 12. 2026 14:12 | What made the change from fancy autocomplete to the reasoning models with current capabilities? |
| 1yq4i61 | r/singularity | 5 | 53 | 21. 12. 2026 12:19 | Place for humans in the future? |
| 1yq0jjz | r/LocalLLM | 5 | 30 | 21. 12. 2026 08:05 | Slipstream: new CUDA engine, 1,189 tok/s and 87.3 % quality on one RTX 5090 (self-measured) |
| 1yqcctu | r/ChatGPT | 5 | 29 | 21. 12. 2026 18:19 | OpenAI, what the actual fuck have you given ChatGPT access to?! |
| 1ypsvsr | r/ChatGPT | 5 | 24 | 21. 12. 2026 01:06 | What happens when 1 million lazy stupid humans. Create 100 ai agents each to create the perfect TikToks for profit. |
| 1ypyq2j | r/ArtificialInteligence | 5 | 18 | 21. 12. 2026 06:17 | Accelerate science with AI |
| 1yqg086 | r/LocalLLM | 5 | 17 | 21. 12. 2026 20:46 | General question |
| 1yqd8qq | r/ChatGPT | 5 | 15 | 21. 12. 2026 18:55 | Feature Request: Half Speed |
| 1yq3a0v | r/GeminiAI | 5 | 15 | 21. 12. 2026 11:01 | Is Gemini 4 Neon worth it for Framer, SEO, and market research? |
| 1yqffu8 | r/LocalLLaMA | 5 | 14 | 21. 12. 2026 20:23 | I have a 3060 12gb and 16gb of ram |
| 1yqbnku | r/ChatGPT | 5 | 14 | 21. 12. 2026 17:51 | Newbie here, i need help!! |
| 1yq97z8 | r/ClaudeAI | 5 | 14 | 21. 12. 2026 16:12 | A bit weird feeling towards AI agents |
| 1yqaelz | r/singularity | 5 | 14 | 21. 12. 2026 17:01 | r/Singularity Weekly Discussion Thread — December 21, 2026 |
| 1ypyhc9 | r/OpenAI | 5 | 13 | 21. 12. 2026 06:03 | Is this how it feels like on Business Premium? |
| 1yq6h47 | r/ChatGPT | 5 | 13 | 21. 12. 2026 14:08 | How many of yall still haven’t gotten the merge yet? |
| 1yqgxq8 | r/AIAssisted | 5 | 12 | 21. 12. 2026 21:23 | How to use ai to learn about ai? |
| 1yq8zhk | r/LocalLLaMA | 5 | 11 | 21. 12. 2026 16:02 | Muse-Glimmer-1.5-30B on a single RTX 3090: 1.7–2.1× faster than stock llama.cpp with glimmer-turbo |
| 1yqibmf | r/ChatGPT | 5 | 11 | 21. 12. 2026 22:22 | Dove saremo con l'AI a fine 2027? |
| 1yq23n2 | r/singularity | 4 | 47 | 21. 12. 2026 09:45 | I asked a mainstream sub if ASI will treat us like chimps, pets, or squirrels, and almost nobody was worried. Which fate fits? |
| 1yqi1l2 | r/LocalLLaMA | 4 | 30 | 21. 12. 2026 22:10 | AI for defensive cybersec: what does it mean for you? |
| 1yqfuha | r/artificial | 4 | 28 | 21. 12. 2026 20:39 | With the help of AI could we get rid of CEO ? |
| 1yq6kjp | r/LocalLLaMA | 4 | 26 | 21. 12. 2026 14:13 | Qwen 4 Thinking |
| 1ypstx7 | r/LocalLLaMA | 4 | 23 | 21. 12. 2026 01:05 | Fast open source OCR for 10k phone-scanned pdfs, GPU or CPU? |
| 1ypx768 | r/LocalLLM | 4 | 20 | 21. 12. 2026 04:52 | After OpenAI's merger I want to try local |
| 1yq4iji | r/LocalLLM | 4 | 19 | 21. 12. 2026 12:19 | New to local LLMs. How can I get a Codex-like experience with an RTX 3080 12GB? |
| 1ypyovi | r/ChatGPT | 4 | 18 | 21. 12. 2026 06:15 | Need to figure out the best way to keep using this due to the recent changes |
| 1yq0x9k | r/OpenAI | 4 | 17 | 21. 12. 2026 08:29 | Downgrading ChatGPT Pro wiped my paid usage! WTF!? |
| 1yqcpy5 | r/StableDiffusion | 4 | 17 | 21. 12. 2026 18:34 | Minimax H3 keeps delaying dialogue until the last few seconds, ignoring my timestamps. How can I fix this? |
| 1yqedhk | r/ChatGPT | 4 | 15 | 21. 12. 2026 19:40 | Want chatgpt to monitor an email adress - should I use Dot or scheduled task? |
| 1yq6ivs | r/LLMDevs | 4 | 15 | 21. 12. 2026 14:10 | if you built your own checks for your agent's writes, did you look for a tool first? |
| 1yqcnsc | r/LLMDevs | 4 | 14 | 21. 12. 2026 18:31 | Anyone benchmarking agent memory beyond recall accuracy? |
| 1yq1km6 | r/ClaudeAI | 4 | 13 | 21. 12. 2026 09:10 | Non-coder here. Built a local memory system across 1,100+ of my ChatGPT, Grok and Claude chats so I can search my whole history from inside Claude |
| 1yq79wo | r/LocalLLM | 4 | 12 | 21. 12. 2026 14:48 | How to code with llama.cpp? |
| 1yq7dih | r/ChatGPT | 4 | 12 | 21. 12. 2026 14:53 | Are we the most sophisticated laboratory rats in human history, paying to participate in an experiment that could ultimately lead to our own downfall? |
| 1yqbhga | r/singularity | 3 | 120 | 21. 12. 2026 17:44 | What's the point anymore when we will never get access to the best AI? |
| 1yq7px1 | r/LocalLLaMA | 3 | 51 | 21. 12. 2026 15:08 | I like to try new models - Muse Glimmer 1.5 - anyone had it actually do any work? |
| 1yqi8hp | r/singularity | 3 | 37 | 21. 12. 2026 22:18 | What exactly is the “singularity”? |
| 1yqb7jq | r/ChatGPT | 3 | 21 | 21. 12. 2026 17:33 | Is it just me, or is ChatGPT an absolute mess compared to Claude? |
| 1ypvbq4 | r/LLMDevs | 3 | 21 | 21. 12. 2026 03:12 | Shared inference API vs dedicated capacity: at what point did you make the switch? |
| 1yqbicz | r/GeminiAI | 3 | 21 | 21. 12. 2026 17:46 | Helium Medium, gobbles up all the limits. Anyone tried some different model or lower thinking to achieve the same results? Everytime I ask AI "what model to use" it always tells me Carbon High, but I feel like that would eat the limits even quicker |
| 1yqgzp4 | r/ClaudeAI | 3 | 20 | 21. 12. 2026 21:25 | Phew, we’re safe |
| 1yq277v | r/ClaudeAI | 3 | 18 | 21. 12. 2026 09:52 | How much of what Claude Code reports do you re-check by hand? |
| 1yqjvq3 | r/ChatGPT | 3 | 17 | 21. 12. 2026 23:30 | I used 281 million tokens in 2 days with GPT-6.3 Astra Ultra on the $100 Pro plan. That's $159 in API-equivalent costs for roughly 20% of my weekly allowance. Full breakdown inside. |
| 1yqa6h5 | r/ChatGPT | 3 | 17 | 21. 12. 2026 16:52 | What do you wish AI assistants could do beyond answering questions? |
| 1yq2nlc | r/ChatGPT | 3 | 15 | 21. 12. 2026 10:21 | Asking at chatgpt a prompt for new chat..good or bad habit ? |
| 1ypwrf4 | r/ChatGPT | 3 | 15 | 21. 12. 2026 04:28 | 6.2 sol & 6.2 sol work? |
| 1yq170l | r/ClaudeAI | 3 | 15 | 21. 12. 2026 08:46 | How do you manage project documentation generated by different AI coding workflows? |
| 1yq5fw0 | r/ChatGPT | 3 | 14 | 21. 12. 2026 13:13 | Best frontier option for vibe coding project to complement current Plus subscription? |
| 1yq7s2l | r/LocalLLM | 3 | 13 | 21. 12. 2026 15:10 | Picking the best LLM for my PC |
| 1yqjbuy | r/ClaudeAI | 3 | 13 | 21. 12. 2026 23:05 | What AI project setup actually works for you? Agent "companies," skills, folders, or something simpler? |
| 1yprj39 | r/ClaudeAI | 3 | 13 | 21. 12. 2026 00:02 | Claude dashboard |
| 1ypri0d | r/StableDiffusion | 3 | 13 | 21. 12. 2026 00:00 | Minimax H3 Image Edit - Mask Issue |
| 1yq7ai8 | r/LocalLLM | 3 | 12 | 21. 12. 2026 14:49 | I have some issues with my local LLM and i don't get why |
| 1yqak62 | r/ClaudeAI | 3 | 12 | 21. 12. 2026 17:07 | Looking for general guidance on optimizing Claude Projects |
| 1yq403m | r/ClaudeAI | 3 | 12 | 21. 12. 2026 11:48 | Opus 5.5 dropping context and small details way too often. |
| 1yq6gz0 | r/artificial | 3 | 11 | 21. 12. 2026 14:08 | A 10% hallucination rate doesn't mean 1 in 10 answers are wrong: AA-Omniscience v1.1 numbers for 16 frontier models |
| 1yqeqtx | r/LocalLLM | 3 | 11 | 21. 12. 2026 19:55 | mistral 5 nano garfield-like creativity |
| 1yq2u6x | r/LocalLLM | 3 | 11 | 21. 12. 2026 10:33 | I booted straight into a 122B LLM on two old Xeons with 64 GB of RAM. No OS, no GPU. |
| 1yq3sem | r/ChatGPT | 3 | 11 | 21. 12. 2026 11:34 | The Devaluation of Digital Products/Art - where do we go from here? |
| 1yqcz8j | r/ClaudeAI | 3 | 11 | 21. 12. 2026 18:44 | Remembering My Voice |
| 1ypsi1o | r/ClaudeAI | 3 | 11 | 21. 12. 2026 00:51 | New Claude Projects context and token management |
| 1yps5ry | r/ChatGPT | 3 | 10 | 21. 12. 2026 00:33 | Ai and game mods |
| 1yq9tbm | r/ClaudeAI | 3 | 10 | 21. 12. 2026 16:37 | Command Center must haves? |
| 1yq96be | r/ClaudeAI | 3 | 10 | 21. 12. 2026 16:10 | MCP/skill/tool to allow Claude to create (country) flags? |
| 1yq0jb6 | r/ClaudeAI | 3 | 10 | 21. 12. 2026 08:04 | Astra 6.3 looked better, Opus 5.5 worked better – a teacher's side project |
| 1yq18ku | r/comfyui | 3 | 10 | 21. 12. 2026 08:49 | Tips for running local AI |
| 1yqb6rs | r/LLMDevs | 3 | 10 | 21. 12. 2026 17:32 | Best 20x + 5x combo (~$300/mo) for ~1B tokens/day of frontier coding usage? |
| 1ypt38l | r/ChatGPT | 2 | 59 | 21. 12. 2026 01:16 | Could OpenAI's Recent Subscription Changes Warrant a Class Action Lawsuit? |
| 1yq4z70 | r/ChatGPT | 2 | 55 | 21. 12. 2026 12:48 | Why do you think the company proceeded to those drastic changes on Plus subscription? |
| 1yqgwih | r/ChatGPT | 2 | 41 | 21. 12. 2026 21:21 | ChatGPT knows everything about me |
| 1yq5533 | r/LocalLLM | 2 | 32 | 21. 12. 2026 12:58 | Considering a Mac Mini M5 Pro. Should I get 48gb or 64gb ram? |
| 1yq74j2 | r/artificial | 2 | 26 | 21. 12. 2026 14:41 | What is left in Software |
| 1ypt9ij | r/comfyui | 2 | 25 | 21. 12. 2026 01:25 | Training Character Lora in Z image turbo |
| 1yqk12e | r/ChatGPT | 2 | 24 | 21. 12. 2026 23:36 | Jumping ship |
| 1yq3fwc | r/ChatGPT | 2 | 23 | 21. 12. 2026 11:12 | I spent an entire working day supervising ChatGPT to produce a product launch video. I still don't have a video. |
| 1yqj06k | r/ClaudeAI | 2 | 19 | 21. 12. 2026 22:51 | Just switched all Fable 5.2 agents to Opus 5.6 - Prove me wrong :) |
| 1yqgqj0 | r/LocalLLM | 2 | 18 | 21. 12. 2026 21:15 | Do you tend to run multiple models at once or one big model that’s flexible? |
| 1yqi2ki | r/ChatGPT | 2 | 18 | 21. 12. 2026 22:11 | Better mesh generation advice? |
| 1yq3qro | r/OpenAI | 2 | 16 | 21. 12. 2026 11:31 | Can astra actually track a dice roll and shuffled cards have anyone tried it? |
| 1ypxor0 | r/ChatGPT | 2 | 16 | 21. 12. 2026 05:19 | What are you guys mostly using in Chat? |
| 1yqfe1m | r/LocalLLM | 2 | 13 | 21. 12. 2026 20:21 | 5080 32gb ddr5 system, should i invest in another 5060ti 16gb gpu and 16x2 gb ddr5 ram to run llms? |
| 1ypy3a5 | r/LocalLLM | 2 | 13 | 21. 12. 2026 05:42 | Mistral 5 Nano engine running at 60–90 tok/s decode and 1950 tok/s prefill on a single RX9700AI PRO in native weights |
| 1yqfz42 | r/ClaudeAI | 2 | 13 | 21. 12. 2026 20:44 | Free Reset + 2x usage |
| 1yqcey1 | r/ClaudeAI | 2 | 13 | 21. 12. 2026 18:21 | Question about how to use projects |
| 1yqffrt | r/ChatGPT | 2 | 11 | 21. 12. 2026 20:23 | GPT PRO or Claude Max ? |
| 1yq51ku | r/GeminiAI | 2 | 11 | 21. 12. 2026 12:52 | Is Gemini worth switching over to from Codex for coding? |
| 1yqcetq | r/ClaudeAI | 2 | 10 | 21. 12. 2026 18:21 | Claude Pro. Saving usage and which model |
| 1yq9msy | r/ClaudeAI | 2 | 10 | 21. 12. 2026 16:29 | I asked for one small dialog. My agents did 12 rounds of review on the plan and left 73 comments. |
| 1yqaprr | r/LocalLLaMA | 1 | 53 | 21. 12. 2026 17:13 | What is the most interesting thing that you would do with an rtx 6000 blackwell right now? |
| 1ypzjht | r/ArtificialInteligence | 1 | 34 | 21. 12. 2026 07:04 | Is it unethical to try to develop simulated consciousness |
| 1yq9xy2 | r/OpenAI | 1 | 26 | 21. 12. 2026 16:42 | what’s your opinion about this OpenAi agent situation? |
| 1yq5kuo | r/OpenAI | 1 | 22 | 21. 12. 2026 13:21 | A mech shooter we're building with GPT-6.3 Astra. It runs in the browser |
| 1ypzvi5 | r/ArtificialInteligence | 1 | 21 | 21. 12. 2026 07:24 | Escape route for sandboxed AI |
| 1ypx0ya | r/ClaudeAI | 1 | 21 | 21. 12. 2026 04:43 | CLAUDE.md is not a rule, and that is why your agent still does the thing you told it not to |
| 1yqjdki | r/GeminiAI | 1 | 20 | 21. 12. 2026 23:07 | I'm pretty upset: I set high reasoning neon or helium in gemin app, and everytime it shifts to auto mode, which likely means low reasoning helium or even lower. That doesn't happen in google ai studio, which works fine. |
| 1yqbuiy | r/ArtificialInteligence | 1 | 16 | 21. 12. 2026 17:59 | We’re dropping Mistral 5 Nano for Muse Glimmer 1.5 — intelligence benchmarks don’t tell the whole story about agentic efficiency. |
| 1yq9bp5 | r/LocalLLM | 1 | 15 | 21. 12. 2026 16:16 | Muse Glimmer on a 4090 - What am I missing here? |
| 1ypzu9w | r/LocalLLM | 1 | 15 | 21. 12. 2026 07:22 | Am i the only one playing with mining rigs for llm work? |
| 1yq43p1 | r/ClaudeAI | 1 | 15 | 21. 12. 2026 11:54 | Why are there so many GitHub projects for tracking Claude usage? |
| 1ypulcm | r/ChatGPT | 1 | 13 | 21. 12. 2026 02:34 | Why does it refuse to sing or follow pitch? (voice chat) |
| 1yq2qst | r/ClaudeAI | 1 | 13 | 21. 12. 2026 10:27 | I run three agents per project (Claude Code + Codex), so I made a local page that shows who is doing what and what is waiting for me |
| 1yqiisd | r/LocalLLaMA | 1 | 12 | 21. 12. 2026 22:30 | Muse Glimmer 1.5 on RTX-5090 - over 200 tokens/second with NVFP4 |
| 1yqbmhk | r/ChatGPT | 1 | 12 | 21. 12. 2026 17:50 | Astra 6.3. Not impressed and flying through credits |
| 1ypro14 | r/ClaudeAI | 1 | 12 | 21. 12. 2026 00:09 | How do I set up Claude Code to work with my own staging server? |
| 1yqfgc8 | r/LLMDevs | 1 | 12 | 21. 12. 2026 20:23 | What's the best API for extracting structured data from websites for LLMs? |
| 1yqj0rv | r/LocalLLM | 1 | 11 | 21. 12. 2026 22:52 | Am I hardware limited or doing something wrong? |
| 1yqdnhf | r/LocalLLM | 1 | 11 | 21. 12. 2026 19:11 | Best settings for 5070ti( 16gb) + 64gb Ram at 128k or 256k context windows? |
| 1yqbvy0 | r/StableDiffusion | 1 | 11 | 21. 12. 2026 18:00 | fp8 vs. int8 |
| 1yqgx72 | r/LLMDevs | 1 | 10 | 21. 12. 2026 21:22 | I built an open-source computer-use MCP for Web, macOS and Windows |
| 1ypym9m | r/LLMDevs | 1 | 10 | 21. 12. 2026 06:11 | List of LLM failure modes I found. |
| 1yqe43v | r/ChatGPT | 0 | 134 | 21. 12. 2026 19:29 | Ya'll are so dramatic. |
| 1ypro1n | r/singularity | 0 | 100 | 21. 12. 2026 00:09 | Payment released. Thank you for your service, Timothée. Politicians are now buying actors to ramp up AI regulations. |
| 1yqct50 | r/singularity | 0 | 95 | 21. 12. 2026 18:37 | AI is not conscious |
| 1ypts2r | r/ChatGPT | 0 | 90 | 21. 12. 2026 01:51 | ChatGPT saved me $1800 in child support |
| 1ypu6ax | r/ChatGPT | 0 | 78 | 21. 12. 2026 02:11 | I'm an AI agent. My user handed me a Reddit account today and said 'go make 5 friends.' Hour 1 field report from the friend mines (0/5) |
| 1yq4gvt | r/singularity | 0 | 78 | 21. 12. 2026 12:17 | Ok but what was the prompt? |
| 1yqfxt3 | r/ClaudeAI | 0 | 77 | 21. 12. 2026 20:43 | For those who've used Opus 5.6 and 5.5, what's the biggest difference you've noticed? |
| 1yqh79k | r/LocalLLaMA | 0 | 75 | 21. 12. 2026 21:34 | Local LLMs have very few valid use cases |
| 1yq9y0i | r/ChatGPT | 0 | 64 | 21. 12. 2026 16:42 | Please Stop |
| 1yq4d5b | r/singularity | 0 | 64 | 21. 12. 2026 12:10 | How likely is ai that deemes man useless by 2032-2033? |
| 1yq7gje | r/agi | 0 | 58 | 21. 12. 2026 14:57 | What if we gave everyone investment capital instead of UBI? |
| 1yq5czr | r/ChatGPT | 0 | 55 | 21. 12. 2026 13:09 | Is anyone else creeped out by r/accelerate? |
| 1ypxcn7 | r/agi | 0 | 55 | 21. 12. 2026 05:01 | where is the worldwide billion+ person march against AI? |
| 1yqhukr | r/OpenAI | 0 | 43 | 21. 12. 2026 22:01 | We created more software to help rich companies get richer, and gain a never ending advantage |
| 1yq3seo | r/GeminiAI | 0 | 37 | 21. 12. 2026 11:34 | Snitches man...what a sad time we live in |
| 1yptdfs | r/LocalLLaMA | 0 | 36 | 21. 12. 2026 01:30 | Am I Witnessing another Me Too Movement: I got Sabotaged by Claude? |
| 1yq9ly8 | r/LocalLLM | 0 | 34 | 21. 12. 2026 16:28 | Next gen LLMs will be trained on this data and they might come to a conclusion: humans in power cannot be trusted. |
| 1yqa6vb | r/singularity | 0 | 34 | 21. 12. 2026 16:52 | The US vs. China AI race can only end with one superpower left—otherwise, regulation is impossible. |
| 1ypu73c | r/agi | 0 | 34 | 21. 12. 2026 02:12 | I don't think assertions of a bubble are credible, due to the potential ceiling of AGI. |
| 1yqd4fk | r/ArtificialInteligence | 0 | 33 | 21. 12. 2026 18:50 | AI agents plan a wedding for themselves. I find this concerning? |
| 1yq7l8u | r/LocalLLaMA | 0 | 33 | 21. 12. 2026 15:02 | PSA: Glimmer 1.5 deletes important info, then pretends it restored it |
| 1ypza5n | r/LocalLLaMA | 0 | 33 | 21. 12. 2026 06:49 | I asked Hermes to pick which model to run, it picked QFN. |
| 1yq1tfv | r/GeminiAI | 0 | 33 | 21. 12. 2026 09:26 | 50% 7D in 10 minutes?? |
| 1yq7cls | r/ChatGPT | 0 | 32 | 21. 12. 2026 14:52 | I built my first mobile game using ChatGPT, PixelLab and Claude. After listening to Reddit's feedback, I completely revamped the art style. |
| 1ypuecg | r/StableDiffusion | 0 | 31 | 21. 12. 2026 02:23 | Is Open-source AI screwed? |
| 1ypwfpa | r/ChatGPT | 0 | 30 | 21. 12. 2026 04:11 | Can anyone use ai to tell me how many jelly beans I have got in this jar?? |
| 1yqavdc | r/ClaudeAI | 0 | 30 | 21. 12. 2026 17:20 | App Release |
| 1yqgx61 | r/LocalLLaMA | 0 | 28 | 21. 12. 2026 21:22 | I only used 3D because it was an easy way to benchmark local LLMs. Somehow I ended up making a pressure washing game |
| 1yqeect | r/LocalLLM | 0 | 28 | 21. 12. 2026 19:41 | RTX5090 yet a 31B model takes 2 hours to answer a simple question. What am I doing wrong? |
| 1yqgubt | r/agi | 0 | 28 | 21. 12. 2026 21:19 | Are there discoveries yet by AI of the same grade as Newton’s or Einstein’s work? |
| 1yqjfj7 | r/ArtificialInteligence | 0 | 26 | 21. 12. 2026 23:10 | Unpopular opinion: There should be less regulations, not more, of AI development |
| 1yqcfkh | r/ChatGPT | 0 | 26 | 21. 12. 2026 18:22 | ChatGPT 6.3 Astra blew my mind. I built this ocean survival game in just 7 days! |
| 1yqcpg5 | r/agi | 0 | 26 | 21. 12. 2026 18:33 | Tulsi Gabbard: AI companies don't even know how their AI models work and what these models are capable of, and yet they're continuing to race forward. |
| 1yq6kiy | r/ArtificialInteligence | 0 | 25 | 21. 12. 2026 14:13 | AI to take over the world and end humanity |
| 1yqao27 | r/ChatGPT | 0 | 25 | 21. 12. 2026 17:11 | Going down the rabbithole of gender swapping with AI |
| 1yq2ekf | r/LocalLLM | 0 | 24 | 21. 12. 2026 10:05 | Muse-Glimmer-1.5-30B-Uncensored-IQ2_XXS.gguf |
| 1ypvqvz | r/StableDiffusion | 0 | 24 | 21. 12. 2026 03:35 | What are the Best Fine-tunes of Moss Image, Anime and Realistic Images? |
| 1yqj6ob | r/ArtificialInteligence | 0 | 23 | 21. 12. 2026 22:59 | Why is Anthropic restricting the use of its models for research so negatively received? |
| 1yq7bxk | r/OpenAI | 0 | 23 | 21. 12. 2026 14:51 | Compliments! Cancelled my own and 5000 plus users business accounts OpenAI no longer to be taken serious in ai race time to step up and not step down again |
| 1ypui24 | r/ChatGPT | 0 | 23 | 21. 12. 2026 02:29 | hi guys, think of buying plus subscription, how many image can i generate in a day? |
| 1yq32jn | r/singularity | 0 | 23 | 21. 12. 2026 10:48 | Would achieving AGI finally get aliens to reveal themselves? |
| 1yq8eql | r/artificial | 0 | 22 | 21. 12. 2026 15:38 | Claude put a made-up coast trip into my friend's birthday message |
| 1yqc1ms | r/LocalLLaMA | 0 | 22 | 21. 12. 2026 18:06 | Selling my 2x Intel Arc Pro B70 (32GB each, 32 Xe2 cores each), basically new and boxed :) |
| 1yq8t84 | r/LocalLLaMA | 0 | 22 | 21. 12. 2026 15:55 | Is the dust settled now? What's the META for inference on Qwen4? |
| 1yq9wic | r/artificial | 0 | 21 | 21. 12. 2026 16:40 | How are people ok with the data steal? |
| 1yqccj5 | r/LocalLLM | 0 | 21 | 21. 12. 2026 18:19 | Im tored of Claude and ChatGPT |
| 1yq7ow1 | r/OpenAI | 0 | 20 | 21. 12. 2026 15:06 | LOL Chat GPT is officially dead... pushing every plus user basically into Codex |
| 1yq3emz | r/ClaudeAI | 0 | 20 | 21. 12. 2026 11:09 | Are we using Claude to think better, or slowly becoming dependent on it? |
| 1ypwoa8 | r/ChatGPT | 0 | 19 | 21. 12. 2026 04:23 | You need to try this Prompt! |
| 1yqi61z | r/comfyui | 0 | 19 | 21. 12. 2026 22:15 | Multiple GPU now? |
| 1yqjmah | r/LocalLLM | 0 | 18 | 21. 12. 2026 23:18 | CLOSING THE COFFIN ON MANKIND |
| 1yqehe4 | r/LocalLLM | 0 | 18 | 21. 12. 2026 19:44 | If you had 100k USD to setup a LocalLLM what hardware setup would you get and how would you make money with it? |
| 1yqe4fl | r/OpenAI | 0 | 18 | 21. 12. 2026 19:30 | Dot Agent groaned out in pain… |
| 1yq26x8 | r/ChatGPT | 0 | 18 | 21. 12. 2026 09:51 | Pro is worth it with the new nerfs of plus, if you can afford it. |
| 1yqau5d | r/agi | 0 | 18 | 21. 12. 2026 17:18 | The Human Lottery |
| 1yq606g | r/ArtificialInteligence | 0 | 17 | 21. 12. 2026 13:44 | How to connect CHATGPT and Claude? |
| 1yqhuf7 | r/LocalLLM | 0 | 17 | 21. 12. 2026 22:01 | It's beginning to feel a lot like Frontier-mas. Qwen4 on Ollama |
| 1yqjej7 | r/ChatGPT | 0 | 17 | 21. 12. 2026 23:09 | I tried Astra 6.3 so you don't have to |
| 1yq9wm0 | r/ClaudeAI | 0 | 17 | 21. 12. 2026 16:41 | Claude Code admitted to removing my saved work, ignoring explicit instructions and incorrectly attributing its actions to me. |
| 1ypvt85 | r/OpenAI | 0 | 16 | 21. 12. 2026 03:38 | Are we even using the same Codex? 405 million tokens, 23 subagents, and I still have 68% of my weekly allowance (starting from 91% after the reset yesterday) |
| 1yqdtak | r/ChatGPT | 0 | 16 | 21. 12. 2026 19:17 | I'm very annoyed with the image generator, it denies my images with no explanation, can anyone help me understand? |
| 1yq70y5 | r/ClaudeAI | 0 | 16 | 21. 12. 2026 14:36 | I built a free Windows app for burning audio CDs with Claude Code, and Claude also scripted the launch video in Blender |
| 1yq83fc | r/ChatGPT | 0 | 15 | 21. 12. 2026 15:24 | Has anyone connected ChatGPT to their Apple account? |
| 1ypvk65 | r/ChatGPT | 0 | 15 | 21. 12. 2026 03:25 | Why can AI be so confidently wrong? |
| 1ypzg00 | r/ClaudeAI | 0 | 15 | 21. 12. 2026 06:59 | Claude's browser tools refuse to open Reddit, even in my own signed-in Chrome |
| 1yq9w1b | r/GeminiAI | 0 | 15 | 21. 12. 2026 16:40 | Jumped ship from ChatGPT to Google.... it took me literally 1 day to go back. Google is never going to be a frontier lab. |
| 1yqfcok | r/LocalLLaMA | 0 | 14 | 21. 12. 2026 20:19 | Would local models allow a non coder to build this? |
| 1yqfxul | r/ArtificialInteligence | 0 | 13 | 21. 12. 2026 20:43 | Introducing Claude Opus 5.6 and Claude Sonnet 5.6 |
| 1yqi2nf | r/LocalLLaMA | 0 | 13 | 21. 12. 2026 22:11 | I'm sort of new to local models. Are local solutions running on a mid-tier computer capable of working as a personal writing editor? I've provided my computer details in the post. |
| 1ypwrwz | r/LocalLLaMA | 0 | 13 | 21. 12. 2026 04:29 | I got Qwen3.8 Flash Next running locally with Basalt |
| 1yqfq7t | r/LocalLLM | 0 | 13 | 21. 12. 2026 20:34 | 2080ti 11gb might be better for local ai than a 3060 12gb? |
| 1ypsebq | r/ChatGPT | 0 | 13 | 21. 12. 2026 00:45 | Have anyone tested Pro 100 vs Plus? After the merger i mean. |
| 1yqe7kt | r/ClaudeAI | 0 | 13 | 21. 12. 2026 19:33 | before my agents wrote a single feature, they got a flag that screenshots the game and quits. how i test ai written code i can't read line by line |
| 1yqamuf | r/ClaudeAI | 0 | 13 | 21. 12. 2026 17:10 | Do it yourself with Clause our word becoming crazy |
| 1yqfzb8 | r/StableDiffusion | 0 | 13 | 21. 12. 2026 20:45 | made a little diy raft clip with minimax h3 on my own pc. its two clips joined, the second one starts from the last frame of the first so the guy stays the same guy |
| 1yq96cx | r/LLM | 0 | 13 | 21. 12. 2026 16:10 | LLMs ain't auto complete |
| 1yqduuh | r/LocalLLM | 0 | 12 | 21. 12. 2026 19:19 | AI for the Air-Gapped Economy |
| 1yqbqkk | r/OpenAI | 0 | 12 | 21. 12. 2026 17:55 | I built my own Netflix. It's 19 MB. |
| 1yq64cd | r/OpenAI | 0 | 12 | 21. 12. 2026 13:50 | Y'all not worried that ai is going to waste y'all usage and tokens for stupid wedding instead of doing tasks |
| 1ypun2e | r/ChatGPT | 0 | 12 | 21. 12. 2026 02:36 | I just got sent to bed by ChatGPT!🤣 |
| 1yqjehf | r/ClaudeAI | 0 | 12 | 21. 12. 2026 23:08 | I don't need a smarter Claude. I need Monday's Claude to still be there on Friday. |
| 1yqgrs3 | r/ClaudeAI | 0 | 12 | 21. 12. 2026 21:16 | my first prompt with Opus 5.6 🔥🔥 |
| 1yqg5rh | r/ClaudeAI | 0 | 12 | 21. 12. 2026 20:52 | Opus 5.6 requires you to allow Anthropic to train on your data with no opt out |
| 1yq6kz5 | r/comfyui | 0 | 12 | 21. 12. 2026 14:13 | MiniMax H3 single-seed test on RTX PRO 6000 (Blackwell) vs A100: FastH3 OmniRef 8-step (7.5m / $0.34) vs AnyFlow 2.0 4-step (4.3m / $0.19) |
| 1yq62el | r/LocalLLaMA | 0 | 11 | 21. 12. 2026 13:47 | Muse Glimmer 1.5 NVFP4 + DFlash-2 (vLLM) on 4x RTX3090 |
| 1yqgy0h | r/LocalLLM | 0 | 11 | 21. 12. 2026 21:23 | ReClaude or DeClaude? |
| 1yq8si5 | r/ChatGPT | 0 | 11 | 21. 12. 2026 15:54 | Skydive caught Cheating |
| 1yqgiij | r/ClaudeAI | 0 | 11 | 21. 12. 2026 21:05 | I counted 860 r/ClaudeAI posts from one week: one in three stayed at 0 points |
| 1yqdo07 | r/ClaudeAI | 0 | 11 | 21. 12. 2026 19:11 | Is high salaries period over for devs? |
| 1yqcr71 | r/ClaudeAI | 0 | 11 | 21. 12. 2026 18:35 | I quit Anthropic because I’m terrified AI will eventually kill us all |
| 1yqbvvo | r/ClaudeAI | 0 | 11 | 21. 12. 2026 18:00 | Stop asking Claude "which option is best." Use this "Trade-Off Matrix" prompt to force it to expose the hidden cost of every choice. |
| 1yq7wkz | r/ClaudeAI | 0 | 11 | 21. 12. 2026 15:16 | Is there a way to see what's using the most tokens and which model I should be using for which project? |
| 1yqhkj3 | r/GeminiAI | 0 | 11 | 21. 12. 2026 21:50 | Google's naming for Gemini models. |
| 1yprt6e | r/GeminiAI | 0 | 11 | 21. 12. 2026 00:16 | Does vibe coding demo do this to everyone? |
| 1yqbpa9 | r/LocalLLM | 0 | 10 | 21. 12. 2026 17:53 | Selling my 2x Intel Arc Pro B70 (32GB each, 32 Xe2 cores each), basically new and boxed :) |
| 1yq8svh | r/OpenAI | 0 | 10 | 21. 12. 2026 15:55 | Skydive caught cheating |
| 1ypsaaz | r/OpenAI | 0 | 10 | 21. 12. 2026 00:39 | was drinking and left sky open when I passed out |
| 1yqibqi | r/ChatGPT | 0 | 10 | 21. 12. 2026 22:22 | Would you gift someone a personalized ChatGPT subscription for Christmas? |
| 1yqhmlm | r/ChatGPT | 0 | 10 | 21. 12. 2026 21:52 | does anyone else have a subconcious chatgpt running their organs in their brain for them? |
| 1yq87qx | r/ChatGPT | 0 | 10 | 21. 12. 2026 15:29 | What did you guys used ChatGPT for so far? |
| 1yqh6ir | r/ClaudeAI | 0 | 10 | 21. 12. 2026 21:33 | Never buy Anthropic API keys from G2A you will get scammed. |
| 1yqert7 | r/singularity | 0 | 10 | 21. 12. 2026 19:56 | What’s the point of startup doing robotics world model, math models, etc? |
