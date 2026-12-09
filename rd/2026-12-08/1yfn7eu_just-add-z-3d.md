# 1yfn7eu
**Just Add Z: z fotky udělá rigovanou 3D postavu**

r/ClaudeAI · u/Lozerg · 8. prosinec 2026, 04:39 · 636 bodů / 53 komentářů · [diskuse](https://www.reddit.com/r/ClaudeAI/comments/1yfn7eu/)

Kdo potřebuje 3D postavy do hry a nechce se učit v Blenderu, může si od tohoto týdne pomoct pluginem Just Add Z pro Claude Code. Po příkazu `/3d` se otevře samostatné 3D studio v novém okně a dál se pracuje jen v chatu: z jedné fotky nebo z čelního, bočního a zadního pohledu vznikne texturovaný model, za minutu či dvě k němu přibudou kosti s názvy podle Mixama, takže na něj sedí mixamovské animace. Plugin umí i animace popsané slovy („pomalá těžká chůze"), chůzi, postoj, kousání a plivání u mnohanohých tvorů, efektové flipbooky z 18 presetů a export do GLB, FBX nebo USDZ s omezeným počtem polygonů a menšími texturami.

Autora nejvíc baví kontrola před zobrazením výsledku: Claude nejdřív změří každý snímek na postavě — ruku uvnitř těla, nohu pod podlahou — a podezřelé snímky si sám prohlédne. Právě to komunita vyzdvihla nejvíc. „Nechat Claude zkontrolovat proříznuté snímky před zobrazením výstupu je ten skutečný rozdíl, většina agentních pipeline ověření přeskočí a prostě vyplivne rozbitý výsledek," napsal u/Embarrassed_Cost2533. u/ikrasnopolsky se ptá na detail: když Claude ruku v těle nebo nohu pod podlahou najde, přepíše klíčové snímky, nebo celý klip vygeneruje znovu?

Nejvýš v diskusi se ale vyšplhal dotaz u/OXXXiiXXXO, jestli to umí porno — „nemyslím to ze srandy, fakt mě to zajímá". Automatické shrnutí vlákna po padesáti komentářích odpovídá, že nejspíš ne: guardrails Claude explicitní požadavky zablokují. Jeden uživatel prý uspěl s texturami spodního prádla na nahý základní model, dál to nezkoušel, a thread se rychle zvrtl do vtipů o smršťování ve stylu Seinfelda.

Největší výtka míří k platformě. Plugin je jen pro Windows 10 a 11, takže majitelé Maců zůstali u nadšení s podmínkou — u/TriggerHydrant to shrnul jako „škoda, že je to jen pro Windows, vypadá to skvěle, ale jsem na Macu". Náročné je i vybavení: kosti potřebují 16 GB grafické paměti a všechny enginy dohromady asi 86 GB na disku, byť se dá vybrat jen část. u/boynet2 se proto ptá, které z lokálních modelů ještě rozjede s 5070 a 12 GB VRAM.

Ozvaly se i praktické otázky k nasazení. u/RavenJe94 zajímá, jestli fotka musí být v póze T, u/PrincipalSkudworth zase jak si plugin poradí s plášti a dlouhými kabáty procházejícími tělem. u/Massive_Second_4005 přiznal, že začal stavět něco podobného čistě pro animace, a je rád, že ušetří práci i tokeny. Nechybí ani ironie: u/Emotional-Cut2952 si pochvaluje „svou neoptimalizovanou topologii, rozmazané textury, pečené osvětlení a levné voxelové autorigované modely", a jeden komentující to celé odbyl slovy, že to vypadá jako hovno.

Autor přiznává, že plugin zatím zkoušel jen na svém počítači, a žádá, aby mu lidé hlásili, co se na jejich stroji rozbije. Enginy jsou zdarma a běží lokálně (Pixal3D, TRELLIS.2, SkinTokens, NVIDIA Kimodo a Wan 2.2), nic se nestahuje bez potvrzení, a kdo má AMD nebo Intel, může modely a kosti nechat dělat placenou cloudovou službou Tripo. Kód je pod licencí MIT na GitHubu lurkar/just-add-z.
