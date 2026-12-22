# Geometria della chiusura di un pentagono fra cinque esagoni

In una mappa cubica sferica connessa di girth almeno cinque, senza
tagli ciclici di meno di cinque archi, consideriamo un pentagono
circondato da cinque esagoni. Si tolgono i 20 vertici della corona
e in ciascun settore esagonale si congiungono le due estremità
esterne. L'esterno della corona è connesso già prima della chiusura.
Il ridotto è cubico, sferico, semplice, connesso e senza ponti.

## 1. Porte e tagli lungo il bordo

Il bordo della corona è un ciclo semplice di 15 vertici. Nel
settore $i$ segue il cammino $w_i,p_i,q_i,w_{i+1}$, con indici
modulo cinque. Ogni $w_i$ ha un raggio verso il pentagono centrale.
Le dieci porte sono i $p_i,q_i$, a distanze successive uno e due
sul bordo. I cinque archi di chiusura accoppiano le gambe di $p_i$
e $q_i$ per ogni $i$.
[Geometria della corona](primal_fullerene_coverage-v1.md#1-scelta-e-geometria-della-corona)

Sia $E$ il grafo indotto dai vertici fuori dalla corona, disegnato
nel disco complementare. Le gambe di due sottografi connessi e
disgiunti di $E$ non possono alternarsi sul bordo. Due collegamenti
fra estremi alternati dovrebbero infatti intersecarsi nel disco.
In particolare, tolto un ponte di $E$ quando $E$ è connesso, le
porte delle due sponde formano due intervalli circolari.

Sia $A$ una parte di $E$ le cui gambe occupano un intervallo proprio
di porte. Uniamo ad $A$ tutti i vertici del tratto $I$ del bordo dalla
prima all'ultima porta dell'intervallo. Tutte le gambe di $A$
diventano archi interni e il taglio risultante ha taglia

$$|\delta_G(A\cup V(I))|=|\delta_E(A)|+2+r(I),$$

dove $r(I)$ conta i raggi che arrivano su $I$. Il termine due
conta i due lati del bordo alle estremità di $I$. Il pentagono
centrale rimane intero sull'altra sponda.

## 2. Connessione dell'esterno

Se $E$ fosse disconnesso, ogni sua componente avrebbe almeno una
gamba per la connessione della mappa. Le componenti danno una
partizione non incrociata delle porte. In una tale partizione con
almeno due blocchi ci sono almeno due blocchi contigui. Per vederlo,
fissiamo un blocco $B$. Ogni altro blocco giace in una sola lacuna
fra porte consecutive di $B$. In ogni lacuna non vuota, un blocco
di ampiezza minima dal primo all'ultimo dei suoi elementi è
contiguo. Una porta estranea al suo interno apparterrebbe infatti
a un blocco interamente contenuto in una lacuna più piccola. Se
$B$ è contiguo, basta il blocco trovato nella sua unica lacuna non
vuota. Altrimenti ci sono almeno due lacune non vuote.

Una delle componenti con porte contigue, diciamo $A$, ha quindi
al più cinque porte. Le distanze alternate uno e due fanno passare
il tratto $I$ per al più due arrivi di raggi, perché ci sono al più
quattro intervalli fra le sue porte. La formula del §1 dà un taglio
di al più quattro archi. Il pentagono centrale sta dal lato opposto,
quindi $A$ è aciclica. In una ripartizione $5+5$, il conto vale per
ciascuna componente.

Un albero cubico parziale con $k$ gambe ha $k-2$ vertici. Con tre
gambe, $A$ è un solo vertice e due delle sue porte sono consecutive.
Con quattro o cinque gambe, ha almeno due foglie. Ogni foglia ha due
gambe e il cammino fra le loro porte attraverso la foglia divide il
disco. Il resto di $A$ è connesso e tutte le altre porte di $A$
giacciono dalla stessa parte del cammino. Le due porte della foglia
sono dunque consecutive nell'ordine circolare di $A$. Al più una
coppia di foglia è la coppia formata dagli estremi dell'intero
intervallo di $A$. Almeno una coppia è quindi consecutiva anche
sul bordo della corona. Due gambe sullo stesso vertice che arrivano
a porte consecutive completano un ciclo di tre o quattro archi.
La girth esclude tutti questi alberi. Con una o due gambe la
formula esclude già un albero non vuoto. Quindi $E$ è connesso.

## 3. I ponti e gli archi di chiusura

Una foglia di $E$ avrebbe due gambe consecutive fra tutte e dieci
le porte, per lo stesso argomento del cammino nel disco. Ne
risulterebbe un ciclo di tre o quattro archi. Poiché dieci gambe
richiedono più di un vertice esterno, $E$ ha grado minimo almeno
due. Entrambe le sponde di un ponte di $E$ contengono un ciclo.
Un albero con almeno due vertici avrebbe una foglia diversa
dall'attacco del ponte, e una sponda con un solo vertice darebbe
grado uno in $E$.

Il taglio di una sponda con $k$ gambe conta $k+1$ archi in $G$,
includendo il ponte. Deve valere $k\ge4$. Le sole partizioni
possibili delle porte sono quindi $4+6$ e $5+5$, sempre con
intervalli contigui.

- Nel caso $5+5$, un arco di chiusura unisce le due sponde. Un
  intervallo dispari spezza una coppia a una delle sue estremità.
- Nel caso $4+6$, il lato da quattro può spezzare due coppie, nel
  qual caso due archi di chiusura attraversano il ponte. L'altra
  possibilità è che l'intervallo da quattro sia formato da due
  coppie intere. Il suo tratto $I$ ha distanze $1,2,1$ fra porte
  e contiene un solo arrivo di raggio. Per il §1 il taglio di
  $A\cup V(I)$ ha taglia $1+2+1=4$. Poiché $A$ contiene un ciclo
  e l'altra sponda contiene il pentagono centrale, questo caso è
  escluso.

Gli archi di chiusura sono planari perché accoppiano porte
consecutive in coppie disgiunte. Ogni vertice esterno aveva al
più una gamba, per il grado minimo di $E$, quindi i loro estremi
sono distinti. Un arco già esistente tra due estremi accoppiati
formerebbe un quadrato con le due gambe e il lato $p_iq_i$. Ne
segue la semplicità del ridotto. La chiusura ripristina il grado
tre, aggira ogni ponte originario di $E$ e aggiunge solo archi
i cui estremi sono già collegati in $E$. Il ridotto è perciò
connesso e senza ponti.

Se $E$ ha un ponte, il suo lato da quattro o da cinque porte
ammette un tratto $I$ con esattamente due arrivi di raggi. In
entrambi i casi $|\delta_G(A\cup V(I))|=1+2+2=5$. La sponda
allargata contiene un ciclo e più di cinque vertici. L'altra
contiene il pentagono centrale e la seconda sponda, anch'essa
ciclica. Quindi, se ogni taglio ciclico da cinque archi isola
un pentagono, $E$ è già senza ponti prima della chiusura.

## 4. Esempi con e senza un 4-taglio ciclico

Per costruire gli esterni verificati, usiamo sponde $B_m$ con due
cicli, l'uno di vertici $u_0,v_0,\ldots,u_{m-1},v_{m-1}$, l'altro
di vertici $z_0,\ldots,z_{m-1}$. Si aggiunge un arco $v_i z_i$
per ogni $i$ e si usano gli $u_i$ come estremi delle gambe. Si
attaccano due sponde in intervalli contigui di porte, seguendo
l'ordine degli $u_i$. Negli esempi con un ponte, si riserva
l'ultimo $u_i$ di ciascuna sponda per l'arco fra le due.

| Sponde | Prima porta | Configurazione esterna | Vertici | Taglio ciclico minimo | Ponti dopo la chiusura |
|---|---|---|---:|---:|---:|
| $B_5,B_5$ | $p_0$ | Due componenti $5+5$ | 50 | 4 | 1 |
| $B_5,B_7$ | $p_0$ | Ponte $4+6$, due coppie intere nel lato da quattro | 56 | 4 | 1 |
| $B_5,B_7$ | $q_0$ | Ponte $4+6$, due coppie spezzate | 56 | 5 | 0 |
| $B_6,B_6$ | $p_0$ | Ponte $5+5$ | 56 | 5 | 0 |

Tutte le mappe hanno girth cinque. Per verificare il taglio
ciclico minimo, basta calcolare i tagli minimi che separano
coppie di contorni facciali disgiunti. Infatti si può prendere
un taglio ciclico minimo con entrambe le sponde connesse. Un
ciclo su una sponda delimita un disco che evita la sponda
opposta, perché quest'ultima è connessa. Una faccia incidente
al ciclo su quel lato ha quindi tutti i vertici sulla stessa
sponda. Si ragiona allo stesso modo per l'altra sponda. Il
controllo ha esaminato 276 coppie disgiunte nel primo esempio
e 351 in ciascuno degli altri.

I primi due esempi mostrano la necessità dell'ipotesi sui tagli
per la sicurezza di questa chiusura. Negli ultimi due, un ponte
dell'esterno è compatibile con le ipotesi e viene aggirato dalla
chiusura.
