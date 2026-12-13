# 50864702
**Dvě třetiny plánovaných datacenter v Texasu nemají zákazníka**

Hacker News · thm · 12. prosince 2026, 12:27 · 138 bodů / 83 komentářů · [diskuse](https://news.ycombinator.com/item?id=50864702)

Texaský provozovatel sítě ERCOT ve čtvrtek uvedl, že 67 procent z 429 zařízení, která dodala podklady pro komunitní studii dopadů, žádá o připojení k síti dřív, než má vůbec zákazníka. Jinými slovy: dvě třetiny plánovaných datacenter v Texasu si rezervují kapacitu na spekulaci, že se odběratel najde později. Financial Times případ popisují jako ukázku toho, jak se dnes v AI byznysu obchoduje s přípojkou, ne s hotovým produktem.

Že jde o standardní praxi, potvrzuje uživatel MaciejR: jednání o odběru se podle něj dnes otevírají dostupností energie a termínem nasazení, nikoli konfigurací. Stejný posun vidí i u nákupu GPU serverů od výrobců, jako je Dell — obchodní týmy nejdřív prověřují napájení datacentra, podpůrnou infrastrukturu, připravenost k nasazení a financování, a teprve pak řeší konfiguraci nebo schvalují nabídku.

Proti spekulaci se v diskusi ozývá selský rozum. „Tak určitě si nepodepíšu umístění svého hardwaru v datacentru, které nemá elektřinu," píše toast0. eggsmediumrare dodává, že nikdo nepodepíše nájem na místo, které možná a možná nebude mít proud. vessenes ale vidí i příležitost: rád by získal přístup k „podprodaným" rackům B300, které jsou třetinové ceny oproti „přeprodaným" datacentrům. Podle něj jde hlavně o rozdíl mezi neokloudy a velkými hráči — ti raději spolupracují s ověřenými partnery, dokud nováčci neprokážou, že něco skutečně mají.

Uživatel dgellow upozorňuje na druhou stránku věci: spousta AI GPU leží nevyužitá ve skladech, čeká na instalaci, a když se instalují, stejně stojí a čekají na elektřinu. Doufá, že se nakonec dostanou na spotřebitelský trh, protože financování neokloudů se hroutí. pwarner se ptá, jestli je to celé jen spekulace, a sám si odpovídá, že počítá se scénářem, kdy třetina AI investic skončí nulou. dgellow jde dál: podle něj selžou minimálně dvě třetiny, a to do pěti let.

Část vlákna řeší měřítko. lizknope cituje, že ERCOT posuzoval přes 474 GW žádostí o připojení, což je výrazně víc než letošní rekordní špička 91 GW — a ptá se, v jakém horizontu by Texas měl vyrábět pětinásobek současné elektřiny. YangLeeLab to krotí: velká část fronty jsou duplicitní zástupné žádosti. Protože posílení rozvoden a vedení 345/500 kV trvá tři až sedm let, developeři rutinně podávají stejné žádosti o 1–2 GW na čtyřech či pěti lokalitách a doufají, že jedna projde dřív; zbytek odhodí. Skutečný problém ERCOT podle něj není pětinásobná poptávka, ale rozeznat, které 15–20 procent fronty je reálných, než se utratí miliardy za posílení sítě. cm2187 k tomu dodává, že 474 GW je zhruba polovina spolehlivé kapacity celé americké sítě a mikae1 to shrnuje termínem: dokud hardware nedosáhne konce životnosti, „Inshallah".

Drobnější hlas patří minisq ze Singapuru, který provozuje open-weight modely na hardwaru za méně než 500 singapurských dolarů. Poptávka podle něj existuje, jen nemá podobu nájmu datacentra: chtěl by nudný, předvídatelný kousek inference kapacity bez minimálního závazku, něco mezi účtem za elektřinu a nájmem. Kapacita se ale staví ve velkých blocích, které dávají smysl jen hyperscale zákazníkovi, zatímco dlouhý ocas drobných vývojářů zůstává bez nabídky. Proti pesimismu se staví dist-epoch: AWS, GCP a Azure mají podle něj nedostatek computu a nejsou schopny uspokojit nové velké alokace, takže bublina teprve začíná.

Zůstává otázka, kdo za prázdné haly nakonec zaplatí — a jestli se z rezervovaných přípojek stane infrastruktura, nebo odepsaná sázka.

---

[Zpět na index dne](00-index.md)
