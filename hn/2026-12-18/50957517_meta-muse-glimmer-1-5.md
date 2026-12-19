# 50957517
**Meta vydala Muse Glimmer 1.5, 30B lokální model**

Hacker News · giancarlostoro · 18. prosinec 2026, 22:24 · 413 bodů / 130 komentářů · [diskuse](https://news.ycombinator.com/item?id=50957517)

Meta představila Muse Glimmer 1.5, zatím nejsilnější lokální open-weight model: hustý 30miliardový multimodální
model s váhami pod licencí Apache 2.0, který běží na podporovaných GPU i kompatibilních Macích. Podle
výrobce nabízí nejlepší agentický a kódovací výkon ve své velikosti, zvládá dlouhé sezení s trvalým stavem
mezi restarty, samo spravuje paměť a používá nástroje. Umí číst obrazovku a dokumenty a na základě toho
jednat přes připojené aplikace. Váhy jsou ke stažení na Hugging Face, k dispozici jsou návody pro llama.cpp,
vLLM, kvantizaci, spekulativní dekódování i ExecuTorch.

V benchmarkové tabulce Meta staví model proti Mistralu Inkling 2 Mini a modelům Qwen 3.8-27B a Qwen4-35B-A3B.
Nejvýraznější je skok u agentických úloh: v AA-Briefcase v1.1 dosahuje 1 547 Elo bodů oproti 1 485 u
Qwen4-35B-A3B, v DeepSWE v1.1 dává 74,1 %, v Terminal-Bench 4.1-AA 34,9 % a u ScreenSpot Pro se s pomocí
Pythonu dostává na 83,9 %.

Diskuse se brzy stočila k hardwaru. Uživatel dist-epoch si posteskl, že „tolik malým modelům je jen těsně nad
to, co se vejde do 16 GB VRAM — tenhle má 17 GB". miloignis to upřesnil: Meta míří na 24GB karty, protože
s 1M kontextem a vizuálním enkoderem na CPU je potřeba kolem 22 GB. derac oponuje, že modely téhle velikosti
rozjíždí rychle na 12GB 3080 Ti a 64 GB systémové RAM, a Tade0 s dgellem přidávají zkušenost, že Mistral 5 Nano
jim i na 8GB kartě běží zhruba 13–25 tokenů za sekundu. Uživatel skohan ale připomíná, že k váhám je potřeba
ještě místo na KV cache.

Wheen situaci rámuje jako zlaté časy: „Před pár měsíci byl GLM-5.3-Flash můj standard pro levný inference a
teď mám dva modely, které ho lokálně předběhnou. Dneska se máme dobře." Komunita prý modely nad 16 GB rychle
kvantizuje a Unsloth už podle Retro_Dev vydal i GGUF repozitář. Tentýž uživatel upozornil na hodnocení od
Artificial Analysis a odhaduje, že hustý model proti MoE Qwen4-35B-A3B může být schopnější, i když pomalejší.
dofm dodává, že původní Muse Glimmer už mu přišel příjemnější na používání než Qwen 4 35B — píše lépe a
odpovídá stručněji. Část vlákna hodnotí benchmarky skepticky: podle ekianjo totiž Artificial Analysis
neumožňuje kompakci kontextu.

Stranou se řešily i maličkosti okolo vydání. gslepak postnul přímý odkaz na Hugging Face, protože ho Meta
v oznámení neuvedla, a easterncalculus si stěžoval na přihlašování při stahování; andai namítal, že právě
tak se modely financují. Celý příspěvek původně nesl jen název rodiny modelů, takže a_e_k poprosil
moderátora danga o doplnění „1.5" do titulku — autor příspěvku giancarlostoro to nakonec na mobilu přehlédl
a opravil sám. Jak napsal esafak, modelům Meta se prý začalo dařit až po odchodu LeCuna, a skohan to uzavřel
vtipem, že „Anthropic chce tenhle model zakázat".

Lokální model, který zvládne hodiny běžící agenty, je dnes hlavně otázkou toho, kolik paměti jste ochotni
obětovat GPU nebo Macu — a výběr je větší než kdy dřív.
