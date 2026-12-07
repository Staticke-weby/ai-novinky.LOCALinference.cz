# 50782250
**FrontierCS 2: agent musí vrátit do kódu příspěvek z paperu a překonat autory**

Hacker News · charlie42 · 6. prosince 2026, 10:03 · 20 bodů / 13 komentářů · [diskuse](https://news.ycombinator.com/item?id=50782250)

Tým z Berkeley představil FrontierCS 2, benchmark 48 otevřených výzkumných a vývojových úloh ve 13 oblastech informatiky — od ML systémů a HPC přes databáze a kryptografii až po robotiku. Každá úloha vznikla z publikovaného paperu: autoři z repozitáře smažou kód, který implementuje klíčový příspěvek, a agent ho musí napsat zpět. Projde jen tehdy, když jeho verze překoná kód samotných autorů na každé metrice a na každé skryté zátěži.

Agent má na úlohu pět hodin čistého času a průběžně může posílat patche, za které dostává skóre na vývojové sadě. Na konci ale musí jeden patch označit jako finální a ten se hodnotí na skrytém suite s instancemi, které nikdy neviděl. Soudce běží v odděleném sandboxu bez přístupu k síti, takže si agent nemůže originální kód prostě stáhnout. Z 20 testovaných modelů uspěl nejlépe Claude Opus 5.5 v Claude Code s 28 úlohami z 48 (58 procent), následují Gemini 4 Carbon a Gemini 4 Argon s 26 a Claude Sonnet 5.5 s 24; pod první osmičkou neprojde žádný model víc než 11 úloh. Třetina benchmarku zůstala nedosažitelná — 16 úloh nepřekonal žádný běh.

Diskuse na Hacker News se ale hned stočila k otázce, nakolik výsledky měří schopnosti a nakolik paměť. Uživatel kevmo314 se ptá, jestli benchmark vlastně neměří jen to, „kolik autorů paperů používá Claude“. suddenlybananas dodává, že modely ty papery musely mít v trénovacích datech.

rbehrends tuto obavu rozvádí: poukazuje na benchmark Kotlinu, který je sám o sobě nijak zvláštní, dokud se nepodíváte na propast mezi open source a closed source výsledky. „Možná že samotná existence repozitáře v trénovacích datech už je významná kontaminace, i když model úlohu nezná,“ píše. origini nabízí protiargument: kdyby to byl skutečný problém, projevilo by se to podle cutoff dat modelů — čím novější paper Claude a spol. zvládnou sami, tím lepší signál.

woko pak obhajuje benchmark i s vědomím možné kontaminace. Zajímavá jsou podle něj omezení: pět hodin, lepší výsledek na každé metrice a žádný přímý přístup k originálu. „To, že nejlepší model projde 28 z 48 úloh, ukazuje, že to není triviální,“ uzavírá. Zbytek vlákna je spíš hořký podtón: conartist6 shrnuje celou věc slovy „shit on science“ a bitwize míní, že špičkový výzkum jen ukazuje, jak zbytečné je do výzkumu informatiky vůbec chodit, a doporučuje starat se raději o rodinu a přátele. Uživatel 6510 odbočuje úplně jinam — přemýšlí, jestli by papery neměly být nahrazeny aplikacemi, které si samy animují grafy a nesou si archiv referencí.

Zůstává otázka, kterou žádný komentář nerozsekne: jestli je 58 procent úspěšnosti důkazem výzkumné zdatnosti agentů, nebo jen dobře roztříděné trénovací sady.
