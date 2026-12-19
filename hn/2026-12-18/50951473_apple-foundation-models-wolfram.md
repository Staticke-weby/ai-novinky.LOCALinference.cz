# 50951473
**Použití Apple Foundation Models ve Wolfram Language**

Hacker News · antononcube · 18. prosinec 2026, 14:52 · 86 bodů / 24 komentářů · [diskuse](https://news.ycombinator.com/item?id=50951473)

Apple Foundation Models lze nově volat i z Wolfram Language — v sešitech Mathematica i ve skriptech
— jak ukazuje příspěvek na Wolfram Community od antononcubea. On-device modely Applu tak jde propojit
s výpočetním prostředím Wolframu, což otevírá cestu k lokální AI inferenci přímo uvnitř sešitů a
skriptů bez externího API. Diskuse se ale brzy stočila k tomu, jestli jsou tyto modely vůbec k něčemu.

Zkušenosti z praxe jsou totiž spíš smíšené. Uživatel Brajeshwar popsal, že chtěl Apple FM zapojit do
čtení e-mailů a kalendáře a sestavování ranního přehledu, aby nebyl vázaný na Anthropic ani OpenAI.
„Pro mě to zatím není dobré na nic, co potřebuje mít celý dokument před sebou,“ shrnul s tím, že po
upgradu na macOS 27.3 to vyzkoušel znovu a pořád to není ono. Podle něj se modely hodí jen na „malé,
krátké a rychlé úlohy“. wat10000 oponuje, že mnohem lépe by měla fungovat Private Cloud Compute,
kde jsou modely schopnější — jenže se tím člověk upíše síti a může narazit na limity využití.

Téma opakovaně naráží na jedno úskalí: Apple své modely aktualizuje jen jednou ročně s novou verzí
OS. Podle jshiera je to pro on-device modely „naprostá věčnost“, protože nové techniky destilace
vznikají průběžně. whythismatters doplňuje zkušenost z M1: shrnutí jsou „spíš obecná a povrchní,
občas celá velkými písmeny, místy skoro k ničemu“, a narazil prý i na podivný chatovací šablonový
incident, kdy model svou odpověď zakončil větou hanějící jeho projekt v Swiftu se šklebícím hadem.
repeekad jde ještě dál a tvrdí, že marketing Applu, podle kterého AI běží na zařízení a do cloudu
padá jen výjimečně, hraničí se žalobou — „poprvé, kdy ten on-device model použijete přímo, zjistíte,
že to slovo znamená pokaždé“.

Řešení „stáhněme z modelu fakta a nechme mu jen přemýšlení“, které navrhl choxi, dostalo od
komunity uštěpačnou odpověď. notnullorvoid píše, že je to snazší říct než udělat: LLM aproximují
uvažování predikcí, takže část faktů v sobě nutně mají, a když jich je příliš málo, „uvažování začne
připomínat nesmyslné halucinace“. Russet_gizmo to potvrzuje vlastním měřením: malý lokální model
mu každou noc označí 2000 snímků a funguje to, ale když má vyhodnotit dvě profilace objektivů, vždy
vybere tu, o které napsal v dotazu jako poslední. „Přijde mi, že uvažování je zapečené do faktů,
na kterých je model trénovaný.“

Vedle Wolframu se mluvilo i o alternativách. sorokod upozornil na CLI nástroj Apfel, který tentyž
model zpřístupní z příkazové řádky, a crancher potvrdil, že mu Apfel sedl na tryskání logů —
„trocha uvažování je při zpracování logů v automatizaci k nezaplacení“. LoganDark zavzpomínal, jak
Applu FM napájel Pi pro programování a poukázal na limity kontextu: model má 32768 tokenů v PCC a jen 4096 lokálně,
a pak Apple přidal atestaci, že `fm serve` nejde spustit z ničeho než z Terminal.app. Na závěr se
rozjela i otázka samotného Wolframu: jwr tvrdí, že Mathematica mu s LLM přestává dávat smysl, ale
antononcube odporuje, že ji na řadu věcí naopak používá víc právě kvůli LLM.

Z celé diskuse plyne hlavní praktický dojem: Apple Foundation Models dnes baví spíš jako zábavný
experiment s lokální inferencí než jako seriózní nástroj na dlouhé dokumenty.
