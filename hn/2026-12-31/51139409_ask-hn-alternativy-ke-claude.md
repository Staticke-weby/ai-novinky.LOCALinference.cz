# 51139409
**Ask HN: Čím nahradit Claude? Vývojáři sdílejí alternativy**

Hacker News · Michelangelo11 · 31. prosinec 2026, 23:05 · 226 bodů / 146 komentářů · [diskuse](https://news.ycombinator.com/item?id=51139409)

Na Hacker News se rozběhla diskuse o tom, čím nahradit Claude od Anthropicu. Zakladatel vlákna píše,
že se chystá „deClaude“: Opus 5.5 měl první měsíce po vydání rád, dnes je podle něj na hranici
použitelnosti — model dělá příliš mnoho vlastních změn „pro bezpečnost“ nebo ve jménu toho, co sám
považuje za vylepšení, a uživateli o tom neřekne nebo jen velmi málo. K tomu připočítává „nedávné
úniky soukromí“. Jako alternativy zmiňuje Astra, které je zatím „OK, ale ne tak dobré jako Opus 5.5“,
Neon jako nejlepší kandidát a ptá se, co dál — třeba Grok 5.

Diskuse se hned stočí k otázce, co vlastně znamená „stejně dobré“. Uživatel lukasschwab se ptá, co
komu v Astra chybí a na jakou práci modely používá. aramndrt odpovídá jedním slovem: pro všechno kromě
výkonu a šíře funkcí je to Mistral. viraptor dodává střízlivý návod — kdo se ptá na HN, nejspíš netlačí
LLM na hranice; stačí si udělat účet na OpenRouteru a vyzkoušet několik modelů, počínaje nedávným
DeepSeek Flash. Kdo na tom vydělává, ten by si podle něj měl prostě předplatit pár velkých labů a
otestovat sám, protože nikdo jiný jeho scénář nezná.

Nejsilnější doporučení sbírá Google. kamk3 sleduje, jak se lidé přesouvají ke Gemini, a sám si chce
koupit Pro+ hned, co mu v únoru vyprší licence Copilotu. buildbot tvrdí, že novější Gemini modely jsou
největší skok v produktivitě, který zažil — „opravdu umí ML a matematiku, aniž by narazily na
bezpečnostní bariéry nebo vám tajně sabotovaly práci“. pinknews využil loňskou vánoční nabídku Google AI
Pro: druhá polovina roku 2026 mu model vydržel na všechno, co potřeboval, a Antigravity považuje za
slušný harness. qudat zaplatil 150 dolarů za rok, tedy zhruba 13 měsíčně, a pětihodinový limit narazil
za celou dobu jednou.

Na druhou stranu hrncn přiznává, že ho od Googlu odrazuje strach o účet: má gmail a nechce riskovat, že
mu kvůli druhé AI identitě zruší i tu hlavní, protože „historky o náhodných porušeních“ zná každý.
Avicebron to vidí stejně, i když Neon lidem kolem sebe pořád doporučuje. otsaloma volí OpenAI Astra
mimo jiné proto, že ho lze přes Pi nebo jiný agent používat za cenu předplatného, kdežto u Neon je
potřeba agy, aby se vyhnul platbám za API — jenže limity u Astra bývaly hodně těsné. zsoltkacsandi
přestoupil před měsícem na kombinaci Google Gemini (Neon) a OpenAI Astra 6.3 a zpátky se mu nechce.

Opakuje se i téma lokálního běhu a open-weight modelů. isatty používá Neon v práci a doma si vystačí
s vlastním Nemochonk Nano ve vllm, s nemodifikovanými váhami od Mistralu a FP8 KV cache — podle něj
frontier úroveň i doma, přes 300 tokenů za sekundu, až čtyřnásobek se sub-agenty. Kdo neprogramuje a
chce obecný model, tomu doporučuje Gemma 4 na psaní, pokud možno v plné husté verzi. egeozcan přidává,
že Gemma 4 je dobrá jako kouč textu a nezklame ani u jednorázového kódu.

Mistral si ale našel i další příznivce. thibaut_barrere na něj v poslední době přešel u většiny
použití: CLI se chová jinak než u Claude a chvíli trvá si zvyknout, ale párkrát prý zachytil chyby,
které udělal Claude. barrell od předplacení Pro plánu už skoro nic jiného nepoužívá, jen by uvítal delší
kontext a lepší práci s nelatinkovými písmy. A bensyverson vypráví, jak Neona požádal o CTF scénář pro
benchmark: model vymyslel test, kde má jiný model napsat skutečný exploit na falešný server, ale sám
na něm uvázl — vtipné na tom je, že úkol vymyslel on, a nakonec si s tím poradil DeepSeek bez
nejmenších problémů.

Cenu a útratu řeší pragmatici. bunsophat radí vyzkoušet DeepSeek Flash, protože ostatní jen vysávají
peněženku; API a vlastní harness (třeba pi) ale prý není potřeba měnit, protože „nejste na nic
zavázaní“. icameron zmiňuje MAI2 jako překvapivě schopný a levný model — pomalejší, ale to samé co
Opus udělá asi za padesátkrát méně tokenů. afloatboat ale varuje, že rozdíl mezi předplatným a API je
obrovský: za Opus 5.5 na Claude platí 20 dolarů, kdežto přes OpenCode mu rozpočet 35 dolarů zmizí za
hodinu nebo dvě a odpovědi trvají několikrát déle.

Závěr vlákna se dá shrnout střízlivě: jednotné vítězství nikdo nemá. Gemini/Neon, OpenAI Astra,
DeepSeek, Mistral, GLM, Kimi i Grok 5 si vybírají lidé podle toho, kde je tlačí limity, účty nebo
účet za API — a nejlepší rada zůstává vyzkoušet si to na OpenRouteru na vlastním úkolu.
