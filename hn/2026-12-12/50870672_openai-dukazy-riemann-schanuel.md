# 50870672
**OpenAI předložil důkazy Riemannovy, Schanuelovy i abc hypotézy. Lean je ověřil**

Hacker News · pelican0 · 12. prosince 2026, 23:48 · 265 bodů / 144 komentářů · [diskuse](https://news.ycombinator.com/item?id=50870672)

Na stránce Andrewa Sutherlanda na math.mit.edu visí ověření hned několika tvrzení z rodiny rozšířené Riemannovy hypotézy: ERH pro Dedekindovy zeta funkce, klasické Riemannovy hypotézy, GRH pro primitivní Dirichletovy charaktery a také pro Heckeovy a Artinovy L-funkce. Důkaz z repozitáře openai/math v commitu 0a7d702 má 1 081 modulů a 199 784 řádků Leanu nad Mathlib a nic dalšího. Ve stejném adresáři vznikl i důkaz abc hypotézy s dalšími 927 moduly, takže se přehrávalo 2 008 modulů dohromady.

Ověřování proběhlo na 192jádrovém stroji AWS (AMD EPYC 9R45), každý krok spouštějící kód z důkazu běžel v sandboxu bez sítě. Sestavení trvalo 210 sekund, všech 2 008 modulů prošlo kernelovým přehráním leanchecker i lean4lean, všechny ověřované věty závisí jen na propext, Classical.choice a Quot.sound. Autoři kontrol sami upozorňují, že ověřená jsou tvrzení z challenge souborů OpenAI — zda opravdu říkají to, co tvrdí papers, je podle nich samostatná otázka, kterou tyto kontroly neřeší.

Zakladatel vlákna pelican0 k tomu přidává kontext: práce vyšla tentýž den a ERH zahrnuje klasickou RH i zobecněnou GRH, přičemž důkaz je jiný než ten, který v listopadu publikoval Alpoge. Hned druhý komentář ale uhne jinam — bemtevi si dobírá, že stránka patří člověku, který se sám označuje za „AI safety researcher“, a přesto „nenápadně hrabe všechny AI výsledky, jak nejrychleji to jde“, a podporuje tak velkou firmu „s pochybnou etikou“. jwolfe se ptá, proč by přesné popisování práce AI firem mělo být proti bezpečnosti AI, a nedostává uspokojivou odpověď.

Ozve se i nedůvěra: puffybuf napsal, že „neplatné důkazy mohou projít všemi kontrolami“, načež hveksr oponuje, že pokud důkaz prošel všemi kontrolami, je podle definice platný — snad kromě chyby v zadání úlohy nebo v kompilátoru Leanu, což jsou obě nepravděpodobné možnosti. Větší část vlákna se ale místo matematiky věnuje tomu, co z toho bude mít běžný člověk. thierrydamiba se ptá, jaký je čistý dopad na život průměrného člověka; the-real-cha0s odpovídá ve stylu „dřív jsme říkali, ať si to vygooglíš“ a žádá tři vlastní nápady. BigTTYGothGF to utne jedinou větou: „Žádný.“ FiReaNG3L naopak míní, že objevy samotné mohou být lhostejné, ale schopnost těchto systémů dokazovat věci v takovém rozsahu dopad mít bude — a dost rychle.

kingstnap tenhle spor rozvádí nejsrozumitelněji: i převratný výzkum potřebuje čas, než se projeví, a pro matematiku je ten horizont velmi dlouhý — „poznání komplexních čísel bylo pro středověkého rolníka naprosto nezajímavé, dnes si bez nich život nepředstavíme“. Jiná linka diskuse se točí kolem důvěryhodnosti modelů obecně: vatsachak chce konečně vidět, jak LLM dostane repozitář a udržuje ho celý rok. digitaltrees namítá, že to je jako onboardovat nového kolegu — stačí mu dát ticketing, pravidelný cyklus a práva commitovat, mergovat a nasazovat. GolfPopper to shrnuje poťouchle: „Pšššt. LLM císař je ekonomicky nosný. Nemůžeš jen tak chodit kolem a říkat, že na sobě nemá šaty.“

Zůstává zvláštní směs: technicky vzato jde o nejsilnější veřejně ověřený výsledek svého druhu, ale diskuse se skoro celá vede o tom, komu to slouží a kdy to někdo mimo obor pozná.

---

[Zpět na index dne](00-index.md)
