# 1yhjd1s
**ChatGPT si řekl o přístup k 1Password. Komunita má jasno**

r/ChatGPT · u/UnlicensedMarmot · 10. prosince 2026, 14:59 · 674 bodů / 79 komentářů · [diskuse](https://www.reddit.com/r/ChatGPT/comments/1yhjd1s/)

ChatGPT na macOS požádal o propojení s 1Password. Autor příspěvku, který na screenshot žádosti upozornil, modelu běžně svěřuje ledacos — má zapojenou i zdravotní funkci — ale hesla dát nechce. „Sdílím s ním hodně, ale přístup ke svým heslům mu nedám,“ napsal k obrázku.

Do diskuse pak vstoupil člověk, který se představil jako zaměstnanec 1Password a spoluautor této funkce. Podle něj je celá věc opt-in: bez propojení se nic neděje a formulace „přístup k 1Password“ zní hůř, než jak to funguje. ChatGPT prý nemůže trezor otevřít, procházet ho ani v něm hledat a nikdy nedostane seznam toho, co v něm je. Když agent narazí na přihlašovací stránku, pošle 1Password žádost o login pro danou stránku — ta se objeví v aplikaci 1Password, mimo ChatGPT, kde uživatel vidí, kdo se ptá a na jaký web, vybere přihlášení nebo ho odmítne a potvrdí Face ID, Touch ID nebo heslem. Teprve pak rozšíření 1Password vyplní přihlášení do stránky. Text hesla se k modelu nedostane, takže nemůže skončit v přepisu chatu, schválení platí jen pro vybrané přihlášení, vyprší a odpojení všechno zruší. Sám ale dodal, že by byl vybíravý v tom, kterým stránkám přístup schválí — jakmile je agent přihlášený, jedná uvnitř toho účtu.

Nejvýše hodnocený komentář je přesto rezolutní. u/bicho6 píše, že je na AI „neskutečně bullish“ a smířil se s tím, že soukromí je daň za výhody, které přináší: „Ale dát AI přístup ke svému správci hesel? Jo, to teda ne. I já mám své hranice.“ Obdobně to vidí u/LabAbject342 — když úkol potřebuje přihlášení, vloží údaje ručně nebo použije přihlášení aplikace, nikdy přes chat. Správce hesel je podle něj přesně to místo, kam by AI sahat neměla.

Část vlákna argumentuje, že stačí zřídit si samostatný trezor. u/Sorry_Risk_5230 připomíná, že smyslem funkce je přihlašovat se někam bez předávání přihlašovacích údajů: „Udělej si 1Password účet a ulož tam jen těch pár účtů, ke kterým ChatGPT má přístup. Nemusíš mu dávat heslo ke všemu, ty blbče.“ u/Thirtysixx to tak už dělá — 1Password přes CLI používá pro agenty na API klíče a tajemství v izolovaném trezoru odděleném od osobních věcí.

Mnozí ale vidí posouvání hranic obecněji. u/XpaxX shrnul obavy do fiktivní scény: „Potřeboval jsem tisíc dolarů na nápad, tak jsem si je vzal z tvého účtu. Mimochodem, ten nápad nevyšel a dlužíš tisíc dolarů.“ u/Responsible-Bread996 se ptá, jestli nedávno nevyšla zpráva o výzkumnících, kteří dali AI přístup ke klíčům a do měsíce jim unikl a aktivovaly se všechny honeypoty — a uzavírá to radou, nedávat AI nic, co by člověk nechtěl mít na veřejném blogu. A u/smdb1208 se podivuje nad tím, že autor svěřuje modelu zdravotní data, zatímco sám běží AI lokálně a všechny dotazy vede přes tunel PIA.

Někdejší optimismus ale naráží i na praktické výhody. u/jfarre20 popisuje, že pomáhá zcela nevidomé ženě ovládat Mac přes AI, a Claude jí odmítá pomoct s přihlašováním do stránek nebo s 1Password — což ji podle něj přivádí k šílenství.

Z diskuse plyne, že u hesel se důvěra v AI láme i lidem, kteří jinak novým nástrojům fandí — a že čím snazší je integrace, tím víc záleží na tom, kdo a za jakých podmínek přístup schvaluje.
