# 51056117
**SpaceX prý trénuje 3,6T looped model na 220 tisíci GB300**

Hacker News · ksemianov · 26. prosince 2026, 02:23 · 39 bodů / 17 komentářů · [diskuse](https://news.ycombinator.com/item?id=51056117)

Elon Musk podle svého tweetu uvedl, že SpaceX trénuje model s 3,6 bilionu parametrů v takzvané
looped architektuře a že k tomu používá 220 tisíc GPU Nvidia GB300. Formulace vzbudila pozornost
hned dvakrát: jde o mimořádně velký model na to, že v looped uspořádání je velikost jen jakýmsi
základem, který se násobit cestami skrz stejné bloky teprve dá. Tweet ale na síti X nešel bez
JavaScriptu řádně načíst, a tak se diskuse na Hacker News opřela o samotné číslo a o to, co z něj
plyne.

Uživatel TZubiri hned počítal: model by na kvantizovaný běh potřeboval kolem 3 TB paměti a cena by
podle něj vyšla zhruba na úroveň špičkového Claude Opus, jen s menší marží, protože půjde spíš
o holé náklady, zhruba 30 dolarů za milion tokenů. A protože jde o looped model, platí to prý na
každou smyčku — ve čtyřech smyčkách tedy 120 dolarů za milion tokenů. enslavedrobot doplnil, že
spekulace o podobné, možná i větší velikosti už kolují o samotném Opusu.

Druhá linka diskuse se zasekla na tom, co Musk řekl o tréninkovém stacku — podle komentářů ho
označil za „neohrabaný starý JAX stack“. hyperbovine se ohradil, že JAX jako neohrabaný a starý
nikdy nezažil. kingstnap podotkl, že kritika mířila na stack, ne na JAX samotný, a v relativním
smyslu může být oprávněná: sám s JAX pracoval a má své kostlivce ve skříni — třeba optax, první
stranový balík optimalizátorů, je vystavěný na closures, takže ladění learning rate snadno spustí
rekompilace. Připojil dva odkazy na issue na GitHubu a dodal, že dnes už je to víceméně jedno,
protože hodně kódu píše umělá inteligence.

Řada lidí ale Muskovi kredit nedá. drillsteps5 připomněl jeho známou snahu protlačovat C/C++ všude
možně a tipuje, že JAX nesnáší jednoduše proto, že je v Pythonu — prý skoro nechal předělat klíčové
aplikace PayPalu do C++, což nakonec vedlo k tomu, že ho ostatní spoluzakladatelé vyhodili.
UltraSane to zkrátil: Musk JAXu na takový soud nerozumí dost. A johnnyApplePRNG uzavřel vlákno
poznámkou, že Grok je stejně pořád vtip, takže je jedno, kolik parametrů se kde točí.

Z oznámení tak zůstává hlavně číslo: 3,6 bilionu parametrů a 220 tisíc GB300 je měřítko, které
diskusi spíš šokovalo, než přesvědčilo.
