# 1y83go9
**Minimax H3 rozhýbal sprite animaci**

r/StableDiffusion · u/scooglecops · 29. listopadu 2026, 03:36 · 300 bodů / 61 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1y83go9/)

Autor si pro herní grafiku postavil vlastní node do ComfyUI: nejdřív vygeneruje character sheet v modelu Qwen-Image 2.1 a ten pak node sám rozhýbe do dvousekundového klipu. Zároveň z videa vytáhne jednotlivé snímky a vyrobí JSON se souřadnicemi a návodem, jak sprite sheet rozřezat a složit do animace. Test jel v poměru 1:1 a rozlišení 1MP, smyčkování zatím ladí a hotový build už zveřejnil na GitHubu.

Nejvýš je reakce u/fantasmagore, kterého výsledek překvapil, protože posledních pár dní řešil to samé. Snímek postavy tvořil v Qwen 3.5 a narazil na známý limit: chůze a běh jedním směrem zvládnou modely v pohodě, ale jakmile chtěl nasimulovat osmisměrné sprity, začalo se to sypat. Podobnou cestu zkoušel i u/Mqthelr, jen s výchozími workflow a čistě přes prompty, a experimentoval dokonce s realistickým stylem na zeleném či modrém pozadí pro klíčování. I jemu to prý dopadlo překvapivě dobře, takže je rád, že se tímhle směrem vydal někdo další.

Druhá linka diskuse řeší detaily pohybu. u/Due-Function-4877 si rýpnul, že postava působí nervózně a pata by měla dopadat víc pod tělo, jinak chůze nevypadá přirozeně. Na to navázal u/slowtractor poznámkou, že pro čistou smyčku nestačí, aby postava skončila zhruba na stejném místě — když se změní přenesení váhy nebo náklon, animace viditelně cukne. u/Zorothegallade v tom zase vidí připomínku rotoskopovaných herních spritů a u/Drakfix se hned ptá, jestli by to fungovalo i na pixel art ve velikosti kolem 96x96. Právě konzistence snímků a použitelnost pro skutečný herní vývoj lidi zajímají nejvíc.

Třetí proud je čistě praktický: zájem o node. u/Rosettasees za nástroj děkuje, prý na něco takového čekal roky, a přeje si presety na vysoké kopy, speciální pohyby nebo šablonu pro vlastní akce. u/_Patata se ptá na útočné animace, u/RX93v nástroj už vyzkoušel, chválí ho a zajímá se o licenci. Otázku, kterou si klade víc lidí, napsal nejostřeji u/Ok-Stop794: jestli to autor nasdílí, nebo to plánuje prodávat. Nejambicióznější nápad přinesl u/BossOfTheGame, který už má programově generované sprity i s geometrií a landmarky pro kolize — lákala by ho překladová varianta sprite-to-sprite, která by z jeho SVG předloh udělala v lokálním nastavení uhlazené a konzistentní sprity.

Když to shrneme, nejde jen o efektní video, ale o kousek chybějící infrastruktury pro malé tvůrce: z obrázku postavy rovnou použitelné herní snímky i s návodem na složení.
