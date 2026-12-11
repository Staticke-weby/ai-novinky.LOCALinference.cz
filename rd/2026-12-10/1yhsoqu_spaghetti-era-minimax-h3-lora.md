# 1yhsoqu
**Spaghetti Era: LoRA, která vrací snovou logiku videím z roku 2023**

r/StableDiffusion · u/KayBro · 10. prosince 2026, 21:26 · 291 bodů / 44 komentářů · [diskuse](https://www.reddit.com/r/StableDiffusion/comments/1yhsoqu/)

Autor pod přezdívkou u/KayBro vydal LoRA pro MiniMax H3 s názvem Spaghetti Era, která má vrátit chaotickou snovou logiku text-to-video modelů z roku 2023 — jen v moderní kvalitě. Zadání si položil jednoduše: roky se AI video honilo za realismem, uvěřitelnými rukama a jídlem, které zůstane jídlem. Otázka zněla, co jsme přitom ztratili. Výsledek je zdarma na Civitai, trigger je `oldt2v style`.

LoRA vznikla z ručně vybraných klipů původních modelů ModelScope a Zeroscope. Autor vygeneroval zhruba 720 klipů s banálními každodenními prompty — jídlo, vaření, objetí, sport — a z nich vybral 150 nejdivnějších. Ty pak prošly čištěním: vodoznak Shutterstocku zahladil nástroj LaMa, klipy upscaloval SeedVR2 7B a RIFE je interpoloval z 8 na 24 fps, zvuk doplnil MMAudio, protože H3 se trénuje na zvuku i obrazu současně. Popisky psal Qwen3-VL-8B tak, jako by každý klip dopadl přesně podle zadání, a filtr zakázaných slov vystrnadil výrazy jako „morphing", „distorted" nebo „blurry". Cílem bylo, aby LoRA dělala chaos, ne jen rozostření. Trénink proběhl v Civitai H3 traineru, epocha 16, přibližně 6000 kroků.

Síla efektu se dá dávkovat: při 0,6 jde o „jemně špatné", kolem 1,0 je to „pořádně rok 2023" a od 1,5 výš se věci vymykají kontrole. Autor na okraj dodal, že se zápornou hodnotou mezi −0,2 a −0,5 lze dostat i o něco filmovější obraz, byť to prý ještě neotestoval pořádně.

Nejvýš v diskusi skončil vzkaz u/Zestyclose839: „FIRMY, PROSÍM, použijte tenhle model pro letošní reklamy na Super Bowl." Hned za ním stojí u/urabewe s úlevou, že je konečně v Stable Diffusion kvalitní příspěvek, a u/Zipp425 si stýská, že si pamatuje, jak se na Redditu mluvilo o tom, že někdo jednou znovu vytvoří styl těch otřesných t2v modelů. „Tak jsme v budoucnosti."

Zbytek vlákna se nese v duchu okouzleného zděšení. u/tittock to shrnul jako „Tohle je prokleté. Miluju to," u/motorhead84 poznamenal, že to „jede plný Picasso", a u/Neat_Possession8577 prohlásil, že je dosaženo AGI. u/ImUrFranda dostal „ten graf na konci".

Nostalgie je tu hlavní motiv. u/lechatsportif se ptá, jak může být nostalgický po technologii staré tři roky, u/mastaquake předpovídá, že až se lokální modely dotáhnou na špičkové, budou potřeba právě takové LoRA, které nás vrátí na začátek. A u/Dwedit připomíná, že skutečná výzva by bylo replikovat „Pizza Nuggets". Ne každý je nadšený — u/BrofessorFarnsworth dal příspěvek dolů „za ty zvuky při jezení".

Spaghetti Era je vlastně malá lekce z historie: kvalita, kterou jsme se naučili považovat za samozřejmou, není totéž co zajímavost — a někdy stačí 150 nejdivnějších klipů, aby se ta zajímavost vrátila.
