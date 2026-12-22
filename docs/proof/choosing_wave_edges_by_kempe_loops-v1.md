# Scelta degli archi dell’onda a partire dai loop di Kempe

Partiamo da una colorazione di Tait del grafo corrente. Studiamo quali
fusioni della v8 danno subito un perimetro bicolore e come riconoscerle
sui loop di Kempe già presenti. Un perimetro bicolore coincide per
intero con un loop, perché a ogni suo vertice usa entrambi gli archi
della coppia di colori. [Regole di sicurezza della v8](wave_to_theta-v8.md#2-faces-and-safe-mergers).

## 1. Quando il nuovo perimetro eredita un loop intero

Sia $W$ la faccia attiva e siano $F_1,\ldots,F_k$ le vicine da assorbire,
con $k=1$ oppure $2$. Le facce si incontrano soltanto sugli archi
selezionati, ciascuno condiviso fra $W$ e una vicina. La loro unione è
un disco. Sia $P$ il bordo di tale disco prima di sopprimere gli estremi
degli archi selezionati e sia $P'$ il bordo dopo la soppressione.

**Criterio.** $P'$ è un loop di Kempe già presente, accorciato, se e solo
se gli archi selezionati hanno tutti lo stesso colore $C$ e sono gli
unici archi $C$ sui bordi delle facce coinvolte.

Infatti, se vale la condizione, $P$ usa soltanto gli altri due colori,
$A$ e $B$. Ogni vertice di $P$ ha esattamente due archi $A,B$ incidenti
e $P$ li contiene entrambi. Quindi $P$ è un intero loop $A,B$. Gli archi
selezionati ne sono corde. Si marcano i loro estremi, si scambiano $A$
e $B$ su tratti alterni fra marche consecutive e si sopprimono i
vertici marcati. Si ottiene $P'$ bicolore. Viceversa, se $P'$ segue per
intero un loop originario accorciato attraverso quei raccordi, allora
$P$ coincide con il loop prima dei raccordi. Ogni arco selezionato ha
il terzo colore agli estremi e quel colore è assente dal bordo $P$.

Per una fusione singola si cerca una corda $C$ che sia l’unico arco $C$
su ciascuna delle due facce. Per una doppia si cercano due corde dello
stesso colore, con due occorrenze di $C$ su $W$ e una su ciascuna vicina.
In entrambi i casi bastano i conteggi sui bordi.

## 2. Quando il colore cancellato rimane sul nuovo perimetro

Se si cancellano archi dello stesso colore $C$, la colorazione si può
trasportare lasciando fissi tutti gli archi $C$ superstiti esattamente
quando ogni loop $A,B$ contiene un numero pari di estremi degli archi
cancellati. Su ciascun loop gli archi si raccordano seguendo l’ordine
circolare. Il loop accorciato deve poter alternare $A,B$, quindi deve
avere lunghezza pari. Per la sufficienza si scambiano $A$ e $B$ su
tratti alterni fra estremi consecutivi prima di fare i raccordi.

Per una singola i due estremi devono dunque stare sullo stesso loop.
Per una doppia sono possibili due corde, sullo stesso loop o su due
loop, oppure due collegamenti fra gli stessi due loop. In quest’ultimo
caso il matching $C$ impone di cancellare i due archi insieme.

Supponiamo che $P'$ debba essere bicolore includendo $C$. Indicando
con $n_C(F)$ il numero di archi $C$ sul bordo di $F$, la cancellazione
dei $k$ archi e le $2k$ soppressioni danno

$$
n_C(P')=\sum_F n_C(F)-2k,
\qquad
|P'|=\sum_F |F|-4k .
$$

La somma è sulle facce coinvolte. Le soppressioni raccordano soltanto
archi degli altri colori. Poiché $C$ è un matching, $n_C(F)\le |F|/2$
per ogni $F$. Per avere $n_C(P')=|P'|/2$ si deve quindi avere
$n_C(F)=|F|/2$ su tutte le facce coinvolte. **Ogni faccia di partenza
deve essere pari e alternare un arco $C$ a un arco degli altri colori.**

Quando vale questa condizione, su $P'$ gli archi $C$ occupano già
posizioni alterne. Gli altri archi di $P'$ appartengono ai loop $A,B$
accorciati. In ciascuno di questi loop devono occupare tutti posizioni
della stessa parità nell’ordine circolare. Se la condizione vale su
ogni loop, si può scegliere separatamente la sua fase per dare lo
stesso colore a tutti gli archi di $P'$ fuori da $C$. La fase si sceglie
invertendo il mezzo scambio sul loop raccordato o scambiando un intero
loop che non ha subito raccordi. Se uno stesso loop ha due archi di
$P'$ in posizioni di parità opposta, le due fasi danno entrambe tre
colori su $P'$.

In particolare, quando la doppia fusione assorbe due facce dispari
cancellando due archi $C$, l’unica possibilità con il matching $C$
fisso è il loop intero del §1.

## 3. Preparare la fusione con loop del grafo corrente

Si può preparare il caso del §1 scambiando i colori su alcuni loop
interi della stessa coppia. Si sceglie una coppia $X,Y$ che contenga i
colori attuali di tutti gli archi selezionati, poi si fissa $X$ come
colore comune da ottenere su quegli archi. Il terzo colore resta fermo.

- Ogni arco da cancellare chiede al proprio loop $X,Y$ la fase che lo
  rende $X$.
- Ogni arco del bordo $P$ attualmente colorato $X$ o $Y$ chiede al
  proprio loop la fase che lo rende $Y$.

La preparazione esiste in questa coppia esattamente quando nessun
loop riceve due richieste opposte. Le fasi dei loop distinti si
scelgono indipendentemente. Dopo gli scambi, tutti gli archi selezionati
sono $X$ e il bordo $P$ è un loop negli altri due colori. Il §1
completa la fusione. Il test esamina anche fusioni doppie i cui archi
iniziano con colori diversi. Per minimizzare gli scambi si provano i
due colori obiettivo e tutte le coppie che contengono i colori da
cancellare.

## 4. La singola su un’onda già bicolore

Sia $W$ un perimetro $A,B$ lungo almeno quattro lati e sia $Z$ il
terzo colore. Per cancellare un arco $A$, il §1 richiederebbe una
sola occorrenza di $A$ su $W$, che ne ha almeno due. Scambiare la
coppia $A,B$ cambia l’intero perimetro insieme. Scambiare $B,Z$
lascia fissi gli archi $A$. Per preparare un loop del §1 rimane
quindi la coppia $A,Z$.

**Regola di scelta.** Raggruppare gli archi $A$ di $W$ secondo
il loro loop $A,Z$. L’arco scelto deve essere solo nel suo gruppo.
Infatti tutti gli archi del gruppo cambiano insieme, mentre l’arco
scelto chiede una fase opposta a quella degli altri archi $A$ di
$W$. La condizione esaurisce le richieste su $W$. Resta da controllare
la faccia vicina con il §3. La stessa regola vale per gli archi
$B$ e i loop $B,Z$.

L’allineamento del §2 offre una seconda via per la singola su $W$.
Richiediamo il bordo bicolore al termine della fusione. Durante gli
scambi preparatori il bordo attivo può usare tre colori.

## 5. La doppia su un’onda già bicolore richiede due coppie di scambi

### Il vincolo imposto dalla vicina dispari

Sia $e$ un arco di $W$ condiviso con una faccia dispari $F$.
Su $F$ i due archi adiacenti a $e$ hanno entrambi il colore $Z$.
Se $e$ fosse l’unico arco del proprio colore su $F$, il cammino
ottenuto togliendo $e$ alternerebbe gli altri due colori. Il cammino
ha lunghezza pari, quindi il primo e l’ultimo arco dovrebbero avere
colori diversi.

La conclusione vale ogni volta che questi due archi partono dello
stesso colore. Uno scambio su una coppia che esclude il colore di
$e$ lascia fisse tutte le occorrenze di quel colore. Una coppia che
include il colore di $e$ mantiene uguali i colori dei due archi
adiacenti su $F$. Se li coinvolge, essi stanno nello stesso loop
attraverso $e$ e cambiano insieme. Quindi una sola coppia di scambi
non può rendere $e$ l’unica occorrenza del proprio colore su $F$.

Il §1 richiede precisamente questa unicità sulle due vicine
dispari. Il §2 esclude inoltre l’alternativa che conserva il
colore cancellato sul bordo. Una doppia della v8 da $W$ già
bicolore richiede dunque almeno due coppie per preparare un loop
intero da accorciare.

### Se si usano esattamente due coppie

Dopo gli scambi della prima coppia, per ciascuna vicina dispari
gli archi accanto al taglio devono avere colori diversi. Altrimenti
vale di nuovo il vincolo precedente per la seconda coppia. La prima
coppia deve quindi escludere il colore iniziale di entrambi gli
archi scelti. Questi partono necessariamente dello stesso colore,
diciamo $A$. La prima coppia è $B,Z$. Gli estremi di ciascun arco
scelto devono stare su loop $B,Z$ distinti e occorre scambiare
esattamente uno dei due loop incidenti a ciascun taglio.

Dopo la prima coppia $W$ alterna ancora archi $A$ e archi fuori
da $A$. Ciascun arco scelto ha sui due lati, lungo $W$, un arco
$B$ e un arco $Z$. La seconda coppia include $A$. Sia $T$ il suo
altro colore. Allora il loop $A,T$ che contiene un arco scelto
segue su $W$ l’arco adiacente $T$ e raggiunge il successivo arco
$A$. Entrambi gli archi $A$ ricevono la stessa fase. Il successivo
deve essere il secondo arco scelto, poiché ogni altro arco $A$
su $W$ deve prendere il colore opposto. **I due archi da
cancellare sono quindi separati da un solo lato di $W$.**

Il lato intermedio appartiene a un loop $B,Z$ comune ai due
tagli. Sui loop incidenti ai quattro estremi ci sono due scelte
di fase compatibili. Si scambia il loop del lato intermedio,
oppure si scambiano gli altri loop incidenti. Il programma prova
entrambe, lasciando invariati gli altri loop della prima coppia,
poi applica il §3 con la seconda coppia. Scambiare ulteriori
loop nella prima fase può cambiare i loop disponibili nella
seconda. Le condizioni sugli archi sono necessarie, e ogni esito
positivo del test certifica la fusione.

## 6. Un ostacolo indipendente dalla colorazione

Su un perimetro bicolore, l’arco che esce da ciascun vertice del bordo
ha il terzo colore. Se due di questi archi distinti hanno un estremo
comune, il perimetro non può essere bicolore in alcuna colorazione di
Tait. Gli archi uscenti dai vertici superstiti si leggono nel grafo
prima della fusione, perché la soppressione riguarda soltanto vertici
che già hanno i due archi superstiti sul bordo $P$.

Il cubo dà un controesempio alla possibilità di iniziare sempre
un’onda bicolore con una fusione della v8. Ha soltanto quadrati e
nessun digono, quindi la partenza deve fondere due quadrati adiacenti.
Per simmetria tutte le scelte sono equivalenti. Il grafo ottenuto è un
prisma triangolare e la nuova faccia è uno dei quadrati laterali. Due
vertici consecutivi di quel quadrato stanno su una base triangolare
e i loro archi uscenti raggiungono il terzo vertice del triangolo.
L’ostacolo vale quindi per tutte le partenze dal cubo.

## 7. Esempi e misure sulle mappe oracolo

### Una doppia che prosegue un’onda bicolore

Nella prima mappa, la faccia 4454 è un esagono rosso–verde. Le
facce 4483 e 4439 sono pentagoni. Si scelgono i due archi verdi
9003–8998 e 8993–8831. Fra loro sul bordo sta l’arco rosso
8998–8993. I due estremi interni appartengono allo stesso loop
rosso–blu. I due estremi esterni appartengono a due altri loop
rosso–blu.

1. Scambiare i due loop rosso–blu esterni. Hanno lunghezze 6.046
   e 8 e contengono rispettivamente i vertici 614 e 8880.
2. Nella colorazione così ottenuta, scambiare il loop rosso–verde
   di lunghezza 3.830 che contiene il vertice 3956. Gli archi
   scelti diventano rossi e sono gli unici archi rossi sulle tre
   facce, contando ciascuno su entrambi i lati.
3. Cancellare le due corde rosse e accorciare il loop verde–blu.

Il bordo finale è l’ottagono **verde–blu**
8194–8120–8119–8830–8881–9002–9055–8999–8194.

### Confronto delle scelte

La scansione copre tutte le 151 mappe di 8.000 facce del file
oracolo. Le singole contate sono sicure secondo la v8 e uniscono
facce della stessa parità. Nel conteggio delle continuazioni
singole si fissa quale delle due facce è attiva. Le doppie contate
hanno centro pari e due vicine dispari, secondo la v8.

| Condizione | Casi |
|---|---:|
| Singole candidate | 1.903.642 |
| Singole che ereditano direttamente un loop | 54.690 |
| Altre singole certificate per allineamento | 1.618 |
| Altre singole certificate dopo scambi di una sola coppia | 114.569 |
| Singole candidate da bordo già bicolore | 59.850 |
| Fra queste, superano il test del gruppo di un arco del §4 | 25.426 |
| Fra queste, certificate per allineamento o preparazione | 4.894 |
| Doppie candidate | 2.167.897 |
| Doppie che ereditano direttamente un loop | 8.752 |
| Altre doppie certificate dopo scambi di una sola coppia | 27.753 |
| Doppie candidate da bordo già bicolore | 78.035 |
| Fra queste, superano i vincoli del §5 e l’ostacolo del §6 | 13.282 |

Tutte le mappe hanno almeno una partenza singola certificata. In
nessuna una partenza certificata tocca la faccia più grande fra
quelle che ammettono una fusione singola sicura a parità uguale.
Le 13.282 doppie che superano il filtro del §5 si distribuiscono su
tutte le mappe. Per ciascuna resta il test delle fasi sulla seconda
coppia. Sulle prime 12 mappe, la prova delle due scelte di prima
fase per ciascun candidato ha trovato e verificato almeno una
doppia in 8 mappe. In questa prova gli scambi della prima fase si
limitano ai loop che contengono gli estremi degli archi scelti.

Nella prima mappa, una scansione separata ha fatto crescere lo
stesso bordo con due singole. L’arco 2651–2652, verde, dà 12 lati
rosso–blu per eredità diretta. L’arco 2645–2646, blu, dà 14 lati
blu–verde per allineamento. Sulle prime 12 mappe la scelta della
vicina più grande fra quelle certificate ha prodotto da una a
tre fusioni consecutive nella variante a sole singole.

Per riprodurre le misure e la doppia sulla faccia 4454, eseguire
da `ct/` i seguenti comandi. Gli indici delle facce partono da
zero. [Programma dell’esperimento](../../ct/experiments/oracle_wave_edges.py).

```bash
../.venv/bin/python experiments/oracle_wave_edges.py \
  maps_3000_maps_of_8000_faces.colored.planar --preparation

../.venv/bin/python experiments/oracle_wave_edges.py \
  maps_3000_maps_of_8000_faces.colored.planar --first 1 --last 1 \
  --preparation --wave 20 --two-pair-face 4454
```
