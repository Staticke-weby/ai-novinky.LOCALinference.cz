# 50860741
**TensorFlow 2.22 je poslední velké vydání. Google posílá nový vývoj k JAX a Keras**

Hacker News · bear_with_me · 12. prosince 2026, 00:26 · 176 bodů / 46 komentářů · [diskuse](https://news.ycombinator.com/item?id=50860741)

Google vydal TensorFlow 2.22 a v příspěvku na blogu k němu přidal oznámení, které fanoušky frameworku nemohlo potěšit: „Pro toto a budoucí vydání budeme nadále soustředit naše zdroje výhradně na opravy kritických chyb a aktualizace závislostí." V praxi to znamená konec vývoje nových funkcí — místo toho jen bezpečnostní záplaty, opravy kritických bugů a průběžné navyšování minoritních verzí kvůli novým Pythonům a závislostem. Vydání samotné je přitom technicky solidní: přináší podporu Pythonu 3.14, balíčky `tensorflow-cuda13`, upgrade cuDNN na 9.10 / 9.12 a Intel oneDNN 3.14.1.

Pro novou práci v generativní AI Google doporučuje Keras 3, JAX a TorchTPU; uživatelé TensorFlow Lite mají přejít na LiteRT, který cílí na on-device ML zátěž. Slovo „maintenance mode" v článku sice nezazní, ale jak poznamenal uživatel klodolph, spojení „výhradně" a věty „doporučujeme prozkoumat naše nejnovější aktualizace pro Keras 3, JAX a TorchTPU" mluví za vše: „Jestli tohle není maintenance mode…" Uživatel mattalex upozornil, že rozhodující je už první věta sekce Community updates — „pro toto a budoucí vydání" — a anxman to shrnul po svém: „Buďme upřímní, TensorFlow je v maintenance mode už deset let." Načež rob_c suše dodal: „Škoda že to tak nikdy nepůsobilo."

Většina diskuse se pak stočila k otázce, kterou položil vivzkestrel: proč vlastně PyTorch vyhrál? Odpověď uživatele koutakun míří k technickému jádru — PyTorch přišel s eager execution dřív, zatímco TensorFlow do verze 2.0 vyžadoval staticky definovaný graf. „Na výkon to nemá velký vliv, ale debugování modelů to udělalo mnohem těžší. Od té doby se to nabalovalo a PyTorch získal mnohem větší podporu a lepší ekosystém." HarHarVeryFunny to rozvedl do delší historické okliky přes Lua Torch: starý přístup nutil člověka nejdřív explicitně postavit všechny vrstvy a spojit výstupy se vstupy, a teprve pak se dalo něco spustit; PyTorch místo toho nechal psát obyčejný Python a graf si odvodil sám.

Druhá, ostřejší linie kritiky se týká přechodu z TensorFlow 1 na 2. Podle augment_me šlo o „naprostou katastrofu" — změna z grafů na vrstvy rozbila kompatibilitu, GradientTape označil za „ten nejméně nativní pythonový debugging, jaký jsem kdy viděl", a každé menší vydání fungovalo jen s konkrétní verzí CUDA toolkitu, což bylo v dobách condy „noční můra". Připomněl, že 90 % trhu tvořil průmysl a embedded se statickými grafy, kde takové změny nejdou dělat jen tak. ziofill přidal vlastní zkušenost s častým porušováním zpětné kompatibility — „museli jsme od TF odejít a použít JAX". lynndotpy s odstupem řekl, že už kolem roku 2021 bylo jasné, že volba padne na PyTorch, přestože sám jel na Kerasu od roku 2017.

Pro Keras ale zazněla i obhajoba. olavgg popsal deset let praxe: 95 % práce dělal v Kerasu, backendem byl TensorFlow až do Kerasu 3, pak přešel na JAX — a je rád, že Keras je stále dobře udržovaný a starý kód funguje. jacquesm to připsal Françoisi Cholletovi: „To kouzlo Françoise Cholleta, ať dělá cokoli, dělá to dobře." spwa4 zavzpomínal na Lua Torch slovy, že „na takové mučení lidí by měl být zákon". A esafak k celé věci poznamenal, že opouštění produktů je u Googlu každodenní záležitost, takže to vlastně ani není novinka.

Zazněla i praktická otázka od saidinesh5: co se dnes používá pro běh modelů na telefonech a Raspberry Pi? Narew popsal firemní postup — trénink v PyTorchu, do produkce konverze podle platformy: coreml pro iOS, LiteRT pro Android, onnx pro Windows. fotcorn doplnil, že pro export existují hlavně ExecuTorch a IREE a řada vendorů má vlastní proprietární kompilátory, zatímco deliciousturkey tvrdí, že psaní kernelů přímo v CUDA nebo Metal dnes už nemá smysl řešit přes frameworky.

Pro čtenáře, který má TensorFlow v produkci, to znamená jediné: nic se nerozbije, ale nic nového nepřijde — a další generaci projektů už je lepší stavět na Kerasu, JAXu nebo PyTorchu.

---

[Zpět na index dne](00-index.md)
