# 1yi0oao
**Claude Duet dostal telefonní linku a vyřídil uživateli účet za 93 dolarů**

r/ClaudeAI · u/Likeminas · 11. prosince 2026, 03:44 · 334 bodů / 48 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yi0oao/)

Claude Duet sám volat neumí, ale přes konektor se dá napojit na ElevenLabs — a odtud už vede cesta k telefonnímu číslu u Twilia. Uživatel u/Likeminas tak postavil dva hlasové agenty: první vytáčí čísla místo něj, druhý naopak hovory přijímá. U prvního funguje rozdělení práce jednoduše: uživatel dá Claudovi kontext, ten připraví brief pro hlasového agenta, agent zavolá a Claude si pak stáhne přepis a shrne, co se vyřídilo. Na takový hovor došlo i v praxi — firma mu poslala účet, agent situaci vyřešil a uživateli to podle jeho slov ušetřilo zhruba 93 dolarů.

Druhá linka slouží jako filtr. Číslo může dávat místům, která ho mohou spamovat, a každý hovor nejdřív projde agentem, který zjistí, kdo volá a proč. Skutečné hovory se přesměrují na mobil, zbytek skončí jako zpráva. Claude navíc několikrát denně kontroluje výpis hovorů a shrnuje, co nového přišlo. Provoz je levný: Twilio vyjde na pár dolarů měsíčně a tarif ElevenLabs Starter za 6 dolarů pokryje jeho volání. Proti hotovému řešení, jaké nabízí Muse AI, vyzdvihuje možnost nastavit jméno agenta, hlas, tempo i způsob mluvy — po pár úpravách voice modelu a expresivity už prý nezněl roboticky.

Nejvíc hlasů v diskusi ale nezískal obdiv, nýbrž historka ze strany příjemců. u/pixlatedpuffin líčí, jak v čekárně u doktora slyšel recepční po hovoru vydechnout „Panebože“ — a pak si stěžovat, že jí teď kvůli domlouvání termínů volá AI. Pointa: „Představte si, že by na druhém konci vašeho AI hovoru bylo taky AI. Vsadím se, že byste těch 93 dolarů nezískali zpátky.“ u/lazy-but-talented to shrnul ještě stručněji: „Ten, kdo to zvedne, vás nenávidí.“

Věcné pochybnosti přišly od u/pieterpist: co agent dělá s hlasovou schránkou, když po něm někdo chce číslo na zpětné volání, a jak spolehlivý je přepis u čísel a dat — přesně u účtu by se chyba nevyplatila. u/eagle101 se ptal, jestli protistrana pozná, že mluví s robotem, a u/BabaYagaZ06 připomněl, že billing linky obvykle odmítají řešit účet s někým jiným než s majitelem. u/Ok-League-1106 sází na to, že zrovna volající agenti budou mezi prvními, které dolehne regulace nebo zákaz.

Proti nadšení se postavil u/Titans_Eventually: koncept je fajn, ale průměrný člověk nemá tolik „dramatu“ v životě, aby si to stavěl. Za čtyřicet let prý nikdy nevolal na linku záručních reklamací a účty i refundace se dnes řeší online; sto dolarů ročně za něco, co běžný člověk potřebuje párkrát do roka, mu přijde přehnané. Pro firmu ano, pro „80–90 % populace“ ne. Praktický protipříklad ale přinesl u/WhistleWhistler: vyzkoušel to na své mobilní operátorovi, zadal číslo účtu a požádal, ať ho agent přepojí, až se dovolá — o patnáct minut později mu zazvonil telefon se skutečným člověkem na lince, s pěti minutami konfigurace.

Z diskuse zůstává hlavně otázka, kdo tu úsporu vlastně platí: uživatel ušetří 93 dolarů, ale recepční na druhé straně má o hovor navíc.

[Zpět na index](00-index.md)
