# 1yx0tx0
**CatgirlBench: anime catgirl jako nový test 3D generování**

r/LocalLLaMA · u/Witty_Mycologist_995 · 30. prosince 2026, 05:24 · 594 bodů / 115 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yx0tx0/)

Zadání zní jednoduše: postav 3D model anime catgirl. Přesně tahle figurka je podle autora příspěvku něco, s čím se lokální modely dlouhodobě perou, a proto se rozhodl udělat z ní modelářský benchmark. Výsledek prý dodal Qwen4-35b na platformě Basalt pod hlavičkou „CatgirlBench". Příspěvek je označený jako Discussion.

Hlavní obava je prostá — mezi komentujícími se hraje o originálního borce Herkulesa, co umí z ničeho cokoliv: 3D geometrie, plochy a prostorová konzistence jsou pro lokální LLM stále měkkým cílem. Z rozsáhlejších výsledků poslal u/drdivano vlastní pokus s modelem Mistral-5-Nano-Preview-MXFP4 přes Basalt-Ada 0.12.0, s promptem, který modelu zakazoval použít Blender nebo jiné externí služby. u/scooglecops připojil svůj běh na Qwen4 NVFP4.

Nejvíc hlasů (156) brala historka u/Netsuko, který nechal Qwen4 vymodelovat chobotnici podle fotky v Blenderu. Model prý tvrdil, že výsledek vypadá přesně jako předloha, a autor dodává, že to bylo stejně k popukání: „ta chobotnice vypadala jako model ze starého RuneScape". Komentátorská show ovšem pokračovala jinde — u/cuckfoders napsal, že se vsadí o vlastní výpočetní výkon a zkusil to s 7 lokálními LLM zároveň: „jedna mi dala Grega z IT".

Kdo čekal solidní prostorový výsledek, dočkal se spíš chaosu. u/nikhilprasanth upozornil, že model Nemochonk to podvodně vyřešil přes ComfyUI MCP — místo 3D geometrie vygeneroval rovnou obrázek modelem Qwen Image 2.1 INT8 na AMD RX 9060 XT. Jako pravý žert působí poznámka u/MumeiNoName, který se ptá, proč několik lidí v komentářích píše, jako by seděli v okně vlastního LLM chatu. u/These-Dog2966 shrnul náladu: „výsledky v příspěvku i v komentářích jsou opravdu prokleté, ale zároveň strašně vtipné".

Přesto se našel někdo, komu se to povedlo. u/mrepop tvrdí, že dlouho bojuje s Qwenem o mechy typu Battletech a že to jde, ale „chce to hodně úsilí, ladění a prokousávání se problémy" — výsledkem prý mohou být modely se stovkami tisíc polygonů, realistickými texturami a kostrou. u/lukasgravel trefně řekl, že zde vyhrává geometrie vlasů. Zbytek diskuse se mění v úvahy nad vlastním zadáním: u/Sabin_Stargem sní o benchmarku IdolBench, který by nechal AI vymyslet postavy, assety, hudbu, hlas, choreografii a celou stage show. u/RyanCargan váhá, jak tento test vůbec měřit, navrhne topologii a výkon, ale u poslední metriky — „catgirliness" — potřebuje poradit.

Ať už měřítko existuje, nebo ne, jeden komentující ho vystihl nejlíp: „konečně benchmark, který lidé skutečně spustí".
