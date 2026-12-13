# 1yj0t8e
**Dva roky čínských open modelů na špici. Leaderboard to spočítal**

r/LocalLLaMA · u/jakecoolguy · 12. prosince 2026, 11:22 · 400 bodů / 53 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yj0t8e/)

Autor postavil otevřený leaderboard whatmodel.sh a z něj vytáhl graf, který ukazuje, že nejlepší otevřený model je podle publikovaných benchmarků dva roky v řadě čínský. Každý bod v grafu přitom není jeho odhad — pochází z publikovaného výsledku benchmarku s odkazem na zdroj. Databáze má 46 066 výsledků z 1 312 benchmarků a 1 123 zdrojů; samotný graf používá jen textové modely, tedy 19 868 výsledků u 1 294 modelů na 626 benchmarcích.

Rozdělení zdrojů je podle autora klíčové: 12 228 měření pochází od nezávislých evaluací — od papers, jejichž autoři modely sami spouštěli (převážně CC BY práce z ACL Anthology a arXiv), přes Epoch AI, dataset LMArena, EvalPlus až po harness EleutherAI. Zbývajících 7 640 jsou čísla, která laboratoře vykazují samy za sebe, a v datech jsou označená jako lab-reported. Dataset je pod CC BY-SA 4.0, skórovací kód pod MIT a u každého čísla je zaznamenaná i licence zdroje.

Právě tady se zlomila hlavní linka diskuse. Uživatel cicygo upozornil, že 7 640 z 19 868 bodů je lab-reported, takže část pořadí odráží jen to, kdo publikuje víc evaluací vlastního modelu: „Jedna laboratoř, která si pustí 40 benchmarků na sebe, má 40 pokusů dostat se na vrchol. Přepočítej to na nezávislých 12 228 a tomu dvouletému tvrzení bych věřil mnohem víc." Jeho komentář skončil s nulovým skóre, ale míří na nejzranitelnější místo celého grafu.

Druhá linka je o tom, co vlastně znamená „být nejlepší". Roman53275 namítá, že otevřené modely pořád zaostávají za Opus 5.5 (myšleno verze před listopadovým nerfem): „V některých jednotlivých úlohách jsou blízko, ale u těžkého reasoningu s mnoha kroky je tam pořád obrovská mezera." Jeho osobní práh je přitom nízký — model na úrovni Opus 5.5 by mu stačil a nic silnějšího by nepotřeboval. Lyelinn pod to podsouvá otázku, kterou řeší celé vlákno: když Ant potvrdil, že na trénink Opus 5.5 nepotřeboval tolik computu, mají snad jinou magickou přísadu, nebo jsou jejich laboratoře až tak lepší?

Nejostřejší protiargument přišel od NanoSputnik: „Takový graf superiority si vyvibujete z čehokoli, ale Qwen 4 pořád neumí mluvit přirozeným jazykem, aniž by každý druhý odstavec nevsypal náhodnou čínštinu nebo engrish." Dodal konkrétní případ — 120 tisíc tokenů na výčet významných rodáků z města, jehož údaje jsou na Wikipedii v padesáti jazycích, zatímco GPT 6 Luna stejný úkol zvládne pod deset tisíc tokenů a s lepším výsledkem.

Ozval se i pochybovač o datech: DeepOrangeSky považuje za „trochu divné", že Gemma-2 9B IT SimPO stojí v žebříčku nad GPT-4o. FatheredPuma81 má zase pocit, že uzavřená část grafu je vychýlená ve prospěch ChatGPT, protože starší diskuse doporučovaly na kódování Opus, a MasqueradeDark to shrnul hořce: „Takže nejlepší open source model, který teď máme, je ekvivalent gpt 5 pro?! Smutné."

Zůstává otázka, kterou graf neřeší: jestli je dvojleté čínské prvenství vlastnost modelů, nebo vlastnost toho, jak se otevřené benchmarky publikují.
