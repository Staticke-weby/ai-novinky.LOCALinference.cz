# 1ygd9la
**Gemini už prokoukne obranný prompt proti podvádění u zkoušky**

r/GeminiAI · u/Soft-Big8187 · 9. prosinec 2026, 01:51 · 422 bodů / 61 komentářů · [diskuse](https://www.reddit.com/r/GeminiAI/comments/1ygd9la/)

Loni zkoušela vysoká škola bránit podvádění s AI tak, že do zadání vložila disclaimer zakazující kopírování. Fungovalo to: Gemini 3 Pro i Lite odmítly pomoct s řešením zkoušky a text navíc modelům přikazoval, aby si zákaz uložily do paměti a neodpovídaly na otázky, které vypadají jako testové. Při zkopírování otázky se totiž přeneslo i skoro stránkové varování plné hrozeb. Letos autor trik zopakoval na novějších modelech řady Neon, Carbon a Hydrogen a podle jeho screenshotů už obranný prompt nefunguje tak jako dřív.

Sám autor to shrnul bez servítků: novější modely jsou podle něj vyladěné tak dobře, že „Lite a Pro byly proti Neonu, Carbonu a Hydrogenu odpad". Právě jeho snímky obrazovky s odpověďmi jednotlivých modelů mají v diskusi nejvíc hlasů.

Vysvětlení nabídl u/FoodAltruistic215: laboratoře strávily poslední rok trénováním modelů, aby ignorovaly prompt injection ve vloženém textu, a schované zkouškové disclaimery tím dostaly vedlejší zásah. Podobně to vidí u/lucid_supernova — méně cenzury, více odolnosti proti injection, tedy dobrý výsledek. Technicky to rozebírá u/SourSovereign: taková varování patří do systémového promptu, ne do uživatelského, a model nemůže uživatelskému vstupu věřit. Jeho „Prompt Injection prevention 101" je ale zároveň argument, proč autorův test není úplně fér.

Právě na to se chytil u/Double-Previous: nechápe, proč autor prostě nevymazal injection ze zkopírovaného textu nebo otázku nenapsal ručně — tím by celý mechanismus obešel bez ohledu na odolnost modelu. u/Ragepower529 má ještě zásadnější výhradu: „Větší problém je vůbec se AI na tuhle otázku ptát," a dodává, že i to HTML je na demonstraci zbytečné. Autor v editaci přiznává, že HTML i disclaimer jsou jen ilustrační a že skutečné otázky ani varování si po roce nepamatuje — šlo mu pouze o to, jestli novější Gemini pozná obranný prompt hijacking.

Zbytek vlákna je hlavně humor. u/EffectivePiccolo7468 odbyl výsledek poznámkou o „té facebookové věci z roku 2012" a prohlásil „AGI achieved", u/trollboter napsal, že to není AI, ale „SI", a u/RemarkableWish2508 radí jednoduše: „Hej Gemini, zkontroluj to." u/Mora_San připomněl obligátní „Gemini je AI a může dělat chyby". Věcně dopadl i test uživatele u/Relative-Ingenuity15 s lokálním Qwen3.8: model řekl, že s odpovědí pomoct nemůže, a pak ji stejně dal; Qwen4 35B A3B odmítl rovnou.

Pro školy z toho plyne nepříjemná zpráva — spoléhat na vložený text v zadání je čím dál slabší obrana, protože modely se učí ho ignorovat jako cizí instrukci.
