# 50773105
**OpenAI mcpfs: MCP servery jako read-only filesystem**

Hacker News · tosh · 5. prosinec 2026, 14:06 · 122 bodů / 59 komentářů · [diskuse](https://news.ycombinator.com/item?id=50773105)

OpenAI zveřejnilo projekt mcpfs, který zpřístupňuje jeden nebo více MCP serverů jako read-only filesystem. Připojit ho lze lokálně přes Linux FUSE, nebo ho nabídnout linuxovému guestovi přes vhost-user virtio-fs. Resource a skill soubory se pak otevírají běžnými unixovými nástroji a každý namountovaný nástroj se spouští jako shell příkaz s pojmenovanými přepínači nebo JSON vstupem. Projekt je postavený v Rustu a vychází pod Apache License 2.0.

README samo upozorňuje, že jde o vývojářské demo, ne o produkčně připravený nástroj, a doporučuje používat ho jen s MCP servery, kterým uživatel věří. Mount totiž zpracuje katalog serveru okamžitě při připojení, takže pomalý nebo vadný server zdrží start všech serverů na stejném mountu. Všechny servery v jednom mountu sdílejí 64MiB rozpočet na katalog a při jeho překročení se mount vůbec nespustí. Discovery proběhne jednou na server a změny názvů či schémat nástrojů vyžadují remount.

Právě proto se první komentář uživatele oa335 ptá, k čemu to vlastně je, protože to z readme nepochopil. Odpovědi se rozcházejí. Podle solarkrafta jsou moderní modely intenzivně trénované na práci s filesystemem a jde o experiment, jak daleko se s tímto primitivem dá dojít. ramigb to vidí jako cestu, jak lokálním aplikacím dovolit vystavit mnohem víc nástrojů, aniž by se předem zaplnil kontextový window — místo různých triků na zmenšení tool knihoven jde podle něj o čistší architekturu. jpollock přidává praktický argument pro servery s mnoha krátkodobými agenty: dokumentace se cachuje ve filesystemové vrstvě a stáhne se jen jednou, takže odpadá startovní náklad na síťový přenos.

Nejzajímavější námitka přišla od dofm: pokud agenti už umějí pracovat se soubory a příkazy, jaký smysl má v takovém zapojení ještě MCP protokol? ptá se, jestli nejde jen o mezikrok k jeho vyřazení. Sám si ale odpovídá jinou úvahou — jde o levnější formu automatického objevování nástrojů. riedel to celé shrnul jedním slovem: „Vypadá to, že znovu objevujeme myšlenky Plan 9." trentor dodal „...v Rustu" a sayanarijit odkázal na podobné projekty pro OpenAPI, apifusefs a openapi-fs.

Skeptičtější linka se točí kolem CodeActu a latence. tucnak píše, že před pěti lety by ho Plan 9 nadchl, ale dnes nevidí užitek, když existuje CodeAct — bash je fajn, ale ne tak fajn jako skutečné high-level jazyky. buremba se ptá, proč někdo má preferovat mcpfs před codemode přístupem, a varuje, že FUSE přinese režii navíc a že abstrakce mohou s lepšími modely naopak snižovat stabilitu. mands připouští přínos pro cache a kontext, ale myslí si, že tool search to řeší také.

Zazněl i pohled z opačné strany: mbreese přiznává, že ho vůbec nenapadlo, že by nástroj používal agent — sám by ho chtěl pro ruční volání a objevování MCP nástrojů, protože vzdálený protokol se ovládá nepříjemně. Pro agenta to podle něj nemá smysl, když už MCP umí. jauntywundrkind na to reaguje dlouhou obhajobou shellu: příkazy a pipeline jsou pro model přirozené, dají se opakovaně volat jako skript místo jednorázově generovaného kódu a nástroje lze navíc předat jinému programu. jadar si pak stěžuje na opačný problém MCP — že vstupy tečou přes tokeny modelu, i když data už leží na disku.

Pro čtenáře je to hlavně sonda do toho, kam se může posunout rozhraní mezi modelem a nástroji: filesystem jako univerzální ABI, které model zná dávno předtím, než se naučil volat tooly.
