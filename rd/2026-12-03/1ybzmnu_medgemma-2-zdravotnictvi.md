# 1ybzmnu
**Google vydal MedGemma 2, open model pro zdravotnictví**

r/singularity · u/TorturedPoet30 · 3. prosince 2026, 18:17 · 384 bodů / 25 komentářů · [diskuse](https://www.reddit.com/r/singularity/comments/1ybzmnu/)

Google představil MedGemma 2, rodinu open modelů postavenou na Gemma 4, určenou vývojářům zdravotnických aplikací. Model má pomáhat klinikům pracovat s pacientovými záznamy, lékařskými snímky a klinickými doporučeními — a to i zcela offline, přímo v místě péče. Jde o pokračování řady, kterou Google odstartoval loni modelem MedGemma a na kterou letos navázal oznámením CellGemma o predikci buněčných reakcí na léčbu.

Podle blogového postu jde o „nejpokročilejší open model pro zdravotní AI". Kromě pouhého odpovídání na otázky má zvládat takzvané tool-use: poznat, kdy chybí informace, zavolat správný nástroj a pomoct klinikovi uvažovat nad výsledky. Umí dotazovat elektronické zdravotní záznamy přes standard FHIR, počítat klinická skóre podle doporučených postupů nebo citovat zdroje z PubMedu a nemocničních protokolů, aby šla odpověď ověřit. Google uvádí, že původní MedGemma si za 18 měsíců stáhli vývojáři přes deset milionůkrát a vzniklo z ní víc než tisíc odvozených specializovaných modelů; výzkum za ní vyšel v Nature Medicine.

K dispozici jsou dvě velikosti. MedGemma 2 26B je směs expertů, která při inferenci aktivuje jen 4 miliardy parametrů, takže má být rychlá a levná pro serverový i lokální provoz. Menší MedGemma 2 E4B je optimalizovaná pro telefony, tablety a notebooky a díky malé paměťové stopě umí běžet úplně offline. Model je dostupný na Hugging Face, v llama.cpp, Ollamu, MLX, LiteRT-LM i Unslothu.

Diskuse pod příspěvkem je ale výrazně střízlivější než tisková zpráva. Nejvýše hodnocený komentář od u/yetiflask oceňuje tempo Googlu: „Google má poslední dobou dobrý záběr. Myslel jsem, že už se vzdali pozice na špičce, ale kdepak!" Následuje ale věcná výtka od u/Hans-Wermhatt: „Benchmarkově to není velký pokrok, proto v blogpostu nezmiňují žádné metriky výkonu ani přesnosti." Podle něj je při pohledu na kartu modelu na Hugging Face v většině měření pro danou velikost lepší starší MedGemma 1.5 — a v několika benchmarcích dokonce poráží i tuhle větší novinku.

Ozývá se i nedůvěra k praktickým výsledkům. Uživatel u/Sherman140824 napsal, že mu Gemini dalo „opravdu špatnou radu ohledně zdraví", a u/Even-Inevitable-7243 připomněl starší kauzu: přiložil odkaz na článek The Verge o studii týkající se bazálních ganglií a vzkázal, že tým za MedGemmou spáchal výzkumný podvod, takže je třeba brát všechno „s velkou špetkou soli". Právě tady se láme hlavní spor vlákna — jestli je tahle generace open modelů skutečným posunem pro klinickou praxi, nebo jen dobře zabalenou aktualizací s vylepšeným marketingem.

Pro vývojáře zůstává podstatné, že model je otevřený a dá se přizpůsobit místním jazykům, postupům i hardwaru — Google ostatně zmiňuje nasazení v ugandských venkovských klinikách, keňské síti mateřského zdraví nebo v indické nemocnici AIIMS. Jestli ale MedGemma 2 překoná předchůdce, bude muset ukázat spíš čísla než blogpost.
