# 1ywe2dq
**Čínský čip Houmo M50: 13 W a 24 GB paměti pro lokální AI**

r/LocalLLM · u/RobloxFanEdit · 29. prosince 2026, 12:45 · 537 bodů / 113 komentářů · [diskuse](https://www.reddit.com/r/LocalLLM/comments/1ywe2dq/)

Houmo AI má v M.2 modulu LQ50 akcelerátor MOMAGIC M50 — dedikovaný inferenční čip s 13 W spotřebou, až 24 GB paměti LPDDR5/LPDDR5X a propustností 153,6 GB/s. Modul o rozměrech 80 × 22 mm se doma zapíchne do slotu, kam by se jinak vešla NVMe SSD, a podle výrobce nabídne 160 INT8 TOPS; Firefly u komerční verze uvádí i 100 BF16 TFLOPS. Cena samotného 24GB modulu se ve Firefly e-shopech pohybuje mezi 1 199 a 1 299 dolary. Čip se už objevuje v hotových strojích: v notebooku Great Wall N90 Pro a v mini PC Lenovo AI Host P7.

Technologie stojí na druhé generaci SRAM compute-in-memory: část maticových výpočtů probíhá přímo v paměťových buňkách, čímž se šetří pohyb dat. I tak ale platí, že 153,6 GB/s je zhruba 6,6krát méně než u RTX 4090 (1 008 GB/s) a téměř dvanáctkrát méně než u RTX 5090. Levné to není ani softwarově: specializované akcelerátory potřebují konverzi modelů a vlastní optimalizace, kdežto Nvidii drží nad vodou CUDA a ekosystém jako llama.cpp. Lenovo P7 sice slibuje 80 GB paměti a modely až 125 miliard parametrů, ale jen 48 GB visí přímo na M50 a zbytek patří hostitelskému procesoru; v Číně stojí 17 999 jüanů.

V komentářích se nejvíc hlasů sešlo na naději, že M.2 je začátek nové éry: „Doufám, že tohle bude začátek GPU v M.2 formátu,“ píše u/TTbulaski. Hned pod tím ale přišla studená sprcha od u/Quick_Anybody_6522: „Paměťová propustnost 150 GB/s. Takže ne.“ A u/OvertaxedOne vidí potenciál v ceně a škálování: s nosnou deskou za 50 dolarů se do jednoho PCI slotu vejdou čtyři tyhle moduly a „až budeš mít dvojnásobnou propustnost a poloviční cenu, teprve budeme mít o čem uvažovat“.

Techničtější část diskuse počítá v tokenech za sekundu. u/TV4ELP odhaduje, že po odečtení bufferů a KV cache se do modulu vměstná asi 20 GB modelu: plně hustý model by dal zhruba 7 tokenů za sekundu, MoE se všemi experty v paměti čipu možná až 75, ale prefill zůstane „monstrózně pomalý“, protože je limitovaný výkonem. „Lepší než CPU. Když bude cena správná, může to být užitečné pro starší nebo slabší stroje,“ shrnuje. u/crusaderky to staví vedle sebe do tabulky: osm modulů LM50 s 192 GiB a 1,2 TB/s za 10 400 dolarů proti dvěma RTX 6000 se stejnou kapacitou, 3,6 TB/s a cenou 32 000 dolarů.

Jiní vidí jen další NPU a přirovnávají modul ke kartě Google Coral Edge — „tohle bude zapomenuté stejně rychle,“ míní u/SeaRefractor. u/mawkzin tvrdí, že to není produkt pro chatboty, ale pro vestavěná zařízení, třeba kamery s malým modelem, a na trhu je tohle dlouho. u/sidjohn1 ale upozorňuje, že „13 W, 24 GB, 100 TFLOPS, to je úroveň M řady“ — a závist by podle něj neměla směřovat jen k Nvidii, ale i k Applu.

Z čísel vyplývá, že M50 Nvidii neohrožuje: za hlavní zisk se dá považovat to, že lokální AI může mít úplně jinou hardwarovou podobu než tradiční grafické karty — tedy nový typ modulu do M.2 slotu, který se hodí spíš pro nepřetržitě běžící domácí server než pro herní stůl.
