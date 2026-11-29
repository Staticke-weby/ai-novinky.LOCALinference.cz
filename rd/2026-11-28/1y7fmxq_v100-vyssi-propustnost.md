# 1y7fmxq
**V100 má díky modu vyšší propustnost než RTX 3090**

r/LocalLLaMA · u/Simple_Library_2700 · 28. listopadu 2026, 07:54 · 271 bodů / 85 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1y7fmxq/)

Nástroj FBR RAM Downloader odemyká za běhu takt HBM2 pamětí u Tesly V100. Z továrních 877,5 MHz zvedá hodiny na 1053 MHz, tedy o 20 %, ve volitelném režimu sprint dokonce na 1080 MHz. Propustnost se tak dostává přes hranici 1 TB/s, výše než jakou nabízí RTX 3090, a podle autora příspěvku tím padá smysl továrně přetaktované varianty V100S.

Odkazovaný popis na GitHubu vysvětluje, že k odemčení stačí jediný zápis násobiče HBM PLL do registru 0x98BC98 přes PCI BAR0, takže není potřeba flashování VBIOS, reload driveru ani restart. Změna je přitom jen dočasná, po rebootu se karty vrátí na tovární takty a při jakémkoliv selhání se všechny dotčené karty automaticky vrátí zpět. Autor doporučuje vypnout ECC, aby se předešlo retirementu stránek, když se narazí na špatný takt.

Největší ohlas má praktický test uživatele u/schrotthalde99. Ten repozitář místo binárky postavil ze zdrojáků, dvě V100-SXM2-32GB posunul z 877,5 na 1053 MHz a prohnal je prokládaným A/B testem. Syrová propustnost HBM stoupla ze 822 na 966 GB/s při čtení a ze 783 na 938 GB/s při kopírování, reálné dekódování modelu s kontextem kolem milionu tokenů pak z 93,7 na 99,8 tokenu za sekundu. Sám dodává, že nástroj nvidia-smi po odemčení dál lživě hlásil původních 877 MHz.

Zbytek vlákna balancuje mezi nadšením a opatrností. Uživatel u/LMTLS5 si pochvaluje načasování, protože mu před třemi dny dorazily čtyři V100, u/According_Study_162 zase řeší, jak by flashnul BIOS své CMP100-210 na V100, a u/ddominico vtipkuje, že teď karty ještě zdraží. Naproti tomu u/cheem_moment varuje, že po vyzkoušení přišel o 24 paměťových stránek, a u/tetsuzankou si utahuje, že jde doslova o repozitář „prostě si stáhni víc RAM“.

Nejvěcnější skepticismus přinesl u/dpskipper. Připomíná, že V100 byla při uvedení desetitisícová vlajková loď, takže Nvidia výkon na stole nenechala schválně, a ptá se, jestli V100S nepřinesla lepší výrobu čipů. Poukazuje na to, že samotní autoři přiznávají chyby na 1107 MHz a stabilitu až na 1053 MHz, a vypnutí ECC kvůli přetaktování označuje za problematické. Právě u podnikové karty je to podle něj riskování upečení HBM kvůli pár procentům navíc.
