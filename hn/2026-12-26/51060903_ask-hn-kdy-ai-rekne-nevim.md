# 51060903
**Ask HN: Kdy naposledy AI řekla upřímně „nevím“?**

Hacker News · a_tsyganok · 26. prosinec 2026, 14:37 · 54 bodů / 104 komentářů · [diskuse](https://news.ycombinator.com/item?id=51060903)

Uživatel a_tsyganok otevřel na Hacker News diskusi s prostou otázkou: kdy naposledy jazykový model
řekl, že něco neví? Ptá se i na to, jak kritické to v praxi je — jestli jsme si už zvykli, že AI si
vymýšlí, nebo jestli máme doufat, že se to spraví. Odpovědi se sešly ve dvou táborech: jeden tvrdí, že
přiznaná neznalost je u současných modelů vzácnost, druhý, že modely lžou pořád a vlastně každý den.

Vysvětlení nabídl jareklupinski: malé modely se podle něj zacyklí („ok, zkusme 1, to
nejde, zkusme 2…“) a potřebují vnější nástroj, který je zacyklení upozorní, teprve pak jsou schopné
říct „jo vlastně, nevím“. U velkých modelů je to složitější, protože jsou upovídanější, a cyklickou
kontrolu tam přirovnává k problému zastavení. Pluc to vidí jednodušeji: „AI nevědět je selhání. Chtějí se
selhání vyhnout. Je mnohem výnosnější se mýlit a pak se omluvit.“ Autor příspěvku namítá, že problém
je právě v tom, že model netuší, kdy se mýlí.

Nejvíc konkrétních zážitků přišlo od těch, kdo modely používají denně. Saghm odpověděl na výzvu cheevlyho
(„kdy vám naposledy frontier model dal špatnou odpověď?“), že minulou středu — v poslední den, kdy model
vůbec použil: Astra mu navrhla opravu, aplikovala ji, a oprava zabrala jen napůl. „Děje se mi to mnohokrát
denně s každým modelem, co jsem kdy použil,“ dodává a nesouhlasí, že lidé halucinují víc — podle něj mu
kolegové nikdy netvrdí něco jen proto, že to zní pravděpodobně. Frost1x popsal případ s kavárnou Café
Central ve Vídni: model mu opakovaně tvrdil, že je zavřená kvůli rekonstrukci, ačkoli web s aktualizací
tvrdil opak — až když před ní uviděl dlouhou frontu, uznal chybu. „Pořád vídám případy, kdy novější data
z RAGu prohrají proti tréninkovým datům.“

StevenWaterman přišel s ukázkou, kde model „nevím“ téměř řekl: na otázku, jak daleko od křižovatky smí
stát dopravní kužel na britské silnici, Astra 6.3 xhigh odpověděla „myslím, že 100 metrů… nejsem si
moc jistý, je to neověřený odhad“. Správně je to 50 metrů. „Splňuje to literu, ne ducha,“ komentuje
StevenWaterman. Eterm zase popisuje jemnější formu: model sice neřekne „nevím“, ale svůj závěr postaví
na půl tuctu otevřených otázek, které nechá v textu jako drobečky.

Proti tomu stojí tábor spokojených uživatelů. Jdw64 tvrdí, že kromě lokálních modelů vidí halucinace
téměř nulové a že spíš lidé zakulacují fakta — sám sebe označuje za toho, kdo si často „halucinoval“.
Cheevly chtěl přímo příklady promptů, na kterých frontier model selže. Bsenftner říká, že „nevím“ slyší
pořád — chce to ale nastavit prostředí, kde se agent od začátku ptá na upřesnění; svou metodu nazývá
Method Actor Agents a používá ji od dob gpt-3. Iteria si do instrukcí explicitně napsala, že „to s
aktuálními parametry nejde“ je povolený výsledek, a halucinace jí podle ní výrazně klesly — jen model
pořád častěji dá doporučení, i když je situace nemožná, takže aspoň pozná, že instrukce porušil.

Vlákno pak uzavírá jednoduchá pointa leobga: než budeme soudit AI, zkusme se podívat do zrcadla —
kdy jsme naposledy „nevím“ řekli my sami. KaoD odpověděl jedním slovem: „Nevím.“ Mococa napsal jen:
„Nikdy.“
