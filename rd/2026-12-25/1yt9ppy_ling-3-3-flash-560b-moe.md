# 1yt9ppy
**Ling-3.3-flash: 560B multimodální MoE s 25B aktivními parametry**

r/LocalLLaMA · u/Skyline34rGt · 25. prosinec 2026, 13:17 · 413 bodů / 55 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yt9ppy/)

InclusionAI vydala Ling-3.3-flash, nativně multimodální model typu mixture-of-experts s 560 miliardami celkových parametrů a 25 miliardami aktivními na token. Přijímá text, obrázky i video a má kontextové okno milion tokenů. Na Artificial Analysis Intelligence Index v5.1.1 skóroval 41 bodů, tedy o 11 víc než předchozí Ling-3.2-flash se stejnou velikostí.

Výrazně se zvedl hlavně výkon ve vědeckém uvažování: na Terminal-Bench-Science 0.1 z 19,1 % na 39,0 % a na HLE Diamond z 18,5 na 37,1. Automatizaci vícestupňových pracovních postupů měří AutomationBench-AA, kde skóre stouplo z 64,4 na 78,7. U dokumentů v GDP.pdf model splní všechna kritéria u 38,0 % úloh (dříve 24,8 %) a v AA-Omniscience snížil míru halucinací o 40 %, z 34,7 % na 20,8 %, při zlepšení přesnosti z 31,8 % na 34,0 %.

Komunita ale rychle přešla od čísel k velikosti. Nejvíc hlasů po samotném autorovi (ten do vlákna přidal dva grafy) má u/pmttyji s poznámkou, že většina z nich potřebuje spíš „Ling-3.3-air" se 124B-A5.5B. u/RedditNerdKing to shrnul podobně: „Příliš velké pro nás pěšáky. Zůstanu u Nemochonk Nano v Q8." A u/JLeonsarmiento se ptá, kde je „Ling-3.3-tiny-thicc 40B-A4B".

Našlo se i několik vtipů o tom, že velikost v názvu modelu už nic neznamená. u/Daniel_H212 poznamenal, že „slovo flash rychle ztrácí význam", u/LocalLLaMa_reader si postěžoval, že je toho dortu moc, a můžete se těšit na rok 2027, až všechny ty modely (Muse, Nemochonk a teď Ling) dostanou ngram. u/danigoncalves to uzavřel lakonickým „Jsem unavený, šéfe… 🥲".

Užitečnější je postřeh u/rorowhat: lidé, kteří si koupili Maca s menší pamětí, teď mohou litovat, protože modely rostou a RAM přidat nejde. u/jondarc90 je ale z opačného tábora: „Wat! Nový model! Doufám, že 2027 bude v tomhle tempu pokračovat :D" Mezi mírně kritické hlasy patří u/power97992, který čeká na model, co dá 56 bodů na AA, a u/Easy_Refrigerator280, kterému se zdá, že čínské modely narážejí na strop — neví ale, jestli je to problémy s výpočetním výkonem, nebo dopad zákazů destilace.

Pro místní běžce je tedy Ling-3.3-flash spíš demonstrací možností než modelem do domácího stroje — se 560B parametrů míří na servery a komunita vyhlíží až menší „air" nebo „tiny" variantu.
