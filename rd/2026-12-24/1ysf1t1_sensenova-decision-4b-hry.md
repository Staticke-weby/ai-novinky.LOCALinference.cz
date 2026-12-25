# 1ysf1t1
**SenseNova-Decision-4B: čínský 4B model hraje hry bez generování textu**

r/LocalLLM · u/CommercialMassive751 · 24. prosince 2026, 07:34 · 549 bodů / 68 komentářů · [diskuse](https://www.reddit.com/r/LocalLLM/comments/1ysf1t1/)

SenseTime vydal open-weight model SenseNova-Decision-4B postavený na backbone Qwen3.5-4B. Model místo generování textu přímo vybírá akce z vizuálního vstupu: přes specializované predikční hlavy hodnotí kandidátní akce v jediném dopředném průchodu, takže odpadá autoregresivní dekódování. Čtyřmiliardový model zvládne text, obrázky i video a má kontext až 256K tokenů. V demu na GitHubu vyhrává závod v SuperTuxKartu, kde sám řídí zatáčení, plyn, drifting i nitro.

Podle Wccftech je model dostupný ve váhách BF16 na Hugging Face pod licencí Apache 2.0 a chystá se 8bitová verze GGUF, která má potřebovat jen něco přes 6 GB VRAM — tedy se vejde na herní kartu typu NVIDIA GeForce RTX 3060 8 GB. V plánu je i 4bitová kvantizace. Serverům firma vyčítá, že publikované hraní je zrychlené a chybí nezávislé měření latence, takže není jasné, kolik výkonu zbude na hru samotnou, když model běží na stejné GPU.

Diskusi ovšem nejvíc zaměstnala ironie celé myšlenky. Nejvýše hodnocený komentář u/No_Reference_7678 (227 bodů) shrnuje zklamání: „Tak jo, myslel jsem, že automatizuju svou práci a budu hrát hry… ale ne.“ U/Ok_Sprinkles_6998 to doplňuje: „Chtěl jsem budoucnost, kde AI pracuje za mě, abych si mohl dovolit hraní. Ne abych já pracoval na to, abych si mohl dovolit AI, která umí hrát.“ U/Ok-Emotion-5013 ale vidí praktičtější využití (101 bodů): na testování her, modů a bugů by to prý bylo opravdu užitečné.

Soupeření s lidmi v multiplayeru budí obavy. U/ainnurru poukazuje na lidi, kteří si za 150 dolarů měsíčně vydělávají hraním účtů pro čínské hráče, a míní, že „AI bere práci všem“. U/SansBouillie píše, že si užívá poslední dny multiplayerových her: „Až pochybuju, že všichni na serveru jsou AI, můžu jít hrát offline proti botům.“ U/SlopHunter to glosuje tím, že venezuelská ekonomika RuneScape půjde do háje, a u/RageQuitNub čeká, že problém s boty bude ještě horší.

Někteří ale oponují, že o nic nového nejde. U/Sunny_Starscout připomíná, že boti existují od dob Age of Empires, a u/Mixander dodává, že řada her si denní grind vynucuje sama — špatný design než hra. Technicky zaměřený dotaz přišel od u/AnOnlineHandle: čím se vlastně liší predikce dalšího tokenu od predikce „kontrolního“ rozhodnutí, když je to jen jiný slovník? Rozdíl podle něj může být jen v ceně hlavy nebo v tom, že se naráz promítne celá škála vstupů. U/xImmolatedx si všiml, že 8bitová i 4bitová verze už vyšly, a u/SanDiegoDude hlásí, že model už běží jako „reflexní“ součást jeho emergentní zahrádky a zatím je velmi schopný.

Kdo by čekal herní senzaci, toho asi nepotěší, že model je hlavně zajímavý jako malý lokální démonstrátor rozhodování pro testování, robotiku nebo herní agenty — ne jako náhrada za protivníka v multiplayeru.
