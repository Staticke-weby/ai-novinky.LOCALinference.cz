# 50785564
**Opsh: terminálový AI asistent pro Linux servery přes SSH**

Hacker News · 6bR35 · 6. prosinec 2026, 18:20 · 29 bodů / 16 komentářů · [diskuse](https://news.ycombinator.com/item?id=50785564)

Opsh je open-source (MIT) terminálové rozhraní pro správu Linux serverů přes SSH, které má ve smyčce velký jazykový model. Vznikl v práci, kde ho autoři používají na správu Proxmox VM a kontejnerů, a teprve poslední tři týdny ho čistili a psali k němu dokumentaci, aby se dal použít i mimo jejich interní prostředí. Instaluje se jako jeden samostatný binární soubor — přes `curl` skript nebo npm — a Node.js k běhu nepotřebuje.

Nástroj zvládne spustit příkazy na jednom hostu i na mnoha najednou, s výstupem a timeoutem pro každý host zvlášť. Má dva režimy: Plan a Build, a opakované postupy lze ukládat jako runbooky. Klíčová je bezpečnostní vrstva: opsh každý příkaz nejdřív klasifikuje. Read-only příkazy pustí sám, ale jen když dokáže prokázat, že nic nemění. Modifikující příkazy se vždy nejdřív zeptají, destruktivní v Plan režimu zablokuje úplně. Funguje s Anthropic, OpenAI, Gemini i s OpenAI-kompatibilními a lokálními endpointy, provider se vybírá příkazem `/models`.

Nejvýše položená námitka v diskusi přišla od uživatele halsafar: nebylo by levnější nechat AI jednorázově vygenerovat Ansible playbooky? Místo spalování tokenů při každém použití by se spálily dopředu a vznikly by opakovaně použitelné věci, které AI ve smyčce nepotřebují. Autor oponuje tím, že řádek v `AGENTS.md` je jen doporučení pro model, kdežto opsh vynucuje seznam hostů přímo v enginu a před změnami se ptá — model tedy nemůže rozhodnout, že instrukci ignoruje.

Stejnou linku drží i zackify, kterého nezajímá, co opsh přináší oproti claude, codex, pi nebo agy s malým `AGENTS.md`, kde stojí „když řeknu udělat něco na X, použij ssh test@machine a udělej to tam“, v kombinaci s nástroji jako herdr, paseo nebo t3.

Diskuse se ale brzy stočila jinam. altern8 se zeptal, jestli je jediný, kdo má únavu z AI, a otabdeveloper4 přitakal, že naprostá většina světa na tom je stejně. Praktický dotaz leetee2670, jestli se opsh snadno nastavuje, zůstal v diskusi bez odpovědi — k instalaci je v článku jen pokyn spustit `opsh` a vybrat providera, kroků je tedy minimum, ale zkušenost s prvním během nikdo nepopsal.

Pro čtenáře z toho plyne jednoduché rozdělení: kdo chce AI řídit servery interaktivně a s vynucenými zábranami, dostane hotový nástroj; kdo chce opakovatelnou infrastrukturu, možná si stejně radši nechá playbooky vygenerovat jednou a pak je verzuje.
