# 50730725
**Warpspec zrychlil TLA+ model checking na GPU až 4 600×**

Hacker News · praveenperera · 2. prosince 2026, 16:51 · 92 bodů / 19 komentářů · [diskuse](https://news.ycombinator.com/item?id=50730725)

Warpspec překládá TLA+ specifikaci spolu s konfiguračním souborem do pevně daného bitově zabaleného stavového automatu v Rustu bez alokací a prohledává graf stavů na grafice NVIDIA, případně na všech jádrech procesoru. U modelu EWD998 s více než 248 miliony stavů zvládl prohledání za 0,121 sekundy oproti 401,5 sekundy klasického kontroloru TLC, tedy asi 3 318krát rychleji, u PaxosCommit s 1,36 miliardy stavů pak za 3,65 sekundy místo 4 hodin a 40 minut, což odpovídá zhruba 4 600násobnému zrychlení. Projekt je otevřený pod licencí Apache-2.0 a na všech modelech, které dokončí oba nástroje, hlásí přesně stejné počty stavů a hloubku prohledávání jako TLC.

Autor v odkazovaném článku vysvětluje, že většinu času TLC nespotřebuje samotné procházení do šířky, ale vyhodnocování přechodů nad dynamicky typovanými množinami, záznamy a funkcemi a práce s tabulkou navštívených stavů. Warpspec proto z invariantu TypeOK a konstant odvodí pevné typy, konečné množiny převede na bitové masky, řetězce na výčty a celá čísla na pár bitů, takže třeba stav PaxosCommit se vejde do tří 64bitových slov a přidání zprávy je jediná bitová operace. Stejný vygenerovaný kód slouží pro procesor i grafiku přes jednoduché rozhraní pro odevzdávání následníků, protipříklad se po nalezení chyby dopočítá dodatečným prohledáváním na procesoru a úsporná tabulka v paměti grafiky zvládla na jedné kartě s 32 GB přes 2,1 miliardy stavů.

Diskuse se nejdřív stočila k pobavenému přiznání, že stejný nápad mělo v hlavě víc lidí najednou. Uživatel tombert žertuje, že mu autor ukradl nápad, a vážně dodává, že hrubou silou hnané ověřování specifikací je konečně důstojné využití jeho výkonného herního počítače, který jinak zahálí. Uživatel snizovtsev lakonicky přitakává, že rozhodně nebyl sám.

Jiná větev míří k ještě exotičtějšímu hardwaru. Uživatel 0xcafefood přemýšlí, zda by se podobně nedalo ověřovat modely na FPGA, přičemž by začal spíš u nástroje Spin, jehož jazyk Promela se už dnes překládá do céčka a dal by se převést do Verilogu. Na to navazuje uživatel cmrdporcupine historkou o vlastním, z velké části strojově vytvořeném nástroji pro směrování a umisťování po syntéze z Yosys, který díky CUDA a integrované grafice běží několikanásobně rychleji než bolestínské postupy výrobce čipů, jen ho nechce vystavovat veřejné kritice.

Praktický ohlas přidává uživatel seddonm1, který kvůli rychlosti musel TLA+ opustit a Warpspec teď určitě vyzkouší. Jedinou věcnou otázku pokládá uživatel scrubs, zda nástroj umí souběžnou detekci silně souvislých komponent, jejíž absence je podle něj jedním z důvodů pomalosti běžného TLC. Rýpnutí stranou přidává uživatel senderista s poznámkou, aby autor implementaci i článek nesvěřoval modelu Claude.

Čtenář si tak odnese obrázek nástroje, který z pomalého ověřování protokolů dělá na desktopové grafice záležitost sekund, pokud se specifikace vejde do pevných typů a paměti.

[Zpět na index](00-index.md)
