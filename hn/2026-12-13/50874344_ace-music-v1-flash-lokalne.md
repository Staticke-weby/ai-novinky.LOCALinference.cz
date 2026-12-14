# 50874344
**Ace Music V1 Flash: open-weight model složí celou píseň lokálně**

Hacker News · rawsyn · 13. prosince 2026, 10:30 · 42 bodů / 65 komentářů · [diskuse](https://news.ycombinator.com/item?id=50874344)

ACE Music vydalo V1 Flash, edici svého hudebního modelu určenou speciálně pro lokální běh. Z jednoho
textového zadání a volitelných textů písně vygeneruje až deset minut 48kHz stereo zvuku ve třiceti
jazycích, nebo čistě instrumentální skladbu. Na RTX 5090 se první zvuk ozve po 4,4 sekundy, na M5 Max
po 10,7 sekundy a tříapůlminutová píseň je hotová za 55 sekund. Model zvládne Apple silicon, NVIDIA,
AMD, Vulkan i čisté CPU a vejde se do notebooku s 8 GB GPU paměti.

Základem je Qwen3.5 2B přestavěný na takzvaný looped transformer: z 24 vrstev se použije 32, prostřední
osmivrstvý blok prochází každý token dvakrát a sdílí přitom váhy s jednoprůchodovým i tříprůchodovým
režimem. Flash tak podle autorů získává hloubku většího modelu za paměť menšího. Na WildSongBench
dosahuje nejvyššího celkového indexu mezi open-weight modely (83,28) a nejlepšího SongBench skóre 6,582
před YuE2 s 6,494; v dodržení promptu podle hodnocení Qwen3-Omni vede s 4,791. Na stejném žebříčku
Artificial Analysis je první i samotné ACE Music v1. Váhy jsou na Hugging Face a ModelScope, k dispozici
je i demo Space a web s účtem.

Diskuse ale začala u vtipu. Uživatel Gigachad napsal jen „Endless slop“ a andai ho hned nabídl jako
odpověď do vedlejšího vlákna „What are you optimistic about?“ s dovětkem, že „slop bude pokračovat,
dokud se nezlepší morálka“. Pak se to zvrhlo v obvyklou přestřelku. docheinestages označil generování
bezmyšlenkovité hudby z textu za nejhorší možné použití technologie s nutně negativními účinky, pigpop
namítl, že hudba vždycky sloužila i k zábavě a parodii a že by nerad žil ve světě, kde je pořád jen
vážnou záležitostí. nasso_dev prohlásil, že „nikdo nechce poslouchat stopy na sto procent ze slopu“, a
7734128 oponoval počtem zhlédnutí na YouTube. Ren50001 přišel s tím, že většina hudby, kterou lidé
poslouchají, je stejně hip hop s oříznutým basem a trapovými beaty, a holoduke dodal, že hity top 40
posledních čtyřiceti let také nejsou mistrovská díla.

Druhá linka sporu byla ostřejší. drupe napsal, že se stydí za každého, kdo staví nejjednodušší cestu
k hudbě, jejímž cílem je minimalizovat lidský podíl. archerx kontroval, že na lidské účasti není nic
výjimečně posvátného a že on sám se stárnutím chce lidský podíl na svých projektech naopak omezovat.
Do toho zasáhl potsandpans citací pravidel HN o nešíření flamebaitů a ideologických bitev. benterris
tvrdí, že automatizace tvorby hudby nemá pro lidstvo žádný přínos, protože lidské hudby už je víc, než
kdokoli stihne poslechnout. sublinear to vidí obráceně: podle něj to zvedá laťku komerční produkci a
dává labelům důvod znovu riskovat. Proti argumentu „vždyť je hudby dost“ se postavil 0gs — kvalitní
hudby nebude nikdy dost, protože každý člověk by měl mít milionkrát víc skladeb, které miluje.

Nejzajímavější byla ale praktická část. lic28790 popsal reálné využití: při střihu krátkých videí
hledání stockové stopy správné délky a energie zabere víc času než samotný střih, a lokální generování
je výhodné právě proto, že si člověk může vyzkoušet deset variant. Zajímá ho ovšem, jak přesně model
dodrží délku a strukturu — píseň, která je o dvacet sekund delší a nemá čistý konec, se nedá použít ani
jako dočasná stopa. polotics si stěžoval, že se ACE snažil použít a výsledek je „nepochybně prázdný“,
protože váhy jsou trénované jen na celé písně, nikoli na použitelné podklady. DrSiemer potvrdil, že
z modelu dostal jen čtyřdobé beaty a že záchranou by bylo generování jednotlivých stop. ibrahim-sultan
to shrnul jako seznam chybějícího: přesné smyčky na takt, separace stop pro dynamické míchání a
konzistentní hlasitost napříč variantami. Gold na závěr: Rochus se ptal, jestli je něco k poslechnutí bez
instalace, a andai ho odkázal na acemusic.ai s tím, že na tvorbu je potřeba si udělat účet. dostick si
pak posteskl nad zmatkem v názvech — existuje už ACE Music, Ace Studio i jiné Ace Music, které se po
spuštění představí jako Ace-Step.

Autor příspěvku rawsyn do debaty vstoupil jednou větou: i nástroje pro snadnější tvorbu, které
skladatelům a textařům umožní rychle testovat nápady, mohou být užitečné. Zbytek vlákna se ale spíš
ptá, jestli se model naučí dělat stopy a smyčky — tam se podle diskutujících rozhodne, zda z technické
hračky bude nástroj.
