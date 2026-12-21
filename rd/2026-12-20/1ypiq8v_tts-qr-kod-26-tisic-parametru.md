# 1ypiq8v
**TTS model o 26 tisících parametrech se vejde do QR kódu**

r/LocalLLaMA · u/Affectionate_Hat_585 · 20. prosinec 2026, 17:31 · 1430 bodů / 141 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1ypiq8v/)

Open source projekt sanoTTS se rozhodl zmenšit svůj hlasový model, který měl dosud zhruba 110 tisíc parametrů, a hledal, kde se to začne rozpadat. Šel až na 8 979 parametrů a jako sladký bod nakonec určil 26 435 parametrů (53 KB), kde model dosahuje 4,23% WER a 3,69 UTMOS na 200 neviděných větách. Při dalším zmenšení na 8 979 parametrů autoři zjistili, že 95 % ztráty kvality jde na vrub přesnosti spektrální obálky, nikoli výšce tónu nebo časování. A to celé se prý vejde do jediného QR kódu — autor proto vyzval čtenáře: „Nevěříte? Skenujte QR :D"

Hranice řešení jsou podle autora férově přiznané: QR kód nese 100 % naučených vah i syntetické fáze, malý runtime bez parametrů žije v sanoTTS a anglické převádění textu na fonémy obstarává espeak-ng mimo QR. Projekt je na GitHubu jako sanoTTS a nabízí 44 offline hlasů v 16 jazycích, v Pythonu, JS, C99 i na ESP32. Podrobný scaling a ablace s ukázkami zvuku vyšly na blogu Ampixa pod názvem „26 435 numbers: how small a neural voice can get".

Komunita nejdřív zůstala zaskočená. „Co to sakra je, tohle je šílené," komentuje u/CourageousLionOfGod a vedle něj u/RogerRamjet999 přiznává, že kvalita „není úžasná, ale pravděpodobně lepší než AT&T Natural voices, které byly roky na špici" — a to za zlomek velikosti. u/amgasanov pointy vtípil, že konečně má lokální model, který může nasadit přes termotiskárnu účtenek místo stahování 30 GB GGUF shardů. u/idntx dodává: „Díky, konečně si dovolím něco spustit ve fp32 na svém stroji."

Zástupce praktičtějších hlasů přišel od u/kwinz, který se chystá model vyzkoušet na ESP32-S3, a od u/thirdeyeorchid: „Líbí se mi, že to strčil do QR kódu, tohle je úžasné." Zazněl ale i problém s ukázkami — u/canadaduane chtěl pustit pár vzorků z webu, jenže v hindštině ani angličtině se nedostal přes přihlašovací zeď: „Pokud je Ampixa moc drahá na hosting, nestačilo by pár MP3 na GitHubu?" Další hlásili drobnosti, třeba že na mobilu odkaz jen otevře prázdnou záložku Chromu nebo že na stránce přetéká rozvržení.

Spekulace a pochyby šly bokem operačního systému a rovnou k číslům. u/F_Kal tvrdí, že mu v ukázkách zní 110k model lépe než 512k a ten lépe než 1,57M, a ptá se, jestli nejsou popisky prohozené. u/davidptm56 to potvrzuje pro španělštinu a dodává, že ho to nutí přemýšlet, jestli na větších modelech není něco špatně. u/get_homebrewed se ptá, jestli není divné, že mu tenhle zvuk přijde horší než u některých starších a menších TTS engine.

Nechybí ani vtipy a vedlejší postřehy. u/rickyimmy vidí v QR kódu dobrý počáteční stav pro Conwayovu hru života, u/longtimenoseebro napsal krátce „To skenovat nebudu ; )", u/m1ksuFI poznamenal, že „sano" ve finštině znamená „řekni", a u/EngelbertStuss odreagoval klasikou: „Působivé, moc pěkné. A teď mi ukáž QR kód Paule Allene." u/kwinz mimo jiné podotkl, že ani všechny nové postkvantové klíče se do QR kódu nevejdou, hlavně kvůli nutnosti base64. Jeden komentář označil celý formát za „QR slop", jiný za „top tier marketing, když nic jiného", a u/Sure_Friendship2273 slyší ve výstupu „silné 90/00 demo vibes".

Co si z toho odnést: hlasová syntéza se dá zmáčknout do rozměru, který si odnesete na papíře — otázka už není, jestli to běží, ale jak dobře to zní.
