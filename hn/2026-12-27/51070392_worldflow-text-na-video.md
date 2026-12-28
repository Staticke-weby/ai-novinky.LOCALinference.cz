# 51070392
**WorldFlow: velké generování videa z textu v reprezentačním prostoru**

Hacker News · JDDunn9 · 27. prosince 2026, 05:36 · 110 bodů / 10 komentářů · [diskuse](https://news.ycombinator.com/item?id=51070392)

WorldFlow je projekt zaměřený na rozsáhlé generování videa z textu přímo v reprezentačním prostoru. Místo aby všechno běželo hlavně v pixelovém VAE prostoru, kombinuje přístup vizuální reprezentace (V-JEPA) s dekodérem do pixelů. Autoři přitom ukazují, že reprezentace VFM zachycují objektovou sémantiku, zatímco VAE latenty spíš barvu a texturu.

Ukázka z projektu to dokládá na kočkách: v prostoru V-JEPA se vzorek bílé kočičí srsti podobá spíš černé kočce než bílé dece, kdežto ve VAE prostoru je dece blíž. Když se příznaky V-JEPA zkomprimují kvůli rekonstrukci, mapa podobnosti vypadá spíš jako ta z VAE — a právě to ukazuje, proč jsou dva prostory potřeba.

Diskuse začala uznáním rozsahu práce — uživatel ttul napsal jen stručné „Páni. To je obrovské úsilí." Na to navázala otázka SectWarse, co se stalo s prací o vyřešeném JEPA od Junhana Suna, která ve ML komunitách budila velký rozruch. viksit odpověděl, že po ní autor úplně zmizel: po internetu kolovaly zprávy z čínských výzkumných textových chatů, kde ho jejich vedoucí a další akademici označovali za klenot svých studentů a tvrdili, že si už „prošlápl cestu do dějin". Od té doby nic. suddenlybananas dodal, že propagované články na twitteru jsou skoro vždy horký vzduch.

Věcná výhrada přišla od orbital-decay: výzkum hodnotí kladně, ale použití je nejisté, protože renderování se od reprezentace příliš vzdaluje. Za nejzjevnější příklad označil oranžové oči kočky, tím nejjasnějším je ale sekce „Beyond RGB" a příklad Neon dance, kde jsou rychle se pohybující končetiny v různých rendererech zcela nesynchronizované. Segmenty a hloubkové kanály se tak nedají přímo použít a desynchronizace je podle něj pro tento přístup zásadní — vše drží pohromadě jen sdílená reprezentace.

latchkey mezitím napsal, že nechal AI projekt „portovat" na AMD, aby běžel jako cloud-init na MI300x, a sdílel odkaz na githubový repozitář s šablonou worldflow-bf16. u1hcw9nx dodal chladnější pohled: výsledky ho nezaujaly, protože tohle není špičkové generování videa, ale ukázka pokroku uvnitř technologie. Lidské a zvířecí hlavy taky nevykreslují pixel-perfect obraz nebo plynulé video — používají jen hrubé vnořené modely světa. To podstatné je podle něj dělat to s architekturou JEPA, která umožní plug-in senzorů, LLM dekodérů, aktuátorů i generátorů a myšlení v prediktivním prostoru mnohem efektivněji. Zajímalo by ho, jestli WorldFlow udrží konzistentní logický model světa déle než alternativy při menších nákladech.

Zájem o WorldFlow tak není o krásných videích, ale o otázce, kam až vede učení v reprezentaci místo v pixelech.
