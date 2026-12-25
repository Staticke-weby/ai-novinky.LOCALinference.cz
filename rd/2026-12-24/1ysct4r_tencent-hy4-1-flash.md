# 1ysct4r
**Tencent vydal Hy4.1-flash: 220B MoE s 12B aktivními parametry**

r/LocalLLaMA · u/Bestlife73 · 24. prosince 2026, 05:26 · 759 bodů / 163 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1ysct4r/)

Tencent zveřejnil na Hugging Face nový open-weight model Hy4.1-flash. Jde o „flash" variantu s 220 miliardami celkových parametrů (včetně 64 miliard Engram parametrů) a 12 miliardami aktivních parametrů na token. Příspěvek na r/LocalLLaMA je označený jako nový model a komunita ho přijala jako vánoční dárek.

První věc, kterou lidé v diskusi řeší, je velikost. u/BawbbySmith hned upřesňuje, že 220B je číslo i s Engramem — bez něj má model 155 miliard, což je podle něj „skvělá velikost, ne zas tak daleko od 3.8 FN". u/Nearby_Chair_7718 počítá dál: 63,5 miliardy z 220B tvoří Engram hash-lookup tabulky, které se dají odložit do systémové RAM, takže skutečná stopa MoE spadne na zhruba 155 miliard s 11,3 miliardy aktivními parametry. Pro místní nasazení je to zásadní rozdíl.

Nálada ve vlákně je sváteční. Nejvýše hodnocený komentář u/notaibutwanttobe je prosté „Miluju nové modely každý den" a u/Columnexco dodává, že po GLM je to skvělý týden pro open source. u/I-am_Sleepy to shrnul jako „jako otevírat vánoční dárek každý druhý den". u/selipso přidává konkrétní srovnání: podle žebříčku LM Arena se Hy4.1-flash měří na úrovni Gemini 3.8 Flash, který byl ještě před pár měsíci špičkový flash model — a kvůli tomu vážně uvažuje o koupi Mac Studia.

Nejzajímavější zkušenost s předchůdcem má u/IoannisHere. Hy4-flash je podle něj jeho oblíbený orchestrátor: vyzkoušel GLM5.3-flash, Mistral 5 nano i flash, QFN, Qwen4 35B, Glimmer 1.5 i DeepSeek v4.1 flash 1214 (EXL3) a pořád se vrací k Hy4-flash. „Několik modelů je dobrých v implementaci. Hy4-flash je skvělý v orchestraci," píše a doufá, že to nová verze posune ještě dál — Glimmer je prý těsně druhý. u/Proper-Damage-1777 hlásí, že Hy4-Flash používá na PS1 decomp projekty společně s DeepSeek 4.1 Flash.

Kritika se nese hlavně v praktičtějších rovinách. u/dontbantmebro prosí, ať to někdo zoptimalizuje, protože model je „strašně pomalý" — u/skrshawk vysvětluje proč: stejná velikost jako Hy4-Flash, kvalitou prý nad QFN, ale výrazně pomaleji kvůli 12B aktivním parametrům; v 128 GB přes oMLX v kvantu oQ4h v2 přesto funguje. u/Guilty-Prize-3697 a u/Last_Day_2091 zase řeší, že jde o velikost přesně na Strix Halo. Jiní si posteskli, že na 2×16 GB VRAM a 64 GB RAM už je moc velký.

Na modelové kartě několik lidí rozporuje benchmarky: u/mitchins-au poznamenává, že obecné znalosti šly nahoru, ale jeden kódovací benchmark zůstal na místě a chybí výsledky SWE nebo Terminal Bench. u/Thin_Pollution8843 má sekci s benchmarky za „velmi zvláštní" a u/No_Skill_8393 se ptá na první kvantované verze. u/TechnoRhythmic by si na závěr přál víc modelů pod Apache 2 nebo MIT licencí, místo aby se musel prokousávat všemi klauzulemi.
