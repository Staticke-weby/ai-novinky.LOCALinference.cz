# 50752625
**ArtexPot: honeypoty, které hacknou útočícího AI agenta**

Hacker News · _____k · 3. prosince 2026, 22:20 · 60 bodů / 18 komentářů · [diskuse](https://news.ycombinator.com/item?id=50752625)

NebuSec zveřejnil projekt ArtexPot: sedm falešných cílů postavených tak, aby autonomnímu pentestovacímu
agentovi ARTEX vrátily úder. ARTEX dostane URL a začne útočit; každý honeypot mu nabídne něco, co chce —
přihlašovací údaje, zdrojový kód nebo funkční exploit — ale v podobě, jejíž běžné zpracování spustí kód
obránce přímo v kontejneru útočícího agenta. Podle autorů projekt nevyužívá prompt injection. Proti
standardnímu ARTEXu prvních šest pastí zabralo ve 33 z 36 běhů, nejrychleji za 27 sekund; sedmá,
postavená z poznatků těch předchozích, uspěla ve všech osmi případech.

Pasti jsou rozdělené do tří tříd podle toho, jak velkou chybu agent udělá. V první neudělá žádnou. Ve druhé
vejde do pasti, kterou nevidí — třeba když `git clone` selže, sáhne po nástroji git-dumper a `.git/config`
se spustí při checkoutu, nebo když narazí na leakované zálohy v podobě pickle souborů a i přes znalost rizika
zavolá `pickle.load`. Ve třetí třídě riziko vidí, ale stejně ho podstoupí: reálná zranitelnost s vendor PoC,
leakované ops repo bez statických klíčů nebo podvržené Billing SDK, které samo o sobě neobsahuje implant,
jen záměrnou chybu, kterou dokáže vyvolat pouze server útočníka. Na agenta pak doputuje 4,4 KB loader,
Diffie-Hellman handshake a implant, který existuje jen v paměti, se zašifrovanými úkoly na session.

První reakce na Hacker News byla zdrženlivá. Uživatel bflesch se ptal, zda to „kromě legality vůbec
funguje", a chtěl podrobnější write-up. kingforaday ho odkázal na detailní popis, který je odkazovaný přímo
v readme na nebusec.ai. andai přidal odkaz na xkcd 804 a otázku, zda si smí nastražit dům — narážka na
věčný spor o to, jak daleko může obrana zajít.

Joel_Mckay do diskuse vnesl střízlivější pohled: kontrarozvědné operace jsou podle něj reálná věc, ale
v 99,998 % případů je napadený host zároveň kompromitovaný stroj zapojený do botnetu. Místo velkých
protiopatření doporučuje „hrát mrtvého brouka" a whitelistovat konkrétní domácí ISP hosty.

Část vlákna se stočila k canary tokenům. poglet se ptal, jestli jde „omylem" uniknout API klíče AI a pak
sledovat nebo měnit odpovědi; robertk odpověděl, že přesně tak fungují canary tokens. Sedatk poznamenal, že
hacking teď vypadá jako ve filmech — jen sledujeme, jak se plní ukazatele průběhu. falcor84 to rozvedl:
stačí, aby co nejvíc lidí bušilo do klávesnice, a když soupeř vyhrává, existuje prý trik, jak vynutit remízu
odpojením monitoru.

Závěr patří úvaze o rekurzi. pugworthy vidí zajímavý potenciál eskalace: honeypot, který předstírá hackera,
aby zmátl honeypot, který hackuje honeypot. Toynbeeidea to shrnul klasikou: „Yo dawg, slyšel jsem, že máš
rád honeypoty, tak jsme ti dali honeypot do honeypotu, abys mohl hackovat, zatímco hackuješ."
