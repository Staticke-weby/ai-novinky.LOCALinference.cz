# 50733552
**Amber Eye: AI se naučila Slay the Spire a vyhrává 90 z 100 běhů**

Hacker News · gcmeplz · 2. prosince 2026, 19:38 · 207 bodů / 95 komentářů · [diskuse](https://news.ycombinator.com/item?id=50733552)

Engine Amber Eye zvládá v karetní hře Slay the Spire běhy za postavu Ironclad na nejvyšší obtížnosti A20H. Ve vzorku sto partií odehraných přímo v reálné hře jich vyhrál devadesát, včetně jedné šňůry devatenácti vítězství za sebou.

Autor ho trénoval zhruba měsíc na běžném stolním počítači metodou ve stylu AlphaZero, kdy neuronová síť začíná téměř bez znalosti pravidel a učí se jen z vlastních partií a jejich výsledků. Za tu dobu stihla odehrát asi 13,8 milionu her a na tah měla v testu rozpočet 262 tisíc prohledaných pozic, tedy zhruba půl až hodinu přemýšlení na partii. Svůj herní styl autor popisuje jako nepodobný žádnému lidskému hráči, kterého sledoval, a věří, že jeho nápady stojí za další studium.

Nejživější debata se točí kolem rozporu mezi taktikou a strategií. Uživatel bradleybuda po zhlédnutí videí píše, že taktické hraní takzvaného mikra je příšerné a na úrovni úplného začátečníka, zatímco volby karet, relikvií a eventů jsou naopak překvapivě opatrné na životy. Z toho vyvozuje, že si engine schválně drží životní rezervu, aby překryl vlastní chyby v soubojích. Routine8502 na to odpovídá, že kdyby se tohle špatné mikro opravilo, engine by mohl vyhrávat skoro všechno kromě prokazatelně nevyhratelných seedů.

S tím ale nesouhlasí všichni. GrollingGrakbor tvrdí, že mikro jen vypadá divně, protože se nehraje jako člověk: v odměňovací funkci není nic, co by nutilo šetřit tahy, takže když engine zbytečně ukončí kolo místo dorážky, často prostě vyhraje příští kolo bez ztráty. ACCount39 k tomu přidává vysvětlení z tréninku, že učení z výsledku partie přirozeně zvýhodňuje makro, protože výrazně lepší balíček vyhraje i se špatným mikrem, zatímco výrazně horší balíček prohraje i s výborným mikrem. Podobně to vidí yfontana, kterého překvapilo, jak silné makro dokáže slabé mikro přebít a že to celé stačil natrénovat jeden grafický procesor.

Zvláštní pozornost dostaly žebříčky karet, které engine odvodil z odhadované pravděpodobnosti výhry. Uživatel b450 rozebírá, proč model hodnotí Searing Blow jako nejhorší kartu: karta potřebuje čtyři vylepšení, aby překonala běžné alternativy, a cesta k ní je úzký prudký vrcholek, na který se neuronová síť přes gradient těžko dostane. Místo toho engine tlačí spolehlivou vyčerpávací strategii Ironclada, která sílí víceméně lineárně s každou investicí. Eterm se zase diví, jak nízko skončily Armaments a War Paint, tedy že engine podle něj málo cení vylepšování karet. Do toho zapadá i vysvětlení ideálního Spire: engine prý nevidí seed ani stav generátoru náhodných čísel a učí se verzi, kde padají výsledky skutečně náhodně, aby se nenaučil zneužívat korelovanou náhodnost původní hry.

Řeč se stočila i k budoucnosti. Několik diskutujících by chtělo stejnou analýzu pro Slay the Spire 2 a cygn rovnou odkazuje na vlastního bota Spire Mentor, který má na obtížnosti A10 přes 83 procent výher a umí hrát i v kooperaci. Z Amber Eye tak zůstává hlavně ponaučení, že i s mizernou taktikou v jednotlivých kolech může skvělá stavba balíčku dovést ke světové špičce.

[Zpět na index](00-index.md)
