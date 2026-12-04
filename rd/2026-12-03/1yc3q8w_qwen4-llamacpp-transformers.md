# 1yc3q8w
**Qwen4 se dostal do llama.cpp i transformers — model ale ještě ne**

r/LocalLLaMA · u/Asleep_Literature_70 · 3. prosince 2026, 20:56 · 687 bodů / 162 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yc3q8w/)

llama.cpp ve čtvrtek sloučil pull request #33626 s podporou Qwen4. Autorem je ngxson, změny schválil CISC a merge commit 74e7f44 zamířil do masteru s 25 z 26 prošlých kontrol. Ve stejný den běžel i odpovídající PR v transformerech #51678, takže obě klíčové knihovny umí Qwen4 dřív, než Qwen vůbec oznámil vydání modelu.

Nový typ `qwen4_moe` (`Qwen4MoeForConditionalGeneration`) se v llama.cpp mapuje na existující graf `qwen4_exp`; v transformerech zase třídy `qwen4_moe` dědí z `qwen4_exp` beze změny konfigurace i názvů tensorů. Architektura počítá s PLE, hyper-connections, QSA indexery a n-gram embeddingy a rodina má zahrnovat dense Qwen4 i Qwen4-35B-A3B. Další PR v návaznosti už skládají 35B-A3B GGUF pro Unsloth, ezlocalai nebo strix-llama.cpp.

Nejvýš v diskusi skončil vtip u/LosEagle: „podporu pro Qwen4 jsme sloučili dřív než Qwen4." U/ps5cfw to shrnul ještě stručněji — „teď už nám chybí jen ty skutečné modely." Vlákno je plné netrpělivosti: u/6786_007 se ptá „Qwen 4 flash kdy?", u/El-Dixon píše „Přestaňte mě dráždit… myslel jsem, že už to je tady" a u/Fortyseven dodává, že nás jen kolektivně dráždí. U/SpaceTraveler2084 odhaduje, že by to mohlo vyjít v pátek.

Věcnější část se točí kolem architektury. U/robertpro01 chce vědět, jestli půjde o n-gramy, nebo i o looped architekturu, u/Barni275 se ptá, co se změnilo oproti Qwen3.8 27B, a u/ffgg333 zajímá, jak dlouho u předchozích modelů trvalo mezi podporou v llama.cpp a vydáním. U/tommket zaujalo, že PR byl otevřený i sloučený během pár hodin.

Praktické naděje shrnul u/silent-curious-dev: doufá, že 35B-A3B půjde zkvantovat na 8–9 GB s rozumným KL na Q2/Q3, bez expert pruning a bez doom loopingu, jakým trpěl Qwen3.6 na nízkých kvantech. Zkusit to chce na 16GB MacBooku Air s 14GB limitem pro GPU a kontextem 24k–32k tokenů. U/fortnite_pit_pus se ptá, jestli podporu dostal i vLLM, a u/JsThiago5 soudí, že zatím vyjde jen 35B.

Zbytek je oslava: u/Ok-Youth-160 mluví o „Qwismas miracle" a u/bhones slibuje, že po 44% zrychlení, které naměřil na Qwen3.8 UD 9B+MTP, by rád viděl, co udělá Qwen4.
