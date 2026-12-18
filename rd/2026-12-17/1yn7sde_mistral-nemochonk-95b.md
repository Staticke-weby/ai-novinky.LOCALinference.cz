# 1yn7sde
**Mistral představil NemoChonk 95B A6.7B a další otevřené modely**

r/LocalLLaMA · u/CampMaster69 · 17. prosince 2026, 18:07 · 1363 bodů / 139 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yn7sde/)

Mistral vydal nový open-weight model NemoChonk 95B A6.7B. V diskusi koluje přehled parametrů k verzi NemoChonk-Nano-95B-A7B-Preview: 95,2 miliardy celkových a 6,7 miliardy aktivních parametrů, kontextové okno 1M tokenů, precision MXFP4, vstup text a obrázek, licence Mistral 5 Ecosystem Open-Weight License. Současně se mluví o dalších variantách včetně 422B A24B a Uncensored provedení.

Samotný přispěvatel u/CampMaster69 k tomu dodává jen jedno přání: že by všechny firmy mohly konečně mít jednotné platformy pro inference engine místo vlastních „vibe-coded" alternativ, a to hlavně kvůli chudším strojům (12 GB VRAM + 64 GB RAM), které podle něj budou tou nejnižší třídou, na které model ještě poběží.

Nejvíc hlasů má u/Johnny__Christ: podle něj model poráží GLM5.3-Flash a měl by běžet o něco lépe než Qwen3.8-FN, alespoň na strojích, kde je úzkým hrdlem streamování expertů. V doplnění pak spočítal i podrobnosti: nativní 4-bitové experty a 8-bitovou aktivní část, přibližně 63 GB na disku a v benchmarku AA méně než polovinu reasoning tokenů oproti Qwen4-35 (76k reasoning / 115k celkem pro M5-Nano proti 160k / 205k). „Nemůžu se dočkat, až to vyzkouším," uzavírá.

Enthusiasmus se v diskusi opakuje: u/Low-Big6694 tvrdí, že pokud jsou ty benchmarky aspoň zhruba pravdivé, jde o jeden z největších skoků, jaký laboratoř kdy udělala. u/Nynyso píše, že tento týden je pro komunitu open-weight modelů „čistý oheň", u/WeedFBI chválí velikost 95B a u/redditnosedive říká, že po třech letech zkouší mistral model znovu.

Praktičtější rovinu přidává u/Gloomy_Letterhead395: pro provozovatele qfn serverů to prý znamená delší kontext, rychlejší generování, více inteligence a vyšší souběžnost — navíc nečínský model. u/mr_andrey_isachenko připomíná, že 95B s 6,7B aktivními parametry na Terminal-Bench a Omniscience poráží modely nad 125B a že Q4 se vejde na 64GB Mac nebo 16GB GPU s 64GB paměti.

Nechybělo ani trochu humoru. u/stoppableDissolution si všiml mezititulku „tento není max brrrr" a konstatoval, že Mistral se do memů opravdu opřel, a u/my_name_isnt_clever se pobavil nad tím, že model na ~100 miliard parametrů se jmenuje „Nano" — a zároveň poznamenal, že stupně reasoning effort (low, high, max) by se měly konečně sjednotit. u/Timalakeseinai celé vlákno shrnul dvěma slovy: „Vive La France!".

Komunita z toho má radost i proto, že Mistral po delší době znovu přitáhl pozornost lidí, kteří by si jeho model jinak nekoupili ani nevyzkoušeli.


