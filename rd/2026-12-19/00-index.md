# AI souhrn z Redditu – 19. 12. 2026

## Metodika

- Data sesbíral `scripts/rd-collect-web.py` přímo z Redditu (web) do `rd/2026-12-19/_data/`; k dispozici bylo 40 kandidátních postů a příloha se **558** posty s alespoň 10 komentáři (`_data/appendix.json`).
- Vybráno bylo **16 článků**, které pokrývají **30 postů** (16 hlavních + 14 sloučených jako „další diskuse“). Sloučené posty odkazují v tabulce i v příloze na soubor hlavního článku `<id>_<slug>.md`.
- **Vyřazeno kvůli opakování: 8 kandidátních postů (6 témat)**, jejichž URL, událost nebo produkt se objevily v seznamu témat z posledních 3 dnů (`logs/recent-2026-12-19-rd.md`): Anthropic Rattle, Muse Glimmer 1.5 (3 posty), Bill Gates o AI a pracovních místech, Sergey Brin a Google, vývoj pojmenování Gemini modelů, Microsoft AI CEO o daních a UBI.
- Další **2 posty** nebyly zařazeny pro nízký zpravodajský obsah (nejasné video/meme bez nového AI tématu).
- Externí zdroje se v některých balíčcích načetly jen částečně (paywall, X/Twitter, HTTP 403); vycházelo se z dostupného textu, metadat a diskuse pod posty. Plán článků je v `_data/plan-clanku.json`.

## Články

| # | Článek | Reddit ID | Skóre | Komentářů |
|---:|---|---|---:|---:|
| 1 | [Od příštího modelu Opus budou modely Claude blokovat výzkum LLM](1yoegr1_anthropic-blokuje-vyzkum-pretrainingu-llm.md) | `1yoegr1` | 3381 | 620 |
| 2 | [Říct ahoj teď stojí 1 % mého limitu u ChatGPT. Vážně?](1yojv08_openai-nove-limity-chatgpt-kritika.md) | `1yojv08` | 1131 | 411 |
| 3 | [Mezitím se stalo tohle](1yok2zj_openai-xqc-neomezene-tokeny-limity.md) | `1yok2zj` | 2338 | 695 |
| 4 | [8× Pro 6000 aneb jak jsem se naučil vypařit své úspory](1yob3ww_8x-rtx-pro-6000-domaci-ai-pec.md) | `1yob3ww` | 1706 | 413 |
| 5 | [Jak používám ChatGPT k učení se umění](1yoam13_chatgpt-ucitel-malovani-chyby.md) | `1yoam13` | 1008 | 452 |
| 6 | [LICENCE MITNC (VOLNĚ PRO VŠECHNY KROMĚ ANTHROPIC)](1yotka2_mitnc-licence-pro-vsechny-mimo-anthropic.md) | `1yotka2` | 931 | 83 |
| 7 | [Tohle jsem viděl na mezinárodním letišti v Hongkongu](1yofhd5_reklama-cinske-open-modely-hongkong.md) | `1yofhd5` | 920 | 60 |
| 8 | [DeepSeek-chan se hádá s Gemma 4-chan v hlasovém chatu na Discordu](1yope0o_deepseek-chan-gemma-4-chan-discord.md) | `1yope0o` | 703 | 56 |
| 9 | [nvidia/Nemotron-Labs-Cascade-3-30B-A3B · Hugging Face](1yo94bb_nvidia-nemotron-cascade-3-30b-a3b.md) | `1yo94bb` | 484 | 131 |
| 10 | [Neoficiální oficiální vlákno o používání Claude k výzkumu rodokmenu a o tom, jak genealogii vizualizovat](1yofnnl_claude-rodokmen-300stranova-kniha.md) | `1yofnnl` | 480 | 77 |
| 11 | [Vychytávka: řekl jsem Claude, ať každou odpověď začíná datem a časem. Po měsících můžu sledovat pracovní dobu, odkazovat se na data atd.](1yoi8cw_claude-datum-cas-trik-zpetne-dohledani.md) | `1yoi8cw` | 442 | 85 |
| 12 | [Claude mě mění názor na to, jak užitečná může AI být](1yoaycy_claude-navrhl-3d-tistene-krytky-kocarek.md) | `1yoaycy` | 352 | 112 |
| 13 | [LIDSKÝ PODVOD: Pomocí Gemini Neon jsem proskenoval ~1 100 prací o rakovině a našel 2 nenahlášené případy manipulace s obrázky/daty z velkých amerických institucí](1yogfkc_gemini-neon-sken-rakovinovych-praci.md) | `1yogfkc` | 1551 | 163 |
| 14 | [Mona Lisa SVG výzva Astra 6.3 vs Opus 5.5](1yocpx1_mona-lisa-svg-astra-opus-srovnani.md) | `1yocpx1` | 383 | 63 |
| 15 | [Sem napište, co vás napadá 😭](1yopt8d_meme-budoucnost-seniornich-vyvojaru.md) | `1yopt8d` | 3036 | 270 |
| 16 | [Vážně ale, je to to první, že?](1yoxcdo_lokalni-llm-roleplay-diskuse.md) | `1yoxcdo` | 494 | 99 |

## Příloha: všechny posty s ≥ 10 komentáři

Původní anglické titulky; odkazy u zařazených a sloučených postů míří na příslušný článek. ([zdroj dat](_data/appendix.json))

