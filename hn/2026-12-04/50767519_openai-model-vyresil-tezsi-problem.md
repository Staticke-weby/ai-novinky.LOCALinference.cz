# 50767519
**OpenAI model mimochodem vyřešil těžší problém informatiky**

Hacker News · shinryuu · 4. prosince 2026, 23:01 · 126 bodů / 17 komentářů · [diskuse](https://news.ycombinator.com/item?id=50767519)

OpenAI minulý týden zveřejnilo paper „The matrix multiplication exponent is nine fourths“, který napsal jeho nezveřejněný model. Úkolem bylo najít minimální počet kroků potřebných k násobení matic — a cestou model vyřešil něco jiného a podstatně většího: první superlineární dolní odhad složitosti pro problém zvaný element distinctness v modelu Booleovských obvodů, ve tvaru n (log n)^a. Informace o tom, že jde o průlom, se přitom skrývala v drobném písmu dokumentu.

New Scientist připomíná, že všechny dosud známé dolní odhady pro problémy s Booleovskými obvody byly lineární, tedy úměrné velikosti vstupu n. Nalezení superlineárního odhadu je podle Ryana Williamse z MIT „černá díra výzkumu už od raných 70. let“. Or Zamir z Tel Aviv University, který si výsledku spolu s Williamsem všiml, ho považuje za významnější než samotný maticový výsledek a soudí, že posouvá odhady šance na důkaz P vs NP — „jestli to včera bylo jedno procento, dnes to může být pět“. Paper je prý ale špatně napsaný, dlouhý a obfuskovaný, takže nikdo zatím přesně neví, jak model odhad odvodil; maticová část je ověřená v Lean.

Diskuse se brzy stočila k tomu, jestli OpenAI výsledek vůbec zaznamenalo. Uživatel modeless upozornil, že článek tvrdí, že nikdo ve firmě o objevu nevěděl, zatímco výzkumník OpenAI na síti X napsal „we knew“ — což podle něj celou premisu vyvrací. wasabi991011 doplnil reakci staršího editora New Scientistu: redakce se OpenAI ptala, ale tiskové oddělení neodpovědělo, a sám paper z výsledku velkou věc nedělá; editor nabídl rozhovor a úpravu textu.

Věcnou linku otevřel AnotherGoodName: nikdo prý nikdy nenašel dolní odhad větší než lineární pro žádný problém Booleovských obvodů, přestože se to očekávalo. Zdůraznil, že to není důkaz P != NP, ale že by podobné důkazy mohly být cestou, kterou se k němu vydat. Zároveň nesouhlasil s titulkem, že šlo o těžší problém — podle něj to byl jen mezikrok k maticovému důkazu, takže „je těžké tvrdit, že byl těžší“.

Na dotaz abeppua, proč je superlineární odhad u Booleovských obvodů tak obtížný, když se složitost běžně přenáší redukcemi, přišla stručná odpověď od fookera: jde o obecnější problém a obecnost bývá dobrým ukazatelem obtížnosti. jibalt ale argument „byl to mezikrok, tedy ne těžší“ odmítl jako non sequitur — mnoho tvrzení lze snadno dokázat, pokud platí jiné, a přesto je to původní tvrzení těžší.

Zůstává tak podivná situace: model vyřešil problém, na který ho nikdo neposlal, a lidé na obou stranách si toho všimli až zpětně.
