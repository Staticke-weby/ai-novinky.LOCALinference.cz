# 50996047
**Commontraces: sdílejte logy agentů pro open-source výzkum LLM**

Hacker News · MonLiH · 21. prosinec 2026, 20:52 · 579 bodů / 229 komentářů · [diskuse](https://news.ycombinator.com/item?id=50996047)

commontraces.org je crowdsourcovaná sbírka skutečných logů kódovacích agentů. Kdo chce, nahraje své
sezení a uvolní ho pod licencí CC0 do veřejné domény, odkud si je může kdokoli zdarma stáhnout. Smysl
projektu je jednoduchý: uzavřené laboratoře vidí skrz své produkty obrovské množství reálných sezení,
kdežto open-source komunita a open-weight laboratoře nemají teměř žádná. Cílem je dát všem přístup
k těmto datům a zrychlit tak open-source výzkum LLM. Nahrávání jde přes CLI, které klíče a osobní údaje
maže lokálně, účet nevyžaduje e-mail a publikovat se dá anonymně; celý projekt je open source.

Autor MonLiH se v diskusi hned ozval k námitce, že by na odstraňování tajemství měly existovat
nástroje. Právě proto prý věnoval čas tomu, aby bylo čištění robustní, a kromě pravidlového filtrování
natrénoval vlastní redakční model, který běží na CPU. Uživatel matt3210 totiž napsal, že mu přístup
dává smysl pro práci, která stejně půjde zveřejnit, ale „měly by existovat nástroje na odstranění
tajemství“.

Největší pochyby míří k samé podstatě crowdsourcingu. docsinc upozorňuje, že taková sbírka nikdy
nedostane logy z firem s důvěrnými informacemi, a volá po víc otevřených organizací ochotných otevřít
veškerou svou práci. atemerev je nadšený, jen doporučuje depersonalizaci a varuje, že dřív nebo později
Anthropic přijde a zabanuje vás. RomanKornev přitom sám k anonymizaci radí mimořádnou obezřetnost:
část informací se prý dá rekonstruovat – lidé kdysi rozmazávali citlivé údaje, dokud nepřišlo
„odrmazování“, a proto se dnes překrývá velkými obdélníky.

Jádro sporu se pak točí kolem toho, jestli takové logy opravdu něco naučí. addcn tvrdí, že bez
kroků odůvodnění moc užitečné nejsou, docheinestages oponuje, že ani nejsou k ničemu: logy obsahují
volání nástrojů i interakci s uživatelem a odůvodnění se dá dotvořit synteticky. Autor přidává svou
motivaci: současné otevřené RL prostředí je „neuvěřitelně špatné“ co do kvality, složitosti a
realističnosti, takže hlavní hodnota reálných logů je v použití jako seed pro obtížná a realistická
RL prostředí, ne v destilaci chování metodou SFT. lxe dodává, že doplnit mezery a ohodnotit vlastní
kroky je snadné, a ACCount39 souhlasí, že volání nástrojů a shrnutí kroků tam pořád jsou – na
mid-training to stačí, „blízko není dost dobré“.

Zazněly i širší otázky. ReptileMan se ptá, jak v logách poznat „otravné pilulky“; woctordho odpovídá,
že chyby jsou dnes v trénovacích datech řídké, a shrnuje to heslem „garbage in, signal out“.
gslepak v tom vidí cestu k veřejnému commons projektu na model lepší než Claude a ChatGPT, jenže
demibabs namítá: když je commons veřejné, jak zabráníte OpenAI a Anthropicu, aby ho taky využili?
singpolyma3 každopádně věří, že ty už tyto logy mají. wwfn vyčetl z FAQ, že data jsou ve formátu
Hugging Face a celá pod CC0, a zaujalo ho, že „zatím 30 logů, 107,6 MB textu“ znamená zhruba 3 MB na
jedno sezení, přičemž první příklad měl 171 kroků.

Pozoruhodné je, že diskuse pod příspěvkem řeší hlavně čistotu dat, pochybnosti o anonymizaci a o to,
komu vlastně veřejná sbírka reálných logů prospěje – než samotnou techniku.
