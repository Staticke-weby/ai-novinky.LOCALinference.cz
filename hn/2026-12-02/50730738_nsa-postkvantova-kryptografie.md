# 50730738
**NSA vyzvala k okamžitému přechodu na postkvantovou kryptografii**

Hacker News · intunderflow · 2. prosince 2026, 16:52 · 1822 bodů / 915 komentářů · [diskuse](https://news.ycombinator.com/item?id=50730738)

Americká NSA vyzvala k okamžitému přechodu na postkvantovou kryptografii na ochranu země. Důvodem jsou podle ní nedávné objevy, které jí odpovědně nahlásily firmy vyvíjející špičkovou umělou inteligenci a které dopadají na bezpečnost některých dnes používaných kryptografických systémů. Kryptograf Filippo Valsorda k tomu upozorňuje, že 256bitové eliptické křivky mohou být slabší, než se myslelo, takže RSA a P-384 mohou posloužit jen jako dočasná náhrada, ne jako dlouhodobé řešení.

Nejživější spor se rozhořel kolem hybridního přístupu. xhkkffbf nadhodil, proč nešifrovat dvojitě či trojitě a nekombinovat podpisy ze tří či čtyř algoritmů. Odpovědi se stočily k praktičnosti: origini namítá, že možností, kterým opravdu rozumíme, není nekonečně, layer8 dodává, že limitem je velikost a rychlost, a harshaw připomíná, že dvojitě šifrovaný DES byl paradoxně slabý a pomohlo až 3DES, takže hybrid není automaticky silnější. antiloper poznamenává, že tahle stránka sama běží na hybridu X25519MLKEM768, a corvad dodává, že právě kombinaci klasiky a postkvantové ochrany dlouho tlačí Cloudflare pro případ, že se rozbije jedna strana.

AlanYx pak vysvětluje klíčový rozkol v přístupu institucí. NSA pod hlavičkou CNSA 2.0 hybridy spíš odmítá a od roku 2033 chce čistě postkvantová řešení, přičemž klasické složky toleruje jen tam, kde to během přechodu vynucuje interoperabilita. NIST je naopak k hybridům vstřícný a rozdělený je i zbytek světa: francouzská ANSSI s německou BSI stojí spíš na straně NIST, zatímco britská NCSC s australskou ASD se kloní k linii NSA. Sám přiznává, že logice odporu vůči hybridům nerozumí.

Druhá linka řeší, zda varování souvisí s nedávným kvantovým útokem na mřížkové systémy. becquerel se ptá, jestli jde o něco odděleného, peri-cl a jrflo odpovídají, že musí, protože tam šlo o útok na postkvantový systém, zatímco tady jde o výzvu k přechodu na něj. jjice to čte tak, že problém bude spíš v RSA nebo eliptických křivkách, nemo dodává, že útok na ML-KEM a příbuzné konstrukce by vyžadoval inženýrský projekt galaktických rozměrů, což je spíš důkaz, že těžký problém za ním je opravdu těžký. V pozadí visí riziko „skliď teď, dešifruj později", kdy útočník dnešní provoz jen ukládá a počká si na silnější stroj, a proto sigmar upozorňuje na větu o podpisech firmwaru a hardwarových kořenech důvěry, která podle něj mlhavě ukazuje na RSA v secure bootu, jež se v zařízeních mění nejobtížněji.

Třetí, odlehčená rovina patří slovníku oznámení. nater5000 si stěžuje, že ho spojení „Frontier SI companies" okamžitě vytrhne z vážného čtení, kzrdude musel hledat, že SI znamená super inteligenci, tedy běžně umělou inteligenci, a LeBit to shrnuje, že to zní hloupě. jmuguy dodává, že kvůli takové mluvě je dnes těžké brát cokoli z americké vlády bez skepse. insanitybit přesto nabízí vážné čtení: i kdyby byl samotný nález nezajímavý, je zajímavé, že ho našel model, a pokud budou modely tímhle tempem hledat chyby v algoritmech, o nichž už pochybujeme, může kvantová budoucnost přijít dřív, než se čekalo.

Čtenář si tak odnese jednoduché ponaučení: migraci neodkládat a nejdřív si pohlídat podpisy, které nepůjdou snadno vyměnit.

[Zpět na index](00-index.md)
