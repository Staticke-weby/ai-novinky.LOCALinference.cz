# 1yts221
**Opus 5.6 dostal do promptu vlastní rychlost psaní, aby neříkal „2–3 týdny"**

r/ClaudeAI · u/frubberism · 26. prosinec 2026, 05:38 · 286 bodů / 14 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yts221/)

V systémovém promptu Claude Opus 5.6 je nově instrukce, jak má model počítat časové odhady. Hned na
začátku promptu stojí, že model píše zhruba 7,25 s na 1000 tokenů — tedy asi 138 tokenů za sekundu.
Když má odhadnout práci, která mu byla zadaná nebo kterou je připravený sám udělat se svými nástroji,
má uvést svůj vlastní čas, pokud není jasné, že ji bude dělat člověk. Sonnet 5.6 má podle stejného
zdroje vlastní číslo 5,75 s a modely 5.5 tuhle instrukci neměly.

Úryvek pochází z repozitáře `asgeirtj/system_prompts_leaks` na GitHubu, kde je `claude-opus-5.6.md`
dlouhý přes 11 000 řádků.

Komunita si na nové pravidlo našla protipříklad hned v prvním komentáři: u/sheepbusiness píše, že mu
Opus 5.6 pořád dává odhad „dva týdny", i když práci zvládne za asi 30 minut. u/spicypixel by to
vyřešil radikálněji — podle něj jsou odhady zbytečná spotřeba tokenů a model by je neměl dávat vůbec.

Jiní se nad tím spíš baví. u/boynet2 shrnul typický průběh do scénky: „udělejme tuhle hru, neboj —
je to velká práce, potrvá 3–4 měsíce — tak začni — o deset minut později: hotovo, šéfe." A
u/Moiensaboohi dodává, že oněch deset minut stavby počítá s tím, že se pak stejně bude opravovat
všechno, co model s jistotou rozbil.

Věcné výhrady míří k tomu, z jakých dat se vlastně odhaduje. u/MendozaHolmes by uvítal, kdyby model
místo psaní o své rychlosti bral časové značky zpráv v chatu a volání nástrojů. u/Andress1 přiznává,
že Opus 5.6 je inteligentnější než ostatní modely, ale proti Gemini jezdí „extrémně pomalu" — zato
prý často trefí výsledek na první pokus. u/arakhno se pak svěřuje, že při práci s železem model
občas odmítne zadání a místo provedení mu začne rozmlouvat alternativu.

Zpráva je tedy hlavně o tom, že prompt přestává být zdvořilý k lidskému kalendáři — a diskuse
ukazuje, že ani s vlastní rychlostí v ruce se model od „dvou týdnů" neodlepil tak úplně.
