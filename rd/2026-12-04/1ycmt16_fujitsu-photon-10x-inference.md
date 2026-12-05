# 1ycmt16
**Fujitsu slibuje 10× rychlejší inference. PHOTON ale budí pochyby**

r/singularity · u/141_1337 · 4. prosince 2026, 13:20 · 328 bodů / 60 komentářů · [diskuse](https://www.reddit.com/r/singularity/comments/1ycmt16/)

Fujitsu představil architekturu PHOTON, která má převést existující open-weight transformery na rychlejší inference — podle tiskové zprávy až desetkrát, a to bez ztráty přesnosti. Firma zároveň uvádí model Fujitsu Kozuchi PHOTON 35B A3B, o kterém tvrdí, že byl trénovaný od nuly právě pomocí PHOTONu. Zrychlení se týká už hotových modelů, ne jen nově trénovaných.

Nejvýraznější číslo v diskusi ale není desetinásobek. Uživatel u/30DaysEarlyOfficial upozornil, že „2,7× při běžných délkách kontextu je to číslo, na kterém skutečně záleží — desetinásobek naskočí až u milionu tokenů“. Podobně to vidí u/Turtok09, podle kterého to vypadá, jako by AI oddělení Fujitsu dostalo strach z tlaku vedení a vytlačilo „10×“ tvrzení jen proto, aby mělo velký AI titulek na příští kvartální poradu. Jeho pointa: na jejich vlastních grafech se číslo objeví až kolem milionu tokenů, kde standardní transformery stejně kolabují.

Nejvíc se řeší srovnávací grafy. u/Frail_Waif poukázal, že Fujitsu staví 35B A3B proti 118B A8B (Laguna S 2.1) a 594B A17B (Inkling 2 Small), a přitom tvrdí, že překonává benchmarky 26B A4B modelu Gemma 4 — což je podle něj „srovnávání jablek s hruškami“. Poznamenal také, že model „trénovaný od nuly“ nápadně připomíná jiné 35B A3B modely, které svět už viděl od čínských firem. V editaci ale připustil, že se možná spletl, protože firma nazývá PHOTONem i svou inference/context management vrstvu, a srovnání tak možná jablka s jablky jsou.

Skeptický tábor má i techničtější argumenty. u/McNiiby to přirovnává k Memorille aplikované na KV cache a pochybuje o slibu „bez ztráty přesnosti“ — princip má spočívat v kompresi více tokenů do „sémantických jednotek“, což podle něj dříve či později přesnost sníží. Hierarchické modely, které slévají bloky tokenů do jednoho vektoru (MEGABYTE, Block Transformer), podle něj nejsou nic nového, jen se u nich ztrácí dlouhodobá paměť a Fujitsu neukazuje, jak to obchází. u/AcidShAwk to lakonicky shrnul jako „architekturu Cohere“ a u/spinozasrobot zařadil zprávu do šuplíku vedle „nové baterie s 100× hustotou energie, co se nabije za minutu“.

Ne všechno je ale odmítavé. Nejhlasitější komentář vůbec patří u/AuodWinter a netýká se ani tak Fujitsu: i kdyby modely přestaly být chytřejší a jen zefektivnily, pořád se podle něj nevyhneme katastrofické společenské změně, protože „jsme za bodem zlomu“. Věcnější tón volí u/Admirable-Falcon-501: „Je to legitimní firma, ale zatím bych z toho nic nevyvozoval.“ A u/Humble-Resolution449 připomíná dvě slova, která dělají celý marketing: „up to“.

Kdo čekal od japonského průmyslového gigantu hotovou revoluci, ten si odnáší spíš opatrnost: čísla z tiskové zprávy vypadají dobře na slajdu, ale dokud nepřijdou nezávislé benchmarky při běžných kontextech, zůstává PHOTON zajímavým slibem než prokázaným skokem.
