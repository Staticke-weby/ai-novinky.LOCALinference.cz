# 51050546
**Mistral Vibe harness výrazně zvedl skóre Mistral 5**

Hacker News · eigenspace · 25. prosince 2026, 16:36 · 38 bodů / 10 komentářů · [diskuse](https://news.ycombinator.com/item?id=51050546)

Mistral na síti X oznámil update svého harnessu Vibe, který podle příspěvku výrazně zvedl benchmarkové skóre modelů Mistral 5. Komunita to bere jako dobrou zprávu pro open-weight modely: harness se mění, ale modely samotné zůstávají dostupné veřejně. Jde o preview verze Mistral 5 Flash a Mistral 5 Nano, které jsou k dispozici přes API i jako open weights na Hugging Face.

Autor příspěvku eigenspace v diskusi upřesnil, že běží další post-training, od kterého Mistral čeká ještě další zlepšení výkonu. Až skončí, firma pravděpodobně označí výsledek za finální verzi této generace a sundá z ní nálepku „preview“. Připomněl, že stejný scénář nastal u Mistral Large 4, které bylo v preview několik týdnů, než vyšla finální verze s dodatečným post-trainingem. Tentokrát by to podle něj mohlo být rychlejší, protože modely jsou menší než Large 4 — i když výrazně chytřejší. Odkázal přitom na blogpost k vydání preview modelů z předchozího týdne.

Hlavní otázka diskuse směřuje k výpočtům. Uživatel amunozo napsal, že Mistral má obrovský talent a pokud se mu podaří domluvit s Nvidií na více compute pro pretraining, má šanci být na špici. eigenspace na to reagoval opatrně: Nvidia sama nyní říká, že chce být také frontier modelovou firmou, takže je otázka, co to znamená pro její vztah s Mistralem. Doufá, že si Mistral potřebný výpočet dokáže zajistit jinou cestou, pokud mu ho Nvidia neposkytne v rámci „partnerství“. Podle něj ale letošní vydání Mistralu dalo dostatečný profil na to, aby investory přesvědčilo, že financování nebude problém — jak to dopadne, se teprve uvidí.

Ke benchmarkům byl skeptický uživatel throwa356262: Artificial Analysis (AA) jako platný benchmark neuznává, ale každé zlepšení díky harnessu mu přijde zajímavé. Poznamenal, že na stránkách Mistralu o tom není zmínka, a ptal se, kde najít víc informací. eigenspace odpověděl, že tweet od Mistralu je jediný zdroj, který o tomhle skoku ví. Podle release notes harnessu ale soudí, že šlo o verzi v3.2.8, která obsahovala řadu změn, jež by mohly modelům pomoci se zvládáním velkých a obtížných úkolů.

Kromě techniky se vedly i dvě kratší linky. Uživatel megamasterbloc to shrnul jako další výhru pro komunitu otevřených modelů a mft_ poznamenal, že to možná zčásti „zařídilo i HN“ — odkazem na starší diskusi o Mistralu — a pochválil produktového manažera, který zpětnou vazbu aktivně vyhledává i dodává. Ne každý ale tweetová komunikace pobavila: RomanKornev si posteskl nad frází „Spare a thought for the coding agents who won't get the holidays off.“ Ta prose je podle něj unavující, a ptá se, jestli lidé přestali číst oznámení, nebo je prostě nikdo nečte. Neywiny mezitím chtěl jen vědět, o kterou verzi jde a zda už je venku — odpověď dostal od autora příspěvku.

Pro čtenáře je pointa jednoduchá: dobrý harness může model posunout na žebříčcích bez změny vah a Mistral podle diskuse drží open-weight cestu, i když klíčovým faktorem pro další posun zůstávají výpočty.
