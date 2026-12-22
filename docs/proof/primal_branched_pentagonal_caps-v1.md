# Calotte pentagonali su un albero di dodecaedri

Esiste una classe ramificata di mappe cubiche sferiche a connettività
ciclica almeno cinque che si colora in tempo lineare nel primale.
La mossa locale sostituisce una corona di sei pentagoni con un
pentagono. La traccia si legge dalla rotazione, senza un albero dato
in ingresso, e arriva a $\Theta$. Ogni reinserimento di una calotta
estende direttamente i cinque colori già fissati. La risalita usa
zero visite di Kempe.

## 1. Innesti e calotta universale

Sia $U$ il dodecaedro privato dei cinque vertici di una faccia.
Restano il pentagono centrale con vertici $c_i$, i cinque raggi
$c_iw_i$ e il bordo esterno che segue $w_i,p_i,w_{i+1}$ per ogni
$i$ modulo cinque. Le gambe sono ai vertici $p_i$. Le altre cinque
facce interne sono i pentagoni adiacenti al centro.

Un innesto toglie i vertici di un pentagono facciale e collega la
calotta $U$ alle cinque gambe così esposte, rispettando l'ordine del
contorno. Si parte da un dodecaedro e si fa un innesto per ogni
nuovo nodo di un albero. In ogni copia del dodecaedro le facce
assegnate alle giunzioni sono a due a due disgiunte per vertici.
Il dodecaedro ha una tale tripla. Nella numerazione del generatore
della catena si possono scegliere le facce seguenti.

```text
(0, 1, 8, 9, 10)
(2, 3, 4, 5, 6)
(11, 12, 16, 17, 18)
```

Si ottengono quindi anche alberi di grado tre con un numero
arbitrario di biforcazioni. Ogni innesto aggiunge dieci vertici.
[Rotazione del dodecaedro nel generatore della catena](../../ct/experiments/kempe_quadratic_necklace.py)

La costruzione è indipendente dalla scelta della radice dell'albero.
Si possono prima tenere tutti i vertici delle facce assegnate,
togliere i lati di quelle facce e inserire i raccordi fra le copie.
I vertici delle facce assegnate hanno ora grado due. La loro
soppressione raccorda gli stessi cammini in qualunque ordine.
Un circuito fatto solo di vertici da sopprimere proietterebbe un
cammino chiuso nell'albero delle copie. La proiezione non può
tornare indietro sulla stessa giunzione in due passaggi consecutivi,
perché ciò richiederebbe una corda di uno dei pentagoni assegnati.
Tali circuiti sono quindi impossibili. Radicando l'albero si può
sopprimere il bordo di una giunzione alla volta, nella successione
di innesti planari appena descritta.

Per parità, una parola di Tait su cinque gambe ha tre occorrenze
di un colore e una ciascuna degli altri due. Fino a simmetrie del
bordo e permutazioni di colori ci sono due parole, secondo la
distanza fra i due colori singoli. La tabella assegna un colore
a tutti gli archi della calotta per ciascuna delle due parole. Si
leggono il centro a partire da $c_0c_1$, i raggi a partire da
$c_0w_0$ e il bordo a partire da $w_0p_0$.

| Gambe in ordine $p_0,\ldots,p_4$ | Centro | Raggi | Bordo |
|---|---|---|---|
| `11123` | `23213` | `11132` | `3232321312` |
| `11213` | `23213` | `11132` | `3232312312` |

A ogni vertice risultano i tre colori distinti, contando il colore
della gamba alle porte.

## 2. Le giunzioni restano tagli ciclici di cinque archi

