# 1yide9i
**Open-cascade: lokální hlasový agent, kterého v blind testu 17:9 upřednostnili před GPT-Live**

r/LocalLLaMA · u/kvyb · 11. prosince 2026, 15:53 · 469 bodů / 62 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yide9i/)

Open-cascade je open-source engine pro hlasové telefonní hovory, který se dá spustit celý lokálně — na Macu nebo na NVIDIA GPU, bez API, cloudu a platby za minutu. Autoři ho otestovali naslepo na 31 placených volajících z Prolific: každý absolvoval dva hovory do pěti minut v náhodném pořadí, jednou s open-cascade (Deepgram STT a hlas Cartesia „Cathy“ na sonic-3.6), podruhé s GPT-Live (`gpt-live-1`, hlas „gleam“). Sedmnáct lidí dalo přednost open-cascade, devět GPT-Live a pět nevidělo rozdíl. Na škále „zní jako skutečný člověk“ dostal engine 4,00 z 5 proti 3,68 pro GPT-Live, v kvalitě hlasu 3,84 ku 3,58. Odpovědi měl naopak o něco lepší GPT-Live (3,90 ku 3,77).

Lokálně stack stojí na LiveKitu pro místnost, přepisu od NVIDIA Parakeet, vlastním fine-tune `ego-ai/Gemma-4-31B-Persona-Voice` (Apache-2.0 nad google/gemma-4-31B-it) a hlase Breeze TTS 2. Každou část lze vyměnit v `.env` — Cartesia, Deepgram, LiveKit Cloud nebo libovolný model s `/v1/chat/completions`. Zpoždění je srovnatelné: medián 1,83 s na A100 a 2,02 s na plně lokálním Macu proti 1,79 s u GPT-Live. Plně lokální provoz ale chce 48 GB+ paměti, model se veze jako 18,7GB GGUF Q4_K_M a výchozí hlas Breeze je jen pro nekomerční výzkum.

Nejvýš hodnocený komentář je zároveň největší facka pro OpenAI. Uživatel u/BusRevolutionary9893 píše, že jediný důvod, proč může pipeline STT→LLM→TTS porazit model s nativním speech-to-speech, je ten, že OpenAI „zní jako finální boss v simulátoru lidských zdrojů“. Ve stejném vlákně se ale obrací i proti autorům: „Nechali jste AI rozhodovat, který hlas zní lidštěji? No tak.“ Zpochybňuje, jestli AI soudce při hodnocení vůbec počítal se zpožděním.

Druhá nejvyšší odpověď jde po terminologii. Uživatel u/overand namítá, že tady nejde o speech-to-speech: „Není to náhodou Speech-to-Text, Text-to-Text a Text-to-Speech?“ Technicky má pravdu — kaskáda tří modelů není nativní s2s a přiznává to i sám název projektu. u/mr_andrey_isachenko to shrnul jako legraci: porazit nativní s2s v blind hovorech jen tím, že se zbavíte korporátní HR kadence, a přitom nechat Parakeet, Gemmu a Breeze vyměnitelné, je podle něj „docela hackovatelné“.

Zbytek vlákna je směs nadšení a praktických much. u/frograven chválí Gemmu jako „skvělou na tenhle typ věcí“, u/vamsammy potvrzuje, že to na jeho Macu funguje, ale když vypne wifi, hovor zamrzne — „to by se mělo opravit“. u/_TheWolfOfWalmart_ se ptá, proč agent mluví jako mileniál, a u/VotZeFuk plánuje na základní Gemmu nasypat dvacetitisícový persona prompt a čeká, kdy vznikne verze nad větším modelem typu GLM 5.3 Flash. Další se ptají na jazyky a na to, jestli je model necenzurovaný; u/nostriluu by radši asistenty, kteří znějí jako srozumitelní roboti, protože tenhle „jen dláždí cestu, aby nahradil skutečné lidi“.

Co si z toho odnést: levná kaskáda open-source modelů dnes umí v telefonu působit lidštěji než velký nativní model — a to je pro lokální nasazení zajímavější než jakýkoli benchmark.

[Zpět na index](00-index.md)
