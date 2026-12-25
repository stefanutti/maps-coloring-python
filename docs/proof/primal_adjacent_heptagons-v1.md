# Due eptagoni adiacenti con quattro pentagoni

Consideriamo una mappa cubica sferica connessa, senza cappi né ponti, con
facce di taglia almeno cinque e senza tagli ciclici di meno di cinque archi.
Due eptagoni $A,B$ condividono il lato $xy$. Le terze facce in $x,y$ sono
i pentagoni $X,Y$. Lungo $A$, dopo $X$ allontanandosi dal lato $xy$, si
incontra un altro pentagono $U$. Lungo $B$, dopo $Y$ allontanandosi da
$xy$, si incontra un altro pentagono $V$.

Da questa disposizione si ottiene un taglio ciclico di cinque archi con
entrambe le sponde di almeno sette vertici, oppure una riduzione che
toglie 18 vertici netti. Ogni Tait-colorazione del ridotto si reinserisce
in modo deterministico con al più sei giri di scambi. Le mosse usano
soltanto contorni e cammini della mappa cubica. La configurazione può
comparire anche quando nessun eptagono ha quattro pentagoni consecutivi.

## 1. Il disco oppure un taglio

Si usano le seguenti proprietà dei contorni. Due facce possono
condividere al più un lato con i suoi estremi. I soli vicini comuni di
due facce adiacenti sono le terze facce ai due estremi del lato comune.
In particolare, due settori non consecutivi di una stessa faccia sono
disgiunti. Per la seconda proprietà si traccia una curva negli interni
delle tre facce, attraversando i tre lati comuni. Per cubicità, una
foresta di $n$ vertici e $c$ componenti ha $n+2c$ archi uscenti. Una
sponda aciclica di un taglio di tre archi è quindi un singolo vertice.
Per due facce disgiunte, due vicini comuni danno invece una curva
con quattro attraversamenti. La sponda aciclica ha due vertici,
uno su ciascun contorno disgiunto. I due lati tagliati su ogni
contorno devono essere consecutivi. Un terzo vicino comune
permetterebbe di scegliere due lati non consecutivi, impossibile.
[Geometria dei contorni e dei tagli corti](primal_two_large_faces-v1.md#1-connessione-fuori-dalle-due-facce)

In particolare $X,Y$ sono disgiunti, $U$ è disgiunto da $B,Y$ e $V$ da
$A,X$. Se $U,V$ sono adiacenti, una curva passa attraverso $U,A,B,V$
e torna in $U$, tagliando quattro archi. Se condividono un vicino
esterno $R$, si può invece passare attraverso $U,A,B,V,R$ e tagliarne
cinque. Si collegano i punti di attraversamento dentro le facce
distinte, ottenendo una curva di Jordan. Entrambe le sponde sono
connesse. Infatti, il taglio di una componente di una sponda deve
incontrare ogni contorno facciale un numero pari di volte. Una volta
incluso uno dei lati della curva, questo obbliga a includerli tutti,
poiché su ciascuna faccia attraversata ne compaiono esattamente due.

Sul contorno di $A$ la curva taglia i lati verso $U$ e $B$. I due
pezzi rimasti sono un lato contenente $x$ e un cammino di quattro
lati. Sul contorno di $B$ i pezzi sono un lato contenente $y$ e un
cammino di quattro lati. Poiché $xy$ è tagliato, i due cammini
lunghi stanno su sponde opposte. Ciascuna sponda ha quindi almeno
cinque vertici e contiene un ciclo per il conto della foresta.
Questo esclude il taglio di quattro. In un taglio di cinque una
sponda di esattamente cinque vertici avrebbe un arco in più del
cammino trovato. Sarebbe una corda di uno dei due eptagoni e
formerebbe un ciclo di al più quattro archi. Per parità, entrambe
le sponde del taglio di cinque hanno quindi almeno sette vertici.
Si può usare la regola di raccordo delle due sponde su questo
taglio esplicito.
[Raccordo primale sul taglio di cinque](primal_five_edge_cut-v1.md)

Altrimenti, si uniscono lungo $xy$ i due eptagoni, poi si attaccano
$X,Y,U,V$ lungo cammini di due lati ciascuno. Le disgiunzioni appena
mostrate escludono altre identificazioni. Si numerano da 0 a 15 i
vertici del bordo nell'ordine ciclico. I vertici interni sono
$16,17,18,19$, con $x=17$ e $y=19$. I contorni sono i seguenti.

| Faccia | Contorno |
|---|---|
| $A$ | $(0,1,2,16,17,19,15)$ |
| $B$ | $(7,8,9,10,18,19,17)$ |
| $X$ | $(17,16,5,6,7)$ |
| $Y$ | $(14,15,19,18,13)$ |
| $U$ | $(4,5,16,2,3)$ |
| $V$ | $(11,12,13,18,10)$ |

Le dieci porte sono i vertici di grado due del disco. Si numerano
da 0 a 9, nelle posizioni $0,1,3,4,6,8,9,11,12,14$ del bordo.
Le distanze fra porte consecutive sono $1,2,1,2,2,1,2,1,2,2$.
In particolare nessuna distanza supera due e tre distanze
consecutive non possono essere tutte due.

Il disco è indotto. Un arco aggiuntivo dovrebbe collegare due porte.
Ciascuna porta appartiene a una sola faccia conservata. Se la faccia
è la stessa per entrambe, l'arco è una corda di un pentagono o di un
eptagono, esclusa dalla girth. Altrimenti le due facce esterne
incidenti all'arco sarebbero due nuovi vicini comuni delle due
facce conservate. Per ogni coppia adiacente in tabella almeno
una terza faccia a un estremo del lato comune è nel disco. Per
ogni coppia disgiunta diversa da $U,V$ c'è almeno un vicino comune
nel disco. Due facce disgiunte hanno al più due vicini comuni.
L'ultimo caso, $U,V$ con un vicino comune esterno, dà il taglio
già descritto.

## 2. Una chiusura ammissibile

Si tolgono i 20 vertici del disco e si conservano le gambe verso
l'esterno. Si raccordano le porte $01$, $23$ e $78$. Si aggiungono
due vertici uniti fra loro, il primo con porte $4,5$ e il secondo
con porte $6,9$. I raccordi $01,23,78$ stanno presso il bordo.
L'albero sulle altre porte si disegna nel disco perché le due
coppie sono consecutive nell'ordine ristretto $4,5,6,9$.

**Connessione dell'esterno.** Se l'esterno è disconnesso, le sue
componenti inducono una partizione non incrociata delle porte. Ci
sono almeno due blocchi contigui nell'ordine ciclico. Infatti, se
un blocco non è contiguo, in due dei suoi intervalli liberi distinti
si può scendere fino a un blocco contiguo. Almeno uno dei blocchi
contigui ha al più cinque porte. Se la sua componente è un albero,
ha al più tre vertici, perché un albero di $v$ vertici ha $v+2$
gambe. Un singolo vertice tocca porte consecutive. Se l'albero ha
almeno due vertici, ciascuna delle due foglie porta una coppia
consecutiva nell'ordine delle sue porte. Infatti il resto
dell'albero è connesso e sta da una sola parte del cammino fra
le due porte della foglia. Al più una foglia usa la coppia degli
estremi dell'intervallo. Nell'altro caso le due gambe e il tratto
di bordo di lunghezza al più due formano un ciclo troppo corto.

Una componente ciclica con al più cinque gambe dà un taglio
ciclico, perché il lato opposto contiene il disco. Per le ipotesi
rimangono cinque gambe e, se il taglio è banale, un pentagono
esterno. Le cinque gambe collegano nell'ordine i vertici del
pentagono alle cinque porte contigue, per la separazione
nell'anello fra i due contorni. Fra quattro distanze consecutive
del bordo almeno una vale uno. Quel tratto, il lato del
pentagono e le due gambe danno un quadrilatero. Si ottiene quindi
la connessione dell'esterno oppure un taglio ciclico non banale
di cinque archi.

**Ponti dell'esterno.** Un ponte separa due sponde connesse.
Se una ha al più quattro porte, in $G$ ha un arco uscente in più
per il ponte. Se è un albero, una foglia lontana dal ponte ha due
gambe. Anche nell'albero di un solo vertice restano due gambe.
Il resto dell'esterno è connesso, quindi le due porte sono
consecutive e si avrebbe un ciclo troppo corto. Se la sponda
contiene un ciclo, si ottiene un taglio ciclico di cinque archi
(quattro gambe e il ponte), oppure la sponda stessa è un
pentagono.

In quest'ultimo caso, le quattro gambe escono da quattro
vertici consecutivi del pentagono e la quinta uscita è il
ponte. Entrambe le sponde sono connesse e le loro porte
formano due intervalli, altrimenti due cammini disgiunti
si incrocerebbero. Nell'anello fra il pentagono e il bordo
del disco si considerano le quattro gambe e un percorso
dal ponte a una porta dell'altra sponda. L'ordine ciclico
dei cinque attacchi è lo stesso sui due contorni, a meno
di inversione. I tre lati fra le quattro gambe del
pentagono corrispondono quindi a tre intervalli consecutivi
fra porte del disco. Uno ha distanza uno e produce un
quadrilatero come sopra.

Restano eventuali ponti con ripartizione $5+5$. Ciascuno è
aggirato da una componente della chiusura, poiché nessun
insieme di cinque porte è unione di componenti di taglie
$2,2,2,4$. I raccordi hanno attacchi distinti nell'esterno,
altrimenti due gambe e il lato fra le porte appaiate
formerebbero un triangolo. Ogni arco nuovo sta su un ciclo
grazie alla connessione dell'esterno. Il ridotto è
sferico, cubico, connesso, senza cappi né ponti e perde
$20-2=18$ vertici.

## 3. Certificato del reinserimento

Si rappresentano i tre colori con $1,2,3$, ossia gli elementi
non nulli di $\mathbb F_2^2$. Un codice di sei cifre $xyzstq$
indica i colori degli archi $16\!-\!17$, $17\!-\!19$,
$19\!-\!18$, $2\!-\!16$, $10\!-\!18$ e $15\!-\!0$,
in quest'ordine. Si richiede $x\ne y$, $y\ne z$, $s\ne x$,
$t\ne z$. Ai raggi $5\!-\!16$, $7\!-\!17$, $13\!-\!18$,
$15\!-\!19$ si assegnano rispettivamente
$x\oplus s,x\oplus y,z\oplus t,y\oplus z$.
Si parte dal colore $q$ sull'arco $15\!-\!0$ e si avanza
sul bordo. A ogni vertice, il colore del lato successivo è
lo XOR del precedente e del colore su raggio o gamba. Il
codice è valido se nessun colore diventa zero e l'ultimo è
ancora $q$.

Per normalizzare una parola si rinominano i colori in ordine
di prima occorrenza. Si confrontano la parola così ottenuta
e quella ottenuta ruotando prima la parola di cinque porte
e poi rinominando. Si prende la minore lessicograficamente.
Mezzo giro del disco manda $i$ in $i+8$ modulo 16 sul bordo
e scambia $16$ con $18$, $17$ con $19$. Per leggere i
cammini o reinserire il disco si tiene la trasformazione
inversa.

Nella chiusura si rinomina l'arco interno dell'albero con 3
e si fissano 1 e 2 alle porte 4 e 5. Le 54 parole possibili
sono $(a,a,b,b,1,2,e,c,c,f)$, con $a,b,c\in\{1,2,3\}$
e $(e,f)$ uguale a $(1,2)$ o $(2,1)$. Un codice di sei cifre
si applica alla parola così scritta. Una parola di dieci
cifre in grassetto è il suo rappresentante normalizzato
da cercare nella seconda tabella.

| $a,b$ | $e=1,c=1$ | $e=1,c=2$ | $e=1,c=3$ | $e=2,c=1$ | $e=2,c=2$ | $e=2,c=3$ |
|---|---|---|---|---|---|---|
| 1,1 | **1111121112** | **1111121222** | **1111121332** | **1111122111** | **1111122221** | **1111122331** |
| 1,2 | `123312` | `121332` | `121332` | `123322` | `123322` | `132233` |
| 1,3 | `123312` | `121332` | `121332` | `123322` | `123322` | `132233` |
| 2,1 | `213311` | `213311` | **1122212331** | `212331` | `213321` | `212331` |
| 2,2 | `313211` | `131233` | `131233` | `132233` | `313221` | `132233` |
| 2,3 | `213311` | `131233` | `131233` | `132233` | `213321` | `132233` |
| 3,1 | `213311` | `213311` | **1122232113** | `212331` | `213321` | `212331` |
| 3,2 | `123312` | `121332` | `121332` | `123322` | `123322` | `312231` |
| 3,3 | `123312` | `121332` | `121332` | `123322` | `123322` | `212331` |

### Scambi nelle righe di rango positivo

Per la coppia di colori della riga, i cammini dell'esterno
accoppiano senza incroci le porte dei due colori. Una voce
$J$ nella colonna degli scambi elenca le porte da cambiare.
Si può usare se ogni cammino ha entrambe le estremità in
$J$, oppure entrambe fuori. Si scambiano in un giro tutti
e soli i cammini con estremità in $J$ e si normalizza la
parola risultante. Se la voce contiene anche un codice di
sei cifre, questo dà l'estensione diretta per la parola
risultante normalizzata. Altrimenti la parola si trova in
una riga di rango strettamente minore.

| Rango | Parola | Coppia | Porte da scambiare e codice eventuale | Minimi per primo compagno |
|---:|:---:|:---:|:---|:---:|
| 1 | `1111122212` | 12 | `1456 212332`, `2367 123312`, `2378 212332`, `34 323123`, `4567 323112`, `4569 232133`, `4578 231133`, `4589 323122` | 11111 |
| 1 | `1111223113` | 23 | `56 232113`, `69 312132` | 11 |
| 1 | `1112222331` | 13 | `1278 132332`, `2789 323122`, `89 313123` | 111 |
| 1 | `1112231113` | 13 | `12 312212`, `25 232113`, `2589 232113`, `56 313123` | 1121 |
| 1 | `1112231223` | 13 | `12 121232`, `25 323112`, `56 313123` | 111 |
| 1 | `1121112221` | 12 | `12 323222`, `123478 321232`, `234589 323123`, `2367 323113`, `3478 123322`, `4569 131233`, `4578 132233`, `5689 212332`, `67 232133` | 12111 |
| 1 | `1121132113` | 23 | `56 323213`, `69 212332` | 11 |
| 1 | `1121221112` | 12 | `1234 123312`, `34 123312`, `45 232133`, `4589 232133`, `56 212332` | 11111 |
| 1 | `1122113113` | 13 | `14 212332`, `45 132233`, `56 132213`, `58 212332` | 1111 |
| 1 | `1122113223` | 13 | `14 212332`, `45 123322`, `56 121322` | 111 |
| 1 | `1122332112` | 23 | `45 123322`, `56 323112`, `69 132233` | 111 |
| 1 | `1233121331` | 12 | `1456 323122`, `4569 212332`, `69 121322` | 111 |
| 2 | `1111121112` | 13 | `23 132213`, `34`, `46 232113`, `48 312112` | 1111 |
| 2 | `1111121332` | 13 | `23 121322`, `34`, `46 231123`, `4678 232113` | 1111 |
| 2 | `1111122331` | 12 | `23 132233`, `34`, `45 232133`, `4569 231133` | 1111 |
| 2 | `1112122233` | 23 | `58 231123`, `78 323113`, `89` | 111 |
| 2 | `1121112331` | 23 | `67 323223`, `78` | 11 |
| 2 | `1121331112` | 23 | `45`, `59 123213` | 11 |
| 2 | `1122223113` | 12 | `23`, `34 323213`, `45`, `4578` | 1111 |
| 2 | `1122232113` | 12 | `23 232113`, `34`, `46 132213`, `4678 121322` | 1111 |
| 2 | `1222221332` | 23 | `23`, `34 121232`, `345789 121222`, `37 132212` | 1111 |
| 3 | `1122212331` | 12 | `23 232133`, `34`, `45 132233`, `4569 121332` | 1111 |
| 3 | `1122223333` | 13 | `67 312112`, `78`, `89 132332` | 111 |
| 3 | `1122332222` | 12 | `2367 312112`, `3678`, `78`, `89 123223` | 1111 |
| 3 | `1211121331` | 12 | `1256`, `1456 232133`, `2349`, `45`, `69 121322` | 1111 |
| 4 | `1111122111` | 13 | `1234`, `123478`, `234789 121332`, `4789 231133` | 1111 |
| 4 | `1112233111` | 12 | `12`, `1278`, `23 132233`, `2789 121332`, `47 232133` | 1211 |
| 4 | `1211121111` | 13 | `37 132232`, `67 232332`, `78`, `89 212312` | 1111 |
| 5 | `1111121222` | 12 | `1234`, `234567 121332`, `2589 323223`, `4567 231133`, `4589 232133`, `78` | 11111 |
| 5 | `1111222233` | 12 | `23`, `34`, `3456 232113`, `56 232113`, `67 312112` | 1121 |
| 6 | `1111122221` | 13 | `23 312132`, `34`, `49 231133` | 111 |

L'ultima colonna permette di controllare la copertura con
una ricorrenza su intervalli. Sia $\mathcal J$ l'insieme
delle voci $J$ della riga e siano $p_0,\ldots,p_{2h-1}$
le sole porte dei due colori, in ordine. Per una coppia
$p_i,p_j$ si tiene la lista $L(i,j)$ delle voci che
contengono entrambe le porte o nessuna. Su un intervallo
vuoto, l'unica lista risultante è $\mathcal J$. Su un
intervallo non vuoto si accoppia la prima porta con ogni
possibile compagna che lasci un numero pari di porte su
entrambi i sottointervalli. Si intersecano $L(i,j)$, una
lista risultante dall'intervallo interno e una da quello
successivo. Ogni lista così ottenuta rappresenta uno o
più accoppiamenti non incrociati e contiene tutte le voci
utilizzabili per quegli accoppiamenti.

Per ciascun primo compagno $p_1,p_3,\ldots,p_{2h-1}$, la
tabella riporta il minimo delle cardinalità così ottenute.
Per esempio, nella riga di rango 6 le porte sono
$0,1,2,3,4,9$ e le tre voci sono $23,34,49$. Per primo
compagno 1 restano gli accoppiamenti $01,23,49$ e
$01,29,34$, che ammettono rispettivamente le voci $23,49$
e la voce $34$. Per primo compagno 3 c'è $03,12,49$,
che ammette $49$. Per primo compagno 9 ci sono
$09,12,34$ e $09,14,23$, che ammettono rispettivamente
$34$ e $23$. Il minimo è 1 per tutti e tre i compagni.
Il controllo della tabella si limita a queste intersezioni
e allo XOR sui 16 lati del bordo.

In risalita si sceglie la prima voce utilizzabile nella
riga. I minimi positivi garantiscono una scelta per ogni
accoppiamento effettivo. Il rango scende a ogni giro.
Le sei scansioni possibili dell'esterno danno costo $O(n)$
per una singola mossa su $n$ vertici. La scelta del disco e
della chiusura avviene sulla mappa priva di colori. Si
scelgono il primo lato e il primo orientamento ammissibili
nell'ordine dei semiarchi, poi si controllano la connessione
e i ponti dell'esterno con una visita lineare. Il certificato
usa i colori della mappa ridotta in risalita.

## 4. Una condizione inevitabile con densità lineare

Supponiamo ora che ogni faccia sia un pentagono o un
eptagono, ogni vertice tocchi almeno un pentagono, e
manchino i tagli ciclici non banali fino a cinque archi.
Compaiono un diamante, un eptagono con quattro pentagoni
consecutivi, oppure la configurazione dei due eptagoni
di questa nota.
[Diamante](primal_pentagon_triples-v1.md#4-reinserimento-del-diamante-verificabile-a-mano) ·
[Quattro pentagoni consecutivi](primal_heptagon_four_pentagons-v1.md)

Escludiamo i primi due casi. I lati di un eptagono verso
altri eptagoni non sono consecutivi, altrimenti ci sarebbe
un vertice con tre eptagoni. Ce ne sono almeno due, perché
zero o uno lascerebbe quattro pentagoni consecutivi.
Chiamiamo $r_2,r_3$ i numeri di eptagoni con rispettivamente
due e tre contatti. Nel primo caso i tratti di pentagoni
hanno lunghezze 2 e 3. Nel secondo hanno lunghezze 2, 1, 1.

Per ogni lato fra due eptagoni contrassegniamo, separatamente
per ciascun eptagono, l'estremo dove il settore pentagonale
è seguito da un altro pentagono allontanandosi dal lato.
La nostra configurazione è un lato con due contrassegni
su estremi opposti provenienti da eptagoni diversi. Un
eptagono di tipo 2 contrassegna entrambi gli estremi di
ciascun lato di contatto. Uno di tipo 3 dà due
contrassegni, uno su ciascuno dei due lati che delimitano
il suo tratto di due pentagoni.

Siano $m_{ij}$ i numeri di lati tra i tipi $i,j$ e $D_{ij}$
il numero di quelli che danno la configurazione. Vale
$D_{22}=m_{22}$. Sui lati $23$, $D_{23}$ conta esattamente
i contrassegni del tipo 3. Su un lato $33$ due
contrassegni allo stesso estremo hanno una conseguenza
diversa. Il pentagono $P$ in quell'estremo ha l'ordine
dei vicini $H,H,P',K,P''$, con $P',P''$ pentagoni.
Se $K$ è un pentagono, $P$ ha tre pentagoni consecutivi
e dà il diamante. Se $K$ è un eptagono, $P$ è il
settore centrale di un tratto di tre pentagoni su $K$.
Quindi $K$ è di tipo 2 e può essere contato così una
sola volta. Infatti su $K$ quel settore è unico e il
pentagono $P$ ha un'unica coppia di lati consecutivi verso
eptagoni. Ci sono dunque al più $r_2$ doppioni sullo stesso
estremo.

Contando i contrassegni di tipo 3 e i lati fra eptagoni,
si ottiene

$$
2r_3\le D_{23}+m_{33}+D_{33}+r_2,\qquad
2r_2=2m_{22}+m_{23},\qquad 3r_3=m_{23}+2m_{33}.
$$

Con $D=m_{22}+D_{23}+D_{33}$ e $r=r_2+r_3$ segue
$D\ge r_3/2$ e $D\ge m_{22}\ge r_2-3r_3/2$.
Se $r_3\ge r/3$, la prima stima dà $D\ge r/6$.
Altrimenti lo dà la seconda. Se $r=0$, ogni pentagono
dà il diamante. Se $r>0$, posto $p$ il numero di
pentagoni, Eulero dà $p-r=12$ e $n=4r+20$.
Quindi, in assenza delle prime due mosse, ci sono almeno
$(n-20)/24$ lati candidati.

Si possono trovare tutti con una scansione della rotazione
e sceglierne un numero lineare in intorni disgiunti. Si usa
l'ordine degli archi della mappa e si scartano, dopo ogni
scelta, tutti i candidati entro una distanza fissa
sufficiente a rendere disgiunti i dischi e le gambe.
Il numero scartato a ogni scelta è limitato da una
costante, per il grado tre e la taglia fissa del disco.

La stima riguarda il nucleo prima della sostituzione.
In una risalita simultanea uno scambio iniziato da
un altro disco può portare una parola fuori dalla
famiglia del §3. La chiusura a ciclo del §6 consente
di usare i dischi in lotti a partire dalla condizione
più debole della parità.

## 5. Estensione del conteggio

Si può misurare quanto del conteggio sopravvive in una
mappa con altre taglie di facce. Supponiamo sempre assenti
il diamante e gli eptagoni con quattro pentagoni consecutivi.
Chiamiamo regolare un eptagono con soli pentagoni ed
eptagoni per vicini, che non tocca vertici con tre eptagoni.
I soli tipi regolari sono ancora 2 e 3. Siano $g$ e $b$
il numero di eptagoni regolari e degli altri eptagoni. Sia
$e=e_2+e_3$ il numero di lati verso eptagoni non regolari,
contati dai tipi regolari 2 e 3. Qui $m_{ij}$ e $D_{ij}$
contano solo i lati fra regolari.

Un doppio contrassegno allo stesso estremo su un lato $33$
si attribuisce ancora alla faccia $K$ con $P$ fra due
settori pentagonali. Un regolare contribuisce come nel
§4. Un eptagono non regolare può contribuire al più una
volta, perché in sette lati non stanno due tratti distinti
di tre pentagoni. In una faccia di altra taglia si conta
al più una volta per lato. Il pentagono $P$ ha sempre
una sola coppia consecutiva di vicini eptagonali, quindi
la stessa posizione su $K$ non viene attribuita due volte.
Poniamo

$$
\beta=b+\sum_{F:\,|F|\notin\{5,7\}} |F|.
$$

I contrassegni di tipo 3 perduti su lati verso un
eptagono non regolare sono al più $e_3$. Le tre stime
diventano

$$
2r_3\le D_{23}+m_{33}+D_{33}+r_2+\beta+e_3,\quad
2r_2=2m_{22}+m_{23}+e_2,\quad
3r_3=m_{23}+2m_{33}+e_3.
$$

Ne seguono $D\ge r_3/2-\beta-e/2$ e
$D\ge g-5r_3/2-e/2$. Sommandole con pesi $5/6$
e $1/6$ si elimina $r_3$ e si ottiene

$$
D\ \ge\ \frac{g}{6}-\frac{5\beta}{6}-\frac{e}{2}.
$$

In una mappa con sole facce pentagonali ed eptagonali,
sia $\tau$ il numero di vertici con tre eptagoni. Si ha
$b\le3\tau$. Ogni eptagono non regolare ha almeno due
lati verso altri non regolari, entrambi incidenti a uno
di questi vertici. Quindi $e\le5b$, $\beta=b$ e

$$
D\ \ge\ \frac{r}{6}-\frac{7b}{2}
   \ \ge\ \frac{r}{6}-\frac{21\tau}{2},
\qquad r=g+b.
$$

In particolare, anche in presenza di vertici con tre
eptagoni, se $\tau\le r/126$ si hanno almeno $r/12$
candidati. Negli altri casi almeno $r/126$ vertici
segnalano già la configurazione dei tre eptagoni.

## 6. Chiusura a ciclo per un lotto

Per dischi disgiunti e con intorni disgiunti si può
sostituire ciascun disco con un ciclo di dieci vertici,
uno per porta. Si mantengono cubicità, planarità e
connessione. Gli archi nuovi del ciclo non sono ponti.
Per ogni altro arco si prende nel grafo originale un
percorso alternativo fra i suoi estremi. Ogni tratto
tolto dal percorso si sostituisce con un cammino sul
ciclo corrispondente. Si risparmiano dieci vertici per
disco. Le gambe di ogni ciclo in un ridotto colorato
hanno molteplicità pari per ogni colore, per la legge
di parità applicata ai suoi dieci vertici.

Il controllo seguente usa tutte le parole di parità
sulle dieci porte. Qui si rinominano i colori solo in
ordine di prima occorrenza. Le molteplicità ordinate
sono $10$, $8+2$, $6+4$, $6+2+2$, $4+4+2$, con
rispettivamente $1,45,210,630,1575$ parole. Si forma
$R_0$ provando i codici del §3. Vi sono 144 codici
interni possibili dopo le quattro disuguaglianze,
compresa la scelta del colore iniziale $q$.

Dall'insieme $R_i$ si forma $R_{i+1}$ aggiungendo una
parola se c'è una coppia di colori per cui **ogni**
accoppiamento non incrociato ammette una scelta di cammini
da scambiare che porti in $R_i$. Il conteggio si può fare
ordinando le parole in ordine lessicografico. Per ogni
parola e coppia si leggono le porte della coppia e si
generano gli accoppiamenti con la ricorrenza a intervalli
del §3. Per ogni accoppiamento si prende l'insieme delle
parole normalizzate ottenute cambiando le estremità di
ciascuno dei sottoinsiemi dei suoi cammini. La coppia
vale per la parola se ciascuno di questi insiemi incontra
$R_i$.

| Primo rango | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Parole | 496 | 310 | 170 | 177 | 164 | 166 | 155 | 244 | 233 | 209 | 122 | 15 |

Il conteggio finito, verificato con due enumerazioni,
esaurisce le 2461 parole. Si può quindi applicare la
risalita per lotti con bit di regione. La versione
esplicita su $m$ dischi richiede $O(n\log(m+1))$ su un
lotto. In presenza della densità del §4 il lotto
toglie una frazione costante dei vertici, ma il ridotto
può avere altre taglie di facce. Su ogni ciclo aggiunto
compare un decagono centrale e sui contorni esterni
si accorciano gli intervalli che avevano lunghezza due.
La copertura a ogni livello e il costo lineare
complessivo rimangono da dimostrare.
[Reinserimento esplicito per lotti](primal_batched_kempe-v1.md#2-scelta-deterministica-e-costo-della-scansione)

## 7. Risalita sul testimone da 180 vertici

Nel testimone, con gli indici delle facce a partire da
zero, si prendono $(A,B,X,Y,U,V)=(10,27,36,56,91,2)$.
Il contorno dei vicini di $A$ ha taglie $(5,7,5,5,7,5,7)$.
Le coppie $(X,U)$ e $(Y,V)$ sono agli estremi opposti
del lato comune. Sul contorno di $B$ compare anche un
tratto di quattro pentagoni nell'intera mappa.
[Contorni del testimone](../../ct/experiments/data/primal_catalogue_obstruction_1801.json)

La nuova chiusura porta da 180 a 162 vertici. La pulizia
delle facce corte porta a 156. Un eptagono con quattro
pentagoni consecutivi, con indici locali $(10;16,2,68,11)$
dopo la pulizia, porta a 142. Da lì la pulizia e la regola
dei diamanti, comprese le varianti con un esagono, portano
a $\Theta$. Si è effettuata la risalita verificando le
incidenze su tutti i 180 vertici. In questa traccia la
parola iniziale del disco nuovo si è estesa direttamente.
Il controllo separato della tabella del §3 ha verificato
le 46 estensioni iniziali, le 123 istruzioni di scambio
e 426 accoppiamenti non incrociati contati riga per riga.
[Mossa con quattro pentagoni consecutivi](primal_heptagon_four_pentagons-v1.md) ·
[Pulizia e diamanti](../../ct/experiments/compare_primal_starts.py)

Sulle prime dodici mappe del file degli oracoli si
riconoscono 400 occorrenze del disco. In 317 occorrenze
entrambi gli eptagoni sono privi di quattro pentagoni
consecutivi. Nella terza mappa, sulle facce con indici
$2368,2403,2410,2459,2466,2467$, si è usato l'oracolo
per inizializzare l'esterno e ottenere, con uno scambio
di coppia, una colorazione della chiusura di rango 2.
Partendo da questa colorazione, il certificato passa
per il rango 1, scambia complessivamente tre cammini
e ripristina la Tait-colorazione sui 16.058 vertici.
