# 1y7gwr0
**Na MacBooku rozjel 40 linuxových desktopů pro Claude**

r/ClaudeAI · u/Agatsuma_Zenitsu_21 · 28. listopadu 2026, 09:12 · 451 bodů / 104 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1y7gwr0/)

QA inženýr chtěl, aby Claude Code pracoval na skutečných počítačích, ale nesahal mu na vlastní Mac, a tak postavil open-source nástroj adf. Každá plocha je miniaturní linuxová microVM s Firefoxem, vzniká kopií běžící šablony, takže je připravená za méně než sekundu a v klidu si vezme 200 až 450 MB. Při zátěžovém testu na MacBooku Pro M5 s 24 GB paměti jich vedle běžných aplikací běžel najednou čtyřicet, každá s jinou stránkou Wikipedie, a systém ještě hlásil místo na dvanáct dalších.

Právě ta Wikipedie diskusi rozesmála. u/OPengiunovi přijde docela vtipné, že všech čtyřicet ploch jen kouká na encyklopedii, a u/AuditMind přitakává s hláškou o padesáti virtuálních strojích, z nichž osmdesát procent nakonec nejspíš vůbec nebylo potřeba. Za vtipem se ale rychle ozvala vážnější otázka, kterou napřímo položili třeba u/Patronic89 a u/gerrga: k čemu to vlastně je.

Autor odpovídá, že prohlížeč byla jen nejsnazší ukázka a každá plocha je ve skutečnosti plný počítač se soubory, aplikacemi a terminálem. Jako původní motivaci popisuje svou každodenní práci: nechat agenty paralelně proklikat aplikaci v různých nastaveních, datech nebo účtech a vrátit jeden seznam chyb. Na to slyší i u/inhalingsounds, který staví software a chtěl by takhle simulovat různé kombinace uživatelských nastavení při hledání chyb. Další nápady z vlákna jsou testování linuxových aplikací včetně LibreOffice, čistý stroj na jedno použití pro kontrolu instalátoru, bezpečné spouštění agentů s plnými právy nebo riskantních souborů v zahoditelné ploše a souběžné srovnávání výzkumu přes mnoho obrazovek najednou.

Zároveň se ozývají praktické výhrady. u/ianreboot varuje, že zahoditelná plocha kryje jen to, co agent rozbije, a ne to, kam dosáhne po přihlášení, protože každá načtená stránka může nést text mířený na agenta a screenshot ho doručí stejně spolehlivě jako odpověď API. u/xirzon se ptá, jak se to snáší s captchami, když video v repozitáři jednu ukazuje, ale není jasné, jestli ji vyřešil Claude, nebo autor převzal řízení. A u/No_Air9148 nadhazuje, že na linuxovém hostiteli by se přišlo o další paměť navíc díky sdílení stejných stránek přes KSM.

Kdo by čekal těžkopádné virtuálky, bude překvapený lehkostí celého nápadu: desítky plnohodnotných počítačů na běžném notebooku, které Claude řídí, člověk je sleduje živě a pro přihlášení či platbu si jakoukoliv plochu převezme.
