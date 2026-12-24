# 1yrko46
**Google vydal experimentální Model Specializer, agenta na úpravu modelů na vlastních datech**

r/LocalLLaMA · u/HolidayBit143 · 23. prosince 2026, 05:46 · 692 bodů / 47 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yrko46/)

Google Research představil Model Specializer, experimentální autonomní agentní systém, který má doménovým expertům umožnit přizpůsobit LLM na jejich vlastních datech — automatickou kontrolou dat, optimalizací promptů a fine-tuningem. K dispozici je článek na arXiv a formulář pro early access k výzkumnému náhledu. Tým vycházel z toho, že experti z biomedicíny, práva nebo veřejné politiky mají hypotézy, ale bez strojově-učících týmů je nestihnou otestovat včas.

V simulovaném prostředí systém prošel 13 datasety a na všech 13 zvolil správné postupy jako oddělení trénovacích a testovacích dat nebo vhodnou metriku. Na pěti hlavních úlohách zlepšil výsledky v 76 % běhů, průměrně o +11,7 procentního bodu u open-weight modelů (MedGemma 1.5 4B, Gemma 3 4B) a o +7,5 bodu u API modelu Gemini 3.1 Flash Lite; když ladění nepomohlo, systém sám nechal netrénovaný základ. Pracovní postup zvládl v průměru za méně než 1,5 hodiny a asi v pěti konverzačních krocích. Klíčovou součástí je nezávislý Auditor Agent, který každé tvrzení o zlepšení ověřuje proti výstupům kódu v sandboxu — ve 150 simulovaných bězích s tří typy uživatelů snížil míru selhání ze 14,7 % na 5,3 %.

Diskuse se ale ze všech stran vrací k jedné věci: čerstvým zprávám o tom, že Anthropic podobnou práci omezuje. Komentář se 253 hlasy od uživatele u/waste2treasure-org to shrnul stručně — „pěkná změna poté, co jsme slyšeli, že Anthropic omezuje přesně tuhle práci“ — a u/SOCSChamp podotkli, že doufají, že „se ostatní laby distancují od anthropicovských blbin“. Ještě o krok dál šel u/ResidentPositive4122: „Možná to ant může použít na opravu svých Claudn't modelů.“

Načasování části vlákna přišlo jako promyšlené. Uživatel u/SaltFrog poznamenal, že Google nejdřív vydal „Neon, úžasný opus-level model“ a hned potom agenta na ladění modelů, a soudí, že Google viděl tržní příležitost. Jiný napsal, že „Anthropic vytahuje žebřík, zatímco Google otevírá dveře a podává ruku“. Kolem toho se točí i nadšení z budoucího Gemma 5 a jeden uživatel hlásí, že téhož dne zrušil předplatné Anthropicu.

Kdo zůstává skeptický, má technické výhrady. u/thomheinrich i u/lukasgravel připomínají, že 76 % pochází z vlastních benchmarků Googlu a u experimentálního produktu by se vyplatilo počkat na nezávislé přeměření. u/mr_andrey_isachenko řeší, jestli systém exportuje použitelné otevřené váhy nebo LoRA recepty pro lokální modely, protože autonomní smyčka ladící na stejném interním harnessu se na tyto evaluace „celkem rychle přeučí“. A u/Aamir-Herbalist míní, že automatický fine-tuning zní dobře na papíře, ale nejtěžší část je pořád vyčistit okrajové případy v datasetu — agent neuhádne specifickou obchodní logiku, dokud stejně nestrávíte tolik času psaním evalů.

Nejvýše hodnocenou reakcí je nakonec jen obrázková vsuvka, kterou nasdílel u/NandaVegg (293 hlasů). Vedle ní se lidé ptají i na praktickou stránku: jestli půjde stejnou cestou vyladit Qwen, Mistral nebo Muse, a co z toho Google vlastně má. Odpověď vlákna je jednoznačná — hlavně že to dělá někdo jiný než ten, kdo zrovna přitahuje šrouby.

Pro čtenáře je asi nejužitečnější vědět, že Model Specializer je zatím jen výzkumný náhled s omezeným early accessem a čísla jsou z interních testů Googlu; na trhu ale vzniká viditelný rozdíl mezi laby, kteří agentní ladění modelů otevírají, a těmi, kteří ho zavírají.
