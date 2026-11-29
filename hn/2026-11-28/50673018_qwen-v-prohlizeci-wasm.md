# 50673018
**Qwen3.5-2B běží v prohlížeči díky 76KB WebAssembly enginu**

Hacker News · kkm · 28. listopadu 2026, 01:16 · 37 bodů / 13 komentářů · [diskuse](https://news.ycombinator.com/item?id=50673018)

Experiment LLM.OS spouští modely Qwen3.5-2B a Qwen3-0.6B přímo v kartě prohlížeče, bez serveru a bez GPU pro inferenci. Váhy se stáhnou jednou a zůstanou v cache prohlížeče, takže konverzace kartu neopouští, výjimkou je jen volitelný příkaz /search s potvrzením. Na Apple M3 Max dosahuje větší model přibližně 39 tokenů za sekundu a menší kolem 124 tokenů za sekundu.

Inferenční engine je napsaný v Zig a přeložený do wasm32, velikost se podle buildu pohybuje přibližně mezi 76 a 82 KB. Vychází z čistě assemblového llm.asm, pracuje celočíselnými jádry přímo na zabalených 4bitových a 6bitových vahách a výpočty rozděluje malý thread pool nad sdílenou pamětí. Příkaz /python nechá model napsat kód, který pak běží ve druhém sandboxu z CPythonu přeloženého do WebAssembly bez přístupu k síti, což se hodí na počítání, aritmetiku nebo data, ve kterých se malé modely pletou.

První reakce jsou nadšené. gayot stručně vzkazuje působivé, dobrá práce a secbogaloo přidává, že je to úžasné. sapphire4 si hraní vyloženě užívá a luckystarr se hned ptá, zda autor zveřejní zdrojové kódy, protože WebAssembly je skvělý cíl i pro integraci do jiných aplikací. kkm odpovídá, že kód publikuje brzy a není důvod to nedělat.

Věcnější linku otevírá sureglymop: prohlížeč podle něj může být pro lokální AI ten správný sandbox, protože už má všechny bezpečnostní primitivy a pouštění lokální AI se dá aspoň trochu přirovnat k pouštění libovolného javascriptu. kkm souhlasí a dodává, že zkouší další modely, hlavně MoE a trochu větší, a zjišťuje, zda pomůže hrát si na vrstvě expertů a zapínat jen několik z nich. rdeangel to krotí poznámkou, že je to zábavné a zajímavé, ale užitečnost takhle malých modelů je omezená, i když jde asi o nejsnazší a nejrychlejší způsob, jak si malý model pustit lokálně.

Nejostřejší výtku přidává RantyDave: Qwen3-0.6B i Qwen3.5-0.8B podle něj manicky halucinují, na otázku o Jacindě Ardernové byly zcela přesvědčené, ale špatně, a nepomohlo ani ověření. Ptá se, zda existují modely, které raději řeknou, že neví, a zda je nějaké API pro vrácení či nastavení jistoty. kkm souhlasí a odkazuje na verzi se zabudovaným vyhledáváním, kde fakta přicházejí z živého webu, takže zůstávají správně.
