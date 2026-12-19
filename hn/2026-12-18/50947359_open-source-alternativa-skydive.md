# 50947359
**Open-source alternativa k OpenAI Skydive v Go o velikosti 30 MB**

Hacker News · bigwhite · 18. prosince 2026, 06:30 · 280 bodů / 122 komentářů · [diskuse](https://news.ycombinator.com/item?id=50947359)

Projekt Dive Makeup v0.5.1 se na GitHubu hlásí jako open-source, cross-platformní alternativa k OpenAI Skydive — tedy nástroj, který živě anotuje obrazovku, provází uživatele hlasem a dokáže za něj ovládat počítač. Je napsaný čistě v Go nad vlastním grafickým nástrojem MyGo Native GPU, běží na macOS 14+, Windows 10/11 a Linuxu (Wayland i X11) a licencuje se pod Apache-2.0. Autorům se daří držet paměťovou stopu kolem 30 MB RSS bez Electronu nebo WebView.

Zatímco Skydive je uzamčený do ChatGPT Pro, Dive Makeup nabízí BYOK Model Studio se čtvrtými vrstvami routingu (realtime, rozhodování, vizuální ukotvení, plánování) a možnost používat lokální model bez sítě. Výchozí režim M1 je read-only, tedy bez jakýchkoli oprávnění k zápisu do OS, a zapisování vyžaduje explicitní opt-in přes izolované schvalovací okno. Pro agenty je k dispozici MCP 2.0, chybí zatím jen podpisy Windows balíčků čekající na SignPath Foundation.

První výměna se točí kolem konkurence: uživatel jetbalsa doporučuje OpenSky, jehož odkazy se ale podle TomasEkeliho ukázaly jako nejméně šest různých projektů se stejným jménem — a upozorňuje, že pokud některý zabere, OpenAI pravděpodobně neubere o žalobu na ochrannou známku. Jiný ukazuje, že OpenSky na Intel Macích vůbec nejede, takže platformní pokrytí Dive Makeup je vítané.

Hlavní námitkou je rychlost. Na otázku „jak rychlé tyhle alternativy jsou?" odpovídá reassess_blind, že moc ne: klony buď volají vzdálená realtime API, nebo vezmou jeden screenshot po druhém, místo aby jako Skydive zpracovávaly nepřetržitý proud videa. Dodává, že je jen otázkou času, než se objeví dobrý lokální streaming model, a odkazuje na projekt swooplet. Podobně to vidí aussieguy1234: jádro Skydive spočívá v tom, že model obrazovku nahrává neustále, takže otevřené reimplementace budou bez srovnatelného modelu vždycky pomalejší.

Druhou linkou je soukromí. uživatel monksy se diví, proč chce někdo svěřovat celý počítač AI a ještě ho vystavovat poskytovateli inference, a připomíná vzpouru proti Windows Rewind. NitpickLawyer to zpřesňuje: Rewind lidem vadil proto, že data posílal Microsoftu (nebo se aspoň nevěřilo, že neposílá). fpauser je rovný: „nikdy bych neposílal svou obrazovku Googlu. Kdo tohle používá, vždyť je to noční můra pro soukromí?", na což baq odpovídá rezignovaně: „na každého jako ty je deset lidí."

Nakonec vyvstala otázka, k čemu to vlastně je. maxrev17 nechápe, proč by měl „mluvit pomalu na počítač", když ho ovládá klávesnicí, ačkoli uznává, že jako nástroj přístupnosti je to fantastické. _ink_ nabízí jiný pohled: mladší generace k myši a klávesnici přicházejí, až když nastoupí do kanceláře, a tohle by mohla být budoucnost práce. Zaznělo i nedočkavé srovnání LinXitoW: než aby AI každý snímek znovu hledala tlačítko, bylo by mnohem efektivnější, kdyby aplikace měly MCP a přístupnostní rozhraní.

Závěr patří pochvale pro MyGo: uživatel dofm vtipkuje, že grafický toolkit „tiše dělá to, o čem lidi říkali, že Go nikdy nebude dobré". Pro čtenáře z toho plyne hlavně tohle: otevřenou alternativu k Skydive už si můžete stáhnout, ale masivní streamování videa a s ním spojené náklady se zatím nahrazují spíš obrazovkou po obrazovce.
