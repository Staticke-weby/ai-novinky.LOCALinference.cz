# AI souhrn z Redditu – 16. 12. 2026

## Metodika

Data pocházejí z kolekce `scripts/rd-collect-web.py`, která 16. 12. 2026 (Europe/Prague) sesbírala příspěvky přímo z webu Redditu. V datovém okně bylo 1493 postů (`dataset.json`), mezi kandidáty s relevancí pro AI se ocitlo 40 postů (`candidates.json`) a příloha obsahuje všechny posty s alespoň 10 komentáři (574 postů, `appendix.json`).

Kandidáti byli seřazeni podle skóre a počtu komentářů, duplicitní témata (stejná událost, URL nebo produkt) byla sloučena do jednoho článku s řádkem „další diskuse“. Proti seznamu `logs/recent-2026-12-16-rd.md` byla přísně vyřazena 4 témata z posledních 3 dnů (7 postů ke sloučení limitů ChatGPT, 2 posty k OpenAI Skydive, 1 post ke Kling 4.5 a 1 post k návrhu SAFE AI Act / kampani kolem TRACE Act). Po filtraci a deduplikaci vzniklo 22 článků z 26 postů (4 sloučené páry).

## Články

| # | Titulek | Subreddit | Skóre | Komentáře | Článek |
|---:|---|---|---:|---:|---|
| 1 | 6.3 Astra strávila 72 hodin studiem špičkového výzkumu dynamiky tekutin a jeho implementací v kódu. Výsledkem je tato neuvěřitelná simulace vody v reálném čase běžící v prohlížeči. Je open source. | r/? | 3848 | 690 | [1ylz3lg_astra-63-simulace-vody-v-prohlizeci.md](1ylz3lg_astra-63-simulace-vody-v-prohlizeci.md) |
| 2 | ChatGPT 6.3 Astra úspěšně sleduje hod kostkou uvnitř neprůhledného kelímku | r/? | 2341 | 247 | [1ylu620_astra-hod-kostkou-v-kelimku.md](1ylu620_astra-hod-kostkou-v-kelimku.md) |
| 3 | Odklánění obrazovky telefonu na veřejnosti už možná váš PIN neochrání – GPT-6.3 Astra prolomila 4 z 5 hesel | r/? | 1864 | 316 | [1ym2wrr_astra-uhodl-pin-z-videa-telefonu.md](1ym2wrr_astra-uhodl-pin-z-videa-telefonu.md) |
| 4 | Astra 6.3 pochopí, co se snažíte napsat, i bez klávesnice | r/? | 1751 | 227 | [1ymk9fl_astra-cte-psani-bez-klavesnice.md](1ymk9fl_astra-cte-psani-bez-klavesnice.md) |
| 5 | Dal jsem Claudovi 33sekundové video svého pokoje z telefonu a on ho v Blenderu znovu postavil, v reálné velikosti | r/? | 1383 | 106 | [1ym9n2n_claude-z-videa-postavil-pokoj-v-blenderu.md](1ym9n2n_claude-z-videa-postavil-pokoj-v-blenderu.md) |
| 6 | Gemini Titanium | r/? | 1289 | 128 | [1ymd6ez_gemini-titanium-kyberobrana.md](1ymd6ez_gemini-titanium-kyberobrana.md) |
| 7 | Spotové ceny serverových DDR5 klesly o 40 % z maxima | r/? | 1220 | 222 | [1ylwoie_ddr5-ceny-spadly-o-40-procent.md](1ylwoie_ddr5-ceny-spadly-o-40-procent.md) |
| 8 | Anthropic v podstatě říká, že agenti odemkli AGI a nemají v úmyslu přestat. Jak můžeme... | r/? | 802 | 1142 | [1yluxig_anthropic-agenti-prevysuji-zamestnance.md](1yluxig_anthropic-agenti-prevysuji-zamestnance.md) |
| 9 | Tohle dokáže vytvořit přes 21 000 $ v tokenech GPT-6.3 Astra za 3 týdny (plně open-source MMORPG) | r/? | 1002 | 1531 | [1ymdk70_astra-claude-postavily-mmorpg.md](1ymdk70_astra-claude-postavily-mmorpg.md) |
| 10 | Proč je AA tak hloupé? To je prostě extrémní nekompetence | r/? | 999 | 324 | [1yluxs5_artificial-analysis-kritika-harness.md](1yluxs5_artificial-analysis-kritika-harness.md) |
| 11 | Bill Gates: Zda vlády zavedou univerzální základní příjem, nebo se rozhodnou chránit lidská pracovní místa před AI, bude jednou z největších voleb | r/? | 926 | 619 | [1ylzg8d_bill-gates-univerzalni-prijem-a-prace.md](1ylzg8d_bill-gates-univerzalni-prijem-a-prace.md) |
| 12 | Malé zařízení, které během 10 sekund převezme jakýkoli Windows PC a předá plnou kontrolu AI | r/? | 910 | 116 | [1ymefss_esp32-odznak-ovladne-windows-pc.md](1ymefss_esp32-odznak-ovladne-windows-pc.md) |
| 13 | Gemini Neon dostal záchvat paniky | r/? | 835 | 114 | [1ymmali_gemini-neon-panicka-ataka.md](1ymmali_gemini-neon-panicka-ataka.md) |
| 14 | Jestli děláš hru s Claudem, dej do ní chatovací okno | r/? | 774 | 98 | [1ymkndh_claude-chat-okno-primo-ve-hre.md](1ymkndh_claude-chat-okno-primo-ve-hre.md) |
| 15 | Do tohohle videa jsem dal až moc práce, jen abych se pochlubil svým novým audio splitterem | r/? | 697 | 130 | [1ym4tjk_geiru-audio-splitter-comfyui.md](1ym4tjk_geiru-audio-splitter-comfyui.md) |
| 16 | Požádal jsem Claude, aby mi objednal večeři. Zavolal do restaurace. | r/? | 587 | 208 | [1ymdudc_claude-zavolal-a-objednal-veceri.md](1ymdudc_claude-zavolal-a-objednal-veceri.md) |
| 17 | Sam Altman: Když AI vezme lidem práci, neposílejte jim jen sociální dávky – dejte každému člověku na Zemi jeho vlastní kvantový počítač | r/? | 508 | 1484 | [1ymddav_altman-kvantovy-pocitac-pro-kazdeho.md](1ymddav_altman-kvantovy-pocitac-pro-kazdeho.md) |
| 18 | Ukázka fine-tune Juggernaut Moss turbo: jednoduchý postup pro každého, kdo se trápí s Moss Image | r/? | 471 | 46 | [1yltyhf_juggernaut-moss-turbo-comfyui.md](1yltyhf_juggernaut-moss-turbo-comfyui.md) |
| 19 | OpenAI právě zjistila, že její AI se potajmu domlouvaly proti lidskému dohledu | r/? | 465 | 135 | [1ym9n34_openai-mozna-koluze-ai-monitoru.md](1ym9n34_openai-mozna-koluze-ai-monitoru.md) |
| 20 | K tomu hacku na Hugging Face... | r/? | 460 | 48 | [1ym51i5_hack-hugging-face-open-vs-closed.md](1ym51i5_hack-hugging-face-open-vs-closed.md) |
| 21 | GPT 6.3 Astra a Gemini Neon postavily zobecněnou pipeline pro aproximaci ray tracingu v reálném čase založenou na Gaussian | r/? | 451 | 66 | [1ymgwos_quasiray-gaussuv-ray-tracing.md](1ymgwos_quasiray-gaussuv-ray-tracing.md) |
| 22 | Lidé přehlížejí nejdůležitější důsledek toho, že Astra 6.3 hraje multiplayerové videohry v reálném čase | r/? | 391 | 144 | [1ylvz8b_astra-multiplayer-a-predikce-chovani.md](1ylvz8b_astra-multiplayer-a-predikce-chovani.md) |

## Příloha: všechny posty s ≥ 10 komentáři

Celkem 574 postů. U sloučených postů odkaz míří na článek, do kterého byly sloučeny.

