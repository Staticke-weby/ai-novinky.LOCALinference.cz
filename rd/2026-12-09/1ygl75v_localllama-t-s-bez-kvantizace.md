# 1ygl75v
**LocalLLaMA zvažuje zákaz t/s v titulcích bez kvantizace**

r/LocalLLaMA · u/yahbluez · 9. prosince 2026, 09:29 · 676 bodů / 122 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1ygl75v/)

Návrh na nové komunitní pravidlo v r/LocalLLaMA: příspěvky, které mají v titulku čísla tokenů za sekundu, by měly povinně uvádět, na jaké kvantizaci model běžel. Autor příspěvku to zdůvodňuje tím, že „bezduché" příspěvky s výkonnostními čísly nutí čtenáře pročítat míle textu nebo sledovat odkazy, jen aby zjistil, co se vlastně měřilo. Nejde o zákaz měření výkonu ani o zpřísnění jeho zveřejňování — šlo by o to, aby číslo v titulku mělo kontext.

Nejvýše hodnocený komentář (u/ArtyfacialIntelagent) srovnává situaci s audiofilními fóry HydrogenAudio z raných nul: ta podle něj fungovala díky jedinému pravidlu — o kvalitě zvuku nesměl nikdo mluvit bez záznamu o slepém ABX testu, a fórum k tomu zdarma nabízelo software. „Ano, jsem pro pravidlo, které zakazuje tvrzení o t/s bez uvedení kvantu," píše a navrhuje, aby ho vymáhal bot, který příspěvek smaže s výzvou „napište prosím znovu a uveďte model a kvantizaci na viditelném místě".

Diskuse rychle sklouzla k tomu, jak by měl užitečný benchmark vůbec vypadat. u/Pikswiss shrnuje minimum: kvantizaci, aktuálně použitý kontext a hardware. u/pmttyji nabízí konkrétní formát titulku: VRAM/RAM (8 GB/32 GB) – engine (llama.cpp) – kvant (Q4) – kontext (128K) – KV cache (BF16) – pp – tg. u/Zedrixs doplňuje inference engine a říká, že holé „150 t/s" je k ničemu každému, a nováčkům obzvlášť. u/Horny_Dinosaur69 by šel dál a chtěl by normalizovat titulky tak, aby z nich zmizel clickbait úplně.

Vedle věcných návrhů je ve vlákně i slušná dávka ironie. u/WarlaxZ paroduje typický post: „100 tisíc tokenů za sekundu na mé sestavě se 128× B300, stačilo změnit jeden řádek v konfiguraci…" a u/sagiroth si stěžuje na titulky typu „běží mi <model> na jedné <GPU>", po jejichž otevření se v popisu objeví zmínka o dalších 128 GB DDR5. u/themoregames pointu obrací proti autorovi: „OP, nemůžu tvůj příspěvek brát vážně, když jsi neuvedl kvantizaci. (A ani jsi neřekl, kolik máš t/s, co tě to napadlo?)"

Zazní ale i protiargumenty a stížnosti na opačnou stranu. u/helloiamsomeone vidí hlavní problém v reprodukovatelnosti: jeho RTX 3090 má podle cizích čísel zvládat Qwen4 přes 300 tokenů za sekundu v dekódování, jemu se nikdy nepodařilo dostat nad 150–180. u/Not_a_question- by chtěl jako povinné alespoň bpw, protože „lidi postují 1000 tok/s na DeepSeek a pak to je 1 bpw". u/anarchist1312161 by zakázal i chlubení dvoubitovým kvantem DeepSeeku na „lokálním hardwaru", který je podle něj lobotomizovaný natolik, že ho přebije Qwen 3.8 Flash Next. A u/wrgrant připomíná, že část problému jsou nováčci, kteří prostě nevědí, co všechno mají uvést — a jeho vlastní pokus o takový příspěvek prý už zablokoval automod kvůli nedostatku karmy.

Čtenáři si z vlákna odnesou hlavně to, že nespokojenost není s rychlostí jako takovou, ale s číslem bez kontextu: bez kvantizace, kontextu, enginu a hardwaru je každý rekordní údaj jen reklama.
