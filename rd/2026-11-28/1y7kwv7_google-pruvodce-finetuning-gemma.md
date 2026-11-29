# 1y7kwv7
**Google vydal průvodce fine-tuningem modelů Gemma**

r/LocalLLaMA · u/HolidayBit143 · 28. listopadu 2026, 13:23 · 538 bodů / 38 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1y7kwv7/)

Google zveřejnil podrobného průvodce laděním rodiny Gemma na adrese gemma.ai/tuning. Modely Gemma 4 umí uvažovat nad problémem, volat nástroje a rozumí obrazu i audiu, ale teprve fine-tuning z nich udělá specializovaný nástroj. Cílem je naučit je doménový žargon, nový jazyk či korpus a dovednosti, které předtím neměly.

Průvodce staví celé ladění jako mapu čtyř fází: pokračující předtrénování na surovém doménovém textu, supervizované dolaďování přes (Q)LoRA na jedné grafice nebo plné ladění všech vah, a pak trénování ze zpětné vazby přes preferenční páry a ověřitelné odměny pro matematiku či kód. K tomu přidává praktická rozhodnutí, kdy stačí RAG do promptu a kdy už je potřeba sahat na váhy, i paměťovou tabulku od zhruba 7 GB pro QLoRA u nejmenšího modelu po 200 GB pro plné ladění největšího, plus škálování přes FSDP2 a export do vLLM, GGUF či Ollamy.

Nejvýše hodnocený komentář se diví samotnému načasování. Uživatel u/silenceimpaired poznamenává, že je zajímavé, že Google jde tímto směrem místo vydání Gemmy 5. Na to navazuje u/infearia otázkou, zda tím Google nenaznačuje, že budoucnost vidí v malých, lokálních a specializovaných modelech.

Druhá linka vlákna chválí otevřenost návodu. Uživatel u/No-Expert-8725 oceňuje, že Google popisuje i použití QAT pro zotavení přesnosti po 4bitové kvantizaci, zatímco u/fragment_me si všímá drobných překlepů a bere je s humorem jako důkaz, že text psal člověk.

Praktickou pochybnost přináší u/Federal_Signature708, podle kterého je průvodce dobrou kontrolou před spuštěním tréninku, ale zajímalo by ho, kolik kódu se čistě přenese do Unsloth nebo Axolotl a kolik je svázané s vlastním stackem Googlu. Zbytek diskuse odbíhá k vtípkům, kdy se objeví první upravené verze, i k poznámce, že podobný odkaz už tu nedávno byl.

Pro čtenáře z toho plyne jednoduché ponaučení z vlákna: začít mapou, ne metodou pokus-omyl, a většinou vyjít z instruction-tuned checkpointu.
