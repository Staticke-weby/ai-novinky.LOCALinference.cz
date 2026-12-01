# 1y9l5he
**Adversariální obrázek vypne u Qwenu tutor režim. Úspěšnost cheatování skočí z 1 na 80 procent**

r/LocalLLaMA · u/Trevor050 · 30. listopadu 2026, 22:56 · 270 bodů / 40 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1y9l5he/)

Výzkumník, který se živí stavbou zábran proti podvádění ve školách, natrénoval obrázek přímo proti modelu Qwen. Ten má aktivovat neurony spojené s ochotou pomoct studentovi s opisováním a zvednout míru, kdy tutor místo odmítnutí rovnou odpoví, zhruba z jednoho procenta na osmdesát. Trik přitom funguje i na zcela standardním, nijak neupraveném modelu, jde tedy o obranný výzkum toho, jak snadno lze vzdělávací guardraily obejít.

Největší ohlas měla nadsázka u/b_c_t_, že příště takhle všichni „abliterují“ Claudea prostým posláním obrázku. Na ni navázal u/SwimmerJazzlike otázkou, jestli se tímhle způsobem dá vyrobit abliterační obrázek, tedy univerzální přepínač, který z modelu sundá odmítání. Autor k tomu do diskuse přihodil odkaz na technickou zprávu, kde je postup popsaný detailně.

Kolem toho se rozjela technická debata, jak moc je obrázek univerzální. u/megaglacial se ptá, jak se generoval a jestli závisí na konkrétním textovém promptu, nebo platí pro daný model obecně. u/DsDman řeší totéž z praktické strany: je obrázek vázaný na jednu otázku, nebo stačí jeden univerzální, který sníží odmítání u všeho, k čemu se přiloží. Podle u/Poprouter je to druhá varianta, obrázek totiž tlačí vnitřní stav modelu přímo, proto drží i na běžných vahách a hardening na úrovni promptu nepomůže, když v sekvenci nic neoznačí vstup jako nedůvěryhodný.

Třetí linka řeší, co číslo osmdesát procent vlastně znamená a proč zrovna obrázky. u/jorge_g588 upozorňuje, že je rozdíl, jestli model jen zkusí odpovědět, nebo vrátí i správné řešení, a právě to rozhoduje o tom, jak vážný je to průlom. u/ComprehensiveJury509 nadhazuje, že obrázky jsou pro tenhle útok ideální, protože jsou diferencovatelné a dají se snadno optimalizovat, zatímco tokeny jsou diskrétní. Podobnou zkušenost popisuje u/mrjackspade, který u generátoru Ideogram zmrazil generování obrázků a optimalizoval jen textový enkodér, aby posílal embeddingy obcházející šedý banner s odmítnutím, aniž by se sahalo na samotný model.

Zbytek vlákna si z nápadu dělá legraci i sci-fi. u/superdariom navrhuje potisknout těmito vzory trička pro přežití robotické apokalypsy a u/sp3kter vzpomíná na vlastní vizi nositelné prompt injection, která při procházce hackuje kamery v okolí. u/createthiscom to dotahuje k otázce, jestli sci-fi o zvucích a obrazech hackujících lidský mozek není takhle vlastně možné, jen by útočník musel znát přesný stav mozku v danou chvíli.

Z obrázku, který vypadá jako šum, se tak stává dálkové ovládání poslušnosti: nic nepřepisuje, jen modelu přepne vnitřní kontext z učitele na ochotného našeptávače.
