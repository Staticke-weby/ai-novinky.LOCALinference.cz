# 1y86les
**Paint a Plate 1.12 zvládne VFX na 16 GB VRAM**

r/comfyui · u/xCaYuSx · 29. listopadu 2026, 06:22 · 266 bodů / 23 komentářů · [diskuse](https://www.reddit.com/r/comfyui/comments/1y86les/)

Open-source VFX aplikace Paint a Plate postavená nad ComfyUI se v nové verzi 1.12 vejde do 16 GB VRAM. Vznikla v soutěži OpenSourceHiggsfield jako balíček nodů plus stránka, kterou servíruje přímo ComfyUI: uživatel namaluje úpravu na první snímek záběru a zbytek dopočítá ComfyUI. Stránka nově načítá vždy jen jednu rodinu modelů a paměť průběžně uvolňuje, testováno je na ComfyUI 0.45.3 a novějším.

Současně s vydáním vyšel hodinový tutoriál, který provede instalací, modely i celým postupem od prázdného záběru přes malování do EXR sekvence až po matování, export, OCIO, běh na RunPodu, vrstvy, upscale a nasvícení. Každý krok se dá vyexportovat jako samostatný graf ComfyUI – jeden pro fluidní záběr, jeden pro úpravy a jeden pro finiš s převodem SDR do HDR a upscalem SeedVR2 – které na sebe navazují a čtou si výstupy.

Právě otevřenost si v diskusi získala největší pochvalu. u/Federal_Signature708 oceňuje, že každý krok zůstává skutečným grafem ComfyUI místo zamčené černé skříňky, a chystá se to o víkendu vyzkoušet na své 16GB kartě. Podobně to vidí i u/Last_Ad_3151, podle kterého jde o skutečnou hodnotu a velký příspěvek komunitě, zatímco u/TranslatorBoth a u/MedicineTime6681 jen stručně gratulují k povedené práci.

Vedle chvály se řeší hlavně praktické nasazení. u/Tobia96 se ptá, na jaké kartě byl 16GB postup testován, u/DsDman shání obdobu postavenou na H3 a u/prokaktyc zajímá, zda do nástroje půjde importovat obrázek připravený v jiném programu. Kontrast k tomu přidává u/Ok-Career7801, kterému na 5070 Ti po poslední aktualizaci nestačí paměť ani na čtyřsekundové video v nízkém rozlišení, zatímco dřív zvládal pět sekund ve vyšším.

Autor vzkazuje, ať lidé hlásí, co se rozbije, a podělí se o výsledky, když si nástroj vyzkouší. Pro majitele slabších karet tak může být 1.12 cestou, jak si filmové triky osahat bez uzavřeného softwaru a s plně reprodukovatelným postupem.
