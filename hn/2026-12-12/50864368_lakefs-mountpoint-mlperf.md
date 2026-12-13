# 50864368
**lakeFS Mount porazil Mountpoint od AWS v MLPerf Storage**

Hacker News · versionninja · 12. prosince 2026, 11:20 · 66 bodů / 15 komentářů · [diskuse](https://news.ycombinator.com/item?id=50864368)

lakeFS zveřejnil měření, ve kterém jeho Mount překonal Mountpoint for Amazon S3 v benchmarku MLPerf Storage 1.0.1 na datasetu 3D U-net. Na instanci m6idn.8xlarge se 32 vCPU, 128 GiB RAM, 50 Gbps sítí a 1,9 TB lokálního NVMe dosáhl Mount 1171 MB/s při cold čtení proti 938 MB/s u Mountpointu, u warm čtení 2522 MB/s proti 1609 MB/s. Autoři Yahli Ramberg a Ariel Shaqed mluví o zhruba čtvrtinovém a víc než polovičním zlepšení.

Celých 40 TiB dat by se měřilo těžko, a tak z 280 tisíc objektů náhodně vybrali 2400 souborů o celkových zhruba 334 GB. To je víc než paměť stroje, ale dost málo na to, aby se pracovní sada vešla do diskové cache — první kolo tak měří cold start, druhé warm start. Mount běžel ve verzi 0.15.0 s 8MiB chunky a 32 chunky read-aheadu, Mountpoint 1.24.0 se 128 vlákny a výchozí velikostí části 8 MiB. lakeFS sám zůstává mimo datovou cestu, takže rozdíl jde na vrub implementaci mountu.

V diskusi se ale ozvalo hned několik pochybovačů. Uživatel dangoodmanUT napsal, že „překonat mountpoint není vůbec těžké, má hromadu režie“, a bushbaba ho doplnil: „Mountpoint není na vysoký výkon, je pro legacy workloady, které potřebují filesystem přístup k velkým datům v S3. Když chcete rychlost, jděte rovnou objektově.“ To je věcný protiargument k celému srovnání — konkurent tu nemusí být navržený na stejnou disciplínu.

mjevans si prošel testovací konfiguraci a přepočítal ji: z 334 GB na 2400 souborů vychází zhruba 143 MB na soubor, i když podle něj půjde o rozptyl od malých konfiguráků po velké obrazy. Zajímalo by ho, proč ve srovnáních chybí třeba CephFS, a přiložil odkazy na práce z CERNu o CephFS a EOS. Právě tam by se podle něj hledal férovější soupeř než S3 mount.

Druhá linka diskuse je spíš varování než technika. Uživatel mrktf upozornil, že bezplatná verze lakeFS dovoluje jen jednoho přihlášeného uživatele: „Tady jsem se spálil, čekal jsem aspoň ruční workaround, protože jsem potřeboval demo se dvěma rolemi.“ Následně se vlákno zvrhlo do politiky poté, co speedgoose doporučil zjistit, ze které země lakeFS pochází; mathfailure to označil za antisemitské a inglor odpověděl dlouhým výčtem, že by při takovém filtru musel vyhodit Node.js, PHP, C++, čipy NVIDIA, AMD i Intel a cloud AWS, GCP a Azure, a uzavřel to výzvou „nechme politiku mimo startupy na lidské úrovni — nenáviďme vlády“.

Padl i vlastní tip: davnn po zkušenostech s git LFS a DVC tvrdí, že mu na velké soubory stačí obyčejný Git se zámkovým souborem, rychlá lokální cache a rozhraní objektového úložiště, a odkázal na svůj projekt getgat.dev. Sám lakonicky dodal „disclaimer: postavil jsem gat“ — takže čtenář si může vybrat, jestli jde o radu, nebo o reklamu.

Pro čtenáře zůstává hlavní číslo: 1171 MB/s v cold a 2522 MB/s ve warm čtení, s vlastním benchmarkem dodavatele a bez nezávislé replikace.

---

[Zpět na index dne](00-index.md)
