# 1yupqx3
**H3 Vanish Anything: LoRA maže z videa jmenované objekty**

r/StableDiffusion · u/Plenty_Big4560 · 27. 12. 2026, 11:52 · 1005 bodů / 82 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1yupqx3/)

MiniMax H3 má novou LoRA s názvem H3 Vanish Anything, která z videa odstraní to, co v promptu jmenujete. Stačí napsat větu typu „Remove the red smoke“ a předmět zmizí — funguje to na lana, kouř, jiskry, prach, sníh, bubliny, lidi i na psa s vodítkem. Autor u/Plenty_Big4560 tvrdí, že to zvládne bez rotoscopingu a bez clean plate. Model je zveřejněný na Hugging Face (huggingface.co/subash/H3-Vanish-Anything) a inspirací mu byla LoRA Obscura Remova pro LTX od WepeNerda.

Že výsledky nejsou jen dohra se cvičnými záběry, autor podkládá tím, že vstupní záběry v ukázce jsou skutečné footage, které nikdy nebyly v trénovací sadě. Výstupy v ukázkovém videu jsou generované MiniMaxem H3 s jeho LoRA.

Nejvyšší skóre v diskusi posbíral údiv u/Puzzleheaded_Ebb8352: „Je šílené, co už dnes jde. Představte si, co bude za pět let.“ Hned za ním se objevila otázka, kterou asi čekal každý — u/Ill-Ant-9489 napsal stručně „Remove clothes?“ Odpověď přišla od u/diond09, který hlásí, že klip 1056 × 658 o pěti sekundách trval těsně pod 19 minut, a dodává: „A ano, gooneři — funguje to. 😄“

Většina diskuse se ale točí kolem jedné věci: že to H3 umí i bez LoRA. u/ExpressionComplex121 se ptá, proč je LoRA vůbec potřeba, když ho na tohle používá sám, a u/blaou tomu přikyvuje: „bruh, tohle už v pohodě funguje s výchozím workflow a bez lory.“ Autor na to odkázal na rozbor tréninku na h3-vanish-anything.akasubaz.workers.dev. Dotazy na trénování přišly i od u/FinAdda a u/ujah, kteří chtějí vědět, jak se taková LoRA dá vůbec natrénovat lokálně a bez specializované sady. u/dentino_F zároveň vyjmenoval otázky, které by ho zajímaly: kolik bylo párů (zmiňuje 971 a ptá se, zda to zkoušel i s méně nebo více), dělení do kategorií scén a přidávaných objektů, augmentace, Blender, odhad kamery i globální a lokální osvětlení.

Kreativní nápady obecně vítězí nad technickým přemítáním. u/thuanjinkee by z toho udělal filmovou verzi „Garfielda bez Garfielda“, u/Ultradad57 chce „odstranit black snape z HBO Harryho Pottera“, u/muzaffer22 s nadsázkou plánuje: „Insane! Budu chodit po ulicích a nebude tam nikdo.“ u/clerveu to shrnul jako černou magii a přiznal, že si H3 interně přezdívá „Ron Burgandy“ Minimax kvůli chvílím, kdy mu v promptu zůstalo nechtěné slovo a model ho poslušně vykreslil. Technicky zaměřené dotazy mířily k jemnějším případům: u/EbbNorth7735 se ptá, co se stane, když se má odstranit jen skateboard, u/toooft zase co s částmi objektů, třeba pneumatikami z auta nebo paží člověka. u/BountyMakesMeCough chce vědět, jestli je LoRA kompatibilní s Turbo lorou.

Za vším stojí jednoduchá myšlenka s velkým důsledkem: přestat muset video maskovat a čistit a místo toho napsat, co tam být nemá — a model to vezme doslova.
