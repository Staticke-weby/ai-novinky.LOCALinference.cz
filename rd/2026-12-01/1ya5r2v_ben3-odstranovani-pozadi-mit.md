# 1ya5r2v
**BEN3: open-source model na odstranění pozadí s MIT licencí**

r/LocalLLaMA · u/PramaLLC · 1. prosince 2026, 16:10 · 939 bodů / 102 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1ya5r2v/)

Tým PramaLLC po téměř dvou letech od vydání BEN2 představil nástupce BEN3 pro odstraňování pozadí z obrázků a videa. Stojí na dvoustupňové architektuře MHFNet, která místo jedné masky vygeneruje tři kandidátní masky a fúzní síť je pak použije jako priory pro výslednou segmentaci. Model má 167 milionů parametrů, na RTX 3090 zvládne inferenci kolem 208 ms při spotřebě asi 1,7 GiB VRAM s FP16, umí dávkové zpracování obrázků i video a autoři hlásí nejlepší výsledek na sadě DIS-5k s hodnotou F-measure 0,905.

Nejhlasitější ohlas sklidila licence a lokální běh. u/pmttyji prostě poděkoval za MIT licenci a u/Federal_Signature708 to shrnul jako okamžitou záložku, zároveň se ale ptal, kolik paměti bude model potřebovat pro inference v 1080p a 4K. u/politefella0 připomněl, jak moc to znamená pro každého, kdo chce používat open source místo pekla od Adobe, a u/danielcar hlásí, že model rozběhal v reálném čase na webkameře s rozlišením 512 na čipu Strix Halo.

Zároveň se rychle ozvali skeptici kolem průhlednosti. u/Frequent-Conflict983 si všiml, že model neodstranil pozadí v brýlích, a u/saltyourhash dodal, že se sklem má stále potíže, což je ale pochopitelně těžké na hrany i průhlednost. Na to navázal u/get_homebrewed otázkou, zda model kromě čistých výřezů zvládne i skutečnou podporu průhlednosti ve stylu Corridor Key, a u/LoSboccacc rýpl, že bez alfa matování a korekce barev to není tak docela špička.

Třetí linka patří praktikům a srovnávání s konkurencí. u/9_Taurus píše, že tráví přes deset hodin týdně ručním odstraňováním pozadí za složitými stroji focenými ve tmě s vysokým ISO, takže má pochybnosti, ale hodlá model vyzkoušet. u/Numerous-Ad6217 se ptá na srovnání s BiRefNet a u/SmashShock na CorridorKey 2.0, zatímco u/GaboureySidibe tvrdí, že ukázky stojí na lehkých obrázcích, zatímco špička se pozná na obtížných scénách s částečnou průhledností a nutností odmíchat barvy pozadí. Vtipnější notu přidal u/createthiscom, podle kterého vychází nový model na odstranění pozadí každý týden, takže to musí být opravdu důležitý problém, který měl Photoshop vyřešit už před desítkami let.

Z diskuse tak vychází BEN3 jako rychlý a vstřícně licencovaný nástroj na běžné výřezy, u kterého teprve praxe ukáže, jak si povede na skle, průhlednostech a náročných reálných scénách.
