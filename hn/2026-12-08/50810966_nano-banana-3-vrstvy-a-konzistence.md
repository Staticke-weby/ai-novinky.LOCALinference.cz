# 50810966
**Nano Banana 3 rozdělí obrázek na vrstvy a udrží postavy**

Hacker News · ollin · 8. prosinec 2026, 18:03 · 932 bodů / 469 komentářů · [diskuse](https://news.ycombinator.com/item?id=50810966)

Google DeepMind v pondělí představil Nano Banana 3 jako dosud nejpřesnější model pro úpravy obrázků. Model umí podle popisu nebo ťuknutí izolovat konkrétní objekt a měnit jen jej, zatímco zbytek scény zůstane nedotčený. Umí také rozložit plochý obrázek na vrstvy — pozadí, objekty a text — a domalovat, co bylo za jednotlivými prvky skryté. Přibylo průhledné pozadí, barvy zadané přesným hex kódem, volba fontu, výstupy ve formátu SVG a zvětšování až do 8K.

Model se nasazuje globálně od dne oznámení: v aplikaci Gemini, ve Vyhledávání Google, v Google AI Studio, v nástroji Google Flow a přes placené Gemini API. V kreativních nástrojích běží v Adobe, Figma Weave, Comfy a Unreal Engine. Google zároveň připomíná, že každý takto vytvořený nebo upravený obrázek nese neviditelný vodoznak SynthID a metadata C2PA, takže je možné dohledat jeho původ a historii úprav.

Diskuse se ale hned stočila jinam než k technickým parametrům. Nejhlasitější linka je o důvěře: „Skvělé, další eroze naší schopnosti věřit jakýmkoli obrázkům,“ napsal uživatel suddenlybananas. Následovala série hořkých vtipů — uživatel speedgoose poznamenal, že „začíná mít pocit, že ty obrazy Ježíše nemusí být tak přesné“, a MSFT_Edging dodal, že „to byl fajn osmdesátiletý běh fotografických důkazů“. Uživatel xp84 to obrací: podle něj by bylo společensky škodlivější dál naivně věřit, že manipulaci s obrazy lze vyloučit, protože vyrobit přesvědčivý falešný obrázek je dnes tak snadné jako dětská kresba.

Proti „dalšímu konci světa“ se ohradil SirMaster otázkou, jestli to celé přece jen nedělal Photoshop už dávno. waple mu odpověděl Magrittovým obrazem „Toto není dýmka“ a poznámkou, že varování před obrazy je staré jako písmo. samatman srovnání konkretizuje: za přelomový případ považuje vymazání Ježova ze společné fotografie se Stalinem a připomíná i dosazeného muže před tanky na náměstí Nebeského klidu.

Technická debata se vede o tom, co vlastně znamená „domalovat skryté“. Uživatel rafram upozornil, že model si pozadí za objektem neobnoví, ale pouze odhadne, co tam pravděpodobně bylo — a že formulace v blogpostu je v tomhle ohledu zavádějící. vunderba to přirovnává k pastem generativních zvětšovačů typu SeedVR2 ve srovnání s klasickými metodami, jako je Lanczos nebo ESRGAN.

Zazněly ale i konkrétní zkušenosti s tím, co model skutečně zvládl. scottlamb popsal, že diagram zipového sloučení pruhů, který mu dřívější modely kreslily jako scénu zkázy s auty v příkopu, tentokrát dával smysl. gavinray k tomu poznamenal jedinou vadu: blinkr má zapnutý jen druhé auto, to před ním ne. hubraumhugo potvrdil jiné zlepšení — při generování komiksů ve stylu xkcd už model nepřiřazuje bubliny špatným postavám napříč panely. A pippy360 přiznal, že rozdíl mezi skutečnou fotografií a výstupem z předchozí generace už nerozezná.

Čtenář si odnese dvě věci: nástroj je to působivý a jeho vrstvení i konzistence postav řeší reálné bolesti, ale čím lépe vypadá, tím méně se dá obrázku věřit jako důkazu.
