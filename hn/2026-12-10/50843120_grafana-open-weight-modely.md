# 50843120
**Grafana vydala open-weight modely pro observability**

Hacker News · shorez · 10. prosince 2026, 20:37 · 207 bodů / 13 komentářů · [diskuse](https://news.ycombinator.com/item?id=50843120)

Grafana Labs představila specializované open-weight modely a takzvané rozhodovací (decision) modely určené přímo pro observability. Nejde o velký univerzální model, ale o sadu malých modelů pro úzkou doménu — dashboards, dotazy nad metrikami a logy, rozhodování v rámci agentních pipeline. Je to další případ, kdy infrastrukturní firma nestaví na cizím API, ale trénuje si vlastní model pro svou oblast.

Diskuse se hned stočila na to, z čeho modely vlastně vycházejí. Uživatel gopalv ocenil, že základ tvoří modely, se kterými si lidé poslední týdny hráli: „Qwen 27B a Perplexity Decider jsou známé cíle a použili Fireworks AI, ne nějaký interní pool GPU." Podle něj je kromě trénovacích dat celý zbytek toho, co Grafana předvedla, dosažitelný „za méně než Porsche". Zároveň čeká, že za tím bude celý harness, který firma zatím neukazuje — jednotlivé decision modely se dají řetězit, protože jsou levné.

Praktický pohled přidal hadlock: těší se na fine-tuny novějších modelů typu Qwen s 3B aktivními parametry, které se dají provozovat na pozadí a u menších úloh i na CPU. „Pro operations týmy — hodně štěstí přesvědčit management, aby uvolnil peníze na fyzickou GPU nebo cloudové GPU pro model zaměřený na operations," napsal. Právě cena a dostupnost hardwaru je v diskusi silnější argument než benchmarky.

Zbytek vlákna řeší, kam modely zapadnou do existujícího toolingu. skrtskrt připomíná, že Grafana Assistant už existuje v webovém UI a používá ho na dashboards a opravy LogQL, a že CLI gcx už umí spolupracovat s agenty, i když zatím jen s deterministickými dotazy. Čeká posun k modelu „váš harness a agent → gcx → modely Grafany". islewis to srovnává s Claudem, který mu „vibe queries" a dashboards dělá už nějakou dobu, a e12e se ptá, jestli půjdou modely namířit třeba na VictoriaMetrics. LunaSea zase zvažuje, zda by GLiNERovské modely neuspěly stejně dobře při desetinovém počtu parametrů, jenže JudgeBench podle něj není veřejný.

Ozvala se i skepse. tcdent chtěl benchmark, který ukáže, že fine-tuned model poráží základ, a CubsFan1060 mu odpověděl, že přesně tato pasáž je „asi pět odstavců do článku". dangoodmanUT si všiml nepoměru mezi hlasy a komentáři a napsal, že ho to vede k dojmu, že příspěvek byl nějak podpořený. A christianbasile si neodpustil jednu větu: „to se mi líbí — ‚za méně než Porsche'."

Pro čtenáře z observability světa je to signál, že malé doménové modely přestávají být experiment a začínají být součástí produktu — a že otázka už nebude „jaký model", ale „kolik stojí provoz a co všechno kolem něj musíte postavit".

[Zpět na denní index](00-index.md)
