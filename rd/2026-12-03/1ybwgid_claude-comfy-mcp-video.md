# 1ybwgid
**Claude přes Comfy MCP řídil celou produkci videa lokálně**

r/StableDiffusion · u/luckyyirish · 3. prosince 2026, 16:11 · 393 bodů / 51 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1ybwgid/)

Claude dokázal od psaní promptů přes spouštění úloh až po střih a efekty odřídit celou produkci krátkého videa. Stačilo ho propojit s lokálním ComfyUI přes Comfy MCP a všechny modely běžely na autorově GPU. Uživatel u/luckyyirish přiznává, že byl zpočátku skeptický, ale výsledek ho překvapil — sám prý hlavně režíroval, kontroloval a vybíral, co se mu líbí.

Pipeline měla několik fází. Claude nejprve napsal dávky po padesáti nápadech na záběry, každý nechal dvakrát vygenerovat přes MOSS-Image a ponechal verzi, kterou vyhodnotil jako lepší. Následovalo image-to-video přes MiniMax H3, do kterého se pouštěl úsek písně, aby se lidé hýbali do rytmu. Po každé dávce autor dostal HTML stránku k recenzi, klipy označoval palcem nahoru nebo dolů a přidával poznámky; Claude podle toho přepsal další dávku. Po pěti kolech tak vzniklo kolem 220 klipů a 108 vybraných záběrů. Ve fázi ladění vzhledu model nacvičil několik střihových stylů jako testovací reel — trhaný papír, samolepky, halftone, zine a film gate — a autor zvolil papírový cut-out. Střih pak Claude postavil na mattes z Florence-2 a SAM 2.1.

Diskuse byla převážně nadšená. U/addictiveboi napsal, že jde o „naprosto cool" věc a že generování videa s takovými workflow „fakt divočí". U/doomunited ocenil styl a dodal, že „claude a h3 je šíleně dobrá kombinace". U/llama-of-death zmínil vlastní open-source systém Guaardvark, který řeší stejný tok pomocí Film Crew pro záběry a Cast Library pro konzistenci postav. Nejvýše hodnocený komentář ale přišel od u/Significant-Baby-690: „Takže bastlení s AI nám krade AI!?" — narážka na to, že autorovu práci převzal model.

Řada lidí se ptala na praktické detaily. U/HamWallet1048 přiznal, že vůbec nevěděl, že Comfy MCP existuje, a sháněl zdroje k nastavení. U/Electrical_Sand218 chtěl vědět, jestli MCP funguje jen s Claudem, nebo i s GPT či lokálním agentem, a zároveň otevřel otázku, zda by metoda udržela konzistenci a opakující se postavy místo zkoušení jedné generace za druhou. U/TracerBulletX popsal odlišný přístup: nechal Claude přepsat veškerou inferenci pro text, obrázky i video do Rust binárek s nativním CUDA a vše zabalil do kontejnerů, takže může spouštět tolik paralelních workerů, kolik je ochotný zaplatit. U/Noeyiax zase doporučoval vlastní webový střihový engine srozumitelný pro LLM a lokální nástroje jako hunyuan foley, yue2 nebo krea2.

Cena a hardware byly dalším tématem. U/joshvanpraag v diskusi citoval údaj „asi 6–7 minut na klip na 96GB kartě" a dodal: „Každý model běží lokálně“ zní jinak, když lokál stojí asi 8 500 dolarů. U/theRealLongJon i u/Seyi_Ogunde se ptali, jaký stroj je potřeba, jak dlouhé byly rendery a jaký byl odhad nákladů. Ne všichni byli nadšení: u/OldWispyTree s mínusovým skóre napsal, že ho baví, že se autor baví, ale výsledek „není dobrý, a dost očividně AI".

Zajímavé je, že největší část práce neodvedl člověk u klávesnice, ale režie, výběr a vkus — tedy přesně to, co se u AI produkce často ztrácí.
