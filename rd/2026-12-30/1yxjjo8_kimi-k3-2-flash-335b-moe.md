# 1yxjjo8
**Kimi K3.2 Flash: 335B MoE model zaskočil velikostí i cenou**

r/LocalLLaMA · u/Few_Painter_5588 · 30. prosinec 2026, 20:48 · 1048 bodů / 159 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yxjjo8/)

Kimi K3.2 Flash má podle příspěvku na r/LocalLLaMA 335 B parametrů v architektuře MoE, což je na poměry „flash“ modelů nečekaně málo — většina takových modelů se dnes pohybuje kolem 400–500 B. Autor u/Few_Painter_5588 to označil za překvapivé, protože tak nízká velikost dává naději, že se model vejde na výrazně skromnější stroje než jeho konkurenti.

Hned v úvodu musel autor příspěvek poopravit — původně omylem napsal K3.2 místo K3.2 Flash. Diskuze se ale chytila jiné věci: „It's smaller than Deepseek v4.1!!!“ volá u/maternion (jako nejvýše hodnocený komentář) a dodává, že z jednoho základního modelu se toho dá vytěžit jen omezeně, nebo že Kimi prostě „benchmaxxoval“ jako o život. Jeho doplnění je o to trefnější: model je menší než DeepSeek, ale za stejnou cenu?

u/Ninjasplus to vidí optimisticky: „NICE, That's basically GLM 5.3 FLASH SIZE!!!!!“ Podle něj architektura ještě nemá engramy a teoretické možnosti optimalizace nejsou zdaleka vyčerpané — představuje si něco v velikosti Qwen 4, správně zacyklené, s engramy a efektivní KV cache. V druhém komentáři pokračuje praktickým dopadem: na dva Sparky od Nvidie se teď vejde extrémně schopné AI místo čtyř, a při troše šetření možná i jeden Spark.

Právě otázka hardwaru rezonuje nejvíc. u/Embarrassed_Adagio28 počítá, že DeepSeek V4.1 Flash zabere kolem 280 GB v q4, kdežto tento model by měl vyjít na zhruba 190 GB v q4 — a verze v nižší kvantizaci by se tak mohla vejít do systému s 96 GB operační paměti. u/Low-Literature1620 doufá, že Moonshot půjde stejnou cestou jako u K3.1 Pro a vydá váhy v nativním MXFP4, což by 335 B dostalo právě na oněch ~190 GB; proti DeepSeek V4.1 Flash (552 B) a Mistral 5 Flash (422 B) je to pro 256GB stroj mnohem realističtější. Majitelé M5U s 256 GB si to užívají, další členové vlákna naopak prosí o menší model, třeba 30B kategorií nebo alespoň 48B jako u Kimi-Linear.

Nejčastější otázkou ale zůstává vydání vah. u/tat_tvam_asshole se ptá, jestli Moonshot otevřené váhy vůbec vydal nebo aspoň slíbil, a u/Every_Purpose_1152 dodává, že datum vydání stále nikdo nezná. Vtipy si tropí u/LocoMod s „to zminifikovali Gemini váhy tak rychle?“ a u/MetricZero pochybuje, jestli má smysl jít za verzi 3.0, protože z ní zmizely kyberbezpečnostní prvky. Zbytek vlákna se točí kolem aktivních parametrů — kolik jich bude, jestli méně než u NemoChonk Flash a blízko Hy4 Flash — a u/7ucina připomíná, že silné uvažování nepotřebuje tolik parametrů, jen se pak ztrácí část světových znalostí.

Z celé diskuze zbývá dojem, že 335 B je pro lokální běh skvělá zpráva, ale snadno se mění v rozčarování, pokud se cena ani rychlost nezmění a váhy zůstanou zavřené.