Il dodecaedro si partiziona nei cicli $C_5,C_{10},C_5$ con cinque
raccordi per ciascuna giunzione e gambe alternate sul ciclo da dieci.
Ha connettività ciclica almeno cinque per il conteggio dei tagli
sui cicli. [Conteggio per strati](primal_short_strips_and_five_ports-v1.md#3-una-riduzione-chiusa-a-cinque-porte)

Supponiamo che la mappa prima dell'innesto abbia connettività ciclica
almeno cinque e girth almeno cinque. Dopo aver tolto il pentagono
resta un pezzo $H$ a cinque gambe che contiene un ciclo, per il
conteggio dei gradi. Le due sponde di ciascuno dei due tagli, quello
originario attorno al pentagono di $H$ e quello del dodecaedro che
fornisce $U$, sono connesse e senza ponti. Gli attacchi sono
distinti. Un grafo connesso subcubico senza ponti non ha un vertice
di articolazione, quindi il bordo esterno di ciascuno dei due pezzi
è un ciclo semplice che percorre le cinque porte in ordine.
[Geometria dei cinque attacchi](primal_five_edge_cut-v1.md#1-sponde-e-chiusure-planari)

Consideriamo un taglio di al più quattro archi nel composto.
Etichettiamo i vertici con le due sponde del taglio. Siano $h,u,x$
i numeri di archi tagliati rispettivamente dentro $H$, dentro $U$
e sui cinque raccordi. La parola binaria delle etichette delle
porte ha al più $h$ transizioni sul contorno di $H$ e al più $u$
su quello di $U$. Ogni transizione richiede un arco tagliato nel
proprio intervallo del ciclo di bordo.

Richiudiamo ciascun pezzo col suo pentagono mancante, copiando sulle
cinque nuove posizioni le etichette delle porte dell'altro pezzo.
Nei due grafi originali così etichettati il taglio ha ancora al
più $h+u+x\le4$ archi. In un cubico un lato aciclico con $v$ vertici
e $r$ componenti ha $v+2r$ archi uscenti. Su ciascuno dei due grafi
originali vi è dunque un'etichetta con al più due vertici. È la
stessa sui due grafi. Infatti, se in $H$ ci sono al più due vertici
con una data etichetta, almeno tre delle sue cinque porte hanno
l'altra etichetta. Queste diventano tre vertici del pentagono
copiato nel dodecaedro e impediscono che l'etichetta piccola lì sia
l'altra. Nel composto la sponda piccola ha al più quattro vertici.

La girth di almeno cinque si conserva. Un ciclo corto fra i due
pezzi dovrebbe usare due raccordi e un arco fra i rispettivi
estremi in ciascun pezzo. In $U$ le porte sono alternate sul
bordo e fra loro non c'è alcun arco. Quattro raccordi richiederebbero
almeno altri quattro archi, poiché i raccordi formano un matching.
La sponda piccola ha quindi al più quattro vertici e non contiene
cicli. Questo prova che il composto non acquista tagli ciclici di
taglia minore di cinque.

Per ogni lato dell'albero ci sono esattamente cinque archi nel
taglio corrispondente. Ogni cammino soppresso attraversa quel lato
al più una volta, perché la sua proiezione nell'albero non torna
indietro. Le cinque connessioni della giunzione danno quindi cinque
archi distinti del composto. Ciascuna delle due sponde contiene una
foglia dell'albero originario e dunque un ciclo della sua calotta.

## 3. Scelta locale della traccia

In una mappa della classe, ogni pentagono utilizzato per fare un
innesto ha cinque facce vicine distinte. Due facce con due lati
comuni darebbero un taglio di due archi mediante una curva che
attraversa quei due lati. Per ciascuna faccia vicina, il tratto di
tre archi passante per i vertici tolti si sostituisce con due
raccordi e un tratto di due archi nel bordo di $U$. La faccia
guadagna un lato. Tutte le facce risultanti lungo la giunzione
hanno quindi almeno sei lati. I sei pentagoni nuovi sono interni
alla calotta e non sono adiacenti a pentagoni delle altre copie.

In una singola copia con una faccia assegnata, i pentagoni ancora
facce sono i sei della calotta. Un pentagono laterale ha tre
vicini pentagonali e solo quello centrale ne ha cinque. Ogni
ulteriore giunzione della copia elimina almeno uno dei sei
pentagoni. Perciò in una mappa con più di una copia ogni pentagono
con cinque vicini pentagonali è il centro di una foglia
dell'albero. Si può prendere il primo che si trova. Sostituire
quella foglia con un pentagono restituisce esattamente il composto
dell'albero privato della foglia, anche quando si tratta della
radice usata nella costruzione. Con una sola copia si arriva alla
base dodecaedrica.

Per cercare la prossima mossa si accodano inizialmente tutti i
semiarchi candidati. Da un candidato si segue il bordo del
centro e dei cinque vicini, fermandosi su ciascun contorno dopo
cinque passi. Il controllo della calotta legge quindi solo un
intorno di raggio costante. Sostituendola si cambiano le incidenze
soltanto nei suoi vertici e alle estremità esterne delle gambe.
Si riaccodano solo i semiarchi a distanza costante dai punti
modificati e si ricontrollano i candidati quando escono dalla coda.
In un cubico se ne aggiunge un numero costante per mossa. Questa
ricerca fornisce la traccia in $O(n)$ senza scandire le facce lunghe.

In risalita si legge la parola sulle cinque gambe del pentagono
temporaneo, lo si toglie e si inserisce la calotta con la parola
corrispondente della tabella. Gli archi già colorati all'esterno
mantengono il proprio colore. Il costo è costante per innesto e
lineare complessivamente. La stessa prova di costo vale per ogni
traccia che riconosce e sostituisce calotte di questo tipo fino a
una base fissata e colorabile.

## 4. Dal dodecaedro a $\Theta$

Sul dodecaedro rimasto si esegue un'ultima sostituzione di calotta.
Il pentagono temporaneo e il pentagono complementare si collegano
con cinque raggi in ordine e formano il prisma pentagonale. Si
sostituisce un quadrato del prisma con una delle solite due chiusure
planari su quattro gambe. Restano sei vertici.

- Accoppiando fra loro le due gambe di ciascun pentagono si ottiene
  un prisma triangolare. Si contrae un triangolo e si ottiene $K_4$.
  Contraendo un altro triangolo si arriva a $\Theta$.
- Accoppiando le gambe verso lo stesso estremo della parte rimasta
  si ottiene una scala di tre pioli con doppio arco ai due estremi.
  Due riduzioni successive di digoni lasciano $\Theta$.

La base richiede dunque quattro mosse, l'ultima calotta e tre
facce piccole. Si parte dai tre colori distinti sugli archi di
$\Theta$ e si inverte la traccia. Il quadrato, i triangoli e i
digoni si estendono direttamente, come l'ultima calotta. Il
contatore di Kempe della base è perciò zero, così come quello
degli innesti dell'albero.
[Pulizia e reinserimento delle facce piccole](choosing_primal_reduction_restarts-v1.md#2-la-pulizia-ripetuta-come-riduzione-per-facce-intere)

Il riproduttore passa alla pulizia soltanto quando il prisma è
l'unico grafo attivo. Gli slot e la rotazione rimangono quelli
della traccia. L'inizializzazione della pulizia scorre una sola
volta gli slot, compresi quelli inattivi, e trova sette facce
attive. Le tre mosse successive lavorano su quelle facce.

## 5. Riproduzione

Il generatore usa alberi binari perfetti e passa al riconoscitore
soltanto la rotazione della mappa. Il riproduttore verifica
l'ultima riduzione a tre digoni e, dopo la risalita, gli
accoppiamenti, la rotazione originale e i tre colori distinti in
ogni vertice. Le colonne `base_visits` e `cap_visits` contano
rispettivamente le visite di Kempe nella base e negli innesti
dell'albero. In ogni prova la base usa quattro mosse ed entrambi
i contatori sono zero. [Riproduttore](../../ct/experiments/primal_branched_pentagonal_caps.py)

Da `ct/` si esegue il comando seguente.

```bash
../.venv/bin/python experiments/primal_branched_pentagonal_caps.py 0 1 2 3 4 5 6 8 10
```

| Profondità | Dodecaedri | Vertici | Calotte oltre la base | Candidati esaminati |
|---:|---:|---:|---:|---:|
| 4 | 31 | 320 | 30 | 4.502 |
| 6 | 127 | 1.280 | 126 | 26.438 |
| 8 | 511 | 5.120 | 510 | 170.099 |
| 10 | 2.047 | 20.480 | 2.046 | 810.950 |
