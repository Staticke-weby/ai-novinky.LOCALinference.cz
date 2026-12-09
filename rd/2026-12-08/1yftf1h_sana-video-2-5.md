# 1yftf1h
**Nvidia vydala váhy Sana-Video-2.5 se zvukem**

r/StableDiffusion · u/sareewala · 8. prosince 2026, 10:41 · 501 bodů / 112 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1yftf1h/)

Nvidia zveřejnila na Hugging Face váhy modelu Sana-Video-2.5, který generuje video i synchronizovaný zvuk v jednom modelu. Architektura `SanaVideo25` má 16 miliard parametrů — 14B pro videoproud a 2B pro audioproud, dohromady 16 917 427 648. K dispozici jsou váhy základního modelu i few-step destilátu odvozeného z MiniMax-H3, a to pod licencí Apache 2.0, byť použité komponenty si nesou vlastní podmínky.

Z technického popisu: textovým encoderem je Qwen3-VL-4B se šesti vrstvami skrytých příznaků a až 1024 tokeny, video VAE pochází z LTX-2.5 (komprese 8×32×32, 128 kanálů) a audio VAE z MiniMax-H3 (32 kHz stereo, 40 latentů za sekundu). Videopáteř míchá lineární a softmaxové vrstvy v poměru 3 : 1, audiostream má 40 vrstev a s každou vrstvou videa si vyměňuje informace přes cross-attention zarovnanou na fyzikální čas. Výstup je 1344 × 768 při 24 FPS, v délkách 5, 10 nebo 15 sekund, se stereofonním zvukem. Řeč model zvládá anglicky a čínsky, vstupem je prompt s volitelnou strukturou záběrů, dialogy a popisem zvuku a hudby. Základní model jede na 30 kroků, few-step verze na 8 nebo 4 krocích bez CFG.

Diskuse se ale hned stočila k tomu, co model předvedl. Nejvýše hodnocený komentář u/grinr to shrnul bez okolků: „Nechci rejpat, ale to video je dost špatná ukázka." U/Superb-Painter3302 přidal, že Nvidia s miliardami na trénink vyprodukovala „strnulý a nekvalitní" výsledek — „další mluvící hlavy pro reklamy na Facebooku pro mámy. Bez života, bez emocí, umělá kůže." Objevily se i poznámky, že model vypadá, jako by byl deset let starý, a u/addandsubtract si všiml, že „letadla letí pozpátku".

Proti tomu stojí druhá nejhlasitější linka: samotný fakt, že váhy vyšly. „Vždycky je super vidět další open-weight video model. Velký respekt týmu, že to vůbec dodali. Těším se, co s tím udělá komunita kolem ComfyUI," napsal u/Broad-Imagination-49. U/JonnyBrain připomněl, že Wan a Seedance začínaly podobně, a varoval, že Wan kvůli negativní odezvě už otevřené váhy nevydává. U/Upper-Reflection7997 to rozvedl: soutěž pro MiniMax H3 je vítaná, protože po prvním nadšení vidí jeho limity, a je unavený ze „snake oil" nabídek — turbo LoRA číslo 2563, přehnaných VAE finetunů a workflow zamčených za Patreonem.

Věcnější hodnocení přišlo od u/RuprechtNutsax: model konkuruje hlavně rychlostí, je „v podstatě rychlejší než LTX", ale hlasy znějí „brutálně roboticky"; zajímavá je prý podpora prvního a posledního snímku. Několik lidí se ptalo na reálné nasazení — u/tofuchrispy zajímalo, jak model využít pro realtime interaktivní video, u/Salt-Zebra-306 na nativní podporu v ComfyUI. U/Atlas-3I odhadl velikost na „velmi malých, asi 8 GB ve FP4".

Zůstává tak rozpor, který provází skoro každé open-weight video vydání: technicky ambiciózní model s rychlým few-step režimem a otevřenou licencí, jehož uváděcí ukázky komunitu spíš odradily než nadchly.
