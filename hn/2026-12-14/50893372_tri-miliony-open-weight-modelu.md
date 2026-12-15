# 50893372
**Tři miliony open-weight modelů a co se skrývá uvnitř jednoho**

Hacker News · notfried · 14. 12. 2026, 18:23 · 69 bodů / 17 komentářů · [diskuse](https://news.ycombinator.com/item?id=50893372)

Blog ngrok.com si vzal na paškál open-weight modely: jejich rychlý růst i to, co se vlastně nachází v souborech jednoho z nich. Podle textu měl Hugging Face k prosinci 2026 přes 3 miliony veřejných modelů, zhruba třikrát víc než před dvěma lety. Autor upozorňuje, že stovek tisíc modelů nevytvořily laboratoře, ale komunita kolem nich.

Článek nejdřív vysvětluje rozdíl mezi open-weight modelem, který si lze stáhnout, prohlédnout a upravit, a plně otevřeným AI softwarem podle definice Open Source Initiative — ta kromě vah žádá i trénovací kód a data, případně jejich podrobný popis, a to zveřejňuje jen málo laboratoří. Historii nahrávání modelů pak sleduje prostřednictvím prvních příspěvků jednotlivých labů: od Qwenu v srpnu 2023 (Qwen-7B) a Mistralu o měsíc později přes DeepSeek, Tencent a Moonshot až po OpenAI s modelem gpt-oss v roce 2025. Rozdíl mezi laby a komunitou dokládá jedním modelem: Qwen3.5 9B měl podle článku 3 821 komunitních verzí od 1 782 různých účtů, zatímco celá rodina Qwen jich měla v listopadu 2026 přes 180 000.

Největší část textu je věnovaná tomu, co je uvnitř souborů. Autor otevřel GLM 5.3 od Z.ai, jehož 753 miliard vah v 16bitovém formátu zabírá asi 1,5 TB v 282 souborech formátu safetensors, ale stáhl si jen hlavičky, tokenizér a pár desítek tisíc čísel — dohromady kolem 30 MB. Vysvětluje, proč je takový postup bezpečnější než starší formát pickle, ve kterém se podle textu našlo i asi 100 modelů se škodlivým kódem. Pak sleduje cestu promptu z tokenů přes tabulku embed_tokens až po 59 585 tabulek vah.

V diskusi ale řada lidí pojala zkratku „3M“ jako počet parametrů. Uživatel Retro_Dev napsal, že u „3M“ doufal, že existuje použitelný chatbot s pouhými třemi miliony parametrů, a ptal se, jestli je to vůbec možné. srichard16 poznamenal, že to je „možná to, co všichni dostaneme k Vánocům“, a beng-nl přiznal, že si myslel na firmu 3M vyrábějící vlastní modely. moffkalast si rovnou představil, co bude uvnitř, kdyby šlo o 3M, a přidal repliku chatbota: „Jsem šiva, bůh smrti.“

Věcně se k tomu vyjádřil PaulKeeble: zajímavé vlastnosti se podle něj objevují spíš až v řádu miliard parametrů a destilace dnes většinou nejdou pod zhruba 27 miliard, modely pod 9 miliard se používají jen pro speciální případy jako přepis řeči. negativefactori autorovi poopravil, že 3M znamená modely na Hugging Face, ne počet parametrů, a dodal, že malé modely opravdu existují — TinyStories mají méně než 10 milionů parametrů a ještě napíšou souvislou krátkou pohádku, jenže na trénovacích dětských příbězích, takže na chat se nehodí. buildbot připomněl, že GPT-2 Small měl 124 milionů parametrů a original 117 milionů.

Zbytek vlákna je převážně pochvala formátu. thereader12 napsal, že se mu článek líbil, protože vysvětlil, jak LLM funguje detailně a bez žargonu, ačkoli titulek mohl být chytlavější. edmundkwok přiznal, že ho napadlo „ngrok vydává open-weight model?!“ — a naštěstí klikl, protože vizualizace a interaktivní prvky sedí.

Text tak posloužil hlavně jako vysvětlení, že růst počtu modelů nejde z laboratoří, ale z toho, co z jejich uvolněných vah udělá komunita.
