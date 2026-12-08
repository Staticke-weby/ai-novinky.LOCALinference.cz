# 50799662
**Cohere vydal Transcribe 2. Open-weight přepis řeči vede žebříček ASR**

Hacker News · handfuloflight · 7. prosince 2026, 20:49 · 302 bodů / 99 komentářů · [diskuse](https://news.ycombinator.com/item?id=50799662)

Cohere vydal Transcribe 2 (2B parametrů) a Transcribe 2 Nano (450M) pod licencí Apache 2.0. Oba modely jsou trénované na 14 jazycích, nově umí word-level timestampy, automatickou detekci jazyka a přepis ve verbatim nebo clean režimu. Váhy jsou na Hugging Face, nasadit je lze on-device, ve vlastním cloudu i přes Cohere API a Model Vault, firma zároveň hlásí optimalizace pro vLLM a nejvyšší propustnost mezi testovanými open-weight modely.

Podle blogu jde o nejpřesnější open-weight model na Open ASR Leaderboardu, a to v anglické i multilingualní části. Na sedmi anglických datasetech dosahuje WER 4,39 %, o 1,87 procentního bodu méně než původní Transcribe a o 3,45 bodu méně než Whisper large-v3. U šesti evropských jazyků má 2,55 %, kde podle Cohere těsně předčí i MAI-Transcribe-2. Nano přitom dorovnává původní Transcribe při čtvrtinové velikosti a na angličtině (5,22 %) poráží i komerční API ElevenLabs Scribe v3 a Mistral Voxtral Mini Transcribe 3. Firma zmiňuje i odolnost proti vzdálenému a zašuměnému audiu — na CHiME-6 má 13,26 % WER, o 38 % méně než Scribe v3.

Diskuse se ale brzy stočila k otázce, co vlastně Cohere dělá. „Jaký je jejich plán? Pořád zapomínám, že existují," napsal azinman2. Odpověď polio byla krátká: „Být suverénním poskytovatelem pro Kanadu." nylonstrung to vidí jinak — firma podle něj byla ve správný čas na správném místě a před nástupem LLM získala obrovské financování, což ale naprosto promarnila.

K benchmarkům byl skeptický wahnfrieden: Cohere se prý srovnává jen se zastaralou verzí MAI-Transcribe a s novějším srovnáním by výsledek nebyl tak oslnivý. lostmsu oponoval, že nová verze Microsoftího modelu není otevřená, zatímco Cohere je — a přesto je podle tabulek výrazně napřed a mnohem menší. jjcm upozornil, že čísla nejsou aktualizovaná o mai-transcribe-2.5, který vyšel den předtím, a jeho výsledky vypadají lépe; výhodou Cohere tak zůstávají otevřené váhy.

Nejostřejší kritika přišla od nxtfari, který modely používá pro přepis jako službu: podle něj jsou „benchmaxxed" podobně jako každý nový Minimax nebo Stepfun — skóre vypadá skvěle, ale v praxi halucinují katastrofálně a pořád je poráží Whisper v3 starý čtyři roky. U Whisperu se dá selhání poznat, protože začne opakovat fráze; nedávný Nemotron prý vyplivl plně gramaticky správný přepis vlogu o návštěvě Disneylandu k videu, kde dva lidé mluví o poezii. howunfortunate se ptal, proč jsou benchmarkovací firmy proti tomuto zneužívání tak bezmocné, když je to hlavní hrozba jejich hodnoty. ShameWow měl podobnou zkušenost: má platící zákazníky na ASR s nízkou latencí a na jeho interním testu si Transcribe 2 vedl mnohem hůř než stock Whisper v3. Naopak stavros přepsal profesionálně natočené řecké video a byl spokojený, byť přiznal, že jde o jeden datapoint.

Praktické zkušenosti s malým modelem sbíral GodelNumbering: Nano do svého lokálního Mac appu přidal a fungovalo překvapivě dobře. Oproti Parakeet Ultra správně napíše „C plus plus" místo „C<unk>" a zvládne i „Gödel" s přehláskou. Rychlost ale ztrácí — na 3,6sekundovém klipu 76 ms proti 56 ms u Parakeet Ultra, na 37,6sekundovém 647 ms proti 179 ms. Jeho tabulka si vysloužila pochvalu od mtlynche: prý první slušně naformátovaná tabulka, kterou za deset let na HN viděl.

Vedle toho se řešila i otázka, zda strojový přepis ohrožuje tlumočníky. menomatter popsal kamaráda v OSN, který se bojí konce kariéry. ytxm i pornel se shodli, že tam, kde záleží na lidském úsudku a kde by halucinace modelu mohla způsobit mezinárodní incident, bude člověk potřeba ještě dlouho — někdo musí za správnost překladu ručit.

Transcribe 2 je podle papíru nejlepší otevřený model, ale jestli to platí i na vašem audiu, ukáže až vlastní test.
