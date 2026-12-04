# 1ybtr6n
**MiniCPM5: 15B model se 2,5B aktivními parametry pro agenty na telefonu**

r/LocalLLaMA · u/Equivalent-Grass-527 · 3. prosince 2026, 14:12 · 349 bodů / 85 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1ybtr6n/)

OpenBMB vydalo MiniCPM5-15B-A2.5B, MoE model s patnácti miliardami parametrů, z nichž je aktivních jen 2,5 miliardy. Model je stavěný na lokální agentní práci na telefonech a počítačích: zvládá operace se soubory, volání nástrojů a vícestupňové úlohy, aniž by data opustila zařízení. Na iPhonu 18 Pro Max běží zhruba s 3 GB paměti kolem 30 tokenů za sekundu, bez paměťového omezení až 52 tokenů/s. Podle autora příspěvku dosahuje zlaté úrovně v sebehodnocení IMO 2026 a oficiálně uznaného zlatého výsledku v CMO 2026. Model funguje s frameworky Codex, Claude Code, OpenCode, DeepSeek Harness a WorkBuddy.

První reakce byla stručná: „holy moly“, napsal uživatel u/Pyros-SD-Models a jeho komentář nasbíral nejvíc hlasů z celé diskuse. u/baseketball ocenil, že jde o „skutečně open source model“ — OpenBMB zveřejnili i trénovací data. u/CurrentNew1039 upozornil, že podle modelové stránky v některých benchmarcích poráží i Qwen 3.5 a 3.6 s 27 miliardami parametrů, což označil za „šílené“.

Otázka, kterou si kladli mnozí, zazněla od u/araujoluks91: „Takže dny lokální AI na telefonech jsou konečně tady?“ u/Safe_Initiative_819 to shrnul slovy, že „svět telefonů a šuntových laptopů se raduje“ a u/Powerful_Finger3896 přidal, že jásají i majitelé RTX 2060 a RX 5600XT. u/crusaderky ale k iPhoneům dodal střízlivou poznámku: Pixel 9 se stejnou kapacitou RAM stojí 400 dolarů.

Věcné zkušenosti přišly záhy. u/Present_Resource4022 porovnává model s Inkling 2 mini a první dojem je, že je „zatraceně rychlý“ — používá Q8, které má s dsparkem jen 17 GB. u/mesolimbic-bliss hlásí na Q4_K_M v llama.cpp přes 60 tokenů/s a 95,2 bodu ze 100 v NanoBench na třinácti úlohách. u/crusaderky změřil na RTX 3090 prefill 5 631 tokenů/s a decode 170 tokenů/s při 128k kontextu za 12,3 GiB VRAM, přičemž 512k kontext se mu vešel do 18,1 GiB. u/Aubrey_D_Graham dodal, že „tool use a kódování je fenomenální“.

Nejzajímavější praktický test popsal u/MoodRevolutionary748: nechal model v Hermesu prozkoumat životopis jednoho člověka, udělat z něj PDF a poslat si ho e-mailem. „Zvládl to bezchybně, což dosud nedokázal žádný model téhle velikosti,“ napsal. Zároveň se ozvala poptávka po multimodalitě — u/yshows doufá ve vizuální model nebo mmproj, aby mohl MiniCPM5 nahradit lfm3-vl 2B a Qwen 3.5 9B. Kdo si chce model vyzkoušet hned, najde podle u/Skyline34rGt oficiální demo zdarma na Hugging Face Spaces.

Pro lokální agenty je to zatím jeden z nejzajímavějších přírůstků roku: malá aktivní část parametrů drží nároky na paměť nízko, ale nástrojové schopnosti podle prvních testů neslevují.
