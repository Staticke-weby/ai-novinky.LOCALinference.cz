# 51028620
**Perplexity uvádí produkt pro strojní a softwarové inženýry**

Hacker News · gmays · 23. prosince 2026, 21:41 · 65 bodů / 30 komentářů · [diskuse](https://news.ycombinator.com/item?id=51028620)

Perplexity představilo Perplexity for Engineering — vyhledávání a AI asistenta zaměřeného na
technické a softwarové úlohy. Novinka podle popisů v diskusi sází na vyhledávání v reálném čase
s citacemi a na napojení na dokumentaci a kód. Reakce jsou od počátku rozdělené: část vlákna
řeší, k čemu vlastně firma je, jiní popisují konkrétní užitek.

Otázku po existenci firmy otevřel hned první komentář: „Proč ještě vůbec existují?“ Odpověď přišla
rychlá a stručná — „Investiční kola.“ UqWBcuFx6NV4r doplnil, že značnou část drží při životě Nvidia.
Od té chvíle se debata točí kolem toho, jestli produkt nabízí něco, co by jinak nešlo získat jinde.
flowerlad to ilustruje na příkladu: když se ChatGPT zeptal, kdy zemřel Clint Eastwood, model
odpověděl, že o žádné potvrzené zprávě neví; Perplexity podle něj uvedlo datum úmrtí i věk.
„Tohle je důvod, proč existují,“ uzavírá.

Právě aktuálnost výsledků je i hlavní argument obhájců. ygouzerh píše, že mu Perplexity dává
informace rychleji a šířeji než vyhledávání u jiných poskytovatelů modelů, a že si ho zapojil
jako dovednost (skill) ke svému coding agentovi — když si agent neví rady, vyhledá si aktuální
dokumentaci a osvědčené postupy. hn-ai-podcasts popisuje rok zdarma od svého ISP, pak přechod
na měsíční plán za 12 USD, s nímž denně kóduje přes souborové MCP přes tailscale funnel
a který mu slouží jako vzdálený agent.

Proti tomu stojí zkušenost, která zní jinak. elevation chtěl poskládat pokyny k upgradu open
source softwaru přes několik velkých verzí a ověřit, že se řešené chyby vztahují ke správné verzi —
Perplexity prý odpovědělo, že to neví, protože šlo o software vydaný po datu tréninku. mike_ivanov
dodal, že předplatné zrušil ve chvíli, kdy začal dostávat zastaralé „zapamatované“ informace,
doplněné prosbou, aby se obrátil na odborníka. Skepticky zní i genxy: „Jsou to jen agenti
napojení na search s deseti minutami optimalizace promptu.“ Liangxianzhe nevidí důvod to používat
místo agentů od samotných laboratoří nebo open source alternativ.

Samostatnou linkou je část, která odpuzuje samotný produkt a jeho vztah k vývojářům. Problém
identifikoval embedding-shape: prošel Perplexity CLI v podnikovém GitHub repozitáři, a v jeho
patičce stojí, že software, distribuované buildy i služby jsou proprietary a řídí se podmínkami
Perplexity, ne Apache licencí 2.0. „Proč mít vůbec GitHub repozitář, když je to hromada
markdownových souborů?“ ptá se. UqWBcuFx6NV4r vidí v repozitáři jednoduše signál:
„Jsme jeden z vás, kolegové vývojáři! Nejsme firma, jen malý sympatický projekt, kterému můžete věřit.“
threecheese popsal, že po zkoušce jejich aplikace pro Maca skončil na stránce „install a routing
model“ se dvěma 32GB a jedním 16GB modelem — a zavřel a smazal; chyběl mu přitom možnost
připojit vlastní OpenAI kompatibilní URL. jbverschoor a další se vracejí k „toxickým dark patternům“
z doby před rokem až rokem a půl a k rušení oblíbenosti u těch, kdo si Perplexity pustí jen
v prohlížeči. vcryan to shrnul do narážky na „cache destroyer“.

Zbytek vlákna je o trhu. woeirua píše, že Perplexity a Cognition padnou jako první, až bublina
splaskne — žádný moat a žádný důvod platit víc než samotným poskytovatelům modelů za dvě procenta
výkonu navíc. thereitgoes456 je stejně odměřený: už v roce 2023 bylo jasné, že bez vlastního
špičkového modelu nelze konkurovat ani ve vyhledávání, ani v kódu. xnx to vtělil do jedné věty:
„Dokud Perplexity existuje, víme, že jsme ještě v AI bublině.“ Na okraj zazněla věcná otázka
od uživatele quanto, jestli „engineering“ znamená jen software; andreiungurean odpověděl, že
příspěvky jsou sice všechny softwarové, ale vyhledávání s citacemi by mělo fungovat i v jiných
oborech s hustou dokumentací, jako je stavebnictví nebo chemické inženýrství.

Zabaleno je to tak, že Perplexity for Engineering naráží spíš na nedůvěru v byznysový základ firmy
než na odpor k samotné myšlence vyhledávání nad dokumentací.
