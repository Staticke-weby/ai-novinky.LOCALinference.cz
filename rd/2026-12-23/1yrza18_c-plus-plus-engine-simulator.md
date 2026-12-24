# 1yrza18
**Opus 5.6 napsal v čistém C++ simulátor 18 motorů bez zvukových samplů**

r/ClaudeAI · u/AcanthisittaNo249 · 23. 12. 2026, 18:41 · 3507 bodů / 287 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yrza18/)

Claude Opus 5.6 dostal jediný prompt: „Make a software that has various realistic engine sounds using solely C++". Výsledkem je malý simulátor motorů v jediném souboru C++, bez zvukových samplů a bez knihoven třetích stran. Model počítá tlak plynů v každém válci a zvukové vlny ve výfuku a zvuk z těch výpočtů vzniká — třeba typické „bublání" V8 podle autora vychází z pořadí zapalování. Hotových je 18 motorů: muscle V8, závodní V10, Wankelův rotační motor, dvoutakt, dieselový kamion i stíhačkový V12.

Po první verzi autor požádal o přirozenější plyn, řazení a vytáčení. Model si výchozí stav změřil, našel chyby — motor se vytáčel moc rychle a spojka se nikdy nesepnula — a přestavěl pedály, spojku, převodovku i pneumatiky. Kód je zdarma na GitHubu v repozitáři Meenic/firing-order. V diskusi pak autor vysvětlil rozdíl proti projektu Engine Simulator od AngeTheGreat: nejde o fork ani port, koncept je stejný, ale tento kód počítá tlakové vlny putující trubkami a odrážející se od spojů, bez jakýchkoli audio souborů, zatímco jeho open-source verze zvuk odkládá podle délky trubky a tvaruje WAV impulzními odezvami. Mechanika motoru je prý v jeho projektu detailnější.

Diskuse pod příspěvkem je směs úžasu a nápadů, co přidat. Skóre 314 bodů si odneslo jen „wholyyyyyy fuck" od u/Alywan. Uživatel u/schoff navrhl vizualizovaný g-metr, prý proveditelný z odhadů hmotnosti a váhy. Uživatel u/RightCoach5926 si dovolil: „Fajn, a teď to samé na realistické zvuky prdění." A když u/Individual_Big873 napsal, že o 40 minut později v commit logu stojí „feat: add fart engine and g-meter", ukázalo se, že autor obojí opravdu doplnil — nová verze v1.1.0 má 19 motorů.

Věcné příspěvky zmiňují i další využití. Uživatel u/Longjumping-Yam-9229 tvrdí, že mu Claude dělá zapalování a vstřikovací systém pro Yamahu z roku 1978 — nejen kód, ale i potřebný hardware s testovací lavicí, a vytvořil k tomu 3D model motoru z fotek a dat z internetu na tepelné a průtokové simulace. Uživatel u/The_best_husband nechal Gemini projekt převést na APK a u/BuggedBreeze upozornil na detail z README: pro launch control na Linuxu a macOS je potřeba držet brzdu s plynem současně a použít terminál jako kitty, Ghostty, WezTerm nebo foot, aby bylo slyšet uvolnění kláves.

Uživatel u/ThoroughlyLate vzpomněl Engine Simulator od AngeTheGreat a jeho videa, které z mechanického motoru s CFD udělá zvuk, a ptal se, jak to dělá tento kód pod kapotou. Uživatel u/_le_slap poslal seznam motorek, které by rád slyšel — Yamaha R6, Kawasaki H2R, R1, Aprilia RSV4, Triumph Daytona 765 Moto2 nebo jakoukoliv Ducati se suchou spojkou. Uživatel u/mr_dfuse2 se mezitím ptal, co je v posledních dnech tak zvláštního na „pure C++".

Z diskuse tak zůstává jasný dojem: lidem to bere dech a hned je napadá, co s tím zkusit dál.
