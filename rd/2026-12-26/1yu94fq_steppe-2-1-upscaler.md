# 1yu94fq
**Steppe 2.1: rekurzivní upscaler, který se učí z vlastních chyb**

r/StableDiffusion · u/TensorForger · 26. prosince 2026, 21:01 · 320 bodů / 30 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1yu94fq/)

Tvůrce upscaleru Steppe vydal verzi 2.1. Jde o rekurzivní fine-tuny modelů 2.0 o velikostech 500M, 100M a 20M parametrů, které vznikly jako reakce na hlavní slabinu předchozí verze: když se model řetězil několikrát za sebou, kvalita obrazu výrazně padala a špatně si poradil i s nedokonalými výstupy z AI generátorů. Nové modely se proto učí zotavit se z vlastních chyb i z chyb překladatele v každém dalším průchodu. Trénink propouští gradient celým řetězcem „upscale → n opakování → VAE decode" a používá podobný loss, s jakým byl trénovaný VAE. Podle autora to překvapivě vylepšilo i jednoprůchodové 2× zvětšení, takže rekurzivní modely doporučuje pro všechny případy, a nově překonávají i nativní upscalery Flux.2 a Wan2.1 (Krea 2).

Steppe 2.1 umí navíc potlačit drobné AI artefakty, třeba několikapixelové šachovnice některých VAE — když takový obraz dostane na vstup, prostě je ignoruje. Autor ale zdůrazňuje, že to není obecný nástroj na opravu obsahu a pět prstů z šesti neudělá. V balíčku ComfyUI přibyl vstup „repeats", který použitý model a nastavení aplikuje nkrát rekurzivně, a všechny ukázkové workflow vyžadují verzi nodů 2.1.0. Kdo je z výsledků příliš hladký nebo příliš ostrý, má podle autora sáhnout po parametrech hff a guidance.

Diskuse je plná uznání. Nejvíce hlasů má u/Royal_Carpenter_1338: „Za posledních pár týdnů jsme dostali víc upscalerů než za posledních pár let." u/Version-Strong dodává, že zvětšování obrazu je pořád něco, co se ještě nikomu nepodařilo úplně vyřešit. Ale atmosféru dobře zachycuje vtip u/lemordu „Upscaling z policejního seriálu je teď skutečný" a navazující u/DrRonny, který jen napíše „Enhance". u/jokingss k tomu dodá, že se už nikdy nezasměje, až zase uvidí, jak v CSI řeknou „enhance".

Věcnější linka přišla od u/That_Depth_7998: backprop přes celý rekurzivní řetězec mu přijde jako chytrý způsob regularizace, jen ho překvapilo, že pomáhá i jednoprůchodově — čekal, že se model přeučí na řetězený případ. u/suspicious_Jackfruit označil za pěkný nápad trénovat upscaler na jeho vlastních výstupech z toho, co už je ve vysokém rozlišení. u/inb4Collapse děkuje za vydání a ptá se, jestli by šly přidat vstupy X a Y pro vlastní škálování — svůj release 2.0 používá ve fázi refine jako 2MP → Steppe → downscale na 4MP a tuší, že tím ztrácí kvalitu. u/Better-Interview-793 zase zajímá srovnání se SeedVR2, na což v diskusi odpověď nezazněla.

Praktické otázky zůstávají otevřené: u/UseThisNameIGuess se ztrácí v množství workflow a ptá se, které si vybrat, a u/NPHHH chce vědět, jak po třech až čtyřech průchodech vypadají obličeje — u jeho vlastních pokusů prý začínají být plastové. u/thevegit0 naopak chválí kombinaci s h3 image translatorem a ayyvae pro SDXL nebo anima.

Pro autory AI obrazu je to malý krok s velkým dosahem: upscaler, který se vzdělává tam, kde sám chybuje, tak může posloužit i tam, kde řetězení dřív kvalitu ničilo.
