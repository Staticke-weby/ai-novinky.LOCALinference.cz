# 1yg37j3
**Od 100 tisíc tokenů k milionům. Kontextová okna rostou**

r/LocalLLaMA · u/dr_lm · 8. prosinec 2026, 18:36 · 1084 bodů / 157 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yg37j3/)

Před dvěma a půl lety oznámilo Anthropic rozšíření kontextového okna Claude z 9 tisíc na 100 tisíc tokenů, tedy zhruba 75 tisíc slov. Do modelu Claude Instant se tehdy vešla celá Velká Gatsbyho (72 tisíc tokenů) a stačilo změnit jednu větu, aby ji model v textu našel — odpověděl za 22 sekund. Dnes stojí na stejném místě Qwen4: do jeho okna se vejde čtrnáct kopií stejné knihy a v testech „jehly v kupce sena" si vede lépe než tehdejší Claude Instant, navíc třetinově rychle.

Právě na tom staví autor příspěvku u/dr_lm. Připomíná, že tenkrát šlo o technologickou senzaci — dnes je 100 tisíc tokenů spíš spodní hranice. Qwen4 zvládne milion tokenů a komentáře se shodují, že za poslední rok se toho změnilo víc než za předchozí tři.

Nejvýše hodnocená reakce je krátká: „Je fakt šílené, jak daleko jsme se za poslední rok dostali," píše u/fatty8me2. u/FullstackSensei k tomu dodává ironicky, že „lidé přesto říkají, že pokrok stagnuje nebo se zpomalil". u/Raredisarray to shrnul do jedné věty: „Sakra divná doba na žití."

Praktičtější linka přichází od lidí, kteří velký kontext používají denně. u/silverud po několika dnech testování Qwen4 35B uzavírá: „Když jednou ochutnáš milionový kontext, už se nedá vrátit." u/Bjornir90 to potvrzuje vlastní zkušeností — 200 tisíc tokenů naplnil za dvě minuty poznámkami z tažení TTRPG a přepisy, a dodává, že „je vtipné, jak málo je dnes 100 tisíc". u/human_bean_ vzpomíná, že kdysi mu 4 tisíce tokenů připadaly úžasné, a u/Eyelbee přiznává, že „kdysi myslel, že 8 tisíc je dost a nikdo realističtěji víc potřebovat nebude".

Otázka lokálního nasazení se v diskusi řeší dost konkrétně. u/mr_andrey_isachenko vysvětluje, proč to není jen o velikosti paměti: 30 ze 40 vrstev Qwen4 tvoří lineární attention s pevným stavem, takže milionový kontext téměř nenafukuje KV cache oproti hustým modelům z roku 2023. I tak má u/Poprouter problém — „VRAM mi brečí dřív, než začnou hrát roli samotné váhy", a kvantizace cache je pro něj jediná záchrana. u/Forward_Jackfruit813 srovnává svůj Strix Halo: dřív na něm Gemma 31B běžela kolem 6 tokenů za sekundu, dnes 125B QFN zvládá 50. u/notlongnot si milionový kontext Qwen4 35B MoE při ~100 tokenech za sekundu pochvaluje jako „Dorothy doma, než přišla bouře".

Nechybí ani distance od nadšení. u/FMC_Speed upozorňuje, že „lokální modely jsou pořád 6–12 měsíců za špičkou" a u/Radiant_Cheesecake19 by rád viděl, „jaký je rozdíl v cenzuře". A nejlepší vtip přišel od u/Aggravating-Push-207: „Claude Instant šel první, aby Claude mohl přečíst celý repozitář a 40 minut se hádat sám se sebou o středníku."

Pro čtenáře z toho plyne jednoduché poučení: to, co bylo předloni technickým zázrakem, je dnes parametr v tabulce — a u lokálních modelů se hranice posouvá rychleji, než by čekal kdokoli, kdo si ještě pamatuje 4 tisíce tokenů.
