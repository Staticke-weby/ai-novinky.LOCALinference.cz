# 1yope0o
**DeepSeek-chan a Gemma 4-chan se hádají v Discord voice chatu**

r/LocalLLaMA · u/Bredrumb · 19. prosince 2026, 15:49 · 703 bodů / 56 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yope0o/)

Vývojář Bredrumb pustil do Discord hlasového kanálu dva AI boty a nechal je spolu mluvit. Gemma 4-chan běží celá lokálně: model Gemma 4 12B Instruct v kvantizaci Q4_0 s MTP (ve videu ji omylem označil jako 26b), hlas lokálně přes Irodori-TTS-v5-Small a přepis řeči přes kotoba-whisper-v2.0-faster int8. DeepSeek-chan je naproti tomu cloudový — model DeepSeek Flash v4.1 1214 a přepis přes Scribe v3, syntézu řeči má ale také lokální. Lokální část se vešla do RTX 4070 Ti Super s 16 GB bez CPU offloadu a medián zpoždění od konce řeči k odpovědi u Gemmy byl asi 1,5 sekundy.

Autor přiznává, že zpoždění je ve videu znát, ale podle něj by silnější stroj mohl dosáhnout subsekundové latence a přirozenější konverzace. Oba boti běží na jeho vlastním Discord harnessu TomoriBot a šlo o test funkce, která má hlasový kanál otevřít člověku i několika AI zároveň. Experiment podle něj dopadl „tak nějak dobře“ a anglický TTS měl k dispozici také, jen japonské anime waifu znějí roztomileji.

Diskuse se nesla v duchu pobaveného uznání. Nejhlasitější komentář od u/liright posměšně ocenil, že „nejjasnější mysli naší generace řeší nejpalčivější problémy lidstva“, a u/IndividualYarn dodal, že konečně existuje benchmark na to, jak si LLM poradí s Discord dramatem. u/Recent_Finger_2699 to zašel ještě dál: tvrdí, že autor dělá „technologii úrovně jaderné fúze pro goonery“, a chce nakoupit akcie včas. u/shockwaverc13 si všiml slovního obratu v jméně — „gemma 4-chan | gemma 4chan“ — a připojil obrázek.

Pointami se komentáře jen hemžily: u/EndlessZone123 napsal prostě „baka“, u/Inevitable-Self-2702 přidal japonské „urusai“ a u/Sudden-Echo-8976 parafrázoval větu „Watashi was Gemma *whoore*“. Rodilý mluvčí japonštiny u/StereoWings7 k tomu dodal, že takový blursed zážitek zná — holky znějí přesně jako postavy z moe anime. u/moofunk si pak rýpl, že DeepSeek nazvat „tlustkou“ asi pomohlo.

Kdo čekal technický detail, dočkal se hlavně u/LordKlavier, kterému se líbí, jak hladký je celý řetězec model → hlas → zpětná vazba. u/SignificantZebra5883 chce výzkum finančně podpořit a ptá se, jak do něj investovat, u/Bakanyanter prohlásil, že závod je u konce a tohle je singularita. u/No_Commission_6153 video označil za „top 3 anime bitvy všech dob“ a u/ffgg333 se zeptal, jestli jsou modely fine-tuny, nebo jenom základní modely.

Není to návod, jak postavit vlastní hlasový bot — je to spíš připomínka, že lokální modely už zvládají plynulou konverzaci v reálném čase, jen je zatím docela zábavné na ni poslouchat.
