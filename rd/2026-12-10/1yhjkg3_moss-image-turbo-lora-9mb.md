# 1yhjkg3
**Turbo LoRA pro MOSS-Image zmenšil 1,2 GB na 9 MB**

r/StableDiffusion · u/BakaPotatoLord · 10. prosince 2026, 15:08 · 332 bodů / 48 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1yhjkg3/)

Uživatel BakaPotatoLord zkoušel, jestli se dají fp32 LoRA soubory výrazně zmenšit — bf16 by prý přineslo jen zhruba 600 MB. Při experimentech s rankem zjistil, že rank 1 u Turbo LoRA pro MOSS-Image nese dost informací na to, aby původní chování věrně napodobil. Výsledkem je soubor o velikosti 9 MB ve fp32, respektive 4,7 MB v bf16, místo původních 1,2 GB. K dispozici jsou verze pro 3, 4 a 8 kroků, které se nasazují místo originální Turbo LoRA se silou 1.0 a CFG 1.

Autor přiznává, že mini LoRA nejsou novinka — HaDeS už dřív vydal velmi malé verze trénované od nuly, takže ten svůj bere spíš jako zmenšeninu populárních Turbo LoRA. Kredity dává akhaliqovi (originály pro 3 a 4 kroky) a lodestonesovi (8 kroků). Později do repozitáře na Hugging Face přidal i rank 4, který originálu odpovídá lépe — má 37 MB ve fp32 a 19 MB v bf16. Soubory jsou ke stažení na Hugging Face i Civitai.

Nejvýše hodnocený komentář je od u/Dzugavili: „Je něco dost vtipného na tom, že skoro 99 % té LoRA nebylo vůbec potřeba a nic nedělalo." Dodává ale i druhou, méně veselou stránku věci — že původní model je jen pár tisíc neuronů tréninku od toho, aby byl opravdu rychlý. u/terrariyum navrhuje konkrétní test: přírodní vzory, jako štěrková cesta, cihlová zeď, praskliny ve barvě nebo ve zdi, dav lidí, cákance kapalin. Právě tam bývají plnorozměrné Turbo modely slabé, a pokud mini verze kvalitu ztratí, projeví se to podle něj především tam.

Zkušenosti se ale rozcházejí. u/Every-Walrus napsal, že je to „pravděpodobně nejlepší turbo, jaké pro tenhle model použil", a přiložil vlastní ukázku. u/stddealer oponuje, že jde o „stejnou" LoRA, ale výstupy jsou jasně odlišné — i když ne nutně horší. u/crombobular to vidí ostřeji: „Je tam dost velký rozdíl, nestojí to za to jen kvůli úspoře giga místa." u/TigleLive nedůvěřuje vlastnímu dojmu a ptá se, kde je háček.

Část vlákna řeší spíš princip než konkrétní soubor. u/No_Meet5568 připomíná, že u SD 1.4 se podařilo velikost dostat na úrovně v kilobajtech a že to nikdo neřeší. u/No-Sandwich1809 míní, že takové optimalizace mohou být pro komunitu cennější než další o kousek lepší model — méně místa, snazší sdílení, méně starostí. u/Dahvikiin si pak rýpl do lidí, kteří dělají LoRA přes gigabajt s odkazem na „kvalitu", a předpověděl jim kolaps. A u/hideo_kuze_ shrnul otázku tří bodů: disk, rychlost, nebo něco jiného?

Z celé diskuse zbývá praktický závěr: úspora místa je jasná, ale jestli se opravdu nezmění kvalita, ukážou až testy na složitých texturách.

