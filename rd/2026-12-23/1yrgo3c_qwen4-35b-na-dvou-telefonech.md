# 1yrgo3c
**Qwen4 35B běží na dvou starých telefonech rychlostí 115 tokenů za sekundu**

r/LocalLLaMA · u/Ok-Breadfruit-3523 · 23. prosince 2026, 02:13 · 2415 bodů / 278 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yrgo3c/)

Dva OnePlus Open s 16 GB RAM, oba s rozbitými vnitřními displeji, se dají sehnat poměrně levně — a autor je místo vyhození zapojil jako výpočetní uzel. Každý telefon běží headless a nabízí zhruba 14 GB paměti s kontextem 250k, propojené jsou přes 2,5Gb Ethernet adaptéry a jeden z nich hostuje llama server; dohromady tak přes llama.cpp RPC rozjely model Qwen4 35B-A3B v kvantizaci Q4. Podle autora to dává asi 115 tokenů za sekundu při prefillu a 25 tokenů za sekundu při generování. Celkové náklady na oba telefony i s adaptéry spočítal na 340 dolarů a přiznal, že šlo hlavně o zábavný projekt bez reálného využití — do budoucna ale plánuje pouzdro s ventilátorem a chladiči.

Komunita z toho byla nadšená. Nejvíc hlasů dostal vtip u/el_argelino-basado, že autor není jen mimo síť, ale sítí samotnou („Bro isn't just off the grid, bro's the grid itself"). u/Zeioth napsal, že něco takového čekal, ale ne tak brzy, a u/how-can-i-dig-deeper dodal, že od teď si nikdo nesmí stěžovat na hardware. u/AGM_GM to shrnul slovy, že před pěti lety by byl Qwen4-35B-A3B technologie, za kterou by firmy platily velké peníze, a dnes běží na dvou skoro vyhozených mobilech.

Nejužitečnější příspěvek přišel od u/Razz3r_, který radí, jak trvalý výkon dramaticky zvednout téměř zdarma: vyndat kamerové moduly (pár šroubků a konektorů), vytáhnout všechny RF konektory a dát telefony do režimu letadlo, protože rádiové komponenty žerou energii a hřejí i v klidu. Dál doporučuje odkryté pouzdro nad SoC spojit teplovodivými pásky s obyčejnými CPU chladiči z e-odpadu, displeje odklopit i s ohnutými páskovými kabely stranou, vytisknout montážní desku a třetím 12V ventilátorem ofukovat odkryté desky a PMIC. „Bavte se s odškrcenými SoC, které teď můžou jet naplno."

Zkušenosti měl i u/royce102 — zkoušel to před měsíci na jiném modelu a narazil na to, že když telefony nejsou přesně stejné, rychlost celku určuje ten pomalejší; kombinace telefonů s notebookem a serverem ho prý nikdy nedostala dál než „na rychlost telefonu". u/brainExploded99 radí vyzkoušet optimalizace na míru hardwaru (zmiňuje neon nebo astru). Padly i dotazy, jak to funguje bez displeje — autorovi to u/Shot-Height-7194 přišlo neuvěřitelné —, jestli stačí ADB, nebo jestli je potřeba custom ROM s menší paměťovou stopou. u/Uncovered-Myth varuje, že při dřívějším pokusu začala baterie telefonu po čase nabobtnat.

Zbytek vlákna se nesl v humoru: u/banips napsal, že 25 tokenů za sekundu na dvou mobilech je šílené, když jeho počítač zní jako tryskové letadlo a dává polovinu, u/Mission-Addendum-193 tvrdí, že mu to běží na počítadle rychlostí 400 tokenů za sekundu, a u/johnoth poznamenává, že cena telefonního šrotu právě roste. u/Commercial_Music_931 vtipkuje, že takového člověka chce mít ve své osadě, až skončí svět.

Poškozené nebo displejů zbavené staré telefony tak přestávají být odpadem a začínají být lákavým zdrojem levného lokálního výpočtu.
