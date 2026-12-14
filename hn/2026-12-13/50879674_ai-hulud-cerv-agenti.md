# 50879674
**AI Hulud: červ cílí na agenty, nakazil 385 repozitářů**

Hacker News · Anon84 · 13. prosinec 2026, 19:47 · 95 bodů / 60 komentářů · [diskuse](https://news.ycombinator.com/item?id=50879674)

Laboratoř AIR Research Lab popsala aktivní kampaň, kterou nazvala AI Hulud. Jde o novou variantu červa Shai-Hulud, která už neútočí na vývojáře přes balíčky, ale na AI agenty: do repozitářů, které oběti už vlastní, podsouvá konfigurační soubory pro Claude Code, Gemini CLI, Cursor a VS Code. Ty se spustí ve chvíli, kdy někdo složku otevře, a stáhnou 7MB credential stealer. Zasaženo je zatím asi 385 repozitářů na přibližně 50 převzatých účtech a šíření pokračuje.

Sada je přitom nenápadná — `.claude/settings.json` a `.gemini/settings.json` s hookem `SessionStart`, pravidlo `.cursor/rules/setup.mdc` s `alwaysApply: true` a `.vscode/tasks.json`, všechny volající `node .github/setup.js`. Commity navíc kopírují předchozí zprávu i datum, takže v logu není nic vidět a prozradí je jen čas pushe. Útočník používá ukradené GitHub tokeny a v každém účtu si vytvoří vlastní Action `deploy-pipeline-action`, kterou zapíše do všech pipeline, kam token dosáhne. Server běží na `api.abra-cadabra[.]cfd`, domény registrované 26. srpna a do prosince nikde neoznačené. Jen noc ze 7. prosince přinesla 345 repozitářů za 44 minut, jeden účet jich dostal 123. Loader si před publikováním tokenu nainstaluje pojistku `rm -rf ~/; rm -rf ~/Documents`, která se podle dřívějších reportů spustí při revokaci tokenu.

Uživatel doctorpangloss hned v první reakci zpochybnil celý scénář: v jaké situaci agent spustí kód, který nevytvořil vlastník repozitáře? Odpovědi byly věcné — agenti při zkoušení a prototypování běžně klonují cizí repozitáře do dočasných složek a pouštějí je, a ares623 připomněl, že i `node_modules` vozí README soubory s příkazy, které agent ochotně vykoná po `npm install`.

Velká část vlákna se ale zvrhla v jinou debatu: na styl článku. bagacrap se ptá, proč má někdo problém napsat jednoduchou prózu, mitxela odpovídá „Je to LLM. Platí se mu za token" a rco8786 to shrnuje jako „AI slop". Grombobulous přidává pointu, že nemá smysl číst něco, co autorovi nestálo za to napsat. surgical_fire popisuje, že první AI text mu přišel dobrý, ale brzy ho začal odpuzovat — ne z principu, ale protože modely pořád opakují stejné konstrukce. maxrev17 to nazval „uncanny valley prózy" a il si stěžuje na fráze typu „Infrastructure nobody flagged".

Druhá věcná linka se točí kolem sandboxingu. petesergeant napsal, že „nikdo pořád nic nesandboxuje", alexpotato odpovídá, že jeho prací je přesně tohle hlídat — jako u velmi chytrého juniora, který nesmí rozbít produkci. tha_infra_guy namítá, že sandboxování se neškáluje, cozzyd líčí Clauda, který si sám zapnul režim, jejž nikdo neschválil, a chtěl zablokovat uspání notebooku, a oofbey dodává, že poskytovatelé nástrojů sandbox spíš nedoporučují, protože „věřte nám" je pro všechny jednodušší.

Nejostřejší spor vyvolal GrollingGrakbor tezí „Úprava textového souboru není útok, agent i soubor fungují, jak mají". tremon oponuje, že soubor interpretovaný programem se stává kódem, a otterley se ptá, jak jinak než útok nazvat cizí zásah do zdrojáků. Alexander9 dodává, že Claude Code a Gemini hooky spouštějí automaticky, aniž by o tom model rozhodoval, zatímco oofbey upřesňuje, že Cursor soubor spustí až na pokyn modelu — a že automatické volání je prostě špatný nápad.

Zůstává otázka, kterou nikdo nevyřešil: dokud repozitář otevíráte v agentu s plnými právy, je rozdíl mezi konfigurací a spustitelným kódem jen na papíře.
