# 50906767
**SDK Anthropicu a OpenAI nafoukla Go binárku o 75 MB**

Hacker News · jo3_l · 15. prosinec 2026, 17:19 · 182 bodů / 110 komentářů · [diskuse](https://news.ycombinator.com/item?id=50906767)

Malý Go projekt na volání LLM API skončil s binárkou přes 100 MB — a 75 MB z toho podle autora blogu jo3-l.dev připadlo na SDK Anthropicu a OpenAI. Přitom projekt dělá jen ty nejzákladnější volání, nic jako streaming. Sestavení Anthropic SDK navíc podle autora vyžaduje kolem 2 GB a kořenový adresář balíčku je tak plný, že scrollování k README na GitHubu trvá celou minutu.

Go má sice dead-code elimination, ta ale v tomhle případě nepomohla: jakmile projekt kdekoli použije runtime reflexi, linker musí být konzervativní. Autor sice `reflect` přímo nevolal, ale použil standardní `html/template`, které reflexi používá na přístup k metodám a polím. Protože se v kódu objevují hodnoty typu `openai.Client` a `anthropic.Client`, dostalo se do binárky kolem 500 metod služeb, i když se volala jediná. Po dočasném odstranění `html/template` klesl Anthropic SDK z 25 na 8 MB a OpenAI z 51 na 29 MB — pořád dost.

Zbytek jde podle autora za samotnými SDK. Generované unijní typy se registrují v `init()` funkcích, takže jsou za běhu odkazované, i když je nikdy nepoužijete. A že by to šlo opravit, dokládá historkou, kdy Opus 5.5 po ukázání na problém s `init` funkcí téměř hned navrhl rozumnou opravu. Nakonec autor SDK úplně vyhodil a nahradil je přímými HTTP voláními.

Diskuse se rychle stočila na to, jestli SDK vůbec potřebujete. Uživatel mcintyre1994 píše, že většinou stačí HTTP transport a typy pro pár endpointů, mbreese dodává, že i se třemi hlavními providery si vystačí s minimem kódu, jen se bojí, že se protokoly změní. Alexander9 se pochlubil, že jeho agentní harness pro sedm providerů včetně streamingu má 4 331 řádků a binárce přidal 0,2 MB.

Jinde zazněla konkrétní zkušenost s týmž problémem: julesrms staví Go desktop aplikaci Juggler, která tahá oba SDK plus Gemini, a přesto se drží na zhruba 30 MB. `html/template` byla podle něj jen jedna ze čtyř věcí, které vypínají pruning metod — další byly `x/net/trace` z gRPC, reflexní binding GUI frameworku a nejhorší případ: testovací record/replay klient v Google genai SDK. Po jejich odstranění binárka spadla ze 120 na 80 MB.

Objevily se i vtipy a širší stesky: sidewndr46 navrhuje standardní framework, kde si každý vendor dodá vlastní 75MB balík, a xyst se obává, že používání SDK bude jednou povinné. ummonk poznamenává, že samotné neaktivní taby ChatGPT nebo Claude berou v prohlížeči kolem půl GB, a choxi to shrnuje tím, že AI zrychlila prvních 80 % kódování 20× a zbylých 20 % zpomalila 5×. infogulch z toho vyvozuje, že by firmy nemusely publikovat kód vůbec — stačil by OpenAPI spec a prompt.
