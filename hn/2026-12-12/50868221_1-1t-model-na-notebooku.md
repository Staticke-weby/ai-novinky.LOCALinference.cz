# 50868221
**Model s 1,1 bilionu parametrů běží offline na notebooku za 499 dolarů**

Hacker News · ruckfool · 12. prosince 2026, 19:44 · 41 bodů / 10 komentářů · [diskuse](https://news.ycombinator.com/item?id=50868221)

Ken Rheingans z The Burritt Center popsal, jak na notebooku Acer Aspire Go 15 za 499 dolarů z Costca (v akci, běžně 699) rozběhl model Amazon Ergo s 1,1 bilionu parametrů — tedy třídu, která normálně sídlí v datacentrech. Stroj má 16 GB paměti a čtyřjádrový Ryzen 5, grafiku nepoužívá; samotný model zabírá 622 GB na disku, což je zhruba 36násobek operační paměti. Váhy leží na třech discích (interní NVMe a dva externí SSD), které dohromady čtou asi 3,7 GB/s. Celý provoz je air-gapped: žádná síť, žádný účet, žádný cloud.

Rychlost je daná cenou za soukromí. Jednostránková odborná odpověď trvá přibližně 90 minut — vysvětlení fotosyntézy na vysokoškolské úrovni o 473 slovech trvalo 93 minut, překlad krátkého textu necelých 10 minut při 0,211 tokenu za sekundu. Odhad pro revizi desetistránkové právní smlouvy a dvoustránkovou analýzu je 5 až 6 hodin. Motor přitom model nijak nekrátí: je to mixture-of-experts, kde se pro každý token čte jen 8 z 256 expertů, tedy asi 3 % vah, a 126 čtecích vláken si data předpřipravuje až tři vrstvy dopředu. Spotřeba pod plnou zátěží je kolem 44 W, takže jeden „expertní" dotaz se dá nasbírat zhruba ze čtyř hodin slunce přes skládací panel.

Diskuse se brzy stočila k otázce, jestli to celé není jen trik s disky. Uživatel syntaxing upozornil, že byznys Burritt Center zjevně stojí na dodávání SSD s vlastním streamovacím inference enginem — nápad zajímavý a ušlechtilý, ale otázka je, jak je životaschopný, když llama.cpp už SSD streaming vydalo. cyanydeez oponoval, že skoro každý specializovaný engine llama.cpp hravě předčí — jen mu vždy chvíli trvá, než dožene platformní maximum.

Jiní diskutující mají podobné pokusy za sebou a shodují se, že rozhodující není výpočet. hjkloinxbdj napsal, že totéž dělal s Qwenem: „nikdy nešlo o exekuce — SIMD a fúze instrukcí vám dají docela dobrý matmul, ale vždy šlo o to, kolik máte paměti." dadado k tomu přidal konkrétní čísla: Qwen4 35B-A3B v Q4 běží na malém 64GB Strix Halo (AMD Ryzen AI Max+ 395) s plným 262k kontextem a špičkou 51 GiB, při polovičním kontextu 46 GiB.

Nejvíc se diskutuje o tom, komu to vlastně slouží. la64710 přišel s chladnou sprchou: „Upřímně jsem si myslel, že je to užitečné, dokud jsem nečetl, že jednostránková esej trvá 93 minut." mrbonner byl ještě ostřejší a označil stránku za „vrchol AI slopu" — cituje „nic se nikam neposílá, takže není co uniknout" i ty diagramy — a nabídl zkratku: 0,11 tokenu za sekundu. Proti tomu stojí iamjackg s romantičtější úvahou: dřív by si do minulosti vzal smartphone se solárním nabíječem a offline Wikipedií, teď si umí představit jeden notebook s tímhle druhem znalostí a individuální pomoci — a v takové situaci by na odpověď klidně 90 minut počkal.

Pro čtenáře z toho plyne spíš otázka než verdikt: technicky je to pozoruhodné, ale smysl dává jen tam, kde je soukromí nebo nezávislost na internetu důležitější než čas — pro právníka, rodiče s domácí výukou nebo pro chvíli, kdy je síť stejně nedostupná.

---

[Zpět na index dne](00-index.md)
