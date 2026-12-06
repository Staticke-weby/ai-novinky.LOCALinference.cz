# 50774578
**Mistral uvádí Vibe: kódovací agent pro rozsáhlé repozitáře**

Hacker News · doener · 5. prosince 2026, 16:38 · 359 bodů / 127 komentářů · [diskuse](https://news.ycombinator.com/item?id=50774578)

Mistral představil Vibe, agenta, který má zvládat „dlouhé úkoly“ a orientovat se ve velkých codebasích — v marketingu jim říká „chonky codebases“. Produkt slučuje dvě věci do jedné: chatovacího asistenta pro práci (dřívější Le Chat) a kódovacího agenta pro vývoj. K dispozici je desktopová aplikace pro macOS a Windows, Linux je označen jako připravovaný, vedle toho web, iOS, Android, rozšíření do VS Code a Slack. Tarify začínají na Free, Pro stojí 14,99 dolaru měsíčně, Team 24,99 dolaru za uživatele.

Na stránce je i delší demonstrace: agent dostane dotaz na únik přihlašovacích údajů z EC2 role přes službu na náhledy obrázků, sám dohledá dokumentaci AWS, OWASP a MITRE, navrhne řetězec SSRF přes metadata endpoint a pak v repozitáři opraví fetcher, napíše osm regresních testů, spustí suite (61 testů prošlo) a otevře pull request. Mistral tak ukazuje, že Vibe má být napojený na firemní znalosti a nástroje, ne jen na jeden soubor.

Právě k marketingu se ale stočila většina kritiky. Uživatel dingaling911 píše, že mezi miliony agentů stránka neříká, čím se Vibe liší, a že jediné, co ho zaujalo, bylo fine-tunování. fullstackwife to rozvádí: podle něj přijdou diváci hlavně se dvěma otázkami — „je to na úrovni Opus 5.5?“ a „kolik kvóty dostanu proti Claude?“ — a dokud na ně stránka neodpovídá, je zbytek prezentace nuda.

Druhá linka je zmatek kolem názvu. baoooooooooooo píše, že i střízlivý a bdělý nedokázal z titulku pochopit, o co jde, a že jediné vysvětlení našel v FAQ: „Le Chat je nyní Vibe.“ mhitza to komentuje slovy, že spojili Le Chat s existujícím kódovacím harnessem Vibe a nechali oběma stejné jméno, „což tedy vůbec není matoucí“. Zároveň ho překvapuje, že firma s AI v ruce nezvládne vydání pro všechny platformy najednou — Linux je „coming soon“.

Hodně prostoru dostalo slovo „chonky“. ColinEberhardt se ptá, co to znamená, a dostává sérii odpovědí od „velký“ přes odkazy na memy s tlustými zvířaty až po vtip, že „Le Chonk“ byl krycí název pro Mistral Large 4. dionian to shrnuje, že jde o roztomilou verzi slova „chunky“, ale stejně nechápe, v čem má být produkt lepší pro velké codebase.

Nejužitečnější zkušenosti přišly od těch, kdo Vibe už zkoušeli. jamesrr39 popisuje free tarif jako dostatečný pro osobní použití, ale upozorňuje, že bez velkých modelů — nabízí jen Mistral Medium 3.5, devstral-small a GLM-5.3 Flash — a že kvóty jsou „trochu záhada“. Joeri porovnával Vibe s Claude Code na stejných úlohách: harness označil za strohý, chyběl mu plánovací režim a subagenti, a kvalita byla většinou znatelně níž než u Opus. Diskuse se pak zvrhla ve při o to, zda Mistral omezil používání vlastních harnessů třetích stran; mvid tvrdí, že ano, jiní to rozporují a adev_ dodává, že s vlastním Vibe dává Mistral k předplatnému 250 dolarů API kreditu měsíčně navíc.

Kdo čekal odpověď na otázku „proč zrovna Vibe“, ji na stránce nenajde — dostane spíš pěknou ukázku a hromadu otazníků nad tím, co vlastně koupit.
