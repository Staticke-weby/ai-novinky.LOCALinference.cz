# 50766754
**AI nástroje v prohlížeči přes WebGPU. Soubory neopustí zařízení**

Hacker News · MykhailoSailor · 4. prosince 2026, 21:58 · 29 bodů / 10 komentářů · [diskuse](https://news.ycombinator.com/item?id=50766754)

Autor, který pracuje na obchodní lodi, představil OfflaneAI: sbírku padesáti bezplatných nástrojů pro fotky, video, audio a PDF, které běží celé v prohlížeči. Nápad vznikl kvůli pomalému internetu na palubě — nástroje proto nepotřebují drahé servery, soubory se nikam nenahrávají a modely se stáhnou jednou, pak fungují offline. Web zvládne jakýkoli operační systém i telefony, i když na mobilu nefungují úplně všechny nástroje.

Z padesáti nástrojů jich osmnáct používá neuronovou síť a nese odznak AI, zbytek jsou běžné konvertory, editory a rekordéry bez modelu. Výpočet jde přes WebGPU na grafickém čipu, a kde ho prohlížeč nenabízí, přepne se na WebAssembly na procesoru — výsledek je stejný nebo blízký, jen se čeká déle. Modely mají od zhruba 25 MB (vyřezávání portrétu) po přibližně 650 MB (jazykový model pro textové nástroje); prohlížeč je drží v cache, takže další spuštění už nestahuje. Mezi použitými knihovnami jsou Whisper pro přepis řeči, ISNet a MODNet pro vyřezávání, Real-ESRGAN pro zvětšování a Qwen pro psaní.

Diskuse se rychle stočila k tomu, nakolik je „bez nahrávání" vlastně novinka. Uživatel coolelectronics napsal, že málem pokládal příspěvek za satiru, protože „polovinu věcí na Show HN lze popsat jako AI nástroje, které běží v prohlížeči přes WebGPU bez nahrávání". Ještě ostřejší byl ethanj8011, podle kterého je formulace „with no uploads" ukázkový klišé obrat.

Praktičtější námitky měl adrianwaj. Zkoušel stránku uložit a otevřít lokálně, ale nenačetla se správně, a ptal se, jak je vlastně stránka na moři servírovaná, když ji nejde snadno rozjet ze souboru. Zároveň ocenil, že nabídka zahrnuje i zpracování na procesoru, a upozornil, že web má mnoho navázaných URL. Jeho vlastní stránka prý naopak funguje stejně vzdáleně i z lokálního souboru, jen se ze zachované kopie odstraní sledovací JavaScript.

Nejvíc prostoru dostal nápad jareklupinskiho: koupit malou krabičku v Micro Center nebo Best Buy, doma ji zapojit, naskenovat QR kód a na telefonu se objeví tohle rozhraní — jen s tím rozdílem, že výpočet běží na krabičce ve skříni a jde ho sdílet s rodinou. „Něco jako AI NAS," shrnul to. adrianwaj mu přitakal a přidal variantu s Linuxovým handheldem přednabitým těmito nástroji, který by se dal připojit k notebooku nebo telefonu.

Zazněly i drobné návrhy a jedna obecnější otázka. tonymet doporučil přidat PDF nástroje jako převod do formuláře, odemykání a extrakci stránek — prý by z toho byl „zlatý důl". amelius se naopak ptal, proč si nejnovější AI software nemůže nainstalovat přes `apt-get` a proč distribuce AI balíčky nemají rády. A imclaren autora povzbudil: „Jsi na sto procent hacker. Dobrá práce."
