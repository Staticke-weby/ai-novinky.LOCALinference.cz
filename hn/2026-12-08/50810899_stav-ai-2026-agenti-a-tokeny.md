# 50810899
**Stav AI 2026: agenti poslali 79 % tokenů přes OpenRouter**

Hacker News · vinhnx · 8. prosince 2026, 18:00 · 374 bodů / 132 komentářů · [diskuse](https://news.ycombinator.com/item?id=50810899)

OpenRouter zveřejnil výroční zprávu State of AI 2026, postavenou na 3,1 kvadrilionu tokenů a 209 miliardách požadavků od prosince 2025 do listopadu 2026. V týdnu od 1. prosince 2025 platforma zpracovala 5,4 bilionu tokenů, v posledním plném listopadovém týdnu už 250 bilionů — a každý plný týden od 28. září 2026 překonal celý rok od prosince 2024 do listopadu 2025. Objem tokenů meziročně vzrostl 25×, útrata 9×.

Zásadní zlom přišel s agenty. Do listopadu 2026 posílaly agentní API klíče 79 % tokenů, zatímco v prosinci 2025 to bylo 19 %. Průměrný agentní požadavek nesl 86 200 tokenů, zhruba 24× víc než 3 500 tokenů u lidského použití, a agentní klíče čtou přes 90 % vstupu z cache. Necachovaný token stojí téměř 8× víc než cachovaný a výstupní dokonce 28×, takže cache se stala klíčovou součástí ekonomiky inference. Open-weight modely mezitím převzaly 73 % tokenů, ale zavřené modely si drží téměř tři čtvrtiny útraty.

První reakce v diskusi byla nedůvěřivá: uživatel iririririr přirovnal zprávu k „analýze stavu jídla podle prodejů mražených výrobků ve Walmartu“. freecodeio se ohradil, proč tolik jízlivosti, a AndrewKemendo oponoval, že kumulativní metriky z Walmartu jsou lepší než většina jiných statistik, protože jde o reálná data, ne o proxy ukazatele. ddxv nabídl lepší přirovnání — OpenRouter je spíš farmářský trh s obrovskou rozmanitostí prodejců nabízejících různě zabalené verze téhož jídla. applicanofbeans pak přidal protidůkaz: Ramp publikuje data z opačné strany vztahu a trend je stejný, takže OpenRouter je přes svou velikost reprezentativní.

Druhá linka se točí kolem toho, že objem tokenů roste, ale útrata ne. ddxv cituje zprávu, podle níž 57 % firem v listopadu použilo víc tokenů než v červnu, a přesto téměř třetina z nich utratila méně — a potvrzuje to i z vlastní zkušenosti s OpenRouterem, kde už výběru modelu věnuje stále méně pozornosti. DrealForm to vysvětluje prompt caching: opakovaný kontext jako codebase se účtuje mnohem levněji, takže počet tokenů stoupá, zatímco účet se skoro nehne. analyst74 přiznává, že jeho firma letos zažila „token maxxing“ a pak se vzpamatovala; kshacker přidává teorii, že za poklesem útraty je prostě pomalé období mezi Díkůvzdáním a Vánocemi.

Nejvíc osobně laděný příspěvek napsal state_less: postupně přešel z Anthropicu za 100 dolarů měsíčně na dvacetidolarový plán, pak na zdarma, a dnes většinu práce řeší přes DeepSeek 4.1 Flash na OpenRouteru za méně než 20 dolarů měsíčně — s tím, že do budoucna doufá spíš v lepší domácí stroje. Skeptičtější hlas přidal fireflysentinel, podle něhož jsou čísla z API zkreslená, protože předplatné je oproti API často 50–60× levnější; platinumrad mu ale oponuje, že podniky předplatné stejně nemají.

Kdo chce číst zprávu jako důkaz rozmachu agentů, musí počítat s tím, že popisuje hlavně svět firem a vývojářů platících za tokeny — a právě tam se letos rozhodovalo, jestli se za inteligenci platí za kus, nebo za měsíc.
