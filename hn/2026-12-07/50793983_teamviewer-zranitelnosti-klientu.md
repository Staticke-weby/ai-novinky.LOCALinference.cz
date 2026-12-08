# 50793983
**TeamViewer opravil řetěz kritických zranitelností ve klientech**

Hacker News · gaybees · 7. prosince 2026, 12:35 · 537 bodů / 146 komentářů · [diskuse](https://news.ycombinator.com/item?id=50793983)

TeamViewer vydal bulletin TV-2026-1017 popisující řetěz zranitelností v klientských aplikacích pro vzdálený přístup, který v součtu dosahuje skóre CVSS 10.0. Podle shrnutí v diskusi by útočník mohl přes síť spustit vlastní kód na napadeném zařízení. Firma tvrdí, že nemá žádné indicie o tom, že by zranitelnosti byly zneužity, a opravené verze jsou dostupné pro všechny podporované platformy.

Součástí bulletinu je i opatření na straně serveru: zařízení s postiženou verzí budou přijímat připojení jen od partnerů, kteří se k nim už dříve úspěšně připojili. Nová připojení budou možná až po aktualizaci. TeamViewer sám zdůrazňuje, že toto opatření nenahrazuje bezpečnostní update. Technické detaily firma zatím nezveřejnila, aby snížila riziko zneužití, a slíbila je doplnit později.

Právě formulace „nemáme indicie o zneužití" se stala terčem prvních vtipů. Uživatel InfiniteLoup připomněl firemní interní fór: „Nevidím v logách žádné známky neoprávněného přístupu. ...Taky jsou ty logy vymazané." Reassess_blind si zase dobíral slogan firmy — „aby to bylo fér, oni říkali »Vzdálený přístup pro všechny“". A embedding-shape upozornil, že na firemním webu stále visí chlubení, že BitSight řadí TeamViewer do nejlepšího jednoho procenta technologického oboru; ptá se, kolik asi stálo udržet tuhle pozici.

Věcnější linka se týká životního cyklu instalací. itopaloglu83 upozornil, že klienti TeamVieweru běží na spoustě legacy systémů bez přístupu k internetu nebo bez možnosti aktualizace, a licenční model podle něj uživatele v starých verzích držel tak dlouho, že „tohle CVE bude zneužíváno ještě roky". Ostif-derek ale vidí případ jinak: výsledek je podle něj projev řádné bezpečnostní práce, ne kompromitace, a z hlediska disclosury jde o dobrý výsledek — i když TeamViewer sám nepoužívá.

Řeč přišla i na to, proč kurz firmy nereagoval. pavlov čekal propad akcií, místo toho jsou na frankfurtské burze výš o 1,45 procenta, a uzavírá, že „všechny špatné zprávy už jsou v ceně, nebo evropské trhy prostě netuší — možná obojí". AndroTux dodal, že investoři historicky zranitelnosti ani soukromí neřešili, a charcircuit připomněl, že přechod na jiný software taky něco stojí.

Samostatné vlákno patří podvodům. Jeden z diskutujících si postěžoval, že tuhle „sračku" po lidech některé firmy chtějí, aby si nainstalovali na pohovor na remote pozici. mixdup byl nekompromisní: kdo po vás na pohovoru chce TeamViewer, snaží se vás podvést — stačí Teams, Zoom nebo Google Meet, žádný rozumný důvod pro vzdálenou kontrolu vašeho stroje neexistuje. mschuster91 doufal, že si na tom smlsne Scammer Payback, a whizzter zapochyboval, jestli právě tohle nebylo roky zneužíváno „těmi protipodvodovými hackery" — vždyť „žádné důkazy o zneužití" nejsou.

Zaznělo i praktické doporučení: používat webové verze. 202508042147 píše, že aplikace v prohlížeči doporučuje nejen u TeamVieweru, ale i u Meet či Teams, a pochválil se, že kvůli tomu odinstaloval i Discord. mooreds přidal, že sandbox prohlížeče je odzkoušený a robustní, a kobalsky používá stejný princip u VS Code — server v kontejneru, aby se omezil rozsah případného průšvihu.

Pro čtenáře z toho plyne jediné konkrétní poučení: kdo TeamViewer má nainstalovaný, měl by klienta aktualizovat hned, protože serverové omezení je jen dočasná berlička, ne náhrada opravy.