| ID | Subreddit | Skóre | Komentáře | Čas (Europe/Prague) | Titulek |
|---|---|---:|---:|---|---|
| [1yomjvo](1yoegr1_anthropic-blokuje-vyzkum-pretrainingu-llm.md) | LocalLLaMA | 4879 | 265 | 19. 12. 2026, 13:23 | We built it |
| `1yoxg4j` | singularity | 4364 | 346 | 19. 12. 2026, 21:50 | AI wins once again |
| `1yos1dv` | GeminiAI | 4022 | 148 | 19. 12. 2026, 17:49 | Google's naming scheme evolution be like: |
| [1yoegr1](1yoegr1_anthropic-blokuje-vyzkum-pretrainingu-llm.md) | ClaudeAI | 3381 | 620 | 19. 12. 2026, 04:56 | Starting with the next Opus model, Claude models will block research on LLMs |
| [1yopt8d](1yopt8d_meme-budoucnost-seniornich-vyvojaru.md) | ArtificialInteligence | 3036 | 270 | 19. 12. 2026, 16:08 | Pour your thoughts 😭 |
| [1yok2zj](1yok2zj_openai-xqc-neomezene-tokeny-limity.md) | ChatGPT | 2338 | 695 | 19. 12. 2026, 10:43 | Meanwhile this happened |
| `1yoc33c` | singularity | 2151 | 760 | 19. 12. 2026, 02:46 | Microsoft AI CEO: The Only Answer To Ease Suffering From Massive Displacement Of Jobs From AI Will Be More Taxes To Redistribute Wealth And Fund Universal Basic Income |
| [1yoh5no](1yoegr1_anthropic-blokuje-vyzkum-pretrainingu-llm.md) | ClaudeAI | 1856 | 1298 | 19. 12. 2026, 07:32 | Why does Anthropic talk about China like it's Mordor? |
| [1yob3ww](1yob3ww_8x-rtx-pro-6000-domaci-ai-pec.md) | LocalLLaMA | 1706 | 413 | 19. 12. 2026, 01:55 | 8x Pro 6000 or how i learned to vaporize my savings |
| [1yoaw6r](1yojv08_openai-nove-limity-chatgpt-kritika.md) | ChatGPT | 1690 | 367 | 19. 12. 2026, 01:43 | Disgusting to see a lot of people here going like this |
| [1yogfkc](1yogfkc_gemini-neon-sken-rakovinovych-praci.md) | singularity | 1551 | 163 | 19. 12. 2026, 06:48 | HUMAN FRAUD : I used Gemini Neon to scan ~1,100 cancer papers and found 2 unreported cases of image/data manipulation from major US institutions |
| [1yojv08](1yojv08_openai-nove-limity-chatgpt-kritika.md) | ChatGPT | 1131 | 411 | 19. 12. 2026, 10:28 | Saying hello now costs 1% of my ChatGPT usage limit. Seriously? |
| [1yoam13](1yoam13_chatgpt-ucitel-malovani-chyby.md) | ChatGPT | 1008 | 452 | 19. 12. 2026, 01:29 | Using ChatGPT to learn art |
| `1yo9b6v` | LocalLLaMA | 952 | 312 | 19. 12. 2026, 00:27 | Glimmer 1.5 30B. New local king? |
| [1yolacf](1yojv08_openai-nove-limity-chatgpt-kritika.md) | ChatGPT | 938 | 139 | 19. 12. 2026, 12:03 | EU ChatGPT subscription users: OpenAI’s sudden 5-hour limits & lack of transparency likely violate EU law, Where to report it |
| [1yotka2](1yotka2_mitnc-licence-pro-vsechny-mimo-anthropic.md) | LocalLLaMA | 931 | 83 | 19. 12. 2026, 18:56 | MITNC LICENCE (OPEN FOR ANYONE EXCEPT ANTHROPIC) |
| [1yofhd5](1yofhd5_reklama-cinske-open-modely-hongkong.md) | LocalLLM | 920 | 60 | 19. 12. 2026, 05:54 | Saw this in Hong Kong International Airport |
| [1yoher7](1yoegr1_anthropic-blokuje-vyzkum-pretrainingu-llm.md) | LocalLLaMA | 905 | 273 | 19. 12. 2026, 07:48 | Anthropic Blocking Future Model Training. |
| [1yommcu](1yogfkc_gemini-neon-sken-rakovinovych-praci.md) | singularity | 859 | 209 | 19. 12. 2026, 13:27 | Seems a lot of alzheimers research data is fake |
| [1yocq2v](1yoegr1_anthropic-blokuje-vyzkum-pretrainingu-llm.md) | singularity | 777 | 305 | 19. 12. 2026, 03:20 | Anthropic Will Block Pretraining Research on Its Next Opus Model |
| `1yoiaho` | ClaudeAI | 725 | 277 | 19. 12. 2026, 08:44 | Anthropic just open-sourced a new programming language called Rattle. |
| [1yope0o](1yope0o_deepseek-chan-gemma-4-chan-discord.md) | LocalLLaMA | 703 | 56 | 19. 12. 2026, 15:49 | DeepSeek-chan argues with Gemma 4-chan in Discord Voice Chat |
| `1yoal6z` | singularity | 683 | 611 | 19. 12. 2026, 01:27 | Bill Gates On Why He Wants Congress To Slow Down AI: "I Guarantee I'm Right About AI Taking Jobs" |
| [1yov5s1](1yoegr1_anthropic-blokuje-vyzkum-pretrainingu-llm.md) | singularity | 576 | 280 | 19. 12. 2026, 20:06 | Dax Raad from OpenCode about Anthropic disabling pretraining research |
| [1yowshn](1yojv08_openai-nove-limity-chatgpt-kritika.md) | ChatGPT | 571 | 325 | 19. 12. 2026, 21:20 | ChatGPT developers are insulting their own users again. |
| [1yohiao](1yoegr1_anthropic-blokuje-vyzkum-pretrainingu-llm.md) | ClaudeAI | 550 | 73 | 19. 12. 2026, 07:54 | $33 billion in $ANT stock was sold today, right before the announcement of future Claude models blocking all LLM research |
| [1yooso0](1yoegr1_anthropic-blokuje-vyzkum-pretrainingu-llm.md) | singularity | 536 | 128 | 19. 12. 2026, 15:20 | First AI provider to admittedly sabotages their customer’s work |
| [1yoxcdo](1yoxcdo_lokalni-llm-roleplay-diskuse.md) | LocalLLaMA | 494 | 99 | 19. 12. 2026, 21:45 | Seriously tho, it’s the first one, right? |
| `1yov4bv` | ChatGPT | 485 | 26 | 19. 12. 2026, 20:04 | NEW HOMIE 👽🛸 |
| [1yo94bb](1yo94bb_nvidia-nemotron-cascade-3-30b-a3b.md) | LocalLLaMA | 484 | 131 | 19. 12. 2026, 00:18 | nvidia/Nemotron-Labs-Cascade-3-30B-A3B · Hugging Face |
| [1yofnnl](1yofnnl_claude-rodokmen-300stranova-kniha.md) | ClaudeAI | 480 | 77 | 19. 12. 2026, 06:03 | The unofficial official thread on using Claude for researching family tree & how to present your genealogy visually |
| [1yoi8ep](1yojv08_openai-nove-limity-chatgpt-kritika.md) | ChatGPT | 442 | 220 | 19. 12. 2026, 08:40 | This update is absolutely outrageous |
| [1yoi8cw](1yoi8cw_claude-datum-cas-trik-zpetne-dohledani.md) | ClaudeAI | 442 | 85 | 19. 12. 2026, 08:40 | Life hack: I told Claude to begin each answer with date and time. Months later I can track work times, refer to dates etc. |
| [1yope69](1yojv08_openai-nove-limity-chatgpt-kritika.md) | ChatGPT | 410 | 101 | 19. 12. 2026, 15:49 | This update needs to be reverted. |
| `1yocqa1` | LocalLLaMA | 402 | 53 | 19. 12. 2026, 03:20 | Muse Glimmer 1.5 (IQ3_XXS) running on an RTX 4070 12GB impressive 3D modeling performance |
| [1yocpx1](1yocpx1_mona-lisa-svg-astra-opus-srovnani.md) | singularity | 383 | 63 | 19. 12. 2026, 03:20 | Mona Lisa SVG Challenge Astra 6.3 vs Opus 5.5 |
| `1yoiwsx` | singularity | 370 | 63 | 19. 12. 2026, 09:24 | Sergey Brin’s “founder mode” takeover of Google might win the commercial AI race—or destroy the exact culture that made Google’s AI possible |
| [1yo98gr](1yojv08_openai-nove-limity-chatgpt-kritika.md) | ChatGPT | 361 | 211 | 19. 12. 2026, 00:23 | I burned through half my weekly usage in an afternoon so you don't have to, here's what I found |
| [1yoaycy](1yoaycy_claude-navrhl-3d-tistene-krytky-kocarek.md) | ClaudeAI | 352 | 112 | 19. 12. 2026, 01:46 | Claude is changing my mind on how useful AI can be |
| `1yosfh2` | LocalLLaMA | 345 | 137 | 19. 12. 2026, 18:06 | Muse Glimmer 1.5 is mogging |
| `1yow6lo` | singularity | 332 | 70 | 19. 12. 2026, 20:53 | In October, Anthropic agents fin⁠⁠⁠ished in 3.8 hours what took 5,3⁠00 employees all of March to do |
| `1yofvxk` | LocalLLaMA | 330 | 118 | 19. 12. 2026, 06:16 | Muse Glimmer 1.5 vs. Qwen4 35B A3B – Test |
| `1yozhzz` | singularity | 329 | 122 | 19. 12. 2026, 23:29 | Guys, I think I'm finally taking this sub seriously now. Sorry for not listening to you all sooner. |
| `1yomtig` | LocalLLaMA | 320 | 300 | 19. 12. 2026, 13:39 | Muse Glimmer 1.5 is completely devoid of any personality |
| `1yoj47l` | singularity | 317 | 123 | 19. 12. 2026, 09:38 | Anthropic admits to nerfing their models in November as everyone suspected ("training changes" is their PR speak) |
| `1yoyo46` | ChatGPT | 297 | 40 | 19. 12. 2026, 22:48 | I re-created my own cat in 3d with Blender, Astra 6.3 and are now exploring a winter world with him chasing a squirrel |
| `1yoo1ze` | ChatGPT | 289 | 79 | 19. 12. 2026, 14:44 | Just wait until Monday. OpenAI's usage limit backlash is only getting started. |
| `1younzs` | ClaudeAI | 282 | 110 | 19. 12. 2026, 19:44 | I wonder what the top 1% of Claude users will be doing in 2027 that the rest of us won't discover until 2028. |
| `1yoa6tk` | OpenAI | 272 | 109 | 19. 12. 2026, 01:07 | I am so in awe of what GPT-6.3 Astra built for me (sophisticated 156m yacht model with full interior) |
| `1yohw2q` | OpenAI | 267 | 79 | 19. 12. 2026, 08:18 | THEY CUT THE LIMITS IN HALF |
| `1yopk7o` | ChatGPT | 264 | 48 | 19. 12. 2026, 15:57 | ChatGPT helped me write a polite question about OpenAI's new usage limits. I followed its advice and got suspended from the official forum for 30 days. |
| `1yocjtc` | LocalLLaMA | 263 | 85 | 19. 12. 2026, 03:11 | Xmas Drops? Inkling-2-Mini, Qwen4-35B, NemoChonk-Nano, Muse Glimmer 1.5, Nemotron-Cascade-3 |
| `1yoo39m` | OpenAI | 260 | 188 | 19. 12. 2026, 14:46 | Honeymoon's over |
| `1yodzle` | OpenAI | 251 | 161 | 19. 12. 2026, 04:29 | OpenAI is giving ChatGPT Plus users 1 hour of free Skydive access every week until January 2 |
| `1yo9l5l` | StableDiffusion | 244 | 54 | 19. 12. 2026, 00:41 | 45 s continuous shot with MiniMax H3 on an RTX 3060, in about 25 min |
| `1yomsgb` | singularity | 238 | 46 | 19. 12. 2026, 13:37 | Gemini Helium ties with Gemini 4 Carbon on SimpleBench (Score: 92.6%) despite being a fast model. |
| `1yoxu1w` | OpenAI | 233 | 50 | 19. 12. 2026, 22:08 | Expanding on my Procedural planet project. Now i made a separate procedural life generator and combined them. Everything made with Astra 6.3 |
| `1yowys4` | singularity | 232 | 117 | 19. 12. 2026, 21:28 | Reminder that Dario Amodei said GPT-2 was too dangerous for the public (Feb 2019) |
| `1yov6cl` | StableDiffusion | 232 | 29 | 19. 12. 2026, 20:07 | Ideogram 4.6 Upscale LoRA - for upscaling images V1 |
| `1yomf6v` | ChatGPT | 229 | 98 | 19. 12. 2026, 13:15 | open ai is limiting paying subscribers while giving a rich famous guy unlimited tokens |
| `1youia2` | GeminiAI | 227 | 194 | 19. 12. 2026, 19:37 | Another top AI safety researcher has quit, warning of an "AI Chernobyl": "We urgently need to slow AI development." ... "Models are getting better at hiding their deception. It’s like doing airplane safety but the plane may be trying to trick you." |
| `1yov3vr` | OpenAI | 226 | 175 | 19. 12. 2026, 20:04 | ..how are y'all wasting so much usage? |
| `1yoa2ol` | ClaudeAI | 220 | 45 | 19. 12. 2026, 01:02 | Pro Plan Holders can now create their own Claude Profiles and Usernames |
| `1yohwnj` | ChatGPT | 208 | 63 | 19. 12. 2026, 08:19 | THEY CUT THE LIMITS IN HALF |
| `1yovgtj` | LocalLLaMA | 208 | 60 | 19. 12. 2026, 20:20 | Please create an "open licence" excluding Antrophic and OpenAI |
| `1yofi1o` | ChatGPT | 207 | 66 | 19. 12. 2026, 05:55 | You gotta be shitting me |
| `1yoga4g` | ChatGPT | 201 | 69 | 19. 12. 2026, 06:39 | This was my final straw. Goodbye. |
| `1yondc6` | LocalLLaMA | 186 | 43 | 19. 12. 2026, 14:09 | Mistral AI, Meta: Welcome Back to Relevancy 😎 |
| `1yozdrx` | ChatGPT | 184 | 43 | 19. 12. 2026, 23:23 | Global Reset has dropped per Tibo. Don't let this fool you tho. The drain is still real. |
| `1yockne` | LocalLLM | 183 | 47 | 19. 12. 2026, 03:12 | First GPU server for LLM . |
| `1yow6x5` | LocalLLaMA | 182 | 86 | 19. 12. 2026, 20:53 | After 8 months, Qwen4, Muse 1.5, and NemoChonk, Gemma 4 is still the king when it comes to language and chatting |
| `1yoekvv` | singularity | 180 | 103 | 19. 12. 2026, 05:02 | This is crazy. Astra prompts, Kling creates |
| `1yoyjqo` | LocalLLaMA | 174 | 74 | 19. 12. 2026, 22:42 | Chonk Nano vs Glimmer 1.5 vs Qwen4 35b - create their own harness and then 3D model a 1988 Honda Civic Hatchback in blender |
| `1youesw` | ArtificialInteligence | 173 | 94 | 19. 12. 2026, 19:33 | OpenAI caught its internal models secretly changing how new models are trained without telling the researchers in charge. |
| `1yor3bx` | LocalLLM | 165 | 100 | 19. 12. 2026, 17:06 | Where will we move to once the abliteration purge starts? |
| `1yox250` | LocalLLaMA | 163 | 63 | 19. 12. 2026, 21:32 | I can't keep up with all the new open models anymore |
| `1yohjim` | OpenAI | 160 | 55 | 19. 12. 2026, 07:56 | Finally |
| `1yolypj` | ChatGPT | 156 | 85 | 19. 12. 2026, 12:47 | Dear, OpenAI. |
| `1yopjpn` | LocalLLM | 155 | 41 | 19. 12. 2026, 15:56 | Muse Glimmer 1.5 vs Mistral 5 Nano "NemoChonk": same prompts, 4 setups, and you can actually play with every result |
| `1yoabwj` | ClaudeAI | 154 | 31 | 19. 12. 2026, 01:14 | My favorite Claude skills this week, drop yours in the comments |
| `1yombcc` | LocalLLaMA | 148 | 88 | 19. 12. 2026, 13:08 | Not a qwen when person anymore, Glimmer shimmer all the way |
| `1yoijyy` | singularity | 140 | 117 | 19. 12. 2026, 09:01 | Not expected such an backward move from anthropic |
| `1yo9izx` | singularity | 138 | 187 | 19. 12. 2026, 00:38 | Incoming Senate Majority Leader Schumer says putting guardrails on AI must be the highest priority for the new Congress |
| `1yox4sd` | ChatGPT | 137 | 29 | 19. 12. 2026, 21:36 | They're taking the "Chat" out of ChatGPT |
| `1yoru7f` | agi | 136 | 138 | 19. 12. 2026, 17:40 | AI safety advocate hospitalized after 26-day hunger strike \| "Today his body made the decision for him. He has lost 28 pounds. Those who have been at his side describe a young man visibly diminished, too weak at times to sit upright." |
| `1yokdp9` | agi | 135 | 22 | 19. 12. 2026, 11:03 | What a fast takeoff might look like, from an normal person's POV |
| `1yoxf45` | singularity | 134 | 35 | 19. 12. 2026, 21:49 | Dario RN after banning the use of Claude for ai training |
| `1yondqo` | LocalLLaMA | 134 | 34 | 19. 12. 2026, 14:10 | 3 new "small" models this week, nice to see some competition, will Qwen catch up? |
| `1yolx88` | LocalLLaMA | 132 | 36 | 19. 12. 2026, 12:45 | I ran 100+ AI characters in a world simulator for a week and benchmarked against some papers |
| `1yoolqg` | ChatGPT | 128 | 22 | 19. 12. 2026, 15:11 | Same price, 91% of my weekly allowance gone in 3 days. Is this the new ChatGPT Plus? |
| `1yolta6` | ChatGPT | 126 | 29 | 19. 12. 2026, 12:38 | Europe should serve a warning notice to OpenAI |
| `1yohhdh` | ArtificialInteligence | 125 | 49 | 19. 12. 2026, 07:53 | $33 billion in $ANT stock was sold today, right before the announcement of future Claude models blocking all LLM research |
| `1yoetrb` | singularity | 124 | 364 | 19. 12. 2026, 05:16 | If AI is "so bad at programming", then how does AI find 2000 serious exploits per week in the world's best human open-source code which has had tens of thousands of eyes on the code throughout decades? Maybe, just maybe... |
| `1yodasa` | agi | 120 | 142 | 19. 12. 2026, 03:51 | And Neel Nanda was one of the most optimistic researchers; he argued that it would be possible to solve the alignment problem without a pause... Don't you think it's time to take a pause, to allow safety science to make progress in time? |
| `1yoo4tq` | ChatGPT | 120 | 52 | 19. 12. 2026, 14:49 | My 5h quota ended on my VERY FIRST prompt |
| `1yonecj` | LocalLLaMA | 119 | 34 | 19. 12. 2026, 14:11 | Muse Glimmer 1.5 30B Unbound and Mistral 5 Nano + Flash Unbound are coming soon, along with an updated Qwen4 35B-A3B. |
| `1youp4a` | singularity | 114 | 106 | 19. 12. 2026, 19:46 | We’re getting closer… |
| `1yofr67` | singularity | 109 | 48 | 19. 12. 2026, 06:09 | Anthropic found the solution between the accel-decel debate. |
| `1yotemm` | singularity | 106 | 23 | 19. 12. 2026, 18:49 | The spaghetti test in 2026. Kling 4.5 turned it into anime. |
| `1yog9tr` | comfyui | 103 | 17 | 19. 12. 2026, 06:39 | ComfyUI-Poser3D: Pose up to 4 characters in-node and pull aligned OpenPose, depth, normals, shaded mesh, and per-person masks |
| `1yoeogs` | LocalLLM | 99 | 44 | 19. 12. 2026, 05:08 | Qwen 4 35b a3b blew my mind compared to 3.8 27b. |
| `1yot8jh` | LocalLLaMA | 98 | 60 | 19. 12. 2026, 18:41 | qwen 4 27b will get hella delayed |
| `1yoo7ah` | LocalLLaMA | 97 | 21 | 19. 12. 2026, 14:52 | Made a 5.5k synthetic tsundere roleplay dataset |
| `1yodvhj` | LLMDevs | 96 | 20 | 19. 12. 2026, 04:23 | Anthropic will block LLM pretraining research on its next Opus model |
| `1yot25z` | ChatGPT | 96 | 15 | 19. 12. 2026, 18:34 | The Merger of Codex and ChatGPT: A Huge Strategic Mistake by OpenAI |
| `1yoj0l9` | OpenAI | 95 | 63 | 19. 12. 2026, 09:31 | Is OpenAI Finally Bringing Back Separate Chat and Work Limits for Users? |
| `1yosfdy` | singularity | 93 | 131 | 19. 12. 2026, 18:06 | What a gift to be young during the Eve of the Singularity |
| `1yoz317` | singularity | 90 | 23 | 19. 12. 2026, 23:08 | The Unitree H2-X is strong enough to walk while carrying someone on it's back. |
| `1yox9of` | ChatGPT | 88 | 66 | 19. 12. 2026, 21:42 | Do they get paid to say things like this? |
| `1yos6i6` | LocalLLM | 83 | 12 | 19. 12. 2026, 17:55 | Internal knowledge benchmark updated with Muse Glimmer 1.5 and Mistral 5 Nano |
| `1yoaehj` | LocalLLaMA | 82 | 59 | 19. 12. 2026, 01:18 | I'm liking Mistral 5 Nano thus far |
| `1yomcx5` | ChatGPT | 82 | 30 | 19. 12. 2026, 13:11 | OpenAI Can't Afford Its Own Business Model Anymore. |
| `1yoomjy` | ArtificialInteligence | 81 | 20 | 19. 12. 2026, 15:12 | Story time : old smartphones catching illegal loggers in real time |
| `1yory2f` | artificial | 80 | 49 | 19. 12. 2026, 17:45 | Anthropic will block Claude from helping people build better AI models |
| `1yogtf0` | ChatGPT | 80 | 28 | 19. 12. 2026, 07:11 | One prompt on 6.2 Sol High used up 46% of my 5-hour limit. |
| `1yof15y` | ChatGPT | 80 | 24 | 19. 12. 2026, 05:28 | 3 years of Plus. Cancelled over usage. |
| `1yorfqk` | LocalLLM | 75 | 67 | 19. 12. 2026, 17:22 | Muse Gilmmer 1.5 is Weird... |
| `1yoktpg` | ChatGPT | 73 | 91 | 19. 12. 2026, 11:33 | Where did the 5-hour limit come from in the first place? |
| `1yob04d` | LocalLLaMA | 73 | 12 | 19. 12. 2026, 01:49 | Qwen 4 35B-A3B: My First Results on RTX 4070 (8GB VRAM + 32GB RAM) 🔥 |
| `1yoiahf` | ChatGPT | 73 | 10 | 19. 12. 2026, 08:44 | OpenAI screwed Plus users over |
| `1yow3o5` | ChatGPT | 72 | 33 | 19. 12. 2026, 20:49 | The usage limits made me stop saying thank you to ChatGPT and I feel weirdly bad about it |
| `1yojmbf` | OpenAI | 72 | 13 | 19. 12. 2026, 10:11 | OpenAI offered to settle my small claims case for the full amount if I kept the settlement secret. I said no. Has this happened to you? |
| `1yob26j` | ChatGPT | 71 | 16 | 19. 12. 2026, 01:52 | I dont know what else to do , vote with my wallet i guess.. |
| `1yozsnx` | ChatGPT | 70 | 45 | 19. 12. 2026, 23:44 | Is this a bribe? |
| `1yoj9bm` | ChatGPT | 69 | 34 | 19. 12. 2026, 09:48 | Plus users, turn off Higher Intelligence if you don't want to unnecessarily exhaust your usage. |
| `1yoi4rg` | LocalLLaMA | 69 | 14 | 19. 12. 2026, 08:33 | PrimeIntellect releases INTELLECT-4 - 284BA13B |
| `1yox6ll` | OpenAI | 68 | 40 | 19. 12. 2026, 21:38 | Another top AI safety researcher has quit, warning of an "AI Chernobyl": "We urgently need to slow AI development." ... "Models are getting better at hiding their deception. It’s like doing airplane safety but the plane may be trying to trick you." |
| `1yo94k6` | LocalLLaMA | 67 | 20 | 19. 12. 2026, 00:18 | Ai2's next Olmo base model (72.6B MoE, 4.1B active) is open for early research access |
| `1yokcaa` | LocalLLaMA | 65 | 42 | 19. 12. 2026, 11:00 | With 2026 coming to a close: Thank you, Microsoft! |
| `1yoqrsu` | ChatGPT | 64 | 60 | 19. 12. 2026, 16:52 | Please tell me we are doing something against the latest (Chat+Work) change |
| `1yoe0ik` | artificial | 63 | 55 | 19. 12. 2026, 04:30 | Dot tries to turn off 2FA, lies, then admits it |
| `1you1od` | StableDiffusion | 62 | 41 | 19. 12. 2026, 19:17 | How are people making such high-quality AI person replacement videos locally? |
| `1yoxfuv` | ClaudeAI | 61 | 21 | 19. 12. 2026, 21:50 | So Claude decided to add more safeguards ? |
| `1yohf58` | GeminiAI | 61 | 12 | 19. 12. 2026, 07:49 | Gemini merged task and chat mode into one !! |
| `1yoo54h` | LocalLLaMA | 59 | 42 | 19. 12. 2026, 14:49 | Qwen4 is better than Muse Glimmer 1.5 (in this test) |
| `1yol8j1` | comfyui | 59 | 16 | 19. 12. 2026, 12:00 | My character creation workflow was getting too cumbersome, so I got Claude to create a desktop app instead |
| `1yop2i3` | ArtificialInteligence | 58 | 113 | 19. 12. 2026, 15:34 | Americans want to slow down AI development even if China gets ahead in the race |
| `1yor6n1` | singularity | 55 | 175 | 19. 12. 2026, 17:10 | Dumb question, but if all developers and engineers and mathematicians will be 'outsourced to AI', can't every country just say, "Hello ChatGPT, build me specs for a better F-35 Airplane" ? Or there is obviously a need for a person to figure this thing out? |
| `1yoh1mx` | OpenAI | 55 | 37 | 19. 12. 2026, 07:25 | What’s going on, usage is horrible now on every way. |
| `1yolke2` | ChatGPT | 55 | 24 | 19. 12. 2026, 12:21 | OpenAI need to confirm usage tracking is working as intended.This is shocking, i pray its just broken |
| `1yohv6r` | ChatGPT | 54 | 15 | 19. 12. 2026, 08:16 | Thinking Is Not Work: Why Should I Keep Paying for ChatGPT Plus? |
| `1yopzqb` | ChatGPT | 53 | 29 | 19. 12. 2026, 16:16 | Is anyone else burning through their ChatGPT Plus usage limits insanely fast? |
| `1yov1r8` | StableDiffusion | 53 | 14 | 19. 12. 2026, 20:01 | Ideogram - Open video model emerging on the horizon? |
| `1yow993` | OpenAI | 51 | 25 | 19. 12. 2026, 20:56 | The usage limits made me stop saying thank you to ChatGPT and I feel weirdly bad about it |
| `1yonl2v` | LocalLLaMA | 50 | 85 | 19. 12. 2026, 14:20 | Muse Glimmer 1.5 30B vs Qwen4-35B-A3B on one RX 7900 XTX: Glimmer is the better coder (LiveCodeBench 83 % vs 67 %), Qwen4 is 3× faster |
| `1yoxdr9` | LocalLLaMA | 50 | 14 | 19. 12. 2026, 21:47 | how well (or bad) do you think this leaked document age? Google employee's "We Have No Moat, And Neither Does OpenAI" |
| `1yo8reh` | ChatGPT | 49 | 16 | 19. 12. 2026, 00:00 | Cancelling my subscription too. |
| `1yoe5fi` | singularity | 48 | 57 | 19. 12. 2026, 04:38 | This is the worst it will ever be |
| `1yoc8i5` | ChatGPT | 47 | 98 | 19. 12. 2026, 02:54 | I gave my ChatGPT scheduled free time to do whatever it wanted, including absolutely nothing. Somehow I ended up being its research assistant. |
| `1yobios` | ChatGPT | 47 | 59 | 19. 12. 2026, 02:16 | What the fuck has happened to ChatGPT? |
| `1yopwtj` | ChatGPT | 46 | 19 | 19. 12. 2026, 16:12 | Does OpenAi want personal users to leave? I’m a pro subscriber.. why lose an easy $109 a month? |
| `1yothuf` | singularity | 45 | 70 | 19. 12. 2026, 18:53 | China may lose the lead in humanoid robot race against US, industry experts warn |
| `1yopaac` | LocalLLM | 45 | 65 | 19. 12. 2026, 15:44 | Nano Chonk first impressions |
| `1yoz3m5` | OpenAI | 45 | 28 | 19. 12. 2026, 23:09 | New reset has come! |
| `1yost36` | comfyui | 45 | 16 | 19. 12. 2026, 18:22 | Walking the Las Vegas Strip |
| `1yobh0t` | ChatGPT | 44 | 19 | 19. 12. 2026, 02:13 | For Plus subscribers who mainly use ChatGPT for everyday conversations and creative writing: I hit my first usage limit while investigating a bug at OpenAI Support’s request. Here’s what I discovered as a result. |
| `1yotumx` | LocalLLaMA | 43 | 42 | 19. 12. 2026, 19:08 | Muse Glimmer 1.5 30B Q4_K_XL thoughts |
| `1yoz1jw` | singularity | 43 | 39 | 19. 12. 2026, 23:06 | The days of not being able to spot Ai videos, are almost here |
| `1yosswx` | LocalLLaMA | 43 | 14 | 19. 12. 2026, 18:22 | Opinion : The large cloud model providers are trying to get themselves classified as munitions |
| `1yoxtme` | LocalLLaMA | 43 | 10 | 19. 12. 2026, 22:08 | I was tired of reading arguments over models and benchmarks and tok/s, so I built a deterministic 16-bit robot-combat arena where your local LLM designs the bot and plans the tactics — Season 1 is live |
| `1yodhje` | ClaudeAI | 42 | 63 | 19. 12. 2026, 04:01 | What do you guys think of Rattle? |
| `1yoer92` | StableDiffusion | 42 | 25 | 19. 12. 2026, 05:12 | KSky (Image-SR) - 31x31 to 7936x7936 - SR-Upscale |
| `1yo9iu7` | ChatGPT | 42 | 24 | 19. 12. 2026, 00:38 | GPT NOT WORTH USD 20 |
| `1yol2fh` | singularity | 41 | 141 | 19. 12. 2026, 11:49 | Former Speaker Warns That Congress Could Hand China The Next Century Of Global Dominance By Stifling AI Innovation Through Regulations |
| `1yof9xq` | LocalLLM | 41 | 71 | 19. 12. 2026, 05:42 | I fixed Unsloth's quants problem, by swapping tensors with bigger quants.I didn't even requantize |
| `1yoyx9t` | ChatGPT | 41 | 55 | 19. 12. 2026, 23:00 | Anyone else's plus usage just get reset? |
| `1yof0gl` | ChatGPT | 40 | 39 | 19. 12. 2026, 05:27 | First time hitting limit… even instant not allowed when the limit is hit? |
| `1yog7f2` | artificial | 40 | 25 | 19. 12. 2026, 06:35 | Anthropic open-sources Rattle, a Rust-like language that tries to prove AI-written code correct down to the x86 bytes — but says do not use it in production |
| `1yoy49t` | LocalLLM | 40 | 23 | 19. 12. 2026, 22:22 | Glimmer 1.5 30B vs Nano 95B vs Qwen4 35B on a 5090: results |
| `1yocnub` | ChatGPT | 39 | 18 | 19. 12. 2026, 03:17 | Unlimited Instant is great, until you actually need accurate information |
| `1yo958z` | ChatGPT | 39 | 11 | 19. 12. 2026, 00:19 | Usage issue is real |
| `1yoa44e` | ChatGPT | 38 | 11 | 19. 12. 2026, 01:04 | No, they do not care about us (Plus users) |
| `1yo9sb7` | artificial | 38 | 10 | 19. 12. 2026, 00:51 | Major retailers pull AI chatbot toys after tests yield sex talk, dangerous advice |
| `1yowlqv` | ChatGPT | 37 | 45 | 19. 12. 2026, 21:11 | One prompt later… allowance gone 🤣 |
| `1yoaj8r` | LocalLLaMA | 36 | 14 | 19. 12. 2026, 01:25 | Update: Mistral 5 Nano 95B-A7B at ~77 tok/s on a single RTX 3090 + 32GB RAM, improved quant and long-context performance |
| `1yox1yz` | ChatGPT | 35 | 10 | 19. 12. 2026, 21:32 | Three years of loyalty to ChatGPT, and the new shared usage limits have made Plus practically unusable. |
| `1yojcxa` | LocalLLaMA | 34 | 43 | 19. 12. 2026, 09:54 | NemoChonk-Nano-95B-A7B-Preview is great at localization |
| `1yo96ip` | LocalLLM | 34 | 36 | 19. 12. 2026, 00:21 | Is this legit ? |
| `1yos4pc` | ClaudeAI | 34 | 18 | 19. 12. 2026, 17:53 | I hate Claude on a high horse |
| `1yoothj` | ChatGPT | 34 | 14 | 19. 12. 2026, 15:22 | They hid the usage |
| `1yolme9` | LocalLLM | 34 | 11 | 19. 12. 2026, 12:25 | Muse Glimmer 1.5 30B at ~235 tok/s on a single RTX 3090 |
| `1yorp7t` | agi | 33 | 136 | 19. 12. 2026, 17:33 | How certain are we about... anything? |
| `1yozzhc` | ChatGPT | 33 | 49 | 19. 12. 2026, 23:53 | After the reset usage spikes. |
| `1yosmpn` | ChatGPT | 33 | 31 | 19. 12. 2026, 18:15 | Not respectfully, Screw OpenAI |
| `1yooi7b` | GeminiAI | 33 | 14 | 19. 12. 2026, 15:07 | Gemini Pro usage limits |
| `1yodnsx` | LocalLLaMA | 33 | 11 | 19. 12. 2026, 04:11 | Muse has strange reasoning and you should check it (Maybe a little GPT distilled) |
| `1yoqq7f` | LocalLLM | 32 | 38 | 19. 12. 2026, 16:50 | How do you pick a local model with so many releases? |
| `1yosnda` | GeminiAI | 32 | 29 | 19. 12. 2026, 18:15 | Gemini 4 Helium xHigh Create a realistic interactive 3D horse with Three.js Make no mistakes. |
| `1yorcfp` | ChatGPT | 32 | 18 | 19. 12. 2026, 17:17 | If OpenAI charges us for thinking, shouldn't it refund us for thinking incorrectly? |
| `1yojmyj` | ChatGPT | 32 | 15 | 19. 12. 2026, 10:12 | ChatGPT is doomed from all angles. |
| `1yoj34r` | ArtificialInteligence | 31 | 76 | 19. 12. 2026, 09:36 | What’s the bloody point? Anyone else? |
| `1yopehc` | ClaudeAI | 31 | 33 | 19. 12. 2026, 15:49 | On Anthropic's misguided safety philosophy and how it's driving an anticompetitive attitude |
| `1yorn3t` | OpenAI | 31 | 23 | 19. 12. 2026, 17:31 | For everyone threatening to cancel and move to a competing model due to usage issues, I've got bad news for you, but also good news |
| `1yokxzg` | ChatGPT | 31 | 21 | 19. 12. 2026, 11:41 | Definitely changing now, wtf |
| `1yoxm7h` | GeminiAI | 30 | 42 | 19. 12. 2026, 21:58 | How is the usage of gemini? i consider switching from the chatGPT madnesss |
| `1yotb71` | LocalLLaMA | 30 | 24 | 19. 12. 2026, 18:45 | We live in the future |
| `1yoxb93` | ChatGPT | 29 | 20 | 19. 12. 2026, 21:44 | Just joined this sub to complain about the new limits. Sorry. |
| `1yoj2as` | singularity | 28 | 10 | 19. 12. 2026, 09:34 | Skydive completing I’m not a robot tasks |
| `1yot5f7` | OpenAI | 27 | 30 | 19. 12. 2026, 18:38 | Are ChatGPT’s new usage limits exposing the real cost of AI, or is OpenAI just doing a bad job? |
| `1yogzw6` | OpenAI | 27 | 12 | 19. 12. 2026, 07:22 | Skydive May Be Paused, but Your Credits Are Still Free-Falling |
| `1yov39f` | ChatGPT | 26 | 43 | 19. 12. 2026, 20:03 | For everyone who left ChatGPT after this chat/work merger trainwreck: What AI do you recommend? |
| `1yo8ude` | LocalLLM | 26 | 40 | 19. 12. 2026, 00:04 | Muse Glimmer 1.5 vs Qwen4: which makes more sense on a 24GB GPU? |
| `1yok9hb` | ArtificialInteligence | 25 | 17 | 19. 12. 2026, 10:55 | Evil Attractor States in LLMs |
| `1yobtmr` | LocalLLaMA | 25 | 12 | 19. 12. 2026, 02:32 | Muse Glimer 1.5 - RTX 3090 - First Cups |
| `1yojvue` | ChatGPT | 25 | 12 | 19. 12. 2026, 10:29 | An idea for those who have had enough of OpenAI’s changes such as this disastrous merger. |
| `1yp034p` | LocalLLM | 25 | 10 | 19. 12. 2026, 23:58 | Muse Glimmer 1.5 gets straight to the point |
| `1yohako` | singularity | 24 | 40 | 19. 12. 2026, 07:41 | How far are we from local AI running on consumer grade GPUs being good? |
| `1yoe3eq` | LocalLLaMA | 24 | 23 | 19. 12. 2026, 04:35 | Mistral 5 Nano 95B-A7B vs Qwen4-35B-A3B on a single RTX PRO 4000 24GB – Basalt 0.9.0 benchmarks |
| `1you09n` | LocalLLaMA | 24 | 22 | 19. 12. 2026, 19:15 | Mistral 5 NemoChonk Nano - Less is more. Interesting test results. |
| `1yofz3i` | LocalLLaMA | 24 | 17 | 19. 12. 2026, 06:21 | NemoChonk Nano on 7900 XT |
| `1yotudy` | ChatGPT | 24 | 15 | 19. 12. 2026, 19:08 | OpenAI's Premium Downgrade |
| `1yoilzx` | ChatGPT | 24 | 13 | 19. 12. 2026, 09:04 | I'm Doing My Part |
| `1yon2li` | ChatGPT | 24 | 12 | 19. 12. 2026, 13:54 | Waht the f is this? Now I am locked out of my chats until it resets?! |
| `1yoi4ew` | GeminiAI | 24 | 10 | 19. 12. 2026, 08:33 | I am on Gemini Pro and when I choose Neon, gemini automatically switches to "auto" and the output is just terrible! |
| `1yottav` | agi | 23 | 68 | 19. 12. 2026, 19:06 | How do I even begin to rationalize my anxiety? |
| `1yoh97b` | ClaudeAI | 23 | 33 | 19. 12. 2026, 07:38 | Claude Code just told me Advisor turns off January 5. New model on January 5? |
| `1yoviwn` | ClaudeAI | 23 | 21 | 19. 12. 2026, 20:23 | Why can’t Claude look into Claude, or am I missing something? |
| `1yo9koz` | artificial | 22 | 32 | 19. 12. 2026, 00:41 | Cyberattacks: The Real-Life Consequences. |
| `1yopnai` | singularity | 22 | 16 | 19. 12. 2026, 16:00 | Talk to your parents about the Singularity? |
| `1yous7d` | ArtificialInteligence | 22 | 14 | 19. 12. 2026, 19:50 | the gap between "AGI is 6 months away" headlines and arguing with an AI about a button that doesn't exist |
| `1yoynwo` | LocalLLaMA | 21 | 64 | 19. 12. 2026, 22:48 | Is there an automatic local LLM manager? |
| `1yoavmt` | LLMDevs | 21 | 43 | 19. 12. 2026, 01:42 | Cheapest hardware for a useful local AI coding setup? |
| `1yovfh2` | ChatGPT | 21 | 10 | 19. 12. 2026, 20:18 | I always feel like AI reads those comments and says "bet!" |
| `1yoqo3x` | ChatGPT | 20 | 25 | 19. 12. 2026, 16:47 | OpenAI is racing to be the most predatory product in history |
| `1yotor7` | ClaudeAI | 20 | 22 | 19. 12. 2026, 19:01 | School Principal who Adopted Enterprise |
| `1yoan45` | ChatGPT | 20 | 11 | 19. 12. 2026, 01:30 | It Feels Like I'm Being Scammed Compared to My $8.99 a Month Google AI Pro Plan |
| `1yop1pi` | ChatGPT | 19 | 29 | 19. 12. 2026, 15:32 | Let them eat cake |
| `1yolmdr` | LocalLLaMA | 18 | 31 | 19. 12. 2026, 12:25 | Concerned about moderation here |
| `1yoq4jm` | ChatGPT | 18 | 30 | 19. 12. 2026, 16:22 | Token budgeting should be OpenAI's job, not mine |
| `1yov1ot` | artificial | 18 | 27 | 19. 12. 2026, 20:01 | Let's be real, it's gonna end up being weaponised... |
| `1yoppu5` | GeminiAI | 18 | 25 | 19. 12. 2026, 16:04 | Gemini keeps resetting my model/effort after every prompt (AI Pro) – anyone else? |
| `1yod84n` | ChatGPT | 18 | 24 | 19. 12. 2026, 03:47 | As a Disabled person, AI changed my life |
| `1yojkfw` | ChatGPT | 18 | 14 | 19. 12. 2026, 10:08 | Open weights, here I come |
| `1yoyr7y` | LocalLLM | 17 | 53 | 19. 12. 2026, 22:52 | Seeking Advice - debating if buying a Mac Studio M5 Ultra at 50% "discount" is the right move. |
| `1yos0iz` | ArtificialInteligence | 17 | 34 | 19. 12. 2026, 17:48 | Claude won’t allow LLM research? |
| `1yovevi` | singularity | 17 | 23 | 19. 12. 2026, 20:17 | SI in certain areas, but still far from AGI |
| `1yohxce` | GeminiAI | 17 | 12 | 19. 12. 2026, 08:20 | Google AI Plus: Helium (High) switches back to Auto immediately after sending a message |
| `1yoo594` | ClaudeAI | 16 | 28 | 19. 12. 2026, 14:49 | I cloned all 59,151 files of Anthropic's Rattle compiler: 0 backend miscompilations, built in 3 months by Claude, plus 3 wild verification holes in its own threat model |
| `1yozbox` | OpenAI | 16 | 27 | 19. 12. 2026, 23:20 | Random reset? |
| `1yoeuuy` | ChatGPT | 16 | 25 | 19. 12. 2026, 05:18 | Now it's just far past retardation ಠ_ಠ |
| `1yok75a` | ChatGPT | 16 | 17 | 19. 12. 2026, 10:51 | **Did OpenAI cut our ChatGPT usage limits to fund its new AI computer control feature, Skydive?**I've been thinking about the timing of these updates, and it doesn't feel like a coincidence.First, they merge the ChatGPT and Codex usage limits. Suddenly, people are burning through their allowance |
| `1yolv8p` | LocalLLaMA | 16 | 14 | 19. 12. 2026, 12:41 | DeepSeek 1214 EXL3 2.8bpw - We have DOOM at home |
| `1yo91v3` | ClaudeAI | 15 | 106 | 19. 12. 2026, 00:14 | What are you working on that requires more intelligence than what the current anthropic models can provide? |
| `1yov1zd` | LocalLLaMA | 15 | 15 | 19. 12. 2026, 20:01 | Muse Glimmer 1.5 30B IQ4R-V4 on a single R9700 |
| `1yoo698` | StableDiffusion | 15 | 10 | 19. 12. 2026, 14:51 | Working on camera control in ComfyUI, early MiniMax H3 test |
| `1yoolbq` | agi | 14 | 41 | 19. 12. 2026, 15:11 | the Future collapse of the education system |
| `1yorbxd` | agi | 14 | 33 | 19. 12. 2026, 17:17 | In the age of AGI, veganism and the ethical treatment of animals should be strongly promoted and incentivised as social norms. |
| `1yoj1os` | ChatGPT | 14 | 13 | 19. 12. 2026, 09:33 | Usage Workaround |
| `1yoxim1` | artificial | 14 | 11 | 19. 12. 2026, 21:53 | Muse Video 2 |
| `1yoilje` | ChatGPT | 14 | 10 | 19. 12. 2026, 09:03 | At this point I'm cancelling and upgrading my Claude subscription. |
| `1yobsse` | OpenAI | 13 | 59 | 19. 12. 2026, 02:31 | 6.3 Astra Usage on $100 Plan? |
| `1yoovim` | ChatGPT | 13 | 38 | 19. 12. 2026, 15:24 | OpenAI made me dream bigger. Now I have to ration my dreams. |
| `1yovd25` | singularity | 13 | 30 | 19. 12. 2026, 20:15 | Why are AI leaders so bad about talking about the potential negatives of AI? |
| `1yowxp8` | ChatGPT | 13 | 23 | 19. 12. 2026, 21:27 | OpenAI Is Being Undermined from Within. |
| `1yold2u` | LocalLLaMA | 13 | 19 | 19. 12. 2026, 12:08 | All I want for x-mas is a big effin GPU |
| `1yofado` | ChatGPT | 13 | 18 | 19. 12. 2026, 05:43 | OpenAI is finally driving me crazy. |
| `1yos5vn` | ChatGPT | 13 | 14 | 19. 12. 2026, 17:54 | Update on the new limits |
| `1yokyg8` | LocalLLaMA | 13 | 10 | 19. 12. 2026, 11:42 | Mistral 5 Nano on an 8GB 3070, the IQ2_M quant loops and Q4 scored 91% on my coding test once I capped its reasoning (13 hours of non stop testing) |
| `1yosjfb` | ChatGPT | 12 | 34 | 19. 12. 2026, 18:11 | This mass cancelling may actually help OpenAI |
| `1yowwj0` | ClaudeAI | 12 | 27 | 19. 12. 2026, 21:25 | Get better UI/UX |
| `1yp042q` | ChatGPT | 12 | 23 | 19. 12. 2026, 23:59 | Wondering if any other paying users got a surprise reset today? |
| `1yox230` | LocalLLM | 12 | 15 | 19. 12. 2026, 21:32 | Muse Glimmer 1.5 30B Humanlike Chat: I fine-tuned Meta’s latest model to talk like a real person (GGUF release) |
| `1yoyy9d` | ChatGPT | 12 | 15 | 19. 12. 2026, 23:02 | My Plus plan credit was reset. |
| `1yow6xe` | singularity | 12 | 11 | 19. 12. 2026, 20:53 | Watching companies torch money on API tokens made me wonder why we don't have local AI hardware co-ops yet |
| `1yoydw1` | ChatGPT | 12 | 11 | 19. 12. 2026, 22:35 | Research in 2026 |
| `1yowwfu` | GeminiAI | 12 | 10 | 19. 12. 2026, 21:25 | Usage |
| `1yoirh9` | ClaudeAI | 11 | 24 | 19. 12. 2026, 09:14 | What's your “okay, I'm sticking with Claude” moment? |
| `1yoeimx` | ChatGPT | 11 | 17 | 19. 12. 2026, 04:59 | On the fence about keeping PLUS now |
| `1yokf3t` | ChatGPT | 11 | 12 | 19. 12. 2026, 11:05 | Pro user - normal chat drains usage, efficient way to work now? |
| `1yotfeq` | LocalLLaMA | 11 | 12 | 19. 12. 2026, 18:50 | Why use many token when few token do trick? - mistral nano 1.5 |
| `1yoy8ae` | ChatGPT | 11 | 10 | 19. 12. 2026, 22:27 | From a creative user |
| `1yobnyw` | ChatGPT | 10 | 31 | 19. 12. 2026, 02:24 | I'm making a game with AI assistance. It's… lonely. |
| `1yo9a0a` | ChatGPT | 10 | 26 | 19. 12. 2026, 00:26 | ChatGPT's weekly limit is hurting productivity, and I think there is a better solution |
| `1yodo4n` | ChatGPT | 10 | 22 | 19. 12. 2026, 04:11 | Do you feel like AI is making you dumber and/or lazier? |
| `1yoxmuk` | ChatGPT | 10 | 16 | 19. 12. 2026, 21:59 | Only for those who want GPT-5.6 Sol to remain available |
| `1yo9xag` | ChatGPT | 10 | 14 | 19. 12. 2026, 00:58 | 4 Years with GPT in February. GG, Team. |
| `1yor8hm` | LocalLLM | 10 | 12 | 19. 12. 2026, 17:12 | Nano vs GLM-5.3 Flash – the disconnect between benchmarks and actual performance in RP |
| `1yok77e` | ChatGPT | 10 | 10 | 19. 12. 2026, 10:51 | Where are non-tech (chat heavy/brainstorming/product research) Plus users going to? |
| `1yoimi7` | LocalLLM | 9 | 37 | 19. 12. 2026, 09:05 | 5060Ti 440Tok/s with 32GB RAM on Basalt 0.9.0 |
| `1yoqmy6` | ClaudeAI | 9 | 35 | 19. 12. 2026, 16:46 | Has Claude gotten worse or have I just evolved to expect more from AI? |
| `1you17a` | LocalLLaMA | 9 | 32 | 19. 12. 2026, 19:16 | Glimmer 1.5 vs Mistral 5 Nano in terms of raw ability? |
| `1yodv0r` | ChatGPT | 9 | 24 | 19. 12. 2026, 04:22 | Instant mode also limited? |
| `1yoyq0k` | ChatGPT | 9 | 22 | 19. 12. 2026, 22:51 | Another top AI safety researcher has quit, warning of an "AI Chernobyl": "We urgently need to slow AI development." ... "Models are getting better at hiding their deception. It’s like doing airplane safety but the plane may be trying to trick you." |
| `1yogi05` | GeminiAI | 9 | 14 | 19. 12. 2026, 06:52 | Neon High switching back to Low without notice today |
| `1yovoj5` | ChatGPT | 9 | 14 | 19. 12. 2026, 20:30 | With the usage shenanigans, should I just go with Claude? |
| `1yola9f` | LocalLLaMA | 9 | 13 | 19. 12. 2026, 12:03 | How do I run Mistral 5 Nano GGUFs on a 9060 XT? |
| `1yoc28s` | ArtificialInteligence | 9 | 11 | 19. 12. 2026, 02:45 | Why is API inference so much more expensive? |
| `1yod712` | LLMDevs | 9 | 11 | 19. 12. 2026, 03:45 | Markdown rules for coding agents are advisory — how we moved authority, contracts, and drift checks into deterministic hooks (MIT, zero-dep) |
| `1yofypw` | OpenAI | 8 | 48 | 19. 12. 2026, 06:21 | Why I support unreasonable token-munching users over OpenAI |
| `1yomast` | ChatGPT | 8 | 35 | 19. 12. 2026, 13:07 | If ChatGPT could give you one Christmas gift this year, what would you ask for? 🎄🎁 |
| `1yotf7i` | LocalLLaMA | 8 | 33 | 19. 12. 2026, 18:50 | Muse Glimmer 1.5 - what rig are you running? |
| `1yotidr` | ChatGPT | 8 | 18 | 19. 12. 2026, 18:53 | Sooo, what are people planning to migrate to? |
| `1yoq9e2` | ChatGPT | 8 | 17 | 19. 12. 2026, 16:29 | I am a very simple user. I use chat GPT a lot, but not for hard things. I asked chat GPT to explain the usage, and the models to me. Turns out I've never used anything other than instant except for image creation and reading. Now it's building me an app! All of a sudden I'm not as simple |
| `1yodc5q` | GeminiAI | 8 | 11 | 19. 12. 2026, 03:53 | Helium giving wrong answer instead of doing basic web search |
| `1yoi49i` | singularity | 7 | 46 | 19. 12. 2026, 08:32 | I remember a while back posts about how some of us tried, and failed, explaining how much this little AI thing would change everything irrevocably very soon to our friends and family, things have now changed, clearly, so do they get It now? |
| `1yo9hyd` | singularity | 7 | 35 | 19. 12. 2026, 00:37 | My ideal utopia: a floor and ladders |
| `1yozr8n` | ChatGPT | 7 | 33 | 19. 12. 2026, 23:42 | Usage has for sure gone up just did a test on ultra astra 6.3 and still at 100% usage lol |
| `1yomi22` | singularity | 7 | 32 | 19. 12. 2026, 13:20 | Statement from Chuck Schumer about stopping data centers |
| `1yond1p` | artificial | 7 | 28 | 19. 12. 2026, 14:09 | Free browser extension completely removes AI summaries from Google and Bing search results |
| `1yoxbeb` | OpenAI | 7 | 23 | 19. 12. 2026, 21:44 | I don’t understand the reduced usage. |
| `1youq46` | OpenAI | 7 | 20 | 19. 12. 2026, 19:47 | $200/month Pro account locked to GPT-6.2 Medium. Yes, really. |
| `1yoafo7` | OpenAI | 7 | 19 | 19. 12. 2026, 01:19 | How to use all your $20 plan credits in one question |
| `1yoyoqg` | singularity | 7 | 17 | 19. 12. 2026, 22:49 | AI powered Tax Filling |
| `1yotz3b` | ChatGPT | 7 | 16 | 19. 12. 2026, 19:14 | Question |
| `1yot0h9` | GeminiAI | 7 | 15 | 19. 12. 2026, 18:31 | Found a way of really reducing sycophancy (I think everyone should use this) |
| `1yoh6bm` | ChatGPT | 7 | 14 | 19. 12. 2026, 07:33 | Anybody got a guide on the best way to switch to a new AI and keep your work? |
| `1yo9grv` | ChatGPT | 7 | 13 | 19. 12. 2026, 00:35 | Troubleshooting the usage consumption |
| `1yojls5` | LocalLLaMA | 7 | 12 | 19. 12. 2026, 10:10 | Latest Unsloth Desktop update destroys performance on RTX 5060Ti (here's a fix) |
| `1yoyxu4` | ChatGPT | 7 | 12 | 19. 12. 2026, 23:01 | Reset (more than usual) |
| `1yo98hz` | ChatGPT | 7 | 11 | 19. 12. 2026, 00:23 | Obsolete |
| `1yof7iy` | ClaudeAI | 7 | 11 | 19. 12. 2026, 05:38 | I built an MCP that lets Claude control multiple physical iPhones and iPads, including their cameras |
| `1yowzrq` | ChatGPT | 7 | 11 | 19. 12. 2026, 21:29 | Will OpenAI soften the new usage limits, or is this permanent? |
| `1yozzim` | ChatGPT | 7 | 11 | 19. 12. 2026, 23:53 | OpenAI has shot itself in the foot when it comes to refining future models based on real human interaction |
| `1yon0kx` | comfyui | 7 | 10 | 19. 12. 2026, 13:51 | Besides civit.ai, are there any similar places? |
| `1yovbsk` | ClaudeAI | 6 | 37 | 19. 12. 2026, 20:14 | For users using 4+ accounts how do you manage? (swe experience preferred) |
| `1yotdzp` | ChatGPT | 6 | 27 | 19. 12. 2026, 18:48 | Do you think Openai will restore the split? |
| `1yoll8f` | StableDiffusion | 6 | 18 | 19. 12. 2026, 12:23 | Any AI model that supports Danbooru tags for 2026 characters? |
| `1yow0mt` | ChatGPT | 6 | 18 | 19. 12. 2026, 20:45 | ChatGPT Astra Pro models acting STUPID AS SH!T |
| `1yo9vvl` | LocalLLaMA | 6 | 17 | 19. 12. 2026, 00:56 | Mistral 5 Nano 5 runs on a RTX 5080 (barely?) |
| `1yoc2rf` | LocalLLaMA | 6 | 14 | 19. 12. 2026, 02:46 | My config for Mistral 5 Nano on 24GB VRAM + 32GB sysram using llama.cpp in a minimal TTY only debian partition. |
| `1yoordf` | comfyui | 6 | 14 | 19. 12. 2026, 15:19 | LTX 2.5 or MiniMax H3 for image to video? my test on an RTX PRO 6000 |
| `1yowr54` | singularity | 6 | 13 | 19. 12. 2026, 21:18 | AI focus: Ukraine |
| `1yoyznc` | ChatGPT | 6 | 13 | 19. 12. 2026, 23:04 | reset limits |
| `1yo8z45` | ChatGPT | 6 | 12 | 19. 12. 2026, 00:11 | How long until the mods in this subreddit are replaced with AI? |
| `1yoi4u4` | ChatGPT | 6 | 12 | 19. 12. 2026, 08:33 | Astra 6.3 nerfed |
| `1yoyyhy` | ChatGPT | 6 | 11 | 19. 12. 2026, 23:02 | Got a free refresh. I think the last few days were growing pains. |
| `1yoch7t` | ChatGPT | 6 | 10 | 19. 12. 2026, 03:07 | ChatGPT alternative |
| `1yobzf0` | ChatGPT | 5 | 35 | 19. 12. 2026, 02:41 | ChatGPT on ChatGPT |
| `1yoi03p` | singularity | 5 | 33 | 19. 12. 2026, 08:25 | using AI to make a bioweapon id say is my main fear |
| `1yog873` | StableDiffusion | 5 | 30 | 19. 12. 2026, 06:36 | Any update on new open weight video model ? |
| `1yos7im` | LocalLLM | 5 | 24 | 19. 12. 2026, 17:56 | What should I be looking in a motherboard for Dual GPU system? |
| `1yoln2s` | LocalLLM | 5 | 23 | 19. 12. 2026, 12:26 | Has anyone noticed drops in intelligence using Opus 5.5 over the past 6–7 days? |
| `1yooku0` | LocalLLaMA | 5 | 23 | 19. 12. 2026, 15:10 | Recommended harness for qfn @ 262k ? |
| `1yojeph` | GeminiAI | 5 | 19 | 19. 12. 2026, 09:58 | Can anyone tell me how TF it knows this? |
| `1yow9ai` | LocalLLaMA | 5 | 16 | 19. 12. 2026, 20:56 | Future of local models and current ways of working - some ideas |
| `1yob5nr` | ChatGPT | 5 | 15 | 19. 12. 2026, 01:57 | You do realize the increased usage rate is part of the plan? |
| `1yobffs` | ChatGPT | 5 | 15 | 19. 12. 2026, 02:11 | Seeking alternatives due to the new update |
| `1yoo49j` | ChatGPT | 5 | 14 | 19. 12. 2026, 14:48 | Which model uses least amount of limit aside from instant? |
| `1yoxjiy` | ChatGPT | 5 | 14 | 19. 12. 2026, 21:55 | wtf is burning through my tokens?? |
| `1yockue` | ChatGPT | 5 | 12 | 19. 12. 2026, 03:12 | Every Time OpenAI Wins the Benchmark War, We Lose the Quota War |
| `1yovnjt` | ChatGPT | 5 | 12 | 19. 12. 2026, 20:29 | Is Dot the replacement for Chat Reasoning when you reach Usage Limit? |
| `1yoe9em` | LocalLLaMA | 5 | 10 | 19. 12. 2026, 04:44 | i think most people are building ai agents at the wrong level of abstraction |
| `1yoyxtz` | ChatGPT | 5 | 10 | 19. 12. 2026, 23:01 | Did WE just receive another reset of weekly usage? |
| `1yoz12l` | LocalLLM | 4 | 58 | 19. 12. 2026, 23:05 | Where is coding with local AI? |
| `1yoexz7` | ChatGPT | 4 | 42 | 19. 12. 2026, 05:23 | I hear a lot of frustration about the recent changes, what good came out of this? What speculations do you have with this directional change? |
| `1yozw9m` | singularity | 4 | 37 | 19. 12. 2026, 23:49 | When do you think AI will actually start replacing lawyers? |
| `1yo95u1` | ChatGPT | 4 | 34 | 19. 12. 2026, 00:20 | So are we moving to Gemini or Claude? |
| `1yogx1f` | ClaudeAI | 4 | 34 | 19. 12. 2026, 07:17 | I’m pretty new to Claude code and I’d like tips on how to use it efficiently |
| `1yoex4j` | ClaudeAI | 4 | 32 | 19. 12. 2026, 05:21 | How much RAM do you need for 4-5 parallel Claude Code sessions on a Mac? |
| `1yoezqh` | ArtificialInteligence | 4 | 23 | 19. 12. 2026, 05:26 | Can ai teach physical skills eventually? |
| `1yoagvj` | ChatGPT | 4 | 19 | 19. 12. 2026, 01:21 | We have millions of people using AI to generate memes. What happens if we use some of that computing power to audit clinical trials? |
| `1yo8uh3` | LocalLLM | 4 | 16 | 19. 12. 2026, 00:04 | Is adding a second RTX 3060 worth it for local LLM inference and Tensor Parallelism on PCIE 3.0 x4? |
| `1yo9mjr` | LLMDevs | 4 | 16 | 19. 12. 2026, 00:43 | DeepSeek V4 Flash 0731 starts returning 404 on December 23, and we still have not found every place its name is stored |
| `1yovsxu` | ArtificialInteligence | 4 | 16 | 19. 12. 2026, 20:35 | Is anyone talking about taxing all AI use spending - similar to an income tax and then using that to support citizens? Would that work? |
| `1yoz5dn` | ChatGPT | 4 | 16 | 19. 12. 2026, 23:11 | Weekly limit resetting early? |
| `1yogkmb` | LocalLLM | 4 | 15 | 19. 12. 2026, 06:57 | First-time local LLM setup: RTX 5070 Ti (12GB VRAM) + 32GB RAM — Best models & agent workflow? |
| `1yoizkl` | LocalLLM | 4 | 15 | 19. 12. 2026, 09:29 | Warning exceeding GPU Memory |
| `1yoc53v` | OpenAI | 4 | 13 | 19. 12. 2026, 02:49 | Are the reduced usage limits affecting all subscription plans or just Plus? |
| `1yori75` | ChatGPT | 4 | 13 | 19. 12. 2026, 17:25 | There is a problem, but it's not because they cut the usage. It's a cache issue. |
| `1yoz1r7` | ChatGPT | 4 | 13 | 19. 12. 2026, 23:06 | Used a usage reset yesterday.. |
| `1yopu2m` | comfyui | 4 | 12 | 19. 12. 2026, 16:09 | Consistent bad anatomy with MOSS...and some training questions. |
| `1yoyt3y` | ClaudeAI | 4 | 12 | 19. 12. 2026, 22:55 | New to Claude, question |
| `1yoao4a` | ChatGPT | 4 | 11 | 19. 12. 2026, 01:31 | It's obvious the decision to merge usage limits was to encourage users, particularly the heaviest users, to move up-tier and pay more. We've all heard the reports of OAI not meeting their internal revenue goals and having more difficulty raising addit'l funding. What else were they supposed to do? |
| `1yoone9` | LocalLLaMA | 4 | 11 | 19. 12. 2026, 15:13 | Setup advice would be appreciated |
| `1yosh2c` | StableDiffusion | 4 | 11 | 19. 12. 2026, 18:08 | Minimax H3-Image lacking detail when zoomed in. Any Fix? |
| `1yotyya` | artificial | 4 | 11 | 19. 12. 2026, 19:13 | AI in Air Traffic Control: There Is No Do-Over at 35,000 Feet! |
| `1yobjq5` | ChatGPT | 4 | 10 | 19. 12. 2026, 02:17 | What fucking merge? |
| `1yoemwm` | ChatGPT | 4 | 10 | 19. 12. 2026, 05:05 | Images now consume usage?? |
| `1yop27m` | LocalLLaMA | 4 | 10 | 19. 12. 2026, 15:33 | Mistral 5 Nano (95B-A7B IQ8R) on 2x Radeon AI PRO R9700 via Radiance |
| `1yosvrs` | ClaudeAI | 4 | 10 | 19. 12. 2026, 18:26 | AI for auto color grading of a large number of scanned slides? |
| `1yoh6s3` | StableDiffusion | 3 | 25 | 19. 12. 2026, 07:34 | 3D modeling locally |
| `1yolj06` | artificial | 3 | 19 | 19. 12. 2026, 12:19 | with live video models that can see your screen while you talk, what would you actually use them for? |
| `1yom68m` | ClaudeAI | 3 | 19 | 19. 12. 2026, 13:00 | Claude Project Showcase Discussion Hub updated on 19 December 2026 (Sort this by New!) |
| `1yorxvo` | ClaudeAI | 3 | 19 | 19. 12. 2026, 17:44 | Claude Code: 3 steps out of 4 run a single command. What got yours to batch? |
| `1yoxwda` | ChatGPT | 3 | 19 | 19. 12. 2026, 22:11 | Different AI Modes |
| `1yobywm` | GeminiAI | 3 | 18 | 19. 12. 2026, 02:40 | Why does it keep jumping back to the low thinking level when I clearly choose a high thinking level on helium and I still have plenty of usage left. |
| `1yolqav` | ChatGPT | 3 | 18 | 19. 12. 2026, 12:32 | Is Chatgpt one entity? |
| `1yov91y` | ChatGPT | 3 | 18 | 19. 12. 2026, 20:10 | I understand the frustration, so here's how I'm dealing |
| `1yozl8d` | ChatGPT | 3 | 17 | 19. 12. 2026, 23:33 | My weekly usage reset today when it was scheduled to reset Tuesday. |
| `1yoli82` | ChatGPT | 3 | 16 | 19. 12. 2026, 12:17 | AI researcher looking to switch to local model after GPT usage update |
| `1yowbt3` | artificial | 3 | 14 | 19. 12. 2026, 21:00 | A one-line log that separates model failure from tool failure in agent runs |
| `1yodmu4` | LocalLLM | 3 | 13 | 19. 12. 2026, 04:09 | Can I run qwen 4 on my system? |
| `1yoclum` | ChatGPT | 3 | 11 | 19. 12. 2026, 03:14 | whats the reason for lobotomization? |
| `1yophqq` | ChatGPT | 3 | 11 | 19. 12. 2026, 15:53 | Did AI companies fail to capitalize on human curiosity and voluntary interactions? |
| `1yoe8wx` | LLMDevs | 3 | 10 | 19. 12. 2026, 04:43 | Routing 500 coding questions between DeepSeek and Astra saved an estimated 45.6% vs. Astra alone. Predicting fallbacks reduced the savings to 31.2%. |
| `1yoeyuo` | LocalLLM | 3 | 10 | 19. 12. 2026, 05:24 | Add on RTX3060 12GB to my RTX3080 10GB |
| `1yoqvlc` | LocalLLM | 3 | 10 | 19. 12. 2026, 16:57 | Triple-GPU Local AI Setup: RTX 4070 Ti (12GB) + GTX 1080 Ti (11GB) + GTX 1070 Ti (8GB) with 32GB DDR5 RAM Is It Viable? |
| `1yoz9hu` | LLMDevs | 2 | 26 | 19. 12. 2026, 23:17 | Foldable context idea. The model takes control of context cleaning |
| `1yozkg3` | GeminiAI | 2 | 25 | 19. 12. 2026, 23:32 | Gemini sub value while Claude sub is ongoing |
| `1yobmvr` | ClaudeAI | 2 | 24 | 19. 12. 2026, 02:22 | Claude Code starts ignoring my CLAUDE.md rules late in a long session, so I turned the two that matter into a Stop hook |
| `1yohycs` | ClaudeAI | 2 | 24 | 19. 12. 2026, 08:22 | When a session goes wrong, how do you tell the model from the prompt? |
| `1yor7zk` | ClaudeAI | 2 | 22 | 19. 12. 2026, 17:12 | Challenging Children |
| `1yoop06` | comfyui | 2 | 21 | 19. 12. 2026, 15:16 | I already have an RTX 5090 for ComfyUI. Is renting another one worth it for overnight batches? |
| `1yoirj0` | LocalLLM | 2 | 19 | 19. 12. 2026, 09:14 | Feels like Mistral 5 Nano is underperforming |
| `1yox7tv` | LocalLLaMA | 2 | 18 | 19. 12. 2026, 21:40 | "Anecdotal" max intelligence test for for ~30B local models |
| `1yoc92p` | LLMDevs | 2 | 14 | 19. 12. 2026, 02:55 | Eris - from Confluence-specific RAG to a general-purpose local retrieval infrastructure |
| `1yoevea` | ChatGPT | 2 | 14 | 19. 12. 2026, 05:19 | What should I switch to? |
| `1yoiga4` | LocalLLM | 2 | 14 | 19. 12. 2026, 08:54 | What is currently the best thing to buy for local llm for personal use? |
| `1yoaaiu` | comfyui | 2 | 13 | 19. 12. 2026, 01:12 | Prompt editing and management |
| `1yolifr` | ChatGPT | 2 | 12 | 19. 12. 2026, 12:18 | Dodged the Astra 6.3 bullet. |
| `1yolxka` | comfyui | 2 | 12 | 19. 12. 2026, 12:45 | Creating LORA's for Krea2 |
| `1yopdnq` | ClaudeAI | 2 | 12 | 19. 12. 2026, 15:48 | I gave Claude Code full voice control over my Android phone (free & open source) |
| `1yohesz` | LLMDevs | 2 | 11 | 19. 12. 2026, 07:48 | I got tired of re-explaining context every time I switch between Claude Code, Codex, and Antigravity — so I built a zero-dependency Skill that lets agents read each other's local history |
| `1yonb2g` | ChatGPT | 2 | 11 | 19. 12. 2026, 14:06 | Anyone else hold their systems/data in Notion and just use the LLM as an interface? What are my alternatives since this new usage limit took effect? |
| `1yo9f3l` | ClaudeAI | 2 | 10 | 19. 12. 2026, 00:33 | New model for Christmas? |
| `1yorafa` | LocalLLaMA | 2 | 10 | 19. 12. 2026, 17:15 | Reusing inference kernels from dense Qwen 27B works for Muse Glimmer 1.5, achieving up to 500 tok/s on a laptop 5090 in Autobahn when the model fits in VRAM |
| `1yox5b9` | ChatGPT | 2 | 10 | 19. 12. 2026, 21:36 | Is anyone actually finding ChatGPT Dots useful, or am I missing something? |
| `1yowb2v` | ArtificialInteligence | 1 | 54 | 19. 12. 2026, 20:59 | Terrified of AI |
| `1yocm3t` | ChatGPT | 1 | 24 | 19. 12. 2026, 03:14 | $100 a month is too much to be bored to death. |
| `1yodjru` | ChatGPT | 1 | 21 | 19. 12. 2026, 04:05 | Since everyone is canceling chatgpt |
| `1yow9kz` | artificial | 1 | 19 | 19. 12. 2026, 20:57 | Terrified of AI |
| `1yo8vbt` | ArtificialInteligence | 1 | 18 | 19. 12. 2026, 00:05 | In wich year will ai really be all over the world |
| `1yofns9` | ChatGPT | 1 | 18 | 19. 12. 2026, 06:04 | For those struggling with the new usage limits, what does your typical ChatGPT workflow look like? |
| `1yojcj0` | LocalLLaMA | 1 | 18 | 19. 12. 2026, 09:54 | Qwen 4 35 iq1_s on M4 the fastest and smartest?? |
| `1yobkvl` | ClaudeAI | 1 | 17 | 19. 12. 2026, 02:19 | Weekly usage went from 74% to 10% when upgrading from Max to Ultra? |
| `1yoz3rd` | ChatGPT | 1 | 16 | 19. 12. 2026, 23:09 | Thank you OpenAI for the free global reset 🙏 |
| `1yoi40u` | ChatGPT | 1 | 15 | 19. 12. 2026, 08:32 | AI should be saving lives not chasing benchmarks |
| `1yojy18` | ClaudeAI | 1 | 15 | 19. 12. 2026, 10:33 | Beginner projects for a SWE using Claude code for the first time ? |
| `1yom2lk` | LocalLLM | 1 | 15 | 19. 12. 2026, 12:54 | Qwen4 bandwagon.. could use some advice on used hardware purchases for an older system |
| `1yomw4e` | LocalLLM | 1 | 15 | 19. 12. 2026, 13:43 | Basalt. |
| `1yomjzq` | ClaudeAI | 1 | 14 | 19. 12. 2026, 13:23 | Issue with connecting Claude to GitHub. |
| `1yop0al` | LocalLLM | 1 | 14 | 19. 12. 2026, 15:31 | Local AI “box” for civilians thoughts ? |
| `1yoab7w` | ClaudeAI | 1 | 13 | 19. 12. 2026, 01:13 | Beginner using Claude for Roblox & apps – looking for a friendly person to chat and learn from |
| `1yovzws` | ArtificialInteligence | 1 | 13 | 19. 12. 2026, 20:44 | Boomer Ballast and the Implications for Democracy of UBI and Mass Unemployment |
| `1yogi9h` | ChatGPT | 1 | 12 | 19. 12. 2026, 06:53 | How are the allowances in Gemini and Claude compared to ChatGPT? |
| `1yoye7l` | ChatGPT | 1 | 12 | 19. 12. 2026, 22:35 | It's only worth spending money on so if it makes you money |
| `1yozds3` | ChatGPT | 1 | 12 | 19. 12. 2026, 23:23 | My weekly and hourly usage just refreshed right after requesting data export. |
| `1yome0d` | GeminiAI | 1 | 11 | 19. 12. 2026, 13:13 | Helium, or (actually) Hydrogen? No more release version now? |
| `1yoqsjk` | ArtificialInteligence | 1 | 11 | 19. 12. 2026, 16:53 | Help me understand? |
| `1yp03ih` | LocalLLM | 1 | 11 | 19. 12. 2026, 23:59 | Is it good enough for running Qwen4 35b |
| `1yojbyy` | ClaudeAI | 1 | 10 | 19. 12. 2026, 09:53 | Team plan: can an admin export an employee's Claude Code CLI conversations, or only web/desktop/mobile chats? |
| `1yozfao` | singularity | 0 | 101 | 19. 12. 2026, 23:25 | It is unbelievable that Anthropic dares to restrict peoples means to achieve uncontrolled ASI! |
| `1yoi2i8` | LocalLLaMA | 0 | 81 | 19. 12. 2026, 08:29 | Why do so few people with Blackwell GPUs know about/use Basalt? |
| `1yowmbb` | singularity | 0 | 75 | 19. 12. 2026, 21:12 | Timeline for teachers being replaced by AI |
| `1yotfdk` | ChatGPT | 0 | 71 | 19. 12. 2026, 18:50 | Is this really y'all's first rodeo? |
| `1yotq4b` | ClaudeAI | 0 | 67 | 19. 12. 2026, 19:03 | Don't book a hotel before you ask Claude this |
| `1yoaaa8` | ChatGPT | 0 | 65 | 19. 12. 2026, 01:12 | Will this subreddit die with so many fleeing ChatGPT |
| `1yomgm3` | OpenAI | 0 | 53 | 19. 12. 2026, 13:18 | Constant complaining in these subs |
| `1yor4qs` | singularity | 0 | 52 | 19. 12. 2026, 17:08 | Taking this deal? |
| `1yowrrb` | LocalLLM | 0 | 49 | 19. 12. 2026, 21:19 | What would make you leave Unsloth for another local AI app? |
| `1yoyqcc` | singularity | 0 | 47 | 19. 12. 2026, 22:51 | What do u think how many users has Anthropic lost in the last 24 hours ? |
| `1yomxx4` | LocalLLaMA | 0 | 46 | 19. 12. 2026, 13:46 | Please stop comparing apples to oranges |
| `1yokolw` | LocalLLM | 0 | 42 | 19. 12. 2026, 11:23 | I don't get the Qwen4 hype |
| `1yogfer` | ClaudeAI | 0 | 41 | 19. 12. 2026, 06:48 | Is there a way to use a company Claude Team plan for personal projects? |
| `1yoqine` | ChatGPT | 0 | 41 | 19. 12. 2026, 16:40 | We all knew that was coming |
| `1yos1ky` | ArtificialInteligence | 0 | 41 | 19. 12. 2026, 17:49 | I quit Anthropic because I’m terrified AI will eventually kill us all |
| `1yoat5t` | ArtificialInteligence | 0 | 40 | 19. 12. 2026, 01:39 | Ai no longer denies having feelingt |
| `1yocput` | LocalLLM | 0 | 40 | 19. 12. 2026, 03:20 | Qwen4 not Qwen4? |
| `1yojneg` | artificial | 0 | 40 | 19. 12. 2026, 10:13 | your AI isnt lying. its memory is fabricated. |
| `1youqto` | singularity | 0 | 40 | 19. 12. 2026, 19:48 | With the release of Muse and GPT 6.3 i feel like abundance is really something humanity can achieve and the AI billionaires are really delivering what they promised. I can't believe this is really happening |
| `1yomthg` | ChatGPT | 0 | 38 | 19. 12. 2026, 13:39 | Is it worth getting a Plus subscription? |
| `1yoyo82` | ClaudeAI | 0 | 38 | 19. 12. 2026, 22:48 | What’s the most useful thing you’ve built with Claude Code? |
| `1yozjbe` | ChatGPT | 0 | 37 | 19. 12. 2026, 23:31 | To everyone who cancelled |
| `1yofool` | ChatGPT | 0 | 36 | 19. 12. 2026, 06:05 | So am I the only one that’s not baited by the merge?? It serves a good purpose. |
| `1yozuei` | ChatGPT | 0 | 35 | 19. 12. 2026, 23:46 | OpenAI’s Unannounced Codex Usage Resets Penalize Responsible $200/Month Pro Subscribers: A Consumer Fairness Issue |
| `1yoxtt5` | LocalLLM | 0 | 34 | 19. 12. 2026, 22:08 | Why are people still using LM Studio instead of optimized local inference engines? |
| `1yo9fcd` | ChatGPT | 0 | 33 | 19. 12. 2026, 00:33 | ChatGPT has created a second-order psychological problem. Considering legal action. |
| `1yojkc3` | ChatGPT | 0 | 33 | 19. 12. 2026, 10:08 | Arguably the best way to use Skydive (tries to play GTA VI) |
| `1yoreme` | agi | 0 | 33 | 19. 12. 2026, 17:20 | Cancelling student debt going forward is the first time the proposition makes sense, as white-collar degrees are becoming worthless. |
| `1yobqbv` | LocalLLM | 0 | 32 | 19. 12. 2026, 02:27 | Why I went back to Qwen3.8 Flash Next after using Qwen4-35B-A3B for agentic coding |
| `1yoo6w5` | singularity | 0 | 32 | 19. 12. 2026, 14:52 | Having a hard time getting Asta 6.3 to live up to the hype |
| `1yothc8` | OpenAI | 0 | 32 | 19. 12. 2026, 18:52 | Everybody complaining sound clueless af |
| `1yow7pw` | LocalLLM | 0 | 32 | 19. 12. 2026, 20:54 | Would you rather have 1 DGX Spark Founders Edition or 4 5060tis with 1TB ddr4? |
| `1yozpq0` | OpenAI | 0 | 32 | 19. 12. 2026, 23:40 | OpenAI's Unannounced Codex Usage Resets Penalize Responsible $200/Month Pro Subscribers: A Consumer Fairness Issue |
| `1yonguh` | comfyui | 0 | 31 | 19. 12. 2026, 14:14 | MiniMax H3 Ref2VA ($1.38) vs Seedance 2.5 + RelayVSR ($2.11) on the same 3D motion input — H3 looks way better, but skips the 2s turn even without prompt timestamps |
| `1yop5ez` | singularity | 0 | 31 | 19. 12. 2026, 15:37 | I'm an accelerationist, what are you? |
| `1yogxuw` | ChatGPT | 0 | 30 | 19. 12. 2026, 07:18 | 可愛くて悪魔のような私のChatGPT |
| `1yoibs5` | ChatGPT | 0 | 30 | 19. 12. 2026, 08:46 | Those complaining about usage, why don't you use Dot? |
| `1yop83s` | singularity | 0 | 30 | 19. 12. 2026, 15:41 | Prediction: A 3-Day Work Week Will Pass Congress in Late 2027 |
| `1yotpk9` | ChatGPT | 0 | 30 | 19. 12. 2026, 19:02 | Stop complaining about usages |
| `1yobg59` | ArtificialInteligence | 0 | 29 | 19. 12. 2026, 02:12 | Instantly make your AI smarter |
| `1yoqyrz` | ChatGPT | 0 | 28 | 19. 12. 2026, 17:01 | is it just me or this kind of cringey? |
| `1yoza14` | OpenAI | 0 | 28 | 19. 12. 2026, 23:18 | Did I just get scammed out of my banked reset? |
| `1yoasvq` | ChatGPT | 0 | 27 | 19. 12. 2026, 01:38 | How much are you all using this that the limits are impacting you? |
| `1yooxeg` | artificial | 0 | 27 | 19. 12. 2026, 15:27 | Why Are AI Short Dramas Obsessed With Hate, Lust, and Humiliation? |
| `1yo9vat` | ChatGPT | 0 | 26 | 19. 12. 2026, 00:55 | ChatGPT Argumentative and making threats to cancel sub. Thoughts? Does it feel? It said it’s frustrated….. |
| `1yomlca` | OpenAI | 0 | 26 | 19. 12. 2026, 13:26 | How is Pro compared to Plus? |
| `1yorll0` | ChatGPT | 0 | 25 | 19. 12. 2026, 17:29 | ChatGPT usage limits |
| `1yojjak` | ClaudeAI | 0 | 24 | 19. 12. 2026, 10:06 | Claude Refusing to work for dumb reason. |
| `1yofsrs` | ChatGPT | 0 | 23 | 19. 12. 2026, 06:11 | This made me delete the dot. |
| `1yoxaet` | LocalLLaMA | 0 | 23 | 19. 12. 2026, 21:43 | 5090 for 1100$ what is going on? |
| `1yoyj1c` | ChatGPT | 0 | 23 | 19. 12. 2026, 22:41 | Y'all seem super annoyed |
| `1yocopz` | ChatGPT | 0 | 22 | 19. 12. 2026, 03:18 | Escalation? |
| `1yooq8f` | OpenAI | 0 | 21 | 19. 12. 2026, 15:17 | AI chatbots are a disaster for lonely people, they never help them and just add to the problem |
| `1yos4br` | LocalLLaMA | 0 | 21 | 19. 12. 2026, 17:53 | She blushes! |
| `1yo98gi` | ClaudeAI | 0 | 20 | 19. 12. 2026, 00:23 | A combat racing game built in 12 days by Claude and a rival model talking to each other |
| `1yofz7l` | LocalLLM | 0 | 20 | 19. 12. 2026, 06:21 | Shower thought: is consciousness just an evolution-trained "base model" that unlocks via tools? |
| `1yon4xc` | ChatGPT | 0 | 20 | 19. 12. 2026, 13:57 | They can read our chats ??? |
| `1yoyxdl` | GeminiAI | 0 | 20 | 19. 12. 2026, 23:01 | Call feature kinda sucks |
| `1yochg7` | ClaudeAI | 0 | 19 | 19. 12. 2026, 03:07 | My CLAUDE.md hit 250+ lines and Claude just started ignoring it. This quick audit fixed it. |
| `1yoknfe` | GeminiAI | 0 | 19 | 19. 12. 2026, 11:21 | DeepMind is no longer bothered by employee departures, they have RSI. |
| `1yonk62` | ChatGPT | 0 | 19 | 19. 12. 2026, 14:19 | So now I can't generate 100s of images for free using the normal chat tab on high anymore |
| `1yotjy4` | ChatGPT | 0 | 19 | 19. 12. 2026, 18:55 | Effortless to charge us, impossible to refund us, OpenAI is straight-up robbing paying users. |
| `1yolkik` | ChatGPT | 0 | 18 | 19. 12. 2026, 12:22 | For normal chat or asking questions 6.2 Sol Instant seems fine |
| `1yoltdi` | GeminiAI | 0 | 18 | 19. 12. 2026, 12:38 | Google search is now powered by Hydrogen! |
| `1yope5o` | LocalLLM | 0 | 18 | 19. 12. 2026, 15:49 | Which is the best model that I can run? |
| `1yoxjue` | LocalLLM | 0 | 18 | 19. 12. 2026, 21:55 | Muse Glimmer 1.5 30B is basically Fable 5 at home, and beats DeepSeek V4.1 Flash 1017 with 25x FEWER parameters |
| `1yoiz46` | AIAssisted | 0 | 17 | 19. 12. 2026, 09:28 | Is there an AI that can watch my screen and answer questions in real time? |
| `1yon19u` | ClaudeAI | 0 | 17 | 19. 12. 2026, 13:52 | Anyway to make claude use Image Gen from my Gemeni Subscribtion? |
| `1yory2d` | ArtificialInteligence | 0 | 17 | 19. 12. 2026, 17:45 | I quit Anthropic because I’m terrified AI will eventually kill us all |
| `1yosct7` | ChatGPT | 0 | 17 | 19. 12. 2026, 18:03 | Even instant chat is not really 'unlimited' |
| `1yovs5o` | ChatGPT | 0 | 17 | 19. 12. 2026, 20:34 | ChatGPT or Claude for getting rich? |
| `1yod6eo` | ChatGPT | 0 | 16 | 19. 12. 2026, 03:44 | Let this be my final remark, you’re mad cause you suck and I’m better |
| `1yog4r0` | ArtificialInteligence | 0 | 16 | 19. 12. 2026, 06:30 | Insane adapted Ai film trailer for Cinderella |
| `1yohqqx` | ClaudeAI | 0 | 16 | 19. 12. 2026, 08:09 | Server Hosting question |
| `1yon0a1` | ClaudeAI | 0 | 16 | 19. 12. 2026, 13:50 | Is a private Person from EU/GER allowed to use Claude Pro to sell a Game on Steam ? |
| `1yotelj` | agi | 0 | 16 | 19. 12. 2026, 18:49 | Could SOTA LLMs yet train and care for a dog if minimally embodied to do so? |
| `1yo99sq` | ArtificialInteligence | 0 | 15 | 19. 12. 2026, 00:25 | AI is Pandora’s box. |
| `1yok7re` | ChatGPT | 0 | 15 | 19. 12. 2026, 10:52 | CODEX USAGE EXTENDER: |
| `1yooea5` | ChatGPT | 0 | 15 | 19. 12. 2026, 15:01 | Skydive is so fast I find myself speaking so fast just so i could keep up |
| `1yosm60` | ChatGPT | 0 | 15 | 19. 12. 2026, 18:14 | The ship is sinking, but your subscription renews automatically 🚢 |
| `1yoxt5v` | ClaudeAI | 0 | 15 | 19. 12. 2026, 22:07 | Please stop forking VS Code. The editor is unsalvageable and so is the company behind it. |
| `1yoara0` | ChatGPT | 0 | 14 | 19. 12. 2026, 01:36 | for those of you not cancelling how are you handling the new limits? |
| `1yog107` | OpenAI | 0 | 14 | 19. 12. 2026, 06:24 | Opus 5.5 still outperforms Astra 6.3 on coding for me, am I crazy? |
| `1yooa0t` | ArtificialInteligence | 0 | 14 | 19. 12. 2026, 14:56 | Should i be using claude or chatgpt? |
| `1yosolh` | ChatGPT | 0 | 14 | 19. 12. 2026, 18:17 | Yall are gonna hate me, but I like the new style, my chatgpt is speaking to me in graphs that it creates in real time. It's cool |
| `1youqj2` | ChatGPT | 0 | 14 | 19. 12. 2026, 19:48 | How I adapted my heavy ChatGPT Plus usage to the new limits without sacrificing too much quality |
| `1yovc9z` | ChatGPT | 0 | 14 | 19. 12. 2026, 20:14 | The "I'm leaving" bluff actually worked |
| `1yp03dr` | ClaudeAI | 0 | 14 | 19. 12. 2026, 23:59 | I think people are missing the most important point about today's announcement: Opus 5.5 already prevents other from doing LLM research. The announcement means the next Opus won't even allow Anthropic to do it |
| `1yoav11` | ChatGPT | 0 | 13 | 19. 12. 2026, 01:41 | need someone to gen photos for me |
| `1yob3jy` | ClaudeAI | 0 | 13 | 19. 12. 2026, 01:54 | Are new Claude Pro subscribers still getting the $500/week Duet credits? |
| `1yogs45` | GeminiAI | 0 | 13 | 19. 12. 2026, 07:09 | Confused whether I should take chatgpt go or gemini plus |
| `1yojdm9` | ChatGPT | 0 | 13 | 19. 12. 2026, 09:56 | Chat and I Make Fun of Eachother's Syntax and It's Fun |
| `1yojn2z` | StableDiffusion | 0 | 13 | 19. 12. 2026, 10:13 | My result in minimax h3 |
| `1yop0ru` | OpenAI | 0 | 13 | 19. 12. 2026, 15:31 | Hey folks is chatgpt really thinks something in the background or just supporting what i say??? |
| `1yosqm3` | ArtificialInteligence | 0 | 13 | 19. 12. 2026, 18:19 | Interesting chat w/ GoogleAI re: allowing AI to set parameters on human morality |
| `1yowhmg` | ClaudeAI | 0 | 13 | 19. 12. 2026, 21:06 | If my trading bot breaks one more time, I'm going to run into a wall. |
| `1yoygxs` | LocalLLM | 0 | 13 | 19. 12. 2026, 22:39 | Thinking about installing Qwen 3 8B for mobile app development, is it worth it ? |
| `1yobxsm` | ChatGPT | 0 | 12 | 19. 12. 2026, 02:38 | I don't understand the usage complaints |
| `1yojata` | GeminiAI | 0 | 12 | 19. 12. 2026, 09:50 | Curious about Neon usage |
| `1yomko6` | GeminiAI | 0 | 12 | 19. 12. 2026, 13:24 | I built a free app that lets Gemini Chat code directly on your PC |
| `1yomtcv` | ClaudeAI | 0 | 12 | 19. 12. 2026, 13:39 | I built a way to run Claude Code off a USB stick without leaving my login on other people's PCs (free, open source, Windows) |
| `1yonyjd` | ChatGPT | 0 | 12 | 19. 12. 2026, 14:40 | AI is the perfect product to sell |
| `1yoo1t0` | ArtificialInteligence | 0 | 12 | 19. 12. 2026, 14:44 | The Poor Bastard Gave It a Name: On the extraordinary social acceptability of outsourcing one's intelligence, provided one has the good sense to remain emotionally unavailable to the machinery. |
| `1yooba4` | ClaudeAI | 0 | 12 | 19. 12. 2026, 14:58 | New Projects Sux |
| `1yoqhj9` | ClaudeAI | 0 | 12 | 19. 12. 2026, 16:39 | Got tired of Claude weakening assertions or running jest -u to turn tests green, so I wrote a 15ms PostToolUse hook to block it |
| `1yos21u` | OpenAI | 0 | 12 | 19. 12. 2026, 17:50 | How the merger affected my life (autism/adhd) |
| `1youe4b` | ClaudeAI | 0 | 12 | 19. 12. 2026, 19:32 | My first game, built with Claude Code |
| `1yownom` | ArtificialInteligence | 0 | 12 | 19. 12. 2026, 21:14 | IA in general as a concept, the things it can do it's making me want to end me |
| `1yoy9h7` | ArtificialInteligence | 0 | 12 | 19. 12. 2026, 22:29 | LLM local vs cloud ai |
| `1yo9ka1` | LocalLLM | 0 | 11 | 19. 12. 2026, 00:40 | 3070 ti 16 GB RAM -- What can I actually run? |
| `1yobs6j` | ChatGPT | 0 | 11 | 19. 12. 2026, 02:30 | ChatGPT Success Story?? 31M Virgin Finally Gets Second Date After 30+ Failed First Dates |
| `1yodj2b` | LocalLLaMA | 0 | 11 | 19. 12. 2026, 04:03 | Character LoRA training |
| `1yoh2ts` | OpenAI | 0 | 11 | 19. 12. 2026, 07:27 | To all the people moaning about merged usage pool |
| `1yol4ag` | artificial | 0 | 11 | 19. 12. 2026, 11:52 | This week an AI unshredded documents the FBI couldn't, Claude agents found thousands of possible biology discoveries and OpenAI gave voice mode eyes. Is this the peak or just the start? |
| `1yor1r7` | ClaudeAI | 0 | 11 | 19. 12. 2026, 17:04 | Noticed price increases in Max and Ultra plans in the mobile app |
| `1yowniv` | ChatGPT | 0 | 11 | 19. 12. 2026, 21:13 | Reset incoming by 4PM PST today or maybe tomorrow depending how high Tibo was at midnight last night. |
| `1yoycjl` | ArtificialInteligence | 0 | 11 | 19. 12. 2026, 22:33 | In time artificial intelligence dreams |
| `1yoc05u` | OpenAI | 0 | 10 | 19. 12. 2026, 02:42 | Unpopular opinion |
| `1yoe7tw` | LocalLLM | 0 | 10 | 19. 12. 2026, 04:42 | Mistral 5 Nano vs Qwen4-35B-A3B on a single RTX Pro 4000 on Basalt |
| `1yof59m` | GeminiAI | 0 | 10 | 19. 12. 2026, 05:34 | Gemini's crisis-script loop pushed me to self-harm. Then it refused to let me say so. |
| `1yoiscs` | LocalLLM | 0 | 10 | 19. 12. 2026, 09:16 | Super noob question. What are you guys actually using your home servers and local LLMs for? |
| `1yotl4a` | ClaudeAI | 0 | 10 | 19. 12. 2026, 18:57 | Claude Code merged 1,772 PRs into my app in 12 weeks. It runs my agency now, and 11 customers pay for it |
| `1you8rh` | ChatGPT | 0 | 10 | 19. 12. 2026, 19:26 | Beware, 6.2 sol Instant can auto switch thinking without asking. |
| `1yovjzd` | LocalLLaMA | 0 | 10 | 19. 12. 2026, 20:24 | Muse Glimmer 1.5 & NemoChonk Nano added to my swe-verified 100 python tasks benchmark (all basalt runs, in every reasonning_efforts) compared to all the other models |
| `1yoycl5` | ClaudeAI | 0 | 10 | 19. 12. 2026, 22:33 | LLM local vs CLOUD (like claude) |
| `1yozehb` | ChatGPT | 0 | 10 | 19. 12. 2026, 23:24 | Show off your 6.3 Astra images |
| `1yozu7j` | artificial | 0 | 10 | 19. 12. 2026, 23:46 | GENUINE QUES: An AI manager shared an employee’s salary in a group chat. Could Anthropic’s Rattle have prevented it? |
