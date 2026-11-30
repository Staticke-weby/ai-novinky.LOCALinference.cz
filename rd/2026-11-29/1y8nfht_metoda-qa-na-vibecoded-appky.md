# 1y8nfht
**Metoda QA, která zbaví vibecoded aplikace nedodělků**

r/ClaudeAI · u/ody_isaac · 29. listopadu 2026, 20:39 · 158 bodů / 40 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1y8nfht/)

Aplikace postavené s Claudem či jinými nástroji umělé inteligence fungují, ale nesou typické stopy nedodělků: blikání, nepříjemné skoky v layoutu a hrubé animace. Autor proto místo zdlouhavého focení obrazovek a ručního vypisování chyb zapne na telefonu nahrávání obrazovky se zvukem, aplikaci normálně používá a nahlas komentuje vše, co ho zarazí. Video pak nahraje Claudovi, u rychlých a těžko postižitelných chyb ho výslovně požádá o kontrolu snímek po snímku.

Největší část diskuse se stočila k ceně. u/wagwan_g112 napsal, že mu postup připadá absurdně drahý na tokeny, a u/shorns_username se ptal, kolik vlastně analýza pětiminutového videa spálí. Podobně u/MantisTaboggan9 navrhuje starou školu: video si znovu poslechnout a připomínky prostě přepsat. Podle automatického shrnutí vlákna autor oponuje, že je na tarifu Max a video se mu vyplatí právě u rychlých vizuálních záškubů, které se slovy popisují jen těžko.

Nejoblíbenější protinávrh zachovává mluvený komentář, ale škrtá video. u/shetritr doporučuje prohnat zvuk lokálně přes Whisper a vytáhnout jen snímky z míst, kde si člověk stěžoval, případně k nim přiložit krátký klip. u/pushforwards radí vyexportovat klíčové snímky v momentech, kdy je slyšet hlas, protože kontext si model domyslí. u/disgruntledempanada k tomu přidává lokální vizuální model, který udělá hrubou kontrolu zdarma a šetří limit Claudea pro lepší úkoly.

Zaznívají i tipy na systematičtější kontrolu. u/norviking navrhuje nechat si od Claudea nastavit Playwright a soubor s designovými pravidly, proti kterým bude kód kontrolovat levně, u/Persil1 zmiňuje logování akcí v aplikaci nebo automatické screenshoty při každé akci. Praktickou zkušenost přidává u/Successful_Funny_115, který Claudeovi vždy říká, ať změny vizuálně zkontroluje v emulátoru. Podobně u/GromitInWA si nechává z videa vyrábět náhledy přes ffmpeg a páruje je s logy, zatímco u/sneakoo ke komentované procházce přidává pevnou sadu regresních testů, aby se jednou opravené chyby nevracely.

Pointa, na které se vlákno celkem shodne, je nakonec spíš o nárocích než o nástroji: umělá inteligence postaví aplikaci na úrovni standardu, který jí člověk nastaví. Kdo přestane přehlížet drobné záškuby, dostane znatelně uhlazenější výsledek.
