# 1yib3nr
**MPEG-Diffusion: Roblox zveřejnil generování videa ve smíšeném rozlišení**

r/StableDiffusion · u/Total-Resort-3120 · 11. prosince 2026, 14:08 · 338 bodů / 36 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1yib3nr/)

Roblox Research představil MPEG-Diffusion, metodu generování videa, která části obrazu zpracovává v různé kvalitě podle toho, kde je to potřeba. Název odkazuje právě na tenhle princip: výpočet se soustředí tam, kde ho divák pozná, a jinde se šetří. Autoři kromě projektové stránky zveřejnili kód na GitHubu i váhy na Hugging Face, takže metoda není jen papírová ukázka.

Hlavní otázka, kterou vlákno řeší, je praktický dopad na současné video modely. Uživatel u/robertwellesley se ptá, jestli tím odpadne takzvaný problém malých tváří u modelu H3 — tedy nutnost dohánět obličeje postprocesem a pouštět workflow v „nesmyslně vysokých rozlišeních". u/No-Educator-249 to považuje za významný posun: metoda by podle něj mohla vyřešit slabinu Minimax-H3, konkrétně rozmazávání a duchování v dynamických scénách a deformace vzdálených obličejů.

Nejvíc hlasů ale dostala kratičká poznámka u/Powerful_Evening5495: „někdo zavolejte týmu minimax". Ve stejné větvi pak nabízí pomoc s výpočetním výkonem u odkazu na `johndpope/MiniMax-H3-MPEG-Diffusion` na Hugging Face — někdo tedy už zkouší metodu nasadit přímo na H3. To odpovídá i dotazu u/purelawan, jestli jde o samostatný checkpoint, nebo o něco, co se dá posadit na existující video model jako LoRA nebo trik v sampleru. Sám si odpovídá, že repozitář vypadá jako samostatný checkpoint.

Stejný uživatel narazil i na slabé místo celé myšlenky: jak se oblasti s vysokým rozlišením vybírají. „Je to automatické — obličeje, pohyb, cokoli, co model považuje za důležité — nebo mu můžete předat masku?" ptá se. U malých tváří v širokých záběrech je to podle něj celá otázka: když model rozhoduje sám a v prvních snímcích se splete, obličej se pořád rozmaže. u/MandyKagami posouvá úvahu dál k produkci a chtěl by rozšíření pro chroma key, které by oddělilo pozadí od popředí, aby se výpočet dělil podle priority — tuší ale, že by to vyžadovalo nový formát videa s průhledností.

Část vlákna zůstává u údivu nad tím, kdo za tím stojí. u/Derefringence: „Proboha, tohle je od THE Roblox Cloud org? Stejní lidé jako ta hra?" u/pablocael upozorňuje, že výsledné rozlišení je sice nejjemnější mřížka, ale ne množství informace, a zajímá ho, jestli by šlo najít efektivnější reprezentaci pro ukládání pixelů. Jiní tipují základ: u/alerikaisattera to označuje za „Wan mod" a u/DelinquentTuna dodává, že Wan je dar, který pořád dává. u/EirikurG se pak ptá na to nejpraktičtější — snižuje to spotřebu paměti, nebo jen zlepšuje určité části výstupu.

Pro čtenáře je podstatné, že jde o zveřejněnou metodu s kódem i váhami, ne o slib. Jestli ale vyřeší rozmazané obličeje v pohybu, ukáže až to, jak dobře si model vybírá, kde si má připlatit výpočtem.

[Zpět na index](00-index.md)
