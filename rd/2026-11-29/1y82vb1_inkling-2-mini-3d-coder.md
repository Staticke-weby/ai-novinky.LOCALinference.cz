# 1y82vb1
**Inkling-2-Mini-3D-Coder zvládne scény s mnohem méně tokeny**

r/LocalLLaMA · u/ConfidentDinner6648 · 29. listopadu 2026, 03:05 · 601 bodů / 86 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1y82vb1/)

Autor vyladil model Inkling 2 Mini pro generování 3D scén v Three.js pomocí bezplatného dolaďování LoRA na vlastní sadě 7,1 tisíce příkladů. V testu devatenácti scén v kontextu 64 tisíc tokenů pátá epocha spotřebovala v průměru o 34,7 procenta méně tokenů než základ a ani jednou nenarazila na limit, zatímco základ ho vyčerpal ve dvanácti případech ze sedmdesáti. Největší úspora vyšla u řezu rodinným domem, kde spotřeba klesla až o 86,8 procenta při zachování čisté geometrie.

Dolaďování přitom bylo překvapivě nenáročné. Autor čekal, že se delším tréninkem LoRA rozpadnou proporce objektů, jak to zažil u pokusů s Qwenem, ale tady se to nestalo. Vysvětluje si to tím, že Inkling 2 Mini už slušné Three.js umí z výroby, takže adaptér musel výstupy jen zpřesnit a zkrátit přemýšlení, ne učit celou 3D geometrii od nuly. Hotové váhy ve formátech GGUF a Safetensors včetně samotného LoRA adaptéru slíbil nahrát na Hugging Face pod názvem ccore/Inkling-2-Mini-3D-Coder.

Nejvýše hodnocený komentář v diskusi řeší srovnání s Qwenem. Podle u/MerePotato slabší 3D ukázky Inklingu proti Qwenu neznamenají, že by byl model slabší, jen dosud neprošel specializovaným tréninkem v téhle oblasti. Podobnou zkušenost popisuje u/secunder73: čtyřmiliardový Qwen sice modeloval hezky, ale nerozuměl zadání, takže z kartonové krabice od bot udělal vždycky jen dřevěnou bednu. Právě proto si chce novinku vyzkoušet, stejně jako u/q_tech_x51, který zrovna nechává Inkling 2 generovat Three.js a hodlá ho rovnou vyměnit.

Druhá linka diskuse se točí kolem toho, co model obětoval. U/Substantial_Big3191 se ptá na obecné a agentní benchmarky a u/adityasaksianarki to rozvádí: úspora tokenů je skvělá, ale než novinku nasadí jako každodenní model, chtěl by vědět, co ztratil na obecných schopnostech. Zároveň uznává, že nula přetečení proti dvanácti u základu je pro dlouhé generování velký rozdíl. Praktičtěji se ptá u/MilkManGuy46290, jestli model umí jen konkrétní typy scén, nebo i širší kreativní zadání, a u/Andreea_tucker04 zajímá, zda autor hodnotil geometrii z vyrenderovaných scén, nebo jen z vygenerovaného kódu.

Třetí téma je lokální provoz. U/cookiengineer řeší rozdíl mezi kvantizacemi Q4_K_M a Q8, protože menší varianta by se i s cache vešla do 48 GB videopaměti a mohla by běžet celá na Vulkanu. U/Markus2816 se ptá, jak dlouho trvá jedna epocha a na jakém hardwaru, a u/TTV_Overhaul, který doma používá větší Qwen s 96tisícovým oknem, se ptá, jestli by mu menší specializovaný model neposloužil lépe na kódování. Mezitím u/blazze novinku s nadsázkou pasuje na špičku pro generování voxelů a další uživatelé si říkají o čistý LoRA adaptér a ptají se, na jakém postroji model spustit.

Z vlákna tak vychází jednoduchý obrázek: malý specializovaný model, který píše kratší a spolehlivější kód pro 3D scény, sbírá body hlavně u lidí, kteří ho chtějí hned nasadit lokálně a porovnat s obecnými modely.
