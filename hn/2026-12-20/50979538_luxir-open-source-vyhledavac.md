# 50979538
**Luxir: open-source vyhledávač pro fulltext, vektory i analytiku**

Hacker News · kordlessagain · 20. prosinec 2026, 18:54 · 132 bodů / 20 komentářů · [diskuse](https://news.ycombinator.com/item?id=50979538)

Yonik Seeley, původní autor Apache Solr, vydal Luxir — open-source vyhledávací engine pod licencí Apache 2.0, který v jednom systému pokrývá fulltextové, vektorové a fazetové vyhledávání spolu s analytikou. Engine je napsaný v nativním C++ bez garbage collectoru a slibuje co nejvíc práce z každého jádra a každého gigabajtu: segmenty jsou neměnné a mapované do paměti, postings a vektorové vzdálenosti běží na SIMD cestách a top-k dotazy se prořezávají přes block-max. API stojí na curl a JSON na portu 9400, vedle toho nabízí rovnocenné gRPC.

Podle vlastních benchmarků autora na 10 milionech dokumentů Wikipedie Luxir zvládá fulltextové dotazy zhruba 1,6× rychleji než Elasticsearch a 2× rychleji než OpenSearch,indexace jedním segmentem je údajně 9× rychlejší. Na 10 milionech syntetických dokumentů pak filtrované řazení stringových fazet dosahuje 12–14× vyšší mediánové propustnosti. Pre-1.0 verze zatím nemá autentizaci ani TLS a formát indexu se prý může měnit.

Diskuse se hned stočila k tomu, co Seeleyho jméno znamená. Uživatel simonw připomněl, že Solr vyšel v roce 2004 a Elasticsearch v roce 2010 působil jako „to, jak byste Solr navrhli, kdybyste měli všechno, co se za šest let naučilo — třeba výchozí JSON místo XML". Nový engine od tvůrce Solru proto bere jako hodně vzrušující. Uživatel j45 to zjednodušil: „Když to postavil vývojář Solru, nebyl bych skeptický a prostě bych to zkusil nebo zahodil jiné vyhledávače."

Uživatel raybb doplnil technický kontext: Solr, Elasticsearch i OpenSearch stojí na Lucene, knihovně v Javě. Luxir obojí zahazuje ve prospěch enginu napsaného od nuly v C++, který sází na to, že moderní stroj zvládne práci, jež se dřív rozdělovala mezi cluster. Sharding ani replikaci zatím nemá, dokumentace to ale popisuje jako „nejdřív scale up, pak scale out". Z jiné části vlákna přišla prostá otázka uživatele mococa „Proč ne Postgres?" — a věcná odpověď uživatele eaafixpack: tsvector, pg_trgm a pgvector dostanou většinu aplikací přes 90 %, ale dynamické fazetové vyhledávání nad milionovými katalogy potřebuje počty bucketů v 10–15 dimenzích při každém kliknutí na filtr, a tam už se Postgres začíná zadýchávat.

Zazněla i námitka: uživatel agosta namítl, že landing page hlásí velké věci, ale nemá publikované srovnání s Typesense nebo Algolia, na což LewisOrton odpověděl odkazem na benchmarky proti Elasticsearch a OpenSearch a kordlessagain to uzavřel slovy, že velká tvrzení si „OG" může dovolit. Uživatel harshreality se ptal, čím se Luxir liší od Manticore (forku Sphinx), když cílí na stejnou sadu funkcí a je také v C++. Za praktickou zkušenost se pak přidal chopete3: Manticore zvažovali, ale zpracování překlepů zvládalo jen na jeden znak — „když napíšete ›lether jket‹, první výsledek je sukně."

Pro čtenáře zůstává hlavní sdělení jednoduché: jméno stojí za to brát vážně, ale než se Luxir dostane do produkce, chybí mu autentizace, replikace i nezávislé ověření benchmarků.
