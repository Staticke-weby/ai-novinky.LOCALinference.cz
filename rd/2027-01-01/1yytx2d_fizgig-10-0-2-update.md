# 1yytx2d
**Fizgig 10.0.2: Krea 2 dostává Fast Identity a LoRA izolaci pro MiniMax H3**

r/StableDiffusion · u/shootthesound · 1. leden 2027, 14:01 · 298 bodů / 20 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1yytx2d/)

Open-source studio Fizgig vydalo na Nový rok aktualizaci 10.0.2, která přináší Fast Identity mód pro Krea 2 a novou testovací sadu pro LoRA izolaci. Podle autora je trénink člověka na Krea 2 zhruba 1,5× rychlejší na krok a při stejné podobnosti. LoRA izolace navíc nově trénuje i videoklipy na videomodelech, tedy i na MiniMax H3.

Fizgig je open-source workbench na trénink LoRA a fine-tuningu na spotřebitelských GPU — zvládne to od 8 GB VRAM. Podporuje Flux, Klein 9B, Fibo 2.0, Krea 2, MiniMax H3, Vimoo 1.0 Lite, Qwen Image 2.1, MOSS-Image, Ideogram 4.6, SenseNova U1.6, Z-Image Turbo & Base, SDXL i Anima. Kromě tréninku umí i opravu rozbitých LoRA bez přetrénování a epochy hodnotit okem v náhledech. V 10.0.2 přibyly také SDXL V-Pred checkpointy jako NoobAI V-Pred, které má na svědomí uživatel @kisuka.

Diskuse je malá, ale vesměs optimistická. Nejvýš vyskočil krátký komentář u/MomentJolly3535: „Jsem jednoduchý člověk, vidím Fizgig, dám upvote." Většina ostatních jsou novoroční přání — u/hyxon4 děkuje a doufá, že rok bude pro Fizgig i pro autora úspěšný, u/nicegrump děkuje za „skvělé aktualizace, které jsi pustil v roce 2026".

Sám autor u/shootthesound v komentáři upřesňuje, jak nová testovací sada funguje: přibalený skript najdete na kartě Subjects v tréninkovém tabu a vytvoří dvouosobní dataset pro izolaci. Pozor na jednu věc — dataset používá videoklipy, aby se dal vyzkoušet i na videomodelech, takže u obrázkových modelů si bere vyextrahované snímky. „Na špičkovou kvalitu u obrázkového modelu to není ideál, použít čisté obrázky je samozřejmě lepší," píše autor. Pro naučení se funkci na ověřeném datasetu to ale podle něj poslouží dobře.

Otázkou, která v komentářích skutečně visí, je Fast Identity. u/jaosntao ho označuje za to, co ho zajímá nejvíc: u portrétů podle něj nejde o to, aby se tvář podobala na jednom snímku, ale aby zůstala stejnou osobou, když se najednou změní světlo, úhel i pozadí — a kůže přitom nezplastovatěla. Když k tomu přidá i LoRA izolace, považuje to za velkou věc.

Zbylé dotazy jdou jinam: u/frogsty264371 se ptá, co je vlastně LoRA izolace — jestli víc než trénink jedné postavy. u/storo95 navrhuje podívat se na Magi-2, kde se dají odstranit určité experimenty a použít jen ty, které se hodí, což by model udělalo přátelštějším k běžnému hardwaru.

Kdo tedy na Nový rok hledá nástroj na vlastní LoRA, dostal od autora dárek i s návodem, jak si izolaci nejdřív vyzkoušet na připravené dvojici.
