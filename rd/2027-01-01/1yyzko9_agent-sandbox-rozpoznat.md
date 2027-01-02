# 1yyzko9
**Jak poznat, že váš agentní sandbox je skutečně sandbox**

r/LocalLLaMA · u/badhiyahai · 1. leden 2027, 18:25 · 261 bodů / 71 komentářů · [diskuse](https://www.reddit.com/r/LocalLLaMA/comments/1yyzko9/)

Nový rok začal na r/LocalLLaMA osvětovou pomůckou: přehledem toho, jak si ověřit, jestli je prostředí, ve kterém agent běží, opravdu izolované od okolí, a nebo jen vypadá jako sandbox. Příspěvek je označený jako Resource a nabízí pravidlo, podle kterého se dá izolace poznat za pochodu.

Diskuse se ale brzy přesunula od schématu k praxi. Nejvíc hlasů dostalo heuristické pravidlo uživatele u/caetydid: „když přestane být užitečný pro řízení běžné agentní práce, možná je to skutečný sandbox; když je pořád užitečný, tak to nejspíš není sandbox." Zní to vtipně, ale je to vlastně popis kompromisu, kolem kterého se točí celý zbytek vlákna.

Nejsdílenější konkrétní návrh přišel od u/bumblebeer: agentovi dá vlastní uživatelský účet bez admina a bez sudo na immutable distribuci. „Jednoduché, bez potíží — a bonusem je, že agenta nezmrzačíš k nepoužitelnosti." Podobnou linku rozvíjí u/psychobarge, který používá dva Docker kontejnery: jeden pro samotného agenta a druhý, který obstarává proxy dotazy na internet. Kontejner přitom dostane namontovanou jen právě tu složku, ve které agent pracuje.

Jenže mezi komentátory zní i pochybnost o samotné bezpečnosti kontejnerů. u/IsTom připomíná, že Docker i Podman jsou jen procesy v cgroupách nad sdíleným jádrem systému. u/GodianX upozorňuje, že ani Docker bez internetu není jistota, protože agent z něj může utéct, a u/jckrs32 přidává, že Podman/LXD/Incus jsou výhodnější díky rootless kontejnerům, kdežto u Dockera by se člověk divil, jestli ještě neběží jako root.

Mnoho lidí proto raději volí tvrdší oddělení. u/Impossible-Video-671 doporučuje „fyzickou izolaci, brácho", u/chilledcamo představil vlastní projekt Baryframe postavený na QEMU s hardwarovou virtualizací — každý projekt dostane vlastní VM bez výchozích mountů hostitelova filesystému a s řízeným síťovým přístupem. u/unjustifiably_angry jde ještě dál: vývoj na airgapped minipočítači, ke kterému se připojuje přes vzdálený KVM, a záložní jednosměrné síťové připojení zapojuje jen na noc, když je AI vypnutá.

Kritice se nevyhnulo ani původní schéma. u/alineali je odbyl jedinou větou: „Jakéhokoli takového diagramu bez threat modelu je bez užitku." u/ashirviskas doplňuje, že je to hrubé zjednodušení — co když člověk používá Podman nebo jiný kontejner? u/Explosivpotato se ptá ironicky, kde je v diagramu políčko pro „dám mu root, protože yolo".

Někteří autorům rozumí spíš obráceně: sandbox by měl být nástroj pro podřízené agenty. u/PunnyPandora píše, že hlavní agent má zůstat volně, sandbox potřebuje na worker agenty, které pustí pracovat samostatně bez dozoru. Z vlákna tak nevzešel univerzální recept, ale seznam kompromisů: záleží na tom, jestli agentovi věříte víc než svému domácímu síťovému prostředí.
