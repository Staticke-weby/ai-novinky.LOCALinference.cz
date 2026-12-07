# 1ye5k2e
**Microsoft: agenti s jediným shellem jsou levnější a lepší**

r/ClaudeAI · u/Eliv_nurotic · 6. 12. 2026, 09:54 · 240 bodů / 48 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1ye5k2e/)

Microsoft podle čerstvého paperu zjistil, že špičkoví agenti podávají lepší výsledky a stojí méně, když jim harness dá jen shell a přestane za ně rozhodovat. Řešení pojmenované Freehand stojí na jednom bash nástroji, chatové historii, kterou model může sám editovat, a měřiči tokenů, nákladů a času. Prompt má asi 200 slov a žádný postup práce nepředepisuje.

Dosavadní harnessy — Codex, Claude Code i Gemini CLI — obalují model dlouhými instrukcemi, více než dvaceti nástroji, pevnými timeouty a automatickou kompresí paměti. Tím podle autorů uzamykají volby dřív, než model úkol vůbec uvidí. Freehand v 11 nastaveních napříč pěti doménami porazil první-party harness každého modelu pokaždé, v průměru o 5,1 bodu a při o 49 procent nižších nákladech. Zajímavý je zvrat u slabších modelů: tam naopak vyhrály původní harnessy, a to o 5,1 až 6,7 bodu.

Nejvýše hodnocený komentář to shrnul nejstručněji. „O 49 procent levněji s jediným bash nástrojem. Takže zhruba polovina účtu byl harness, který se hádal s modelem,“ píše u/Individual_Big873. u/Frenascena se ptá, k čemu vlastně harness je, když ne k tomu model zkrotit a udržet pod kontrolou. Automatické shrnutí diskuse to posunulo jinam: harness má být podle převládajícího názoru tělo s nástroji, ne svěrací kazajka — model bez něj je jen mozek ve sklenici.

Skeptici ale nesouhlasí s nadšením. u/NullzeroJP varuje, že úspora jde na účet bezpečnosti a kvality: „Stačí, aby model halucinoval jednu hvězdičku nebo lomítko, a máte incident se ztrátou dat.“ Připouští ale, že 50 procent dolů je znatelná úspora. u/Sun77177 nabízí kompromis: i shell je rozhodnutí za model, jen je méně míst, kde se dá schovat. Jeho tým prý převedl každé tvrdé pravidlo na skript, který skončí nenulovým kódem — pravidlo „nikdy neposílej vertikální video na platformu, která bere jen 16:9“ psané prózou ignoroval model tak často, že to přestal počítat, čtyřicet řádků kontroly hlavičky souboru neignoruje nikdy. Uznává ale, že u padesáti pravidel místo osmi to může být jinak.

Věcná linka přišla od u/edgetools-dev, který popisuje vlastní zkušenost s Opus 5.5: od iterování harnessů a multi-agentních workflow přešel k tomu, že modelu prostě dá nástroje. Agent je prý lepší ve hledání referencí i v učení se CLI než ručně psaný skill a problém všech těch instrukcí je, že zestárnou přesně ve chvíli, kdy modelu brání najít vlastní lepší postup. u/tobinso88 ale rozlišuje, kdo rozhoduje: struktura, na které mu záleželo, přišla od něj, ne od harnessu — jasné zadání, věta „hotovo, když“ a test na skutečném zařízení. Zajímá ho, jak to vydrží na dlouhých projektech přes mnoho sezení, protože benchmarky jsou většinou jednotlivé úkoly.

Otázku měření kvality otevřel u/HairyAugust: jak vlastně output hodnotí z pohledu spokojenosti uživatele. A u/AntiquatedMLE si neodpustil rýpnutí, že Microsoft do srovnání nějak nezařadil GitHub Copilot ani Scout.

Pointa je nakonec střízlivější než titulek: u silných modelů přestává scaffolding pomáhat, u slabých ještě potřebný je — a rozdíl mezi tím je to, co by si měl čtenář odnést dřív než smazání harnessu.
