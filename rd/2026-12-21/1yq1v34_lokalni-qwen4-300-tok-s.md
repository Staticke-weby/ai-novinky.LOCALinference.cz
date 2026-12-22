# 1yq1v34
**Domácí LLM na RTX 5070 Ti: Qwen4 35B přes 300 tokenů za sekundu**

r/LocalLLM · u/Dark_Joker0214 · 21. prosince 2026, 09:29 · 648 bodů / 224 komentářů · [diskuse](https://www.reddit.com/r/LocalLLM/comments/1yq1v34/)

Na běžném herním PC s Intel Core i5-12600KF, 32 GB DDR4 a jedinou RTX 5070 Ti s 16 GB VRAM rozjel uživatel u/Dark_Joker0214 lokální server s modelem Qwen4 35B A3B NVFP4, kontextem 262 144 tokenů a režimem uvažování „high". Původně mířil na zhruba 170 tokenů za sekundu při 232K kontextu, benchmarky ale ukázaly víc než 300. Autor to shrnul slovy, že nečekal „300+ t/s", a ptá se, o co celou dobu přicházel. Běží na enginu Basalt v0.10.0, s dedikovaným 2TB NVMe diskem a headless systémem Omarchy.

Nejdůležitější čísla jsou v benchmarkové tabulce. Při 232K kontextu dosáhl decode rychlosti 316 tok/s v jednom běhu a 385 tok/s v druhém, prefill se držel kolem 18 000 tok/s a první token přišel za necelých 13 sekund. Spotřeba vyvrcholila na 306 W a teplotě 69 °C, VRAM se zastavila na 14,91 GiB a systémová RAM na 27,13 GiB. Za prvních zhruba 7,5 hodiny provozu server zvládl 752 požadavků a 66,8 milionu promptových tokenů, z toho 99,09 % se trefilo do cache. Celé nastavení — prompt agenta, deploy skripty, benchmarky i konfiguraci Basaltu — autor zveřejnil na GitHubu v repozitáři local-llm-lab.

Diskuse se rychle stočila na otázku, kde se takový výkon bere. Uživatel u/Damn-Sky píše, že s podobnými specifikacemi tlačí na 170 tok/s, a ptá se, jak se dá dostat přes 300. Odpovědi se shodují na enginu: u/EducationalWelcome31 se ptá „není Basalt krásná věc?" a u/AvidCyclist250 ho označuje za nového krále pro nvidia karty. u/SupinePandora43 tvrdí, že po aktualizacích běží Qwen4 v pásmu kolem 400 tok/s, u/Kilzrus hlásí 500–700 tok/s na 5090 a u/itsneedtokno 430 tok/s na 9800X3D s 5070 Ti a 32 GB DDR5.

Druhá linka diskuse je opatrnější k samotným číslům. u/infboras s téměř identickou sestavou sám převedl Qwen4-35B-A3B UD-Q6_K_XL do formátu Basalt, protože NVFP4 s n-gram tabulkou IQ4_NL podle něj sedne spíš slabším strojům — u něj už MXFP8/Q8_0 tlačilo systém do swapu na SSD. Výsledkem je podle něj model, který uvažuje konzistentněji a dělá méně hloupých chyb. Podobně u/Alternative-Panic69 žádá o test kvantizace Q4 a u/Different-Flight6088 se ptá na kvantizaci KV cache, protože s 16GB kartou a 32 GB RAM se mu 300 tok/s nedaří.

Věcná výhrada zazněla i k samotnému modelu. u/itbro1 píše, že Qwen4 je skvělý, ale na vyřešení úkolu potřebuje třikrát víc tokenů než jiné modely, takže Mistral 5 Nano nebo Muse Glimmer s dekódováním kolem 100 tok/s mohou být celkově rychlejší. u/Grumpflipot dodává, že tokeny za sekundu nejsou všechno — Qwen4 35B je rychlý, ale ne tak inteligentní jako jiné modely. u/PsychologicalOne752 to shrnul prakticky: frontier modely používá na plánování a open-source na exekuci, Basalt mu dává 600+ tok/s na Qwen4, ale „po chvíli už rychlost přestane být důležitá".

Kdo chce podobnou sestavu reprodukovat, najde v repozitáři i benchmarky a optimalizační postup — podle diskuse je ale klíčové sladit kvantizaci modelu, KV cache a zvolený drafter, protože právě v nich se rozdíl mezi 170 a 300+ tokeny za sekundu skrývá.