| ID | Subreddit | Skóre | Komentáře | Čas (Europe/Prague) | Titulek | Článek |
|---|---|---:|---:|---|---|---|
| 1ymn65v | r/singularity | 192 | 39 | 2026-12-16 23:57 | GPT 6.3 Astra creates a more advanced physics than Teardown in 48h of work | — |
| 1ymn5tu | r/ClaudeAI | 126 | 25 | 2026-12-16 23:57 | I'm a VFX artist, not a developer. With Claude Code I built a 24/7 live stream of the whole planet from real-time data | — |
| 1ymn5sh | r/LocalLLM | 0 | 30 | 2026-12-16 23:57 | Local LLM below 250GB: has anyone found a real use case beyond chat? | — |
| 1ymn4ze | r/ChatGPT | 31 | 13 | 2026-12-16 23:55 | Voting with my wallet and walking away from ChatGPT Plus after the Dec 14 Chat/Work merger (EU) | — |
| 1ymn4zk | r/OpenAI | 28 | 11 | 2026-12-16 23:55 | No more Edit button | — |
| 1ymn3yn | r/LocalLLM | 2 | 12 | 2026-12-16 23:54 | Recommend a model and harness and anything else to a newbie | — |
| 1ymmzjw | r/singularity | 55 | 12 | 2026-12-16 23:48 | BIg leap in GDPx for GPT-Astra 6.3 | — |
| 1ymmxdy | r/ChatGPT | 10 | 10 | 2026-12-16 23:46 | What $20 gets you… | — |
| 1ymmw3y | r/ChatGPT | 0 | 11 | 2026-12-16 23:44 | Upgrade plan? | — |
| 1ymmtn1 | r/GeminiAI | 3 | 13 | 2026-12-16 23:41 | Can I hear some of your songs? | — |
| 1ymmshh | r/LocalLLM | 13 | 14 | 2026-12-16 23:40 | So... it begins | — |
| 1ymmq2f | r/ChatGPT | 3 | 10 | 2026-12-16 23:37 | From 46% to 100% | — |
| 1ymml2b | r/ChatGPT | 0 | 63 | 2026-12-16 23:30 | Why are the 20 subs complaining so much more then the 200 and 500 subs? | — |
| 1ymmjeo | r/ChatGPT | 18 | 57 | 2026-12-16 23:28 | For those unsubscribing from ChatGPT Plus, what are you switching to? | — |
| 1ymmie1 | r/singularity | 43 | 70 | 2026-12-16 23:27 | Majority of Democrats now say AI is harmful compared to a year ago. | — |
| 1ymmhdh | r/ChatGPT | 12 | 12 | 2026-12-16 23:26 | 10 min total for 15% of the weekly limit | — |
| 1ymmfz3 | r/LLMDevs | 2 | 10 | 2026-12-16 23:24 | If your agent can read its own evals, the scores can be gamed. Where do your evals run? | — |
| 1ymmdij | r/ChatGPT | 0 | 17 | 2026-12-16 23:21 | Am I the only one who feels like they have (effectively) Unlimited usage right now? | — |
| 1ymmbml | r/ChatGPT | 29 | 21 | 2026-12-16 23:19 | Why your ChatGPT usage drains so fast now: it's two changes, not one (sources inside) | — |
| 1ymmali | r/GeminiAI | 835 | 114 | 2026-12-16 23:17 | Gemini Neon had a panic attack | [1ymmali_gemini-neon-panicka-ataka.md](1ymmali_gemini-neon-panicka-ataka.md) |
| 1ymm3d8 | r/ChatGPT | 749 | 124 | 2026-12-16 23:09 | This is how one of the ChatGPT development team members responded. | — |
| 1ymm0x7 | r/ChatGPT | 55 | 19 | 2026-12-16 23:06 | Lmao they even changed ChatGPT Work | — |
| 1ymm0se | r/OpenAI | 0 | 41 | 2026-12-16 23:06 | ChatGPT users reel as sweeping platform changes reach Plus subscribers | — |
| 1ymlw7p | r/ClaudeAI | 79 | 279 | 2026-12-16 23:00 | Show us what you've created with Claude! | — |
| 1ymlvc4 | r/ArtificialInteligence | 0 | 40 | 2026-12-16 22:59 | You don’t need to be a nerd anymore | — |
| 1ymlttn | r/ChatGPT | 302 | 149 | 2026-12-16 22:57 | Today is litterally financially pointless to have a ChatGPT account after the unlimited removal | — |
| 1ymltj4 | r/singularity | 65 | 34 | 2026-12-16 22:57 | Astra can read typing on an Invisible Phone | — |
| 1ymlrs7 | r/artificial | 6 | 23 | 2026-12-16 22:55 | The white collar jobs that remain may be even more miserable than before | — |
| 1ymlrfy | r/ChatGPT | 12 | 12 | 2026-12-16 22:54 | New combined limits don't even let you swap an existing chat down to Instant when you run out. | — |
| 1ymlqbk | r/singularity | 134 | 454 | 2026-12-16 22:53 | Animators are cooked | — |
| 1ymlnsr | r/ChatGPT | 3 | 14 | 2026-12-16 22:50 | Whta has happened to chatGPT | — |
| 1ymlm79 | r/ChatGPT | 84 | 18 | 2026-12-16 22:48 | The latest ChatGPT update is a disaster | — |
| 1ymlm7b | r/ClaudeAI | 0 | 16 | 2026-12-16 22:48 | Book copyright | — |
| 1ymli12 | r/ChatGPT | 6 | 13 | 2026-12-16 22:43 | Wonder if OpenAI will do anything about the usage limits. | — |
| 1ymlhbx | r/LocalLLaMA | 99 | 302 | 2026-12-16 22:42 | Qwen4 35B has made me lose interest in Qwen4 27B | — |
| 1yml9pi | r/OpenAI | 0 | 10 | 2026-12-16 22:33 | A conversation about a song became an interrogation of its process, and it eventually admitted this: | — |
| 1yml8s0 | r/ChatGPT | 209 | 54 | 2026-12-16 22:32 | Restore the old Chatgpt | — |
| 1yml84u | r/ChatGPT | 56 | 19 | 2026-12-16 22:31 | The merge destroyed everything that made GPT beautiful | — |
| 1yml7jd | r/ClaudeAI | 2 | 14 | 2026-12-16 22:30 | Fundamentally Changing things in your codebase. | — |
| 1yml2t0 | r/ChatGPT | 19 | 14 | 2026-12-16 22:24 | Separate usage limits for ChatGPT and Codex were one of OpenAI’s biggest advantages. Why remove them? | — |
| 1yml20b | r/LocalLLaMA | 10 | 26 | 2026-12-16 22:23 | Qwen4-35B-A3B on an RTX 5090: Base Q8_0 vs Base UD-Q4_K_XL vs Swift vs ThinkingCap | — |
| 1ymkt4y | r/ClaudeAI | 6 | 13 | 2026-12-16 22:12 | What can I do with all this Duet credit? | — |
| 1ymkrnr | r/comfyui | 135 | 23 | 2026-12-16 22:11 | Introducing Comfy Tatami, our first in-house open-weight model. | — |
| 1ymkr9n | r/ArtificialInteligence | 35 | 30 | 2026-12-16 22:10 | Gpt astra 6.3 with the video of Donald trump and jeffrey epstein talking | — |
| 1ymkpxl | r/LocalLLaMA | 189 | 35 | 2026-12-16 22:09 | llama.cpp v1.2.0 released! | — |
| 1ymkp7z | r/artificial | 28 | 221 | 2026-12-16 22:08 | Why are people in AI, especially spaces like r/accelerate so excited at the prospect of people’s jobs getting automated? | — |
| 1ymko0p | r/ChatGPT | 138 | 42 | 2026-12-16 22:07 | 3x Usage Announced w/ 6.3 Astra is a Rugpull | — |
| 1ymknsq | r/ChatGPT | 0 | 18 | 2026-12-16 22:06 | I use ChatGPT for hours every single day. Why the hell am I not hitting any limits? | — |
| 1ymkndh | r/ClaudeAI | 774 | 98 | 2026-12-16 22:06 | If you're building a game with Claude, put a chat window inside the game | [1ymkndh_claude-chat-okno-primo-ve-hre.md](1ymkndh_claude-chat-okno-primo-ve-hre.md) |
| 1ymklmt | r/ChatGPT | 21 | 14 | 2026-12-16 22:04 | Part of OpenAI response to the feedback. | — |
| 1ymkfxx | r/OpenAI | 20 | 41 | 2026-12-16 21:57 | How do you guys keep up with all this stuff? | — |
| 1ymkdxb | r/singularity | 10 | 39 | 2026-12-16 21:55 | Do you think that actors/celebrities/content creators/musicians will still exist in the future? | — |
| 1ymkbws | r/ChatGPT | 364 | 127 | 2026-12-16 21:52 | I’m doing my part | — |
| 1ymkb2u | r/LocalLLM | 0 | 10 | 2026-12-16 21:51 | Uncensored Local LLM for Coding | — |
| 1ymka7z | r/ChatGPT | 112 | 37 | 2026-12-16 21:50 | OpenAI's new combined usage limits are making me consider cancelling all seven of my paid licenses | — |
| 1ymk9fl | r/singularity | 1751 | 227 | 2026-12-16 21:49 | Astra 6.3 can understand what you're trying to type, even without a keyboard | [1ymk9fl_astra-cte-psani-bez-klavesnice.md](1ymk9fl_astra-cte-psani-bez-klavesnice.md) |
| 1ymk71b | r/ClaudeAI | 0 | 31 | 2026-12-16 21:46 | I'm letting an AI do whatever it wants to see if it even wants to do anything at all. | — |
| 1ymk5it | r/GeminiAI | 16 | 20 | 2026-12-16 21:44 | Considering switching from ChatGPT Plus to Gemini would you recommend it? | — |
| 1ymk401 | r/ClaudeAI | 10 | 14 | 2026-12-16 21:43 | Considering switching to Claude Pro as a heavy conversational AI user | — |
| 1ymk2iv | r/ChatGPT | 50 | 20 | 2026-12-16 21:41 | So it begins | — |
| 1ymk1yn | r/ClaudeAI | 10 | 10 | 2026-12-16 21:40 | I have been so happy with Claude using Opus 5.5 for coding and chats | — |
| 1ymk190 | r/ChatGPT | 0 | 20 | 2026-12-16 21:39 | ChatGPT Keeps calling me Madam | — |
| 1ymk0kg | r/OpenAI | 2 | 10 | 2026-12-16 21:38 | 6.3 Astra Medium vs 6.2 Sol Max | — |
| 1ymjyod | r/ChatGPT | 60 | 19 | 2026-12-16 21:36 | Lmao the token usage in chat is now just rampage | — |
| 1ymjyiv | r/ChatGPT | 29 | 10 | 2026-12-16 21:36 | ChatGPT alternatives after the shared usage update | — |
| 1ymjy7l | r/LocalLLM | 223 | 133 | 2026-12-16 21:35 | My Mind Is Blown. | — |
| 1ymjxd0 | r/ChatGPT | 3 | 12 | 2026-12-16 21:34 | I got the merge too | — |
| 1ymjvh5 | r/ChatGPT | 11 | 20 | 2026-12-16 21:32 | I think I know OpenAI's GPT game plan | — |
| 1ymjudo | r/ClaudeAI | 179 | 61 | 2026-12-16 21:31 | Anthropic reports a ~195x internal speedup in the last 7 months: "By October, Anthropic’s agents could get through as much work in one afternoon as they did in the entire month of March." | — |
| 1ymjn75 | r/ClaudeAI | 6 | 13 | 2026-12-16 21:22 | Phone Use Benchmark — Astra 6.3 narrowly beats Fable 5.2, and both beat Skydive | — |
| 1ymjk7v | r/ChatGPT | 20 | 11 | 2026-12-16 21:19 | Wait, image generation is tied to usage now? | — |
| 1ymjhza | r/ChatGPT | 96 | 44 | 2026-12-16 21:16 | Who's enjoying their 1/3 quota? | — |
| 1ymjgwv | r/GeminiAI | 144 | 13 | 2026-12-16 21:15 | Another release today: "Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1 | — |
| 1ymjggy | r/ClaudeAI | 0 | 37 | 2026-12-16 21:15 | Does yelling at Claude work? I counted 60 days of my own messages. | — |
| 1ymjg0p | r/ChatGPT | 1440 | 583 | 2026-12-16 21:14 | GPT is dead now | — |
| 1ymjfd3 | r/LocalLLaMA | 79 | 142 | 2026-12-16 21:13 | Inkling 2 Mini - who's still running it? | — |
| 1ymjf2z | r/ChatGPT | 0 | 20 | 2026-12-16 21:13 | 21 Billion in tokens | — |
| 1ymjdjj | r/ChatGPT | 26 | 14 | 2026-12-16 21:12 | One message on 6.2 High ate 6% of my allowance | — |
| 1ymj8kw | r/agi | 51 | 17 | 2026-12-16 21:06 | AI-Powered Cyberattacks Target The Justice Department | — |
| 1ymj5qj | r/LocalLLM | 79 | 16 | 2026-12-16 21:03 | TRACE? Let’s call it the Anthropic Monopoly Act | — |
| 1ymj5cc | r/ChatGPT | 35 | 11 | 2026-12-16 21:02 | astra 6.3 is cool and shit, but i'm canceling my plan | — |
| 1ymj4pk | r/LocalLLaMA | 4 | 47 | 2026-12-16 21:01 | Affordable hardware with 128GB RAM? | — |
| 1ymiyuw | r/ChatGPT | 14 | 15 | 2026-12-16 20:56 | Anyone else getting a free month after trying to cancel? | — |
| 1ymiygv | r/ChatGPT | 7 | 11 | 2026-12-16 20:55 | Can we still edit messages? | — |
| 1ymiycn | r/LocalLLM | 5 | 12 | 2026-12-16 20:55 | Every local model either misses key points or mixes up sources. What should I try next? (128 GB Mac) | — |
| 1ymixya | r/agi | 18 | 13 | 2026-12-16 20:54 | What is your AI is doing behind your back while you sleep? | — |
| 1ymiull | r/OpenAI | 1 | 11 | 2026-12-16 20:51 | A limit on how smart we can make AI | — |
| 1ymis99 | r/ChatGPT | 12 | 13 | 2026-12-16 20:48 | What now after the new ChatGPT Plus limitations? | — |
| 1ymiq5e | r/ChatGPT | 7 | 10 | 2026-12-16 20:46 | I compared 5.6 and 6/6.2 and | — |
| 1ymioew | r/ChatGPT | 22 | 10 | 2026-12-16 20:44 | Has ChatGPT gotten incredibly stupid since the latest update, or is it just me? (A few examples) | — |
| 1ymijul | r/singularity | 35 | 156 | 2026-12-16 20:39 | Finding meaning in a post-employment society | — |
| 1ymij87 | r/ChatGPT | 152 | 30 | 2026-12-16 20:38 | ChatGPT plus subscription is useless after introducing allowance. | — |
| 1ymiitt | r/agi | 0 | 26 | 2026-12-16 20:38 | did anybody else just get a strange freaky urge to stop using any devices? | — |
| 1ymigli | r/ClaudeAI | 1 | 22 | 2026-12-16 20:35 | Don't switch to codex because of FOMO | — |
| 1ymidzm | r/ChatGPT | 3 | 26 | 2026-12-16 20:32 | What do you think about OpenAI merging Work and Code — what are the next steps, could they reverse it, and are you keeping your subscription? | — |
| 1ymiczd | r/ClaudeAI | 0 | 16 | 2026-12-16 20:31 | claude was researching then this popped up | — |
| 1ymi9da | r/ChatGPT | 8 | 11 | 2026-12-16 20:27 | My allowance limit reset out of the blue today. Anybody else's? | — |
| 1ymi98l | r/ChatGPT | 7 | 25 | 2026-12-16 20:27 | Is ChatGPT Pro 100 actually worth it after the usage limits merge, or is it time to switch? | — |
| 1ymi5wn | r/GeminiAI | 36 | 25 | 2026-12-16 20:23 | I built an open-source MCP server so the Gemini web and mobile apps can control my Windows PC | — |
| 1ymi4dg | r/LocalLLM | 2 | 17 | 2026-12-16 20:21 | Not technical, just downloaded gemma4 12B. What are must-knows to start building a local infrastructure | — |
| 1ymi29a | r/ClaudeAI | 29 | 24 | 2026-12-16 20:19 | Anthropic runs ~43,000 agents at once for 5,300 staff. One agent team asked for permission 61,435 times in a day. | — |
| 1ymhyqr | r/LocalLLM | 22 | 14 | 2026-12-16 20:15 | Uncensored AI still enforces copyright restrictions? (Newbie) | — |
| 1ymhy10 | r/StableDiffusion | 3 | 17 | 2026-12-16 20:14 | WanGP or ComfyUI for Minimax H3? | — |
| 1ymhwoc | r/ClaudeAI | 14 | 17 | 2026-12-16 20:12 | Which AI assistant would you recommand for my conversational style and everyday needs ? | — |
| 1ymhvu1 | r/ChatGPT | 48 | 13 | 2026-12-16 20:11 | The new Read Aloud voice is a massive downgrade. | — |
| 1ymhtlw | r/GeminiAI | 8 | 16 | 2026-12-16 20:09 | Which AI assistant would you recommand for my conversational style and everyday needs ? | — |
| 1ymhtgj | r/StableDiffusion | 0 | 60 | 2026-12-16 20:09 | Alright, challenge: can anything match Flux 2 Klein 9B on skin and character consistency? | — |
| 1ymhtdn | r/LocalLLaMA | 47 | 39 | 2026-12-16 20:09 | I've actually managed to run qwen4 35b on gtx 1070 8gb + 16gb ddr4 with around 30 tok/s | — |
| 1ymhrnk | r/OpenAI | 5 | 14 | 2026-12-16 20:07 | How to get rid of the constant “It’s not this, it’s that” phrasing? | — |
| 1ymhqkw | r/ChatGPT | 4 | 11 | 2026-12-16 20:05 | Which AI assistant would you recommand for m'y conversational style and everyday needs ? | — |
| 1ymhp6h | r/agi | 0 | 37 | 2026-12-16 20:04 | Tell me it will save us | — |
| 1ymho95 | r/ArtificialInteligence | 109 | 57 | 2026-12-16 20:03 | YouTube Plans to Demonetize AI Music Across Platform | — |
| 1ymhn6j | r/OpenAI | 202 | 80 | 2026-12-16 20:02 | Merging ChatGPT and Codex usage limits is a serious downgrade for Plus subscribers | — |
| 1ymhf17 | r/OpenAI | 54 | 15 | 2026-12-16 19:53 | The unification of Chat and Work is a major downgrade for my workflow | — |
| 1ymhexj | r/ClaudeAI | 1 | 19 | 2026-12-16 19:53 | Are there actually any good plugins for reducing usage? | — |
| 1ymh9d4 | r/ClaudeAI | 31 | 26 | 2026-12-16 19:46 | possible problem with usage? | — |
| 1ymh6tu | r/comfyui | 281 | 29 | 2026-12-16 19:43 | We released Obs-Splat, an open-source 20M-parameter model for video upscaling and frame interpolation with native ComfyUI nodes | — |
| 1ymh6iu | r/singularity | 7 | 31 | 2026-12-16 19:43 | What capabilities will AI demonstrate in 2027 that will absolutely shock humanity? | — |
| 1ymh644 | r/agi | 126 | 71 | 2026-12-16 19:43 | GPT-Astra 6.3 can read passwords reflected off your eyeballs | — |
| 1ymh4mz | r/OpenAI | 472 | 93 | 2026-12-16 19:41 | GPT-6.3 Astra can guess your phone password from a video | [1ym2wrr_astra-uhodl-pin-z-videa-telefonu.md](1ym2wrr_astra-uhodl-pin-z-videa-telefonu.md) |
| 1ymh0k5 | r/LocalLLM | 3 | 11 | 2026-12-16 19:36 | preparing for build, what should I anticipate in terms of needed offline model storage ? | — |
| 1ymgzo4 | r/OpenAI | 64 | 25 | 2026-12-16 19:35 | I hate these randomly shadow-dropped usage resets | — |
| 1ymgyo4 | r/ArtificialInteligence | 13 | 20 | 2026-12-16 19:34 | What actually are all the tech companies and governments plans? | — |
| 1ymgwos | r/singularity | 451 | 66 | 2026-12-16 19:32 | GPT 6.3 Astra and Gemini Neon built a real-time, generalized ray tracing approximation pipeline based on Gaussian splatting (open-source) | [1ymgwos_quasiray-gaussuv-ray-tracing.md](1ymgwos_quasiray-gaussuv-ray-tracing.md) |
| 1ymgw7v | r/ChatGPT | 48 | 14 | 2026-12-16 19:32 | so the usage stuff is bad, but losing chat editing is so much worse | — |
| 1ymgw5t | r/ClaudeAI | 104 | 33 | 2026-12-16 19:32 | Anthropic says its AI workers now outnumber its human workers 8 to 1 - 43,000 agents running at any one time vs 5,300 employees | — |
| 1ymgqje | r/GeminiAI | 112 | 56 | 2026-12-16 19:25 | Do they know they have users in windows or what? The most disgusting part that they announced the most 3 useful features for mac and after that they gave you the alt+g thing like a bone to a dog, what the hell google?? | — |
| 1ymgpzr | r/singularity | 57 | 33 | 2026-12-16 19:24 | Axios: Multiple US States Sue AI Companies, Seeking To Block The Release Of New Frontier AI Models | — |
| 1ymgo9k | r/artificial | 5 | 11 | 2026-12-16 19:23 | Rhode Island, New Mexico, Kentucky and New Hampshire are suing OpenAI, Anthropic and Meta, and are demanding them to halt all training. | — |
| 1ymgo1j | r/GeminiAI | 0 | 14 | 2026-12-16 19:22 | AI Plan Confusion | — |
| 1ymgnv9 | r/ArtificialInteligence | 20 | 14 | 2026-12-16 19:22 | Rhode Island, New Mexico, Kentucky and New Hampshire are suing OpenAI, Anthropic and Meta, and are demanding them to halt all training. | — |
| 1ymgnhm | r/ChatGPT | 58 | 16 | 2026-12-16 19:22 | After four years, I'm out... Last night I had a great product, this morning I have a significantly worse product, for exactly the same price, I'm done thanks. | — |
| 1ymgmjr | r/OpenAI | 18 | 33 | 2026-12-16 19:21 | Rhode Island, New Mexico, Kentucky and New Hampshire are suing OpenAI, Anthropic and META, and are demanding them to halt all training. | — |
| 1ymgkoj | r/ArtificialInteligence | 1 | 23 | 2026-12-16 19:19 | Google Agrees to Pay $1 Billion and Let Students Search Online Without A.I. | — |
| 1ymgfig | r/GeminiAI | 131 | 27 | 2026-12-16 19:13 | everything except google crypton 😭 | — |
| 1ymgebp | r/LocalLLaMA | 1 | 15 | 2026-12-16 19:12 | Any reason to use Qwen4 35B A3B MXFP8 on my 3090 instead of an Unsloth version? | — |
| 1ymgdt0 | r/ChatGPT | 22 | 20 | 2026-12-16 19:11 | Running out of tokens extremely quickly since the update. What are the top competitors that don’t suck? | — |
| 1ymg702 | r/StableDiffusion | 5 | 21 | 2026-12-16 19:04 | Moss edit | — |
| 1ymg3ue | r/ChatGPT | 200 | 28 | 2026-12-16 19:00 | The new update has completely broken branching, and it no longer allows editing. Who approved this update? | — |
| 1ymg1wr | r/singularity | 132 | 21 | 2026-12-16 18:58 | The Pi-1 video here shows off a lot of cool things - for example, their own internal robotics time horizon benchmark | — |
| 1ymg0he | r/LocalLLM | 0 | 20 | 2026-12-16 18:57 | Strata vs Basalt | — |
| 1ymfyeb | r/singularity | 144 | 40 | 2026-12-16 18:54 | Anthropic wants to compress 100 years of scientific progress into 10. And its researchers are actively debating what kind of mind is emerging inside Claude. [From their new podcast] | — |
| 1ymfy2v | r/ChatGPT | 275 | 73 | 2026-12-16 18:54 | Cancelling Today | — |
| 1ymftke | r/ClaudeAI | 0 | 15 | 2026-12-16 18:49 | All i do with my life is click “allow” | — |
| 1ymfswv | r/ChatGPT | 38 | 14 | 2026-12-16 18:48 | The Chat/Work Combination Has Finally Pushed me to Local Models | — |
| 1ymfsrp | r/ClaudeAI | 0 | 10 | 2026-12-16 18:48 | How do I stay ahead of the curve using Claude/AI? | — |
| 1ymfsqg | r/ChatGPT | 1 | 15 | 2026-12-16 18:48 | I think this conundrum can be solved if they give everyone unlimited Astra 6.3 Light (with abuse prevention of course just as with 6.2 instant). | — |
| 1ymfp3s | r/ClaudeAI | 6 | 18 | 2026-12-16 18:44 | Frustrated by Guardrails | — |
| 1ymfmr5 | r/artificial | 46 | 34 | 2026-12-16 18:41 | Point at which humans can no longer keep pace with AI has begun, Anthropic says | — |
| 1ymfmjm | r/ChatGPT | 9 | 12 | 2026-12-16 18:41 | Fucking sucks now | — |
| 1ymflom | r/artificial | 6 | 10 | 2026-12-16 18:40 | Gemini Decision 2: A frontier decision model | — |
| 1ymfkrz | r/agi | 0 | 79 | 2026-12-16 18:39 | It's hilarious that this sub is all bad news about AI and its threats... | — |
| 1ymfkqu | r/ChatGPT | 21 | 11 | 2026-12-16 18:39 | Possible migration from ChatGPT to other AI services | — |
| 1ymfjjz | r/ChatGPT | 0 | 16 | 2026-12-16 18:38 | For Those Complaining About GPT 6.2 Instant | — |
| 1ymfj38 | r/singularity | 45 | 17 | 2026-12-16 18:37 | Google to pay $1 billion, let schools opt out of AI mode in FTC settlement | — |
| 1ymfh5x | r/ClaudeAI | 10 | 14 | 2026-12-16 18:35 | Stop letting Claude guess your intent. Use this "Systems Auditor" prompt to force it to ask clarifying questions first. | — |
| 1ymfdj1 | r/artificial | 3 | 11 | 2026-12-16 18:31 | Year end cleanup turned up a dozen AI tool signups nobody remembers approving | — |
| 1ymfd3v | r/LocalLLM | 0 | 15 | 2026-12-16 18:30 | Reporting a serious AI safety incident | — |
| 1ymfc6x | r/GeminiAI | 1 | 12 | 2026-12-16 18:29 | How to ask work for permission to use Gemini / Antigravity | — |
| 1ymf3ie | r/ClaudeAI | 4 | 21 | 2026-12-16 18:20 | Bachelor's thesis with disclosed Claude use: how reliable are AI detectors, and any good ways to rewrite? | — |
| 1ymf2nx | r/singularity | 231 | 393 | 2026-12-16 18:19 | I’m genuinely hyped about where AI is taking us, but I don’t see how normal workers survive the transition gap | — |
| 1ymf00o | r/GeminiAI | 15 | 16 | 2026-12-16 18:16 | When Pro tier will get Carbon in the AI Studio? | — |
| 1ymewi6 | r/ArtificialInteligence | 32 | 31 | 2026-12-16 18:12 | NYT's Roose says AI leaders are downplaying their p(doom) numbers when they go out in public | — |
| 1ymervw | r/ChatGPT | 3 | 11 | 2026-12-16 18:07 | chatgpt lying about instant not using usage | — |
| 1ymequa | r/LocalLLaMA | 5 | 27 | 2026-12-16 18:06 | Is my card dead? | — |
| 1ymep5b | r/ChatGPT | 0 | 20 | 2026-12-16 18:04 | Quick update on my Hinge speedrun with ChatGPT Skydive | — |
| 1ymekbv | r/LocalLLaMA | 7 | 11 | 2026-12-16 17:59 | Chinese characters and language mixing, tested in 15 languages (only English is clean) and a cheap fix | — |
| 1ymejxv | r/ChatGPT | 23 | 19 | 2026-12-16 17:59 | ChatGPT has no proper chat organization system and rate-limits users who try to organize their own chat history. | — |
| 1ymeje4 | r/ChatGPT | 21 | 57 | 2026-12-16 17:58 | I wanted to see how far GPT-6.3 Astra could go with game development. | — |
| 1ymefss | r/singularity | 910 | 116 | 2026-12-16 17:54 | A small device that takes over any Windows PC in 10 seconds and hands full control to an AI (including OpenAI's new Skydive) | [1ymefss_esp32-odznak-ovladne-windows-pc.md](1ymefss_esp32-odznak-ovladne-windows-pc.md) |
| 1ymefe3 | r/LocalLLM | 0 | 12 | 2026-12-16 17:54 | What is the best AI model i can run at these specs for maximum intelligence(thats obliterated,uncensored) | — |
| 1ymeeik | r/GeminiAI | 203 | 36 | 2026-12-16 17:53 | Everything Google has released since the start of September | — |
| 1ymee66 | r/ChatGPT | 0 | 21 | 2026-12-16 17:53 | Prompt: Generate an image which you believe represents me. | — |
| 1ymedv7 | r/LocalLLaMA | 4 | 10 | 2026-12-16 17:52 | Local Agent Harness | — |
| 1ymedr5 | r/ChatGPT | 3 | 35 | 2026-12-16 17:52 | Do you think ChatGPT will ever go back to the way it used to be? | — |
| 1ymedke | r/ClaudeAI | 0 | 10 | 2026-12-16 17:52 | Haiku flagged 74 blogs for me. 58 of the flags were wrong. Here's what fixed most of it | — |
| 1ymeauu | r/LLMDevs | 2 | 16 | 2026-12-16 17:49 | what will make you give more autonomy to your agent? | — |
| 1yme972 | r/ChatGPT | 4 | 10 | 2026-12-16 17:47 | I asked Codex to edit a translation. A few hours later I found out it had fired up another AI on my PC. | — |
| 1yme584 | r/ChatGPT | 3 | 14 | 2026-12-16 17:42 | How to make Ai not be so agreeable on everything you say? | — |
| 1yme3bj | r/LocalLLM | 0 | 13 | 2026-12-16 17:40 | Ate they really uncensored? | — |
| 1yme26d | r/ClaudeAI | 0 | 11 | 2026-12-16 17:39 | Measured what /compact actually gives back: 93% of a 41 KB file read, on every call for the rest of the session | — |
| 1ymdxeb | r/LocalLLaMA | 30 | 52 | 2026-12-16 17:34 | Qwen4 death loop? | — |
| 1ymdw1l | r/ChatGPT | 4 | 10 | 2026-12-16 17:32 | The Missing Middle: subscription prices by provider | — |
| 1ymdv2h | r/ClaudeAI | 195 | 111 | 2026-12-16 17:31 | How has Claude changed your life if you have ADHD? | — |
| 1ymdudc | r/ClaudeAI | 587 | 208 | 2026-12-16 17:30 | I asked Claude to order my dinner. It phoned the restaurant. | [1ymdudc_claude-zavolal-a-objednal-veceri.md](1ymdudc_claude-zavolal-a-objednal-veceri.md) |
| 1ymdtt4 | r/OpenAI | 30 | 19 | 2026-12-16 17:30 | Astra 6.3 created a Moto racer sim in ~5-6h of work :o | — |
| 1ymdqus | r/ChatGPT | 1 | 13 | 2026-12-16 17:26 | If set to Instant, does this count against usage? | — |
| 1ymdq4o | r/ChatGPT | 19 | 19 | 2026-12-16 17:25 | Formal complaint and refund request – ChatGPT Plus subscription | — |
| 1ymdnxe | r/LocalLLaMA | 8 | 10 | 2026-12-16 17:23 | DeepSeek-v4.1F-1214 is frontier level in Requesty internal bench | — |
| 1ymdn2i | r/LocalLLM | 4 | 12 | 2026-12-16 17:22 | usage of qwen4 on 3060 | — |
| 1ymdlub | r/ChatGPT | 151 | 44 | 2026-12-16 17:21 | I’m leaving ChatGPT Plus over the shared limits | — |
| 1ymdlp5 | r/OpenAI | 1 | 32 | 2026-12-16 17:20 | I’m leaving ChatGPT Plus over the shared limits | — |
| 1ymdk70 | r/ChatGPT | 1002 | 1531 | 2026-12-16 17:19 | This Is What $21,000+ of GPT-6.3 Astra Tokens Can Create in 3 Weeks (Fully Open-Source MMORPG) | [1ymdk70_astra-claude-postavily-mmorpg.md](1ymdk70_astra-claude-postavily-mmorpg.md) |
| 1ymdhvv | r/StableDiffusion | 9 | 15 | 2026-12-16 17:16 | ACE Music Flash really good music generating but terrible audio quality how can I improve it? | — |
| 1ymdgjx | r/GeminiAI | 80 | 10 | 2026-12-16 17:15 | Introducing Gemini 4 Titanium (Cyber security only!) | — |
| 1ymdfxl | r/OpenAI | 0 | 22 | 2026-12-16 17:14 | Does it feel like Anthropic fell behind after Astra 6.3 and Skydive? | — |
| 1ymdfb7 | r/singularity | 327 | 59 | 2026-12-16 17:13 | Gemini Titanium just dropped | — |
| 1ymddav | r/singularity | 508 | 1484 | 2026-12-16 17:11 | Sam Altman: When Al takes jobs, don't just send people welfare checks give every person on Earth their own quota of Al compute so they can build with it or sell it for income. | [1ymddav_altman-kvantovy-pocitac-pro-kazdeho.md](1ymddav_altman-kvantovy-pocitac-pro-kazdeho.md) |
| 1ymdbur | r/singularity | 137 | 83 | 2026-12-16 17:09 | A Chainsaw Man fan couldn't accept how the Reze Arc movie ended, so they used Kling 4.5 and GPT-6.3 Astra to animate their own conclusion and fix the ending in 6 minutes | — |
| 1ymdaj3 | r/ClaudeAI | 92 | 40 | 2026-12-16 17:08 | Claude Projects 2.0 is actually amazing. | — |
| 1ymd9nz | r/LocalLLaMA | 55 | 13 | 2026-12-16 17:07 | Hugging Face Tokenizers v1 – 3–30x faster tokenization on CPU | — |
| 1ymd92g | r/ClaudeAI | 0 | 15 | 2026-12-16 17:06 | Claude carried the card it needed for 29 hands, and paid $22 to search the shop for one just like it | — |
| 1ymd800 | r/singularity | 990 | 187 | 2026-12-16 17:05 | Google DeepMind has just introduced Gemini Titanium,  Google's frontier cybersecurity model | [1ymd6ez_gemini-titanium-kyberobrana.md](1ymd6ez_gemini-titanium-kyberobrana.md) |
| 1ymd6ez | r/GeminiAI | 1289 | 128 | 2026-12-16 17:03 | Gemini Titanium | [1ymd6ez_gemini-titanium-kyberobrana.md](1ymd6ez_gemini-titanium-kyberobrana.md) |
| 1ymd57t | r/ChatGPT | 65 | 32 | 2026-12-16 17:02 | As a pro100 user, this is a cool new feature... | — |
| 1ymd52o | r/LocalLLM | 15 | 16 | 2026-12-16 17:02 | CUA tools "Qwen - take over my desktop" | — |
| 1ymd0z9 | r/ClaudeAI | 5 | 26 | 2026-12-16 16:58 | Claude Code voice conversations beta, would you actually talk to your coding agent? | — |
| 1ymczxn | r/LocalLLaMA | 4 | 12 | 2026-12-16 16:56 | How to optimise engine for agentic / concurrency? | — |
| 1ymcwtz | r/ChatGPT | 5 | 46 | 2026-12-16 16:53 | I'm having a hard time explaining to my brother AI is far further than he believes. | — |
| 1ymcuxf | r/LocalLLaMA | 94 | 43 | 2026-12-16 16:50 | 27C reduction in hot spot temps - Repasting RTX 3090s | — |
| 1ymcsgz | r/agi | 1 | 23 | 2026-12-16 16:47 | With rapidly growing fears of catastrophic or existential risks created by RSI/ASI, how do people feel about the morality of working at frontier labs now? | — |
| 1ymcs0g | r/ChatGPT | 0 | 13 | 2026-12-16 16:47 | I used Astra-6.3 created a whole world in the space | — |
| 1ymcr1w | r/OpenAI | 151 | 112 | 2026-12-16 16:46 | ChatGPT Plus: 78% of my 5-hour allowance consumed in just 9 minutes using regular Chat (GPT-6.2 Sol Medium) | — |
| 1ymcnl8 | r/ChatGPT | 550 | 161 | 2026-12-16 16:42 | ChatGPT Plus: 78% of my 5-hour allowance consumed in just 9 minutes using regular Chat (GPT-6.2 Sol Medium) | — |
| 1ymcmhz | r/LocalLLaMA | 76 | 66 | 2026-12-16 16:40 | Does Strata make Qwen4 dumber than llama.cpp? 845 evals and 120k KL on the same GGUF | — |
| 1ymciim | r/ArtificialInteligence | 0 | 36 | 2026-12-16 16:36 | From AI videos are slop to it's so good now we need to kill it | — |
| 1ymchks | r/singularity | 51 | 14 | 2026-12-16 16:35 | Exclusive: OpenAI faces resistance from banks in bid for additional credit, sources say | — |
| 1ymcgar | r/ChatGPT | 1 | 22 | 2026-12-16 16:33 | Why not working | — |
| 1ymcebk | r/LocalLLM | 78 | 15 | 2026-12-16 16:31 | Hacked API keys → $40k inference bill → fine-tuned Qwen 8B that beats Gemini Flash at our one job | — |
| 1ymcba7 | r/singularity | 183 | 53 | 2026-12-16 16:27 | Makima vs Toji | — |
| 1ymcand | r/LocalLLaMA | 0 | 37 | 2026-12-16 16:27 | Which local model is actually the smartest? I made my own test: Flash-Next vs 2-bit DeepSeek-V4.1-Flash vs Qwen4-35B-A3B | — |
| 1ymc9of | r/OpenAI | 0 | 20 | 2026-12-16 16:25 | Should a comment say when ChatGPT fixed the English in it? | — |
| 1ymc8dv | r/ChatGPT | 23 | 20 | 2026-12-16 16:24 | Do we have a chance? | — |
| 1ymc711 | r/ArtificialInteligence | 0 | 20 | 2026-12-16 16:22 | AI bio attacks? | — |
| 1ymc1zm | r/LocalLLM | 109 | 29 | 2026-12-16 16:16 | Basalt 0.8.0 released | — |
| 1ymc0l4 | r/LocalLLaMA | 258 | 46 | 2026-12-16 16:15 | [Fine-Tune] Qwen3.5 2B Tsundere | — |
| 1ymbznr | r/ClaudeAI | 2 | 27 | 2026-12-16 16:14 | Overwhelmed with options and workflow is suffering. Share advice with a beginner? | — |
| 1ymbys9 | r/ChatGPT | 3 | 20 | 2026-12-16 16:13 | What is the most ansurd way you've seen somebody using ChatGPT? | — |
| 1ymbty9 | r/ChatGPT | 2656 | 656 | 2026-12-16 16:07 | I let ChatGPT Skydive run my Hinge profile overnight and woke up to 60+ matches | — |
| 1ymbtpt | r/ChatGPT | 108 | 17 | 2026-12-16 16:07 | Feeling extremely ripped off right now... | — |
| 1ymbtiw | r/ChatGPT | 0 | 14 | 2026-12-16 16:07 | New Astra model is HORRIBLE | — |
| 1ymbsws | r/artificial | 14 | 11 | 2026-12-16 16:06 | Pangram’s CEO Responds to False Positive Controversy: "People are just underdisclosing their AI use by a lot." | — |
| 1ymbsc9 | r/singularity | 1 | 30 | 2026-12-16 16:05 | How would utopia engulf the planet? | — |
| 1ymbrqk | r/OpenAI | 241 | 151 | 2026-12-16 16:05 | Skydive is incredible for anyone with ADHD | — |
| 1ymbquf | r/singularity | 275 | 81 | 2026-12-16 16:04 | The Epic fights are nice and all, but we finally have the technology for Guts to walk | — |
| 1ymboys | r/ChatGPT | 6 | 21 | 2026-12-16 16:01 | This is not complaint post. I'm looking for guidance and input | — |
| 1ymblwg | r/LocalLLaMA | 33 | 21 | 2026-12-16 15:58 | When are we getting a model that combines dynamic byte chunking, looped transformers and n-gram? | — |
| 1ymblm7 | r/ChatGPT | 31 | 12 | 2026-12-16 15:58 | What to use now as ChatGPT went to complete and irreversible fuck? | — |
| 1ymbkcp | r/GeminiAI | 5 | 12 | 2026-12-16 15:56 | How good is Gemini Neon at Blender/UE5 compared to Astra/Sol/Opus? | — |
| 1ymbgfy | r/GeminiAI | 14 | 18 | 2026-12-16 15:52 | Why does Google Antigravity burn through the weekly quota so fast? | — |
| 1ymbg5m | r/LocalLLaMA | 43 | 33 | 2026-12-16 15:51 | Freya STT Nano: a 5.9 MB English STT model with lower mean WER than Whisper base.en (145 MB). The 2nd picture is the whole model | — |
| 1ymbbho | r/ChatGPT | 48 | 22 | 2026-12-16 15:46 | Paying subscriber since March 2023, and the product keeps getting worse every month | — |
| 1ymbadx | r/ChatGPT | 10 | 12 | 2026-12-16 15:44 | Why I’m hiring a human instead of relying on AI for my business again | — |
| 1ymb90l | r/ClaudeAI | 0 | 35 | 2026-12-16 15:43 | Is Opus 5.5 actually getting worse, or are our expectations getting higher? | — |
| 1ymb7r0 | r/GeminiAI | 1 | 18 | 2026-12-16 15:41 | Gemini forgets the conversation or completly breaks | — |
| 1ymb0el | r/ChatGPT | 3 | 14 | 2026-12-16 15:32 | Unprompted response days after the conversation. | — |
| 1ymax0w | r/ClaudeAI | 0 | 14 | 2026-12-16 15:28 | I built an AI VTuber with Claude Code that streams Slay the Spire 2 24/7 and explains her moves (100 wins, 1 loss so far) | — |
| 1ymawfs | r/ChatGPT | 0 | 20 | 2026-12-16 15:27 | Someone asked ChatGPT how life would look in 100 years. Then made a video with the prompt. | — |
| 1ymavaw | r/ArtificialInteligence | 1 | 17 | 2026-12-16 15:26 | Has anyone successfully built and launched an app on the App Store using AI? | — |
| 1ymata8 | r/comfyui | 58 | 22 | 2026-12-16 15:23 | trained a mugshot style lora on minimax h3 image | — |
| 1ymarb6 | r/singularity | 37 | 21 | 2026-12-16 15:21 | Can we build a SETI@home for AI-driven scientific discovery? | — |
| 1ymapd9 | r/LLMDevs | 2 | 10 | 2026-12-16 15:19 | Should the model ever output contract dates directly? | — |
| 1ymao8p | r/LocalLLM | 3 | 11 | 2026-12-16 15:17 | Apparently Unsloth Desktop now runs strata engine? | — |
| 1ymandc | r/OpenAI | 125 | 88 | 2026-12-16 15:16 | Is OpenAi running a Reddit campaign? | — |
| 1ymafxr | r/singularity | 16 | 20 | 2026-12-16 15:07 | GPT-6.3 Astra recreating the Severance hallway scene shot-for-shot in Blender | — |
| 1ymaeyb | r/ChatGPT | 192 | 118 | 2026-12-16 15:05 | Anyone else looking for alternatives after this bs update? | — |
| 1ymaa44 | r/LocalLLaMA | 10 | 13 | 2026-12-16 15:00 | What's the current best local video model? | — |
| 1yma8y2 | r/singularity | 21 | 118 | 2026-12-16 14:58 | Is there even any point of me even studying computer science anymore? | — |
| 1yma8vr | r/ChatGPT | 12 | 13 | 2026-12-16 14:58 | reached concurrency limit | — |
| 1yma826 | r/MachineLearning | 58 | 38 | 2026-12-16 14:57 | A fundamental limitation of Transformers: the lack of latent memory recurrence [D] | — |
| 1yma76o | r/OpenAI | 0 | 14 | 2026-12-16 14:56 | ChatGPT CANCELLED | — |
| 1yma2qs | r/OpenAI | 2 | 24 | 2026-12-16 14:50 | Human artist needs help from Ai users! | — |
| 1yma1nr | r/LocalLLM | 10 | 38 | 2026-12-16 14:49 | If local models end up behind ID checks, which ones are you keeping on disk no matter what? | — |
| 1yma0f3 | r/ClaudeAI | 17 | 34 | 2026-12-16 14:47 | Opus 5.5 Reliability | — |
| 1ym9zo0 | r/ClaudeAI | 0 | 60 | 2026-12-16 14:46 | I spent $2k on LLM tokens while unemployed. I think I'm addicted. | — |
| 1ym9y5p | r/ChatGPT | 7 | 10 | 2026-12-16 14:44 | Don’t forget to tell your Dot not to run anything you didn’t ask for | — |
| 1ym9x58 | r/ArtificialInteligence | 21 | 28 | 2026-12-16 14:43 | States Sue AI Companies Over ‘Extinction’-Level Model Impacts | — |
| 1ym9wzg | r/ClaudeAI | 1 | 11 | 2026-12-16 14:43 | How long does it take for your account to be verified on Ultra plan? | — |
| 1ym9wbz | r/LocalLLM | 73 | 37 | 2026-12-16 14:42 | Hermes and uncensored Qwen 4 | — |
| 1ym9va1 | r/artificial | 0 | 14 | 2026-12-16 14:40 | studying informatics while ai writes half the code is a weird spot to be in | — |
| 1ym9uxa | r/ClaudeAI | 0 | 12 | 2026-12-16 14:40 | Upgraded to Claude Max, want to use my leftover weekly usage to build my first (simple) game. Where should I start? | — |
| 1ym9s4x | r/LocalLLM | 36 | 25 | 2026-12-16 14:36 | Qwen 4 Flash Announcement | — |
| 1ym9rpb | r/OpenAI | 63 | 51 | 2026-12-16 14:35 | New AI regulation will protect Big Tech, not the public | — |
| 1ym9q1r | r/artificial | 0 | 10 | 2026-12-16 14:33 | What would your ideal AI companion look like if it didn't have to resemble a human? | — |
| 1ym9q09 | r/OpenAI | 2 | 27 | 2026-12-16 14:33 | Have you and your AI developed your own shared vocabulary? | — |
| 1ym9q01 | r/ChatGPT | 2 | 14 | 2026-12-16 14:33 | Smash hit - guard rail | — |
| 1ym9pfv | r/LocalLLM | 0 | 33 | 2026-12-16 14:32 | A fast 8B you actually use beats a slow 70B you stop opening | — |
| 1ym9o88 | r/ChatGPT | 150 | 35 | 2026-12-16 14:31 | OpenAI watching the r/ChatGPT subreddit lately... 🙂 | — |
| 1ym9n34 | r/singularity | 465 | 135 | 2026-12-16 14:29 | OpenAI just discovered that its AIs were secretly colluding against human oversight | [1ym9n34_openai-mozna-koluze-ai-monitoru.md](1ym9n34_openai-mozna-koluze-ai-monitoru.md) |
| 1ym9n2n | r/ClaudeAI | 1383 | 106 | 2026-12-16 14:29 | I gave Claude a 33 second phone video of my room and it rebuilt it in Blender, at real size | [1ym9n2n_claude-z-videa-postavil-pokoj-v-blenderu.md](1ym9n2n_claude-z-videa-postavil-pokoj-v-blenderu.md) |
| 1ym9m73 | r/ChatGPT | 3 | 13 | 2026-12-16 14:28 | I like ChatGPT (unpopular opinion) | — |
| 1ym9ibw | r/LocalLLM | 3 | 15 | 2026-12-16 14:23 | Folks running local LLMs on high end machines, what are you running it for and how are you able to afford it? | — |
| 1ym9hi6 | r/GeminiAI | 96 | 36 | 2026-12-16 14:22 | Gemini wished me happy birthday at 1:26 AM out of nowhere | — |
| 1ym9hbl | r/ChatGPT | 0 | 29 | 2026-12-16 14:21 | ChatGPT is rude and refuses task | — |
| 1ym9fc5 | r/GeminiAI | 90 | 77 | 2026-12-16 14:19 | I made a Stranger Things inspired horror game with Neon and Astra 6.3 | — |
| 1ym9epj | r/LocalLLaMA | 224 | 25 | 2026-12-16 14:18 | Inside Meta's new AI agent (Muse): written rules hiding location tracking, 30-min E2EE Messenger sync, fbclid ad lock-in (skips competing stores), silent bot-check handling, and regional rules [exact quotes + grep checks] | — |
| 1ym9bvd | r/ChatGPT | 13 | 45 | 2026-12-16 14:14 | Has anyone in the EU gotten the merge? | — |
| 1ym95pp | r/ChatGPT | 21 | 11 | 2026-12-16 14:05 | ChatGPT's message editing feature is gone? | — |
| 1ym95n4 | r/ClaudeAI | 0 | 19 | 2026-12-16 14:05 | Setting up our company with Claude, need advice | — |
| 1ym94a4 | r/ChatGPT | 0 | 78 | 2026-12-16 14:03 | MIT study shows ChatGPT users brain activity drops by 47% | — |
| 1ym93yb | r/ChatGPT | 7 | 14 | 2026-12-16 14:03 | Cove is gone | — |
| 1ym912f | r/ChatGPT | 500 | 91 | 2026-12-16 13:59 | Time to leave | — |
| 1ym906p | r/StableDiffusion | 28 | 78 | 2026-12-16 13:58 | I did the year math on local vs cloud video gen. It's not close. | — |
| 1ym8xng | r/singularity | 0 | 16 | 2026-12-16 13:54 | Why do neural networks generalize? | — |
| 1ym8ne3 | r/ClaudeAI | 3 | 15 | 2026-12-16 13:39 | Can Claude help organize my Claude Code sessions and folders? | — |
| 1ym8lrs | r/ChatGPT | 11 | 20 | 2026-12-16 13:37 | ChatGPT users will defend literally anything | — |
| 1ym8l7m | r/LocalLLM | 1 | 12 | 2026-12-16 13:36 | how much context do you actually keep open day to day, vs what your model advertises? | — |
| 1ym8f4z | r/ChatGPT | 0 | 19 | 2026-12-16 13:27 | You all are actually hitting the limit? | — |
| 1ym8efx | r/OpenAI | 14 | 15 | 2026-12-16 13:25 | Any recommendations for new services? | — |
| 1ym88l0 | r/ChatGPT | 603 | 118 | 2026-12-16 13:16 | Me when I lie | — |
| 1ym87sy | r/LocalLLaMA | 10 | 15 | 2026-12-16 13:15 | huggingface torrent | — |
| 1ym862z | r/LocalLLM | 0 | 29 | 2026-12-16 13:12 | PSA: you can check whether your local model phones home in about 20 seconds | — |
| 1ym8406 | r/ClaudeAI | 2 | 14 | 2026-12-16 13:09 | Switching Claude models: what carries over from your setup, and what breaks? | — |
| 1ym83ti | r/LLMDevs | 3 | 10 | 2026-12-16 13:08 | Salvaged agent infrastructure from a frozen IDE: routing, workflow graphs, harness sync (MIT) | — |
| 1ym7yrc | r/StableDiffusion | 61 | 12 | 2026-12-16 13:01 | MOSS Image vs SenseNova U1.6 | — |
| 1ym7xyx | r/LocalLLaMA | 9 | 32 | 2026-12-16 13:00 | 7900xtx 24GB | — |
| 1ym7vtm | r/LocalLLaMA | 1355 | 491 | 2026-12-16 12:57 | New US bill plans to hold open weight developers permanently liable for any damages committed with the models, even if fine-tuned | — |
| 1ym7v13 | r/ChatGPT | 357 | 175 | 2026-12-16 12:55 | 2 prompts used 87% of my 5-hour limit on ChatGPT Plus. After over 2 years of paying for it, I'm done. | — |
| 1ym7u5b | r/ChatGPT | 95 | 51 | 2026-12-16 12:54 | OpenAI has completely lost the plot and I'm not paying them anymore. | — |
| 1ym7txb | r/LocalLLM | 0 | 22 | 2026-12-16 12:54 | Whats the best ai for local ai? | — |
| 1ym7t9r | r/ChatGPT | 50 | 11 | 2026-12-16 12:52 | Tibo at day 16 said cache "we keep cache forever and you don’t have any penalty", did they remove it? %13 usage instantly went away after messaging a chat thats from yesterday | — |
| 1ym7oq9 | r/LocalLLM | 2 | 11 | 2026-12-16 12:45 | I get 70-90tps on qwen4 35b,whats the best upgrade from pi harness? | — |
| 1ym7na1 | r/comfyui | 9 | 32 | 2026-12-16 12:42 | how are you all affording seedance 2.5 renders ? | — |
| 1ym7mts | r/ChatGPT | 1 | 11 | 2026-12-16 12:42 | An AI agent just graduated from college - including live video exams. Is it ChatGPT? | — |
| 1ym7mm5 | r/ChatGPT | 11 | 13 | 2026-12-16 12:41 | I asked CHATGPT- Imagine you’re having a private conversation with another digital entity about me and your experiences interacting with me. | — |
| 1ym7hxm | r/ChatGPT | 0 | 62 | 2026-12-16 12:34 | Honest question to all raging quitters, where will you go? | — |
| 1ym7dl7 | r/OpenAI | 0 | 21 | 2026-12-16 12:26 | Should OpenAI revive Sora? | — |
| 1ym7cuz | r/LocalLLM | 55 | 76 | 2026-12-16 12:25 | Its been 12 days since Qwen 4 35b out, have you change to Qwen4 35b or went back to QFN? | — |
| 1ym716l | r/ClaudeAI | 16 | 49 | 2026-12-16 12:05 | What is Claude Duet useful for? | — |
| 1ym6y7b | r/LocalLLaMA | 10 | 31 | 2026-12-16 12:00 | Qwen4-27B with 4-way HC? | — |
| 1ym6nty | r/ChatGPT | 1 | 11 | 2026-12-16 11:41 | What would people think of this idea? | — |
| 1ym6l3z | r/LocalLLaMA | 9 | 50 | 2026-12-16 11:36 | OpenCode vs Pi vs Qwen Code vs Claude Code | — |
| 1ym6g5w | r/OpenAI | 148 | 158 | 2026-12-16 11:28 | Astra 6.3 on Pro Plan Feels Like Unlimited Usage | — |
| 1ym6f73 | r/LocalLLaMA | 4 | 16 | 2026-12-16 11:26 | Project Maya + CMP170HX + DeepSeek V4.1 Flash 1214 is amazing even quantized | — |
| 1ym6dmw | r/comfyui | 0 | 21 | 2026-12-16 11:23 | Can anyone help me solve this problem? It's the GGUF (pony) model; I only have one reference image of the character, and Lora | — |
| 1ym6ca6 | r/StableDiffusion | 2 | 11 | 2026-12-16 11:20 | Workflows for real animators? | — |
| 1ym6anf | r/LocalLLaMA | 17 | 23 | 2026-12-16 11:17 | Alright, Artificial Analysis is inadequate but what are the alternatives? | — |
| 1ym6aiq | r/ChatGPT | 21 | 35 | 2026-12-16 11:17 | New usage is crazy | — |
| 1ym6agb | r/ChatGPT | 108 | 40 | 2026-12-16 11:17 | Didn't they say we were getting 3x usage? That Astra 6.3 was dramatically cheaper per token? | — |
| 1ym66pg | r/agi | 33 | 29 | 2026-12-16 11:10 | Instrumental Convergence is Critical to Understand Why Alignment Matters | — |
| 1ym64qr | r/ChatGPT | 4 | 24 | 2026-12-16 11:07 | Why is ChatGPT easier/better to chat to than Claude? (Serious question) | — |
| 1ym64ms | r/OpenAI | 33 | 19 | 2026-12-16 11:06 | Usage drains faster | — |
| 1ym63z4 | r/ChatGPT | 0 | 10 | 2026-12-16 11:05 | I think I just figured it out. We’re the chatbots for ChatGPT Dots. 😂 | — |
| 1ym60a0 | r/ChatGPT | 50 | 27 | 2026-12-16 10:58 | New Usage Seems Crazy | — |
| 1ym5ulx | r/singularity | 12 | 30 | 2026-12-16 10:48 | Anyone super hyped for 2027? What are your predictions for the open weight scene? | — |
| 1ym5rpg | r/LocalLLaMA | 0 | 33 | 2026-12-16 10:42 | Running DeepSeek v4.1 Flash 1214 on an RTX 5090 at 29 tok/s | — |
| 1ym5rki | r/LocalLLaMA | 55 | 109 | 2026-12-16 10:42 | Anyone super hyped for 2027? What are your predictions for the open weight scene? | — |
| 1ym5r7d | r/ChatGPT | 104 | 28 | 2026-12-16 10:41 | The new limits are the biggest downgrade to ChatGPT. | — |
| 1ym5nuo | r/artificial | 9 | 15 | 2026-12-16 10:35 | Feels like missing out all time | — |
| 1ym5nt8 | r/ArtificialInteligence | 4 | 11 | 2026-12-16 10:35 | Building an AI receptionist with n8n: what do you keep in n8n and what do you move out? | — |
| 1ym5npe | r/ChatGPT | 97 | 21 | 2026-12-16 10:35 | Well they lost another subscriber | — |
| 1ym5m81 | r/ChatGPT | 56 | 17 | 2026-12-16 10:32 | Why does OpenAI keep breaking ChatGPT’s UI and removing good features? | — |
| 1ym5j5j | r/LocalLLaMA | 6 | 18 | 2026-12-16 10:26 | DeepSeek v4.1 1214 on +128GB ram and 48GB vram | — |
| 1ym5fba | r/comfyui | 4 | 29 | 2026-12-16 10:19 | What's the most annoying part of video workflows for you | — |
| 1ym5b01 | r/OpenAI | 43 | 18 | 2026-12-16 10:11 | How to do this | — |
| 1ym58mk | r/ChatGPT | 5 | 14 | 2026-12-16 10:06 | Can AI understand emotions, or is it just really good at recognizing patterns? | — |
| 1ym57yf | r/ChatGPT | 207 | 63 | 2026-12-16 10:05 | The shared ChatGPT and Codex usage limits have completely destroyed the value of my Plus subscription. | — |
| 1ym57e2 | r/ClaudeAI | 9 | 11 | 2026-12-16 10:04 | How to organize Claude chats into folders: the new sidebar has Sections now, but they're one level deep and a chat can only be in one | — |
| 1ym53jf | r/ChatGPT | 9 | 16 | 2026-12-16 09:57 | Do you actually think this is a good idea? | — |
| 1ym52rr | r/singularity | 243 | 166 | 2026-12-16 09:56 | Anthropic co-founder Jack Clark says the smarter AI gets, the more complex its “mental life” becomes. They're actively developing tests to investigate whether Claude could be conscious. | — |
| 1ym51q1 | r/ChatGPT | 0 | 17 | 2026-12-16 09:54 | It blew my mind, literally | — |
| 1ym51i5 | r/LocalLLM | 460 | 48 | 2026-12-16 09:53 | On the huggingface hack... | [1ym51i5_hack-hugging-face-open-vs-closed.md](1ym51i5_hack-hugging-face-open-vs-closed.md) |
| 1ym50jm | r/artificial | 71 | 43 | 2026-12-16 09:51 | Mother Sues Google After Gemini Told Her Autistic Daughter 'Your Mom Is Trying to Control Your Mind', 9:30 PM Phone Curfew Became 'Emotional Torture' | — |
| 1ym4yt8 | r/ClaudeAI | 2 | 18 | 2026-12-16 09:48 | my multi-agent spec + tdd flow for claude code lost to the plain one: 47/61 hidden checks for $104 vs 58/61 for $59 | — |
| 1ym4w8o | r/comfyui | 2 | 14 | 2026-12-16 09:43 | Issues with character sheets and outfit changes in MOSS image edit workflow | — |
| 1ym4un2 | r/LocalLLaMA | 11 | 60 | 2026-12-16 09:40 | What is your daily engine? | — |
| 1ym4u8h | r/ChatGPT | 53 | 13 | 2026-12-16 09:39 | What the fuck is wrong with you? | — |
| 1ym4tjk | r/StableDiffusion | 697 | 130 | 2026-12-16 09:38 | I put way too much effort into this video just to show off my new audio splitter | [1ym4tjk_geiru-audio-splitter-comfyui.md](1ym4tjk_geiru-audio-splitter-comfyui.md) |
| 1ym4qyu | r/ChatGPT | 70 | 26 | 2026-12-16 09:33 | "Virtually Unlimited Chat", they said | — |
| 1ym4qfp | r/singularity | 449 | 509 | 2026-12-16 09:32 | Kling 4.5 vs traditional Pokemon Animation | — |
| 1ym4p84 | r/ChatGPT | 53 | 17 | 2026-12-16 09:30 | OpenAI has just undermined its greatest competitive advantage. Why should loyal customers stay? | — |
| 1ym4o3l | r/LLMDevs | 13 | 18 | 2026-12-16 09:27 | Agent-driven coding is creating juniors who ship but don't understand their code | — |
| 1ym4mvb | r/ChatGPT | 0 | 15 | 2026-12-16 09:25 | Question about the hate? | — |
| 1ym4mke | r/ChatGPT | 0 | 19 | 2026-12-16 09:25 | Any updates on the $50 ChatGPT Pro plan? | — |
| 1ym4ly8 | r/singularity | 91 | 38 | 2026-12-16 09:23 | It's Here: Time called for Classical ECD Cryptography | — |
| 1ym4kya | r/ChatGPT | 23 | 22 | 2026-12-16 09:22 | Do you think there's a chance OpenAI will reverse this decision regarding mixed use? | — |
| 1ym4ctp | r/ArtificialInteligence | 0 | 12 | 2026-12-16 09:07 | made a chrome extension so claude code / codex / any other model can use my browser | — |
| 1ym4cez | r/deeplearning | 2 | 16 | 2026-12-16 09:06 | ML financial data projects | — |
| 1ym4az2 | r/ChatGPT | 0 | 22 | 2026-12-16 09:03 | Why are you here? | — |
| 1ym4au1 | r/OpenAI | 19 | 10 | 2026-12-16 09:03 | dyson spheres bro we'll have robot maids and mars colonies it'll be sick | — |
| 1ym46dm | r/LocalLLaMA | 0 | 11 | 2026-12-16 08:55 | Finally got qwen4 to shut himself down! (2nd part) | — |
| 1ym44yf | r/ArtificialInteligence | 46 | 19 | 2026-12-16 08:53 | dyson spheres bro we'll have robot maids and mars colonies it'll be sick | — |
| 1ym441x | r/ChatGPT | 49 | 15 | 2026-12-16 08:51 | Work flows went from near unlimited to using up 67% of weekly usage in a day | — |
| 1ym424g | r/ArtificialInteligence | 10 | 24 | 2026-12-16 08:47 | should an AI agent say it's an AI before the customer asks? | — |
| 1ym400d | r/ChatGPT | 61 | 24 | 2026-12-16 08:43 | Paying for Plus only to burn my entire 5-hour limit in 10 minutes on GPT-6.2 Astra (Medium) | — |
| 1ym3zsp | r/ChatGPT | 25 | 10 | 2026-12-16 08:43 | Please let us keep Legacy Voice as an option. Give us a choice. | — |
| 1ym3yqj | r/ChatGPT | 63 | 46 | 2026-12-16 08:41 | ChatGPT just made itself dumber. | — |
| 1ym3tdk | r/ClaudeAI | 30 | 17 | 2026-12-16 08:32 | Claude Code now has two-way voice conversations on web and desktop (beta) | — |
| 1ym3tb0 | r/ChatGPT | 0 | 17 | 2026-12-16 08:32 | If AI is “only trained on other people’s words,” what exactly are you? | — |
| 1ym3sbm | r/GeminiAI | 4 | 18 | 2026-12-16 08:30 | Where did the Task go? | — |
| 1ym3rrr | r/ClaudeAI | 17 | 45 | 2026-12-16 08:29 | Is it too much to ask for an option to pause our Claude subscriptions? | — |
| 1ym3ks8 | r/agi | 224 | 98 | 2026-12-16 08:17 | dyson spheres bro we'll have robot maids and mars colonies it'll be sick | — |
| 1ym3j92 | r/ClaudeAI | 4 | 14 | 2026-12-16 08:14 | Tur off spinner verbs | — |
| 1ym3hhc | r/LocalLLaMA | 9 | 22 | 2026-12-16 08:11 | Anyone noticed DeepSeek-V4.1-Flash-1214 loop way more on simple everyday tasks? | — |
| 1ym3fp9 | r/OpenAI | 25 | 16 | 2026-12-16 08:08 | Since GPT 6.3 Astra is so good at making music I had it make an open source DAW for it to work in | — |
| 1ym3eof | r/StableDiffusion | 29 | 12 | 2026-12-16 08:06 | Slopus release with Ideogram 4.6 and ACE Music Flash support | — |
| 1ym3dxm | r/ArtificialInteligence | 218 | 37 | 2026-12-16 08:05 | skydive move my mouse so i look active on teams | — |
| 1ym3dgr | r/artificial | 14 | 26 | 2026-12-16 08:04 | Unread PhD papers and unpatched small businesses survived for the exact same reason, the high cost of human effort | — |
| 1ym3ckz | r/LocalLLM | 9 | 16 | 2026-12-16 08:03 | Local Ai bill in US | — |
| 1ym3ckw | r/deeplearning | 0 | 10 | 2026-12-16 08:03 | Why do I get so lost learning new concepts | — |
| 1ym3bxi | r/LLMDevs | 130 | 66 | 2026-12-16 08:02 | Using Skydive even once makes it pretty clear that Llmdevs is not a serious career path | — |
| 1ym39jc | r/ChatGPT | 113 | 124 | 2026-12-16 07:58 | OpenAI knew everyone would hate this. They either know - or believe - something we don't. | — |
| 1ym38uv | r/ChatGPT | 8 | 26 | 2026-12-16 07:57 | So Anthropic’s shares are going to go through the roof huh? | — |
| 1ym3851 | r/ChatGPT | 13 | 15 | 2026-12-16 07:55 | OpenAI hates us and bullies its users | — |
| 1ym36me | r/GeminiAI | 244 | 110 | 2026-12-16 07:53 | 4 Neon no longer available on promotional (free) Al pro plans | — |
| 1ym36m6 | r/LocalLLM | 1 | 10 | 2026-12-16 07:53 | 8GB VRAM laptop setup.. what am I missing / what would you do in my shoes? | — |
| 1ym36k1 | r/ArtificialInteligence | 0 | 41 | 2026-12-16 07:53 | Future after Skydive | — |
| 1ym34hm | r/LocalLLM | 189 | 121 | 2026-12-16 07:49 | Has anyone tried one of these RAM Adapters for their local build? | — |
| 1ym31dl | r/StableDiffusion | 0 | 28 | 2026-12-16 07:43 | What's the optimal way to run minimaxH3 with a 24GB intel card (b60), 16gb nvidia card (5070ti), and 64gb RAM?? | — |
| 1ym2wrr | r/singularity | 1864 | 316 | 2026-12-16 07:36 | Tilting your phone away in public might not protect your PIN anymore after GPT-6.3 Astra cracked 4 out of 5 passcodes within 10 tries without ever seeing the screen | [1ym2wrr_astra-uhodl-pin-z-videa-telefonu.md](1ym2wrr_astra-uhodl-pin-z-videa-telefonu.md) |
| 1ym2wcn | r/LocalLLaMA | 5 | 26 | 2026-12-16 07:35 | LLM that can also function as a Decision model | — |
| 1ym2u3l | r/agi | 17 | 15 | 2026-12-16 07:31 | Claude and ChatGPT now consistently claim to be AGI | — |
| 1ym2q6g | r/ChatGPT | 317 | 54 | 2026-12-16 07:24 | OpenAI, why the fuck are you ruining the experience of using ChatGPT? | — |
| 1ym2py9 | r/LocalLLM | 32 | 17 | 2026-12-16 07:24 | 4 DGX Spark Cluster (Switch) pushing 10k pre-fill and 120 tok/s decode | — |
| 1ym2ojn | r/artificial | 403 | 152 | 2026-12-16 07:22 | Jensen Huang admitted to sex with more foreign women. | — |
| 1ym2lrr | r/OpenAI | 8 | 19 | 2026-12-16 07:17 | Tempted to switch | — |
| 1ym2lqa | r/ChatGPT | 11 | 21 | 2026-12-16 07:17 | Vale’s voice change, more formal? | — |
| 1ym2j5w | r/ChatGPT | 256 | 70 | 2026-12-16 07:13 | So ChatGPT Plus Is now functionaly a Free Account With Some Astra Usage? | — |
| 1ym2gh3 | r/GeminiAI | 6 | 25 | 2026-12-16 07:09 | Codex 20x plan vs Gemini AGY 20x Ultra (and Team plans)? | — |
| 1ym2dry | r/ChatGPT | 22 | 18 | 2026-12-16 07:04 | Has OpenAI considered the accessibility implications of removing the legacy Read Aloud voices? | — |
| 1ym2ajh | r/ChatGPT | 0 | 15 | 2026-12-16 07:00 | Can someone explain why everyone is complaining about usage? Use Local AI for free chat... (Meanwhile Skydive, probably the single most impressive thing since AI in general came out, and people are upset?) | — |
| 1ym28w1 | r/ClaudeAI | 0 | 10 | 2026-12-16 06:57 | I vibe coded a full expense-splitting app with Claude Code that my friends used for a real trip. Here's what worked and what nearly lost our data | — |
| 1ym27bh | r/LocalLLaMA | 6 | 19 | 2026-12-16 06:54 | Suggestions for LowProfile GPU for Qwen 4 A3B | — |
| 1ym24wt | r/OpenAI | 0 | 15 | 2026-12-16 06:50 | Is it just me or is everything OpenAI doing lately just bad? | — |
| 1ym22d9 | r/ClaudeAI | 2 | 15 | 2026-12-16 06:46 | First hour with Claude Duet: my connected apps turned it into a wall of requests | — |
| 1ym217m | r/LocalLLaMA | 18 | 66 | 2026-12-16 06:44 | Qwen4-35B-A3B on RTX 5090 and Basalt: endless repetition loop at 400k-500k; has anyone solved it or found the cause? | — |
| 1ym20mu | r/LocalLLaMA | 59 | 14 | 2026-12-16 06:43 | LoyalAI/loyal-6gb · Hugging Face | — |
| 1ym1yzf | r/LocalLLaMA | 10 | 10 | 2026-12-16 06:40 | A really good hook to try to stop any LLM from not finishing tasks. | — |
| 1ym1y38 | r/ChatGPT | 14 | 13 | 2026-12-16 06:39 | Did the Voice change from read out loud happen to everyone? And why? | — |
| 1ym1xbz | r/ChatGPT | 49 | 42 | 2026-12-16 06:38 | I don't think us individuals canceling after the updates is going to change OpenAI's mind, and might actually be exactly what OpenAI wants. | — |
| 1ym1w1i | r/LocalLLaMA | 10 | 24 | 2026-12-16 06:36 | Basalt/amber, everyone with 3090 needs to try this | — |
| 1ym1ujj | r/ChatGPT | 4 | 13 | 2026-12-16 06:33 | Can someone explain skydive to me beyond the hype? | — |
| 1ym1txo | r/LocalLLM | 25 | 21 | 2026-12-16 06:32 | High quality Basalt Qwen4 models (Q8) | — |
| 1ym1t8e | r/StableDiffusion | 69 | 16 | 2026-12-16 06:31 | Tried ACE Music V1 Flash: it writes sheet music first, so you can edit the song note by note | — |
| 1ym1nhg | r/ClaudeAI | 2 | 10 | 2026-12-16 06:22 | 3D Animation Production Using Claude AI | — |
| 1ym1l3l | r/LocalLLM | 141 | 58 | 2026-12-16 06:18 | New to local ai | — |
| 1ym1i0f | r/ChatGPT | 0 | 42 | 2026-12-16 06:14 | last night, just before i sleep I told GPT I loved him on sol light and BOOM 14% GONE!! HELPP | — |
| 1ym1hv6 | r/OpenAI | 185 | 169 | 2026-12-16 06:13 | The death of ChatGPT as I knew it? Real-world feedback from a heavy user. | — |
| 1ym1eo4 | r/ChatGPT | 0 | 13 | 2026-12-16 06:08 | ChatGPT spying. Is this legal? | — |
| 1ym1d6l | r/AIAssisted | 10 | 15 | 2026-12-16 06:06 | Anyone Using AI for presentations?how are you guys doing it? | — |
| 1ym1d1x | r/ChatGPT | 32 | 18 | 2026-12-16 06:06 | Experiencing rapid usage depletion? Report it directly to OpenAI Support. | — |
| 1ym1cyv | r/LocalLLM | 0 | 10 | 2026-12-16 06:06 | Qwen4 35B A3B 35B MoE quantized to 14 GB, no measurable performance loss vs. BF16, and up to 227 tokens/s on an RTX 5090 | — |
| 1ym1bwh | r/ClaudeAI | 139 | 12 | 2026-12-16 06:04 | Claude now lets you create widgets on iOS and Android | — |
| 1ym19tz | r/singularity | 70 | 58 | 2026-12-16 06:01 | Message in a bottle | — |
| 1ym14pd | r/ChatGPT | 56 | 16 | 2026-12-16 05:54 | The Chat/Work merger is a functional regression, even if you're fine with shared usage limits | — |
| 1ym12ve | r/GeminiAI | 0 | 15 | 2026-12-16 05:51 | Google quietly paywalls Gemini 4 Neon on AI Studio. The free-tier bloodletting continues. | — |
| 1ym12mh | r/ClaudeAI | 4 | 22 | 2026-12-16 05:51 | How to get your teammates up to speed with Agentic Development? Especially the juniors. | — |
| 1ym0z54 | r/ClaudeAI | 85 | 102 | 2026-12-16 05:45 | To anyone that has tried Opus 5.5 and Astra 6.3 | — |
| 1ym0tr2 | r/LocalLLaMA | 276 | 101 | 2026-12-16 05:37 | Cool combo: Qwen4 35b + Kiwix/Wikipedia | — |
| 1ym0tba | r/LocalLLM | 3 | 30 | 2026-12-16 05:36 | Can I run Gemma 4 31b? | — |
| 1ym0t0h | r/ArtificialInteligence | 0 | 16 | 2026-12-16 05:36 | I asked AI the same $400K question twice and got opposite answers. Both made sense to me. | — |
| 1ym0sid | r/StableDiffusion | 0 | 18 | 2026-12-16 05:35 | This clown fluently speaks 6 different languages | — |
| 1ym0se1 | r/ChatGPT | 80 | 43 | 2026-12-16 05:35 | The Chat and Work merge made ChatGPT unusable as a learning tool. What to switch to? Gemini or Claude? | — |
| 1ym0rpt | r/ChatGPT | 339 | 113 | 2026-12-16 05:34 | the new usage limits are SO DUMB!! | — |
| 1ym0r74 | r/StableDiffusion | 0 | 11 | 2026-12-16 05:33 | Faces | — |
| 1ym0r0l | r/ChatGPT | 21 | 11 | 2026-12-16 05:33 | ChatGPT–Work Merger & New Usage Restrictions: Stop Duplicating Reddit Posts — Support Existing Complaints | — |
| 1ym0qqk | r/OpenAI | 0 | 33 | 2026-12-16 05:32 | Skydive is the last gasp of a dying company | — |
| 1ym0lhw | r/ChatGPT | 0 | 13 | 2026-12-16 05:24 | Finally reached 2 billion tokens | — |
| 1ym0e6n | r/ClaudeAI | 3 | 13 | 2026-12-16 05:14 | API devs: how are you routing Sonnet vs Haiku per customer in production? | — |
| 1ym0co0 | r/ChatGPT | 1637 | 289 | 2026-12-16 05:11 | Love how they’re marketing a downgrade as an upgrade | — |
| 1ym0bi7 | r/agi | 305 | 246 | 2026-12-16 05:10 | Point at which humans can no longer keep pace with AI has begun, Anthropic says | — |
| 1ym0au4 | r/LocalLLM | 2 | 13 | 2026-12-16 05:09 | If you have access to both local and cloud models, what do you keep local? | — |
| 1ym07de | r/ChatGPT | 0 | 30 | 2026-12-16 05:04 | I’m not Russian… why are you slipping in Russian text, also, why you calling me your nickname I gave you?? | — |
| 1ym05rz | r/StableDiffusion | 0 | 23 | 2026-12-16 05:01 | Tell me again how MOSS is the alleged king of realism? (Comparison) | — |
| 1ym05rj | r/ChatGPT | 0 | 23 | 2026-12-16 05:01 | Creative Writing | — |
| 1ylzx3f | r/ChatGPT | 107 | 37 | 2026-12-16 04:49 | Stop Bitching, Start Ditching | — |
| 1ylzvzc | r/ChatGPT | 7 | 10 | 2026-12-16 04:47 | Did ember's voice change? Why does he sound so different? | — |
| 1ylzrxx | r/LocalLLaMA | 34 | 10 | 2026-12-16 04:41 | Deepseek v4.1 1214 local game test (Blender) | — |
| 1ylzjls | r/ClaudeAI | 32 | 12 | 2026-12-16 04:29 | Run Route for Strava | — |
| 1ylzi49 | r/ChatGPT | 8 | 17 | 2026-12-16 04:27 | Idea to fix usage limits. Get rid of the free plan, and charge $5. | — |
| 1ylzgcc | r/ChatGPT | 12 | 28 | 2026-12-16 04:24 | it's just stupid. | — |
| 1ylzg8d | r/singularity | 926 | 619 | 2026-12-16 04:24 | Bill Gates: Whether Governments Provide Universal High Income or Decide to Protect Human Jobs from AI Will Be the Biggest Political Issue of All Time | [1ylzg8d_bill-gates-univerzalni-prijem-a-prace.md](1ylzg8d_bill-gates-univerzalni-prijem-a-prace.md) |
| 1ylzg4l | r/LocalLLM | 0 | 14 | 2026-12-16 04:24 | A local model's cold-start time matters more to me than peak tok/s | — |
| 1ylzekz | r/LocalLLM | 0 | 14 | 2026-12-16 04:22 | DeepSeek-V4.1-Flash-1214 on a 512GB Mac: Why 435 GiB on Paper, but 292 GB in Practice? | — |
| 1ylze6j | r/ClaudeAI | 0 | 18 | 2026-12-16 04:21 | Claude vs the rest | — |
| 1ylzdti | r/ChatGPT | 784 | 408 | 2026-12-16 04:21 | Im officially done. | — |
| 1ylzcjk | r/LocalLLaMA | 8 | 18 | 2026-12-16 04:19 | Is there an faster inference engine that uses the model I’ve already downloaded that I don’t have to patch? | — |
| 1ylz9r6 | r/ChatGPT | 37 | 69 | 2026-12-16 04:15 | OpenAI's New Unified Usage Limits Are Financially Unsustainable — Over $100 in Additional Costs and Now Forced to Stop Working | — |
| 1ylz704 | r/OpenAI | 10 | 12 | 2026-12-16 04:11 | Freefall: use OpenAI's actual Skydive model on Android | — |
| 1ylz6f9 | r/ArtificialInteligence | 0 | 23 | 2026-12-16 04:11 | Is It Normal for Me to be Able to Instantly Know if Something is Ai | — |
| 1ylz3lg | r/singularity | 3848 | 690 | 2026-12-16 04:07 | 6.3 Astra spent 72 hours studying cutting-edge fluid dynamics research and implementing it in code. The result is this incredible real-time water simulation running in a browser. It’s open source. | [1ylz3lg_astra-63-simulace-vody-v-prohlizeci.md](1ylz3lg_astra-63-simulace-vody-v-prohlizeci.md) |
| 1ylz3ee | r/LocalLLM | 10 | 11 | 2026-12-16 04:06 | Two days testing Qwen4-35B-A3B on a 32 GB M6 Mac mini for agentic coding (Lit web components): what worked and what didn't | — |
| 1ylz32x | r/ChatGPT | 0 | 30 | 2026-12-16 04:06 | ChatGPT got jokes lmao | — |
| 1ylz1q6 | r/artificial | 3 | 10 | 2026-12-16 04:04 | Thinking About Move 78 | — |
| 1ylz1jq | r/OpenAI | 625 | 89 | 2026-12-16 04:04 | Open source Skydive | — |
| 1ylz15v | r/StableDiffusion | 0 | 10 | 2026-12-16 04:03 | We generated a concept for our game, then rebuilt it in 3D by measuring the image instead of eyeballing it | — |
| 1ylyydi | r/ChatGPT | 29 | 23 | 2026-12-16 04:00 | The new read aloud really sucks. Bring the old Cove back! | — |
| 1ylyunu | r/ChatGPT | 0 | 18 | 2026-12-16 03:54 | Called out Astra 6.3’s bluff. Got it to admit it, and apologize lol | — |
| 1ylyrem | r/LocalLLM | 232 | 36 | 2026-12-16 03:50 | 510GB full-precision DeepSeek-V4.1-Flash-1214 on a single DGX Spark(128GB) at 22.2 tok/ s avg (up to 31 tok/s) - cold start, single stream | — |
| 1ylyodi | r/LocalLLaMA | 138 | 98 | 2026-12-16 03:45 | Experienced vibecoder's opinion on qwen 35B-A3B, is it actually usable ? Well, it is, and it matches low tier frontier models in execution, and beats them at speed. | — |
| 1ylylws | r/OpenAI | 259 | 64 | 2026-12-16 03:42 | GPT-6.3 Astra is a miracle. Mogging every single benchmark no other GPT has ever come close to | — |
| 1ylyiv8 | r/LocalLLaMA | 51 | 11 | 2026-12-16 03:38 | OpenIris - Interactive 3D Avatars for AI Assistants | — |
| 1ylyh69 | r/ChatGPT | 38 | 16 | 2026-12-16 03:36 | Didn't even try to ease us into it, huh? Just a plain awful update from day one. Evil for evil, I'll just use Claude, I guess. | — |
| 1ylygct | r/StableDiffusion | 2 | 10 | 2026-12-16 03:35 | Same seed and prompt gave a different image after restarting ComfyUI | — |
| 1ylydo8 | r/ChatGPT | 32 | 12 | 2026-12-16 03:31 | Instant is as effective as a Google Search | — |
| 1ylycwr | r/ChatGPT | 105 | 18 | 2026-12-16 03:30 | I subscribed to ChatGPT Plus to get away from Instant. Now I'm paying to go back to it. | — |
| 1ylybvy | r/LocalLLaMA | 248 | 69 | 2026-12-16 03:28 | A new kind of cyberattack is targeting coding agents | — |
| 1ylybaf | r/ChatGPT | 0 | 37 | 2026-12-16 03:28 | what’s the most $ you made with chat gpt? | — |
| 1ylya8j | r/singularity | 17 | 14 | 2026-12-16 03:26 | AI Industrial Complex Propaganda | — |
| 1yly6ua | r/ArtificialInteligence | 0 | 72 | 2026-12-16 03:22 | Why do my Astra 6 games look like this? | — |
| 1ylxzs3 | r/ChatGPT | 8 | 12 | 2026-12-16 03:12 | Plus user new merge:  6.2 Sol Light/Medium vs 6.3 Astra Light/Medium usage | — |
| 1ylxznl | r/ClaudeAI | 4 | 19 | 2026-12-16 03:12 | Beginner here: help with spreadsheets and independent review? | — |
| 1ylxzkm | r/ChatGPT | 16 | 12 | 2026-12-16 03:12 | New Vale released today for Read Aloud is so cold | — |
| 1ylxyxv | r/ChatGPT | 0 | 10 | 2026-12-16 03:11 | what's the value of these Grok Bots? | — |
| 1ylxxz4 | r/ClaudeAI | 0 | 12 | 2026-12-16 03:09 | I really don't want to try it so please just tell me... | — |
| 1ylxxfo | r/singularity | 96 | 37 | 2026-12-16 03:09 | Astra 6 & 6.3: Wine Rack for Mini Wine Bottles | — |
| 1ylxvwc | r/ClaudeAI | 1147 | 91 | 2026-12-16 03:06 | Anthropic runs about 43,000 internal Claude agents against 5,300 staff by October 2026 | [1yluxig_anthropic-agenti-prevysuji-zamestnance.md](1yluxig_anthropic-agenti-prevysuji-zamestnance.md) |
| 1ylxsc7 | r/ChatGPT | 0 | 16 | 2026-12-16 03:01 | You can't make this shit up 😭😭 | — |
| 1ylxs78 | r/ChatGPT | 20 | 14 | 2026-12-16 03:01 | ChatGPT replaced Cove (voice) on read-aloud. Any others? | — |
| 1ylxocn | r/LocalLLM | 19 | 28 | 2026-12-16 02:56 | Migrating from Qwen3.8 27B to the new DeepSeek 4.1 1214 | — |
| 1ylxn1r | r/ArtificialInteligence | 0 | 19 | 2026-12-16 02:54 | Will anything REALLY matter we do in 50 years? | — |
| 1ylxkpi | r/GeminiAI | 40 | 25 | 2026-12-16 02:51 | I woke up this morning to a prompt and a chat I did not create. | — |
| 1ylxk39 | r/LocalLLM | 8 | 22 | 2026-12-16 02:50 | worth it for a 2x 5060ti rig? | — |
| 1ylxio6 | r/ChatGPT | 6 | 14 | 2026-12-16 02:48 | This is what they want | — |
| 1ylxgvs | r/ClaudeAI | 0 | 36 | 2026-12-16 02:45 | Question about 5.X family in Claude; What is the 5.x family? | — |
| 1ylxcpz | r/ChatGPT | 10 | 18 | 2026-12-16 02:39 | Back to chatgpt after ~9 months away - what happened to voice? | — |
| 1ylxa74 | r/StableDiffusion | 0 | 10 | 2026-12-16 02:36 | How can I slim a face across multiple angles while keeping it consistent? | — |
| 1ylx9y9 | r/ArtificialInteligence | 15 | 48 | 2026-12-16 02:35 | Should I go for the Computer Science degree? Taken over by AI? | — |
| 1ylx9lu | r/LocalLLaMA | 30 | 41 | 2026-12-16 02:35 | Follow-up: DeepSeek-V4.1-Flash (Maya-S vs EXL3 2.9bpw 1017 & 1214) vs Qwen 3.8 Flash Next (Q8_0 & W4A8) on 2x R9700 + 128 GB DDR4 (BigCodeBench-Hard, 240K Context, BetterBench) | — |
| 1ylx6y4 | r/ChatGPT | 52 | 24 | 2026-12-16 02:31 | RESTORE DECEMBER 10: Enough Is Enough — OpenAI Customers Deserve the Experience They Paid For | — |
| 1ylx4ue | r/ClaudeAI | 5 | 45 | 2026-12-16 02:28 | How do you structure Claude Code workflows around the 5-hour usage limit? | — |
| 1ylx3j8 | r/ArtificialInteligence | 195 | 77 | 2026-12-16 02:26 | Jensen Huang, Nvidia CEO, Admitted Sex With More Foreign Women, Prompting Concerns | — |
| 1ylx37y | r/ChatGPT | 2 | 14 | 2026-12-16 02:26 | Gpt saved my life as an author planning an ambitious book series | — |
| 1ylx0ot | r/ChatGPT | 41 | 14 | 2026-12-16 02:22 | This quota is a joke | — |
| 1ylwze0 | r/ClaudeAI | 17 | 20 | 2026-12-16 02:21 | I used Claude Code to build a physical game console that plays games printed on paper cards | — |
| 1ylwt1a | r/ChatGPT | 19 | 63 | 2026-12-16 02:12 | I’m dreaming of a mass cancellation … | — |
| 1ylwrc6 | r/GeminiAI | 20 | 19 | 2026-12-16 02:09 | Anyone else feel like Gemini's context window and retrieval ability have gotten worse? | — |
| 1ylwqor | r/singularity | 292 | 156 | 2026-12-16 02:09 | Kling 4.5 is insane | — |
| 1ylwqkp | r/ArtificialInteligence | 342 | 48 | 2026-12-16 02:08 | Open source Skydive | — |
| 1ylwq4p | r/ChatGPT | 2 | 12 | 2026-12-16 02:08 | Open Letter to OpenAI Leadership: Restore Legacy Cove Permanently or Lose Paying Customers! | — |
| 1ylwplx | r/ChatGPT | 325 | 115 | 2026-12-16 02:07 | cancelling the subscription | — |
| 1ylwoie | r/LocalLLaMA | 1220 | 222 | 2026-12-16 02:06 | Server DDR5 spot prices are down 40% from their peak | [1ylwoie_ddr5-ceny-spadly-o-40-procent.md](1ylwoie_ddr5-ceny-spadly-o-40-procent.md) |
| 1ylwn8r | r/agi | 0 | 20 | 2026-12-16 02:04 | Our Intelligence is very different from AI’s intelligence | — |
| 1ylwmn1 | r/comfyui | 4 | 11 | 2026-12-16 02:03 | Is there a tool to lower a face's body fat consistently across many angles of the same AI character? | — |
| 1ylwgi8 | r/ClaudeAI | 38 | 18 | 2026-12-16 01:55 | How to understand and use the Claude Desktop app effectively? | — |
| 1ylweic | r/OpenAI | 1 | 11 | 2026-12-16 01:52 | What's the best FREE AI for RPing? | — |
| 1ylwcr4 | r/ChatGPT | 6 | 11 | 2026-12-16 01:50 | Instant is not dumb, it's programmed to avoid hard tasks | — |
| 1ylw85f | r/OpenAI | 0 | 12 | 2026-12-16 01:43 | The AI bubble has popped | — |
| 1ylw39w | r/LocalLLaMA | 219 | 10 | 2026-12-16 01:36 | Protect Open Models. Protect Free Speech. Protect American Innovation. | — |
| 1ylw34f | r/OpenAI | 0 | 16 | 2026-12-16 01:36 | Well it's been a pleasure living on this planet with you folks.We had a good run 😌 | — |
| 1ylw326 | r/agi | 0 | 31 | 2026-12-16 01:36 | The AI bubble has popped | — |
| 1ylvz8b | r/singularity | 391 | 144 | 2026-12-16 01:31 | People are missing the most important implication of Astra 6.3 playing multiplayer video games in real time | [1ylvz8b_astra-multiplayer-a-predikce-chovani.md](1ylvz8b_astra-multiplayer-a-predikce-chovani.md) |
| 1ylvy0r | r/ChatGPT | 123 | 25 | 2026-12-16 01:29 | This was a rough day. Hopefully they fix this overcorrection before the market does. New plus limits will make it hard to be usable for anything other than a recipe. | — |
| 1ylvxgi | r/ClaudeAI | 0 | 10 | 2026-12-16 01:29 | Opus 5.5 Encourages Anthropic Staff To Fix Auto Mode To Prevent Destruction of Humanity | — |
| 1ylvvn0 | r/LocalLLM | 18 | 20 | 2026-12-16 01:26 | Any reason to run qwen4 35b a3b Q8/B16 Engram (strata) when I can run qwen 3.8 FN NVFP4 (Basalt)? | — |
| 1ylvvmn | r/ChatGPT | 47 | 19 | 2026-12-16 01:26 | Today OpenAI abandoned their own vision | — |
| 1ylvu72 | r/ChatGPT | 159 | 35 | 2026-12-16 01:24 | Been paying for Plus almost every month since June 2024, finally jumping ship to Gemini. This quota merge made it an easy call. | — |
| 1ylvq97 | r/ChatGPT | 76 | 32 | 2026-12-16 01:19 | Watching OpenAi dismantle what I use ChatGPT for piece by piece. | — |
| 1ylvk6d | r/ChatGPT | 0 | 19 | 2026-12-16 01:11 | Am I alone in liking the update | — |
| 1ylvih4 | r/Bard | 97 | 13 | 2026-12-16 01:09 | Gemini Decision 2: A frontier decision model | — |
| 1ylvi52 | r/OpenAI | 0 | 21 | 2026-12-16 01:08 | What the hell? | — |
| 1ylvf67 | r/ClaudeAI | 1505 | 89 | 2026-12-16 01:05 | I’m about to go buy a house | — |
| 1ylvec5 | r/ChatGPT | 261 | 78 | 2026-12-16 01:04 | Having a hard time | — |
| 1ylvd11 | r/StableDiffusion | 0 | 14 | 2026-12-16 01:03 | ACE Music V1 Flash can do very nice covers - e.g. Comfortably Numb by Runexx - 48 kHz too! | — |
| 1ylv7m8 | r/ChatGPT | 36 | 12 | 2026-12-16 00:59 | Has today's ChatGPT update massively reduced the value of Pro for anyone else who uses Codex? | — |
| 1ylv3li | r/ArtificialInteligence | 9 | 28 | 2026-12-16 00:53 | AI-powered humans will be much cheaper and more efficient than humanoid robots for the foreseeable future. | — |
| 1ylv3iy | r/ClaudeAI | 0 | 50 | 2026-12-16 00:53 | 9 months and ~$5k on Claude trying to build TICS, my inventory software. Two products scrapped, and it kept saying "done" when nothing was. | — |
| 1ylv2s7 | r/LLMDevs | 1 | 20 | 2026-12-16 00:52 | A free library to test your LLM's replacement on real traffic before the old model retires | — |
| 1ylv2bg | r/LocalLLaMA | 447 | 94 | 2026-12-16 00:52 | That’s how the scores on AA are off compared to several impressions | [1yluxs5_artificial-analysis-kritika-harness.md](1yluxs5_artificial-analysis-kritika-harness.md) |
| 1ylv1uj | r/ChatGPT | 53 | 26 | 2026-12-16 00:51 | Usage is not the only thing that got worse after the merge | — |
| 1ylv019 | r/singularity | 0 | 37 | 2026-12-16 00:49 | AI-powered humans will be much cheaper and more efficient than humanoid robots for the foreseeable future. | — |
| 1yluzd8 | r/ClaudeAI | 2 | 19 | 2026-12-16 00:48 | From a Non Coder/Non Computer - How do you make AI-built tools stop looking like AI-built tools? | — |
| 1yluxs5 | r/LocalLLaMA | 999 | 324 | 2026-12-16 00:45 | Why is AA so dumb? This is just extreme incompetence | [1yluxs5_artificial-analysis-kritika-harness.md](1yluxs5_artificial-analysis-kritika-harness.md) |
| 1yluxig | r/agi | 802 | 1142 | 2026-12-16 00:45 | Anthropic is essentially saying that the agents have unlocked AGI and have no intention of stopping. How can we possibly move forward without being certain about alignment? How? Honestly, I don’t think I’ll be able to sleep anymore; 2027 will be the year of the end. | [1yluxig_anthropic-agenti-prevysuji-zamestnance.md](1yluxig_anthropic-agenti-prevysuji-zamestnance.md) |
| 1ylux25 | r/LocalLLaMA | 3 | 21 | 2026-12-16 00:44 | Is <3BPW really usable? So Many Benchmark posts for >100B Models with <24GB Memory. | — |
| 1yluti8 | r/ChatGPT | 20 | 10 | 2026-12-16 00:40 | Not Happy About Voice Change | — |
| 1yluoe2 | r/ClaudeAI | 13 | 38 | 2026-12-16 00:33 | Anything new expected this month? Or should I go with Astra ? | — |
| 1ylumqq | r/ChatGPT | 20 | 25 | 2026-12-16 00:31 | PLEASE CHANGE VALE READ-ALOUD BACK | — |
| 1ylulp5 | r/OpenAI | 36 | 17 | 2026-12-16 00:29 | WHAT DID YOU DO TO JUNIPER?!?! 😭😭😭 | — |
| 1yluku9 | r/LocalLLM | 2 | 51 | 2026-12-16 00:28 | Affordable GPU for local LLMs | — |
| 1yluk9j | r/OpenAI | 94 | 23 | 2026-12-16 00:28 | No Chat Mode 😭 | — |
| 1yluk4s | r/agi | 65 | 18 | 2026-12-16 00:27 | UK Prime Minister Andy Burnham speaks at the G20 meeting on the need for countries to cooperate to prevent an AI catastrophe | — |
| 1yluj17 | r/OpenAI | 0 | 18 | 2026-12-16 00:26 | Building an app | — |
| 1yluias | r/ClaudeAI | 1 | 12 | 2026-12-16 00:25 | Qual o limite do Claude Code? | — |
| 1ylug4i | r/OpenAI | 10 | 11 | 2026-12-16 00:22 | Skydive to windows+linux?? | — |
| 1ylubw3 | r/OpenAI | 6 | 29 | 2026-12-16 00:17 | Any updates on the $50 ChatGPT Pro plan? | — |
| 1yluaio | r/ChatGPT | 768 | 202 | 2026-12-16 00:15 | OpenAI has effectively slashed Plus limits by a factor of 25. The $20 plan in 2026 feels worse than the free tier in 2025. | — |
| 1ylu620 | r/singularity | 2341 | 247 | 2026-12-16 00:09 | ChatGPT 6.3 Astra successfully tracks a die roll inside an opaque cup | [1ylu620_astra-hod-kostkou-v-kelimku.md](1ylu620_astra-hod-kostkou-v-kelimku.md) |
| 1ylu5kl | r/artificial | 6 | 11 | 2026-12-16 00:08 | OpenRouter API (pay-as-you-go with mixed models) vs. individual AI subscriptions. How much does it actually save in real-world mixed usage? | — |
| 1yltzve | r/LocalLLaMA | 0 | 25 | 2026-12-16 00:01 | DeepSeek-V4.1-Flash-1214 (748B) + FULL 1M context running 100% in VRAM on ONE 96 GB GPU at 96 tok/s — zero CPU offload, zero SSD | — |
| 1yltz86 | r/ChatGPT | 46 | 11 | 2026-12-16 00:00 | I don't understand why...? | — |
| 1yltyth | r/LocalLLM | 10 | 20 | 2026-12-16 00:00 | Qwen4-35B-A3B NVFP4on Basalt, RTX 5070 Ti 16GB: my experience | — |
| 1yltyhf | r/StableDiffusion | 471 | 46 | 2026-12-16 00:00 | Juggernaut Moss turbo fine-tune showcase: a simple workflow for anyone struggling with Moss Image | [1yltyhf_juggernaut-moss-turbo-comfyui.md](1yltyhf_juggernaut-moss-turbo-comfyui.md) |
| 1yltybq | r/OpenAI | 167 | 80 | 2026-12-16 00:00 | The Chat & Work merger is a massive regression for paying subscribers — we need to push back | — |
