# 1yo6cp1
**Meta vydala Muse Glimmer 1.5, hustý 30B multimodální model**

r/LocalLLaMA · u/ApprehensiveAd3629 · 18. prosince 2026, 22:07 · 682 bodů / 231 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yo6cp1/)

Meta na Hugging Face zveřejnila kolekci Muse Glimmer 1.5. Její hlavní kus, Muse-Glimmer-1.5-30B, je hustý (dense) třiceti­miliardový model typu image-text-to-text a k dispozici je i repozitář s GGUF kvantizacemi, na který v diskusi hned upozornil zakladatel příspěvku.

Podle diskuse model údajně překonává Qwen4 35B A3 napříč všemi testy a je přitom třikrát úspornější na tokeny. Komentář s nejvyšším skóre od u/QuarterLonely9681 to shrnul slovy, že má „velké naděje a velké sny, ale realistická očekávání“ — a v editaci přidal, že když je model hustý 30B, mají očekávání obrovská. u/Few_Painter_5588 připomíná, že skóre 34 v indexu inteligence AA je „šíleně působivé“, a doufá, že tentokrát Muse Glimmer dostane prostor, který mu minule „vzal“ Qwen 3.8 27B.

Zajímavý detail přinesl u/ResidentPositive4122: model prý vychází se dvěma kvantizovanými schématy trénovanými kvantizačně vědomou distillací (QAD) z BF16 verze — nvfp4 pro Blackwell a int4 pro starší generace i Macy, AMD a další. Rozdíl v přesnosti je podle jeho citace 1,3 % u nvfp4 proti 2,0 % u int4. u/Tricky_Reflection_75 se diví, že taková úspornost tokenů je u malého modelu možná, a hlásí, že „všichni jdou po Qwenově místě“: nejdřív Mistral vzal QFN spot, teď Muse bere místo sedmadvacítkám.

Komunita to bere jako předvánoční nadílku, ale s nadhledem. u/GoblinEngineer vidí „třícestný závod“ mezi Qwen-4-35ba3b, LeChonk nano a Muse Glimmer a těší se na jejich srovnání pro agentní použití. u/thirdeyeorchid oceňuje, že Meta zveřejnila i nejslabší výsledky sady, což podle něj „ukazuje integritu“. u/Curious_newt7205 vzkazuje Zuckovi, ať vezme místo devítkám, a u/alexis_moscow se ptá, jestli to rozjede na svém „bramboru“ jako Qwen4. u/TechNerd10191 odhaduje, že s 34 body AA by měl být na úrovni Mistral5 95B-A7B při třetinové velikosti.

Praktické zprávy přišly od u/xPXpanD: starší verze 1.0 byla podle něj skvělá na strukturované úkoly, ale občas „opakovala část promptu trochu jinými slovy“. Pro chybu parseru v některých prostředích („Expected closing statement token“) dal recept — v Jinja šabloně odstranit `sameas` ze tří podmínek. u/maternion upozorňuje na konfiguraci 32 hlavic Q a 2 KV (poměr GQA 16:1) a na to, že model nemá sparse attention, což je proti Qwen rozdíl. u/RedMatterGG se pak ptá, jestli hustý model nebude mít problém s rychlostí dekódování pod 16 GB VRAM, „na 8GB GPU si to dobře nepředstavuju“.

Kdo čeká další lehký vánoční dárek, může si přečíst i sousední diskusi o komunitní necenzurované variantě [Muse Glimmer 1.5 30B Uncensored](https://www.reddit.com/r/LocalLLaMA/comments/1yo7wdi/).
