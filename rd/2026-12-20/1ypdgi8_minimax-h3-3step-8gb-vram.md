# 1ypdgi8
**MiniMax H3 zvládne video na 8 GB VRAM ve třech krocích**

r/StableDiffusion · u/Creative_aidumpster · 20. prosinec 2026, 13:13 · 771 bodů / 138 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1ypdgi8/)

Autor příspěvku představil **3-Step Mixed Model** postavený na MiniMax H3 — kompromis mezi rychlostí a kvalitou určený pro generování koherentního videa i na grafice s 8 GB VRAM. Vzniká při tom jako součást jeho node pro „nekonečně dlouhá videa“, pro která naléhavě potřeboval lehký a rychlý model. Ukázkové video se podle příspěvku vygenerovalo v jednom průchodu za 1 053 sekund (zhruba 17,5 minuty) na RTX 5050.

Model je k dispozici jako NVFP4 soubor `H3-3STEP-NVFP4.safetensors` na Hugging Face a k němu testovací workflow na Pastebin. Postava v ukázce vznikla v Krea2 a v repozitáři je i „slušnější“ verze videa pro jemnější publikum. Příspěvek je označený jako Workflow Included.

Diskuse se ale hned stočila jinam. Nejvýš vyskočil komentář u/smeg0r s pouhým „GOON IS LIFE“ a postupně se k němu přidaly další narážky na to, k čemu autor video nejspíš využije — u/HotUKTakes napsal, že „vím, jaký jsi člověk. Já jsem taky“, u/patricious prohlásil autora za potvrzeného srbského goonera a u/CodeAnguish dodal, že on sám ho „na to, víte co“ nepoužívá, ale na jiné věci je podle něj výborný a „co jsi tam provedl za čarodějnictví, to vyšlo skvěle“. u/MrUnoDosTres přišel s věcnější výhradou: „Zvuk je to, co prozradí, že je to AI.“

Praktičtější linku otevřel u/_led27_ dotazem, jestli to půjde spustit i na řadě RTX 40/30, která nemá podporu FP4 — a zároveň kvalitu pochválil. Na to reagoval u/lokkenjp s tipy: kvantovaný textový enkodér je pro malé VRAM podle něj nutnost, protože Qwen3VL je „monstrum“ a v stísněné paměti se umí dlouho nahřívat; přiložil odkaz na svůj repozitář s optimalizovanými Qwen3VL enkodéry. Místo tří kroků doporučuje dvoufázové workflow s vyšším počtem kroků, což prý přidá jen nepatrně času.

Otázka paměti se vrací opakovaně. u/Crafty_Aspect8122 se zeptal „Kolik RAM?“ a u/jbqjunior odpověděl, že je potřeba alespoň 32 GB systémové paměti. u/Samuraiizen_Studio to ověřil na 5060 Ti 16 GB a 32 GB RAM s autorovým testovacím workflow: tři referenční obrázky a 10sekundové video mu zabraly 4 minuty 19 sekund se startovacími parametry ComfyUI `--fast --fast-disk --use-ck-attention` — a ptal se, jestli něco nedělá špatně. u/raduque se zase divil, jestli autor opravdu vygeneroval 47 sekund v jednom průchodu. Majitelé RDNA2 nebo notebookových 4060 s 8 GB se ptali na svou sestavu, odpověď v diskusi nezazněla.

Zpráva je tedy dvojí: MiniMax H3 se dá rozchodit i na 8 GB, ale počítejte s delším čekáním, 32 GB RAM a chutí hledat kompromis mezi počtem kroků a kvalitou.
