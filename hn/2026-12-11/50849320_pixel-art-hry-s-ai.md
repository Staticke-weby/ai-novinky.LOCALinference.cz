# 50849320
**Pixel-art hry s AI: návod, který sklidil kritiku za detaily**

Hacker News · kalasoo · 11. prosinec 2026, 07:19 · 241 bodů / 165 komentářů · [diskuse](https://news.ycombinator.com/item?id=50849320)

Blog Mopan.ai vydal návod, jak s AI agentem postavit pixel-art hru — od samotné grafiky přes sprity až po animace chůze a skoku. Na Hacker News text nasbíral 241 bodů a 165 komentářů, jenže reakce jsou převážně kritické: diskutující místo obdivu otevírají snímky po snímku a hledají, kde generovaná grafika přestala dodržovat pravidla žánru.

Návod pracuje s agentními „skills“ a doporučuje Aseprite jako nástroj na finální ruční úpravy. Podle uživatele redeemer_pl ale autorovi chybí praktické zkušenosti s vývojem her — mimo jiné popisuje parallax scrolling, pixel snapping a palette swapping, aniž by je pojmenoval, a plete si vrstvy enginu s hloubkou scény. Jiní naopak namítají, že definice parallaxy v článku je pro 2D grafiku standardní a že spousta mladších vývojářů ten termín stejně nezná.

Nejostřejší výhrady míří na ukázkové obrázky „po úpravě“. Uživatel xyzsparetimexyz píše, že i výsledná verze vypadá špatně: „koukněte na obrys meče. Přeskakuje mezi tloušťkou jednoho a dvou pixelů a vypadá to hrozně.“ Uživatel subpixelcowl doplňuje, že článek sice tvrdí třípixelové měřítko, ale na obrázku je vidět hned několik subpixelů — jeden „naprosto očividně na goblinově hlavě“.

Nejpodrobnější rozbor přidal uživatel vunderba. V hlavním demu Kitten Night se kočce v průběhu cyklu chůze fyzicky přehodí palcát z jedné tlapky do druhé, což je přitom ten nejčastější animační cyklus ve hře. Stejný problém je u skoku: v posledním snímku dopadu jsou tlapky úplně jinde než v klidové póze, na kterou animace navazuje, a vzniká „divný posun vzad“. Podle něj je klíčové hlídat, kolik se toho mezi jednotlivými snímky změní — u osmifázové chůze má být změna přibližně stejná a odlehlé hodnoty hráč uvidí jako glitch. Právě tady se hodí nástroj s onion skinningem, jako je Aseprite. Přes všechny výtky ale uzavírá, že článek je velmi dobře napsaný a cituje kvalitní zdroje.

Část vlákna řeší, proč to modelům vůbec nejde. Uživatel PacificSpecific se ptá, jestli by AI neměla ty základní zásady už znát; grumbel odpovídá, že jen v případě, kdy se grafika generuje kódem — samotné obrazové modely pixel artu nerozumí a nedrží se striktní mřížky ani palety. theshrike79 to shrnuje stejně: „AI je strašně špatná v umění, kde musí něco sedět na přesné mřížce,“ a připomíná, že to platí i pro ASCII art. gnoll_of_gozag dodává, že návody typu „jak udělat, aby vaše věc nevypadala jako slop“ mění jen ty nejzákladnější věci, takže výsledek má pořád stejné zpožděné tempo a zaoblené rohy, jen v jiném fontu a barvách.

Vlastní zkušenost s nástrojem z článku popsal PretzelPirate: Pixelcore zkoušel s GPT-6.2 Sol Medium a dostal animované sprite sheety bez časové stability, se všudypřítomným shimmerem a podivnými proporcemi. Lepší výsledky měl, když modelu dodal explicitní reference na perspektivu a nechal ho pochopit geometrii sprity. Sám se přitom letos učil pixel art dělat ručně, aby mohl base sprity v Aseprite doladit.

Kromě techniky se vede i spor o smysl celé věci. maybewhenthesun přiznává smutek a cituje Úžasňákovi: „Každý je výjimečný. Což je jiný způsob, jak říct, že nikdo není.“ the_af má výhrady k představě, že překážky je potřeba odstranit: „Nechte pixel art na pokoji.“ Proti tomu stojí samiv, který šest let psal vlastní engine a s AI má konečně čas dělat hry — jeho pixel-art projekt Summit Smash je na itch.io a podle něj je „docela dobrý“. sublinear to rámuje smířlivěji: AI je levná kytara v době, kdy pianino mělo doma jen zlomek lidí.

Z diskuse zbývá dojem, že agent zvládne nakreslit sprity, ale nepodrží je v jedné mřížce ani v jednom tempu — a že poslední průchod očima nad snímky zatím nikdo neodevzdá.
