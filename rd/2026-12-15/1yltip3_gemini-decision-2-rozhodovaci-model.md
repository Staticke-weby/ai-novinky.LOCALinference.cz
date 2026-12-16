# 1yltip3
**Google vydal Gemini Decision 2, frontier rozhodovací model**

r/GeminiAI · u/AWSGooogle777 · 15. prosinec 2026, 23:39 · 492 bodů / 85 komentářů · [diskuse](https://www.reddit.com/r/GeminiAI/comments/1yltip3/)

Google v úterý představil Gemini Decision 2, novou generaci svého rozhodovacího modelu, který místo generování textu vrací v jednom kroku pravděpodobnostní skóre pro každou nabídnutou odpověď. Na Artificial Analysis Decision Index si model připsal 79 bodů a dělí se o první místo, což je o 13 bodů víc než u předchozí verze. Zvládá nativně text, obrázky, audio, video i PDF, end-to-end latenci stáhl na 120–170 ms a cena zůstala na 0,10 dolaru za milion vstupních tokenů, výstupní tokeny jsou zdarma.

Podle blogu Googlu se největší zlepšení projevila u vícekrokového uvažování, dlouhého kontextu do 256K tokenů, rubrikového skórování, vícejazyčného porozumění a multimodálních úloh. Jeden společný vstup lze prověřit stovkami otázek typu ano/ne, výběrem z možností nebo bodovým hodnocením — například 100 PDF smluv za méně než sekundu nebo 2 330 rozhodnutí o videu v 9,7 sekundy. Model je k dispozici v Google AI Studio a v public preview v Gemini for business, od spuštění Decisions API se přes něj podle Googlu vyhodnotilo přes 30 miliard rozhodnutí.

Příspěvek otevřel u/AWSGooogle777 vlastním souhrnem, který zdůrazňuje hlavně rychlost a nulové náklady na výstupní tokeny. Komunita ale řeší hlavně otázku, k čemu to vlastně je. u/qwertyalp1020 i u/Isunova se ptají na konkrétní využití a dostupnost (API, nebo předplatné), u/vitorino82 píše, že na „realistický a užitečný případ použití“ těchto modelů stále čeká, a u/Ok-Affect-7503 se zajímá o caching: bez něj jsou podle něj podobné modely téměř k ničemu, protože běžné LLM s cache vyjdou levněji při stejné kvalitě.

Nejvýše hlasovaný vtip patří u/shadow_fen, který model vítá jako „konečně náhradu za moji kouli štěstí“. u/dbenc dodává, že ani verzi 1 ještě nestihl vyzkoušet, a u/martinmix se ptá, jestli model rozhodne, co mají mít k večeři. Skeptičtí jsou i další: u/Late-Replacement-481 tvrdí, že trénování těchto modelů je „směšně triviální“ a že Google na to podle něj hodil pár milionů v compute a kus inženýrského času, zatímco u/___positive___ hlásí, že Decision 1 neprošel žádným z jeho testovacích případů a doufá v posun.

Věcný tón drží u/Mortal_Limit, který model testoval během early access a míní, že je „velmi dobrý“ — k příspěvku přidal odkaz na vlastní zápis. u/EverySockYouOwn vidí velký potenciál v párování s počítačovým viděním a agentními nástroji: hromadné označování milionů videí, kontrola souladu s brandem nebo třídění changelogů. u/Inventi se naopak ptá, jestli Google bude mít odpověď na Cloudflare Claric extraction model, a u/chronicenigma to odhaduje jako další nástroj pro automatické známkování testů.

Zajímavý je rozpor mezi marketingem a diskusí: technicky je Decision 2 měřitelně lepší, ale většina čtenářů se neshodne na tom, jakou práci má vlastně nahradit.
