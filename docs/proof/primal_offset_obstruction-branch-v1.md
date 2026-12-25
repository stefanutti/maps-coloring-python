# Scelta degli offset su un albero di facce non pentagonali

Consideriamo una mappa cubica sferica connessa, senza cappi,
ponti, facce di meno di cinque lati, tagli ciclici di meno di
cinque archi o diamanti di Birkhoff. Chiamiamo $P$ i pentagoni
e $H$ le altre facce. Supponiamo che i lati comuni fra le $H$
formino un albero connesso, contando anche le $H$ senza lati
comuni. Un raccordo è un lato fra due pentagoni con entrambi
gli estremi sui contorni delle $H$. Se ogni raccordo fra $H$
a distanza dispari ha un pentagono con quattro vicini $H$,
si possono scegliere gli offset e scrivere una Tait-colorazione
in tempo lineare.

In particolare, quando l'albero ha diametro al più quattro,
si possono sempre costruire gli offset oppure trovare un
taglio ciclico di cinque archi con più di cinque vertici su
ciascuna sponda. La costruzione usa le incidenze del primale.
Il taglio si tratta con la regola di chiusura sulle cinque
gambe. [Regola di chiusura](primal_five_edge_cut-v1.md)

## Il disco delle $H$ e l'albero delle terne

Due facce si incontrano lungo al più un lato con i suoi estremi.
Le $H$ si incollano quindi in un disco, aggiungendo una foglia
dell'albero per volta lungo il suo unico lato in comune con il
disco costruito. Tre $H$ attorno a un vertice darebbero un ciclo
di contatti. Fuori dal disco ogni vertice non sul bordo incide a
tre pentagoni e definisce una terna. L'assenza del diamante rende
le terne disgiunte per pentagoni. In particolare due vertici di
terna non sono adiacenti. [Geometria delle facce](primal_two_large_faces-v1.md#1-connessione-fuori-dalle-due-facce) · [Geometria delle terne](primal_pentagon_triples-v1.md#1-le-terne-e-i-simboli-dei-pentagoni)

Nel disco complementare gli archi fuori dal bordo sono dunque
tripodi, con tre gambe attaccate al bordo, oppure raccordi,
con entrambe le estremità sul bordo. Le loro estremità sul
bordo sono distinte per cubicità. Un raccordo divide in due
il disco in cui viene inserito e un tripode lo divide in tre.
Le parti restano dischi. Se $t$ è il numero di terne, $R$ il
numero di raccordi e $p$ il numero di pentagoni, si ha
$p=1+R+2t$. I pentagoni sono connessi da passaggi lungo lati
comuni, perché un cammino generico nel disco complementare
può evitare tutti i vertici. Contraendo ogni terna a un nodo
si ottiene un albero con $p-2t$ nodi e $R$ lati. I nodi che
rappresentano un singolo pentagono hanno grado al più due.
Eulero dà $p\ge12$ e $t\le p/3$, quindi $R\ge3$.

Le tre $H$ raggiunte dai raggi di una terna sono distinte.
Ciascuna coppia di queste $H$ individua la posizione di un
pentagono nella terna. Una posizione ha un raccordo esterno
fra le due $H$, oppure ha tre contatti consecutivi con le
$H$, con le due $H$ raggiunte dai raggi agli estremi. In
quest'ultimo caso le due $H$ sono unite nell'albero da un
cammino di due lati. La $H$ intermedia non è una delle tre
raggiunte dai raggi. Una stessa $H$ intermedia non può essere
usata da due posizioni della terna. Due pentagoni adiacenti
con una stessa terza faccia la vedono infatti a un estremo
del loro lato comune. Il contatto intermedio è separato da
quel lato dagli altri contatti $H$. [Contatti di una terna](primal_pentagon_triples-v1.md#5-criterio-esatto-per-due-offset-fissati)

## Un raccordo a distanza tre

Un raccordo $e$ collega due contorni $A,C$ di facce $H$.
Ai suoi lati ci sono due pentagoni $P,Q$, vicini comuni di
$A,C$. Se $A,C$ avessero un lato in comune, i soli vicini
comuni sarebbero le due facce ai suoi estremi. I loro lati
su $A$ sono disgiunti, mentre un raccordo richiede che si
incontrino. Se $A,C$ avessero distanza due nell'albero,
ci sarebbe un terzo vicino comune oltre a $P,Q$, vietato
per due contorni disgiunti. Quindi la distanza delle due
$H$ di un raccordo è almeno tre. [Curve di tre e quattro passaggi](primal_two_large_faces-v1.md#1-connessione-fuori-dalle-due-facce)

Supponiamo che il cammino nell'albero sia $A,U,V,C$.
La sequenza $A,U,V,C,P$ dà una curva di Jordan che taglia
cinque archi. Le sponde sono connesse. Infatti, la frontiera
di una componente di una sponda sarebbe un sottoinsieme
del taglio. Su ogni faccia, la frontiera incontra un numero
pari di lati. Se contiene un arco attraversato dalla curva,
questo forza il successivo e quindi tutti e cinque.

Nel pentagono $P$ la curva taglia i lati verso $A,C$.
Da una parte restano i due estremi di $e$, dall'altra
i tre vertici lungo il cammino di due lati che evita $e$.
Sulla prima sponda, entrambi gli estremi di $e$ hanno grado
interno almeno due. I loro lati verso $Q$ non sono tagliati.
Una sponda aciclica di un taglio di cinque archi sarebbe
un cammino su tre vertici e avrebbe un solo vertice interno
di grado due. Una sponda ciclica di cinque vertici sarebbe
un ciclo pentagonale, perché la girth è almeno cinque.
Tale ciclo sarebbe facciale, perché la sponda opposta è
connessa e contiene tutti i vertici fuori dal ciclo. In
questo primo caso la faccia sarebbe $Q$, perché il ciclo
usa $e$ e $P$ attraversa il taglio. Le tre gambe del ciclo
diverse dalle due verso $P$ impongono che $Q$ abbia come
altri vicini $A,U,V,C$, in quest'ordine fra loro.

Sulla seconda sponda, una sponda aciclica avrebbe proprio
i tre vertici di $P$ lungo il cammino di due lati. I lati
attraversati impongono che i due lati interni del cammino
siano verso $U$ e $V$ rispettivamente. Quindi $P$ ha solo
$Q$ come vicino pentagonale e gli altri vicini sono
$A,U,V,C$. Un ciclo di cinque vertici sulla seconda sponda
userebbe entrambi i lati del cammino di $P$. La corrispondente
faccia condividerebbe due lati con $P$, impossibile.

Dunque il taglio ha entrambe le sponde cicliche con più di
cinque vertici, salvo se almeno una delle due facce al lato
del raccordo ha quattro vicini $H$ nell'ordine esatto del
cammino. Questa eccezione si legge dal contorno di cinque
lati. Il pentagono dell'eccezione è una foglia dell'albero
dei pentagoni e delle terne.

Se il diametro dell'albero delle $H$ è minore di tre, il
limite $R\ge3$ contraddice la distanza minima dei raccordi.
Se il diametro è tre, tutti i raccordi hanno distanza tre
e usano lo stesso lato centrale dell'albero. Ciascun
pentagono dell'eccezione tocca un estremo di quel lato e
ha un unico raccordo. Le eccezioni possono coprire al più
due raccordi. Almeno uno degli $R\ge3$ dà quindi il taglio.

## Quando bastano gli offset binari

Assegniamo provvisoriamente offset $0,a$ sulle due classi
dell'albero delle $H$. Gli altri due simboli sono $b,c$.
Supponiamo che ogni raccordo dispari abbia un pentagono con
quattro vicini $H$. Quei quattro vicini sono consecutivi
attorno al pentagono e danno il cammino nell'albero fra
le estremità del raccordo. Il pentagono ha un solo vicino
pentagonale. In particolare, ogni raccordo fra due terne
ha estremi di offset uguale.

Consideriamo le componenti di terne collegate da raccordi.
Se ciascuna ha un raccordo pari verso un pentagono singolo,
radichiamo la componente su quella posizione. In ogni
altra terna scegliamo la posizione verso il padre. Ogni
posizione scelta può usare l'altro valore di $\{0,a\}$
rispetto all'offset comune delle sue due $H$. Il raccordo
verso il padre è scelto solo dal figlio. I pentagoni senza
un simbolo scelto possono tutti usare entrambi $b,c$.
Formano una foresta perché ogni terna ha perso una
posizione e la contrazione delle terne dava un albero.
Basta alternare $b,c$. La stessa alternanza vale se non
ci sono terne.

Se una componente di terne non ha un raccordo pari verso
un pentagono singolo, tutti i suoi vicini esterni sono le
foglie con quattro vicini $H$. Per connessione, l'intero
albero consiste di questa componente e di quelle foglie.

## Scelta della fase su una sponda dell'albero delle $H$

Una terna che raggiunge entrambe le parità ha due posizioni
dispari. Le coppie di $H$ di quelle posizioni non possono
essere unite da due contatti consecutivi. Sono dunque
raccordi verso foglie pentagonali, e la terna ha al più
un raccordo verso altre terne. Ci sono almeno tre terne,
perché una o due terne con tali foglie darebbero al più
dieci pentagoni. Le terne con entrambe le parità sono
quindi foglie nell'albero delle terne. Togliendole resta
un albero non vuoto di terne che raggiungono una sola
parità. I raccordi rendono questa parità comune a tutte
queste terne e alle coppie di maggioranza delle foglie.
Rinominiamo come zero il loro offset comune. Le altre $H$
avevano offset $a$. Diamo ora a ciascuna di esse una fase
$a$ oppure $c$.

### I vincoli delle foglie

In una terna foglia con parità diverse sia $Y$ la $H$ di
minoranza. Le altre due $H$ hanno offset zero. Ciascuno
dei due raccordi dispari ha un pentagono foglia che vede
quattro $H$ consecutive. Partendo da $Y$ il loro ordine
è $Y,X_i,Z_i,W_i$ per $i=1,2$. Le facce $X_i,W_i$ hanno
offset zero. Le fasi di $Y,Z_i$ appartengono a $\{a,c\}$.

Attorno a $Y$ si incontrano in ordine consecutivo $X_1$,
il primo pentagono foglia, le due posizioni della terna
che toccano $Y$, il secondo pentagono foglia e $X_2$.
Se $X_1=X_2$, i cinque lati elencati esaurirebbero il
contorno di $Y$, che ha almeno sei lati. Dunque $X_1$ e
$X_2$ sono distinti. I cammini da $Y$ a $Z_1$ e a $Z_2$
usano lati distinti dell'albero. In particolare le due
$H$ maggioritarie $W_1,W_2$ hanno distanza sei.

Sia $y$ la fase di $Y$ e $z$ l'altra fase. Le due
posizioni dispari hanno lista $\{b,z\}$. Il pentagono
foglia $i$ ha lista $\{b,z\}$ se $Y,Z_i$ hanno la
stessa fase. Altrimenti ha la lista $\{b\}$. È quindi
sufficiente che almeno una delle due $Z_i$ abbia la fase
di $Y$. In quella posizione si può usare $b$ e nell'altra
$z$, assegnando rispettivamente $z$ e $b$ ai due pentagoni
foglia. La posizione sul raccordo pari usa $y$.

### I divieti nell'albero restante

Tutte le posizioni delle terne che restano usano
$\{a,b,c\}$. Una posizione con tre contatti consecutivi
ha un unico divieto, dato dalla fase della $H$ che fa da
contatto intermedio. Anche un raccordo verso una terna
foglia ha un unico divieto, dato dalla fase della sua
$H$ di minoranza. Le altre posizioni sono sui raccordi
interni dell'albero. Il criterio delle liste per un
albero di terne dà un'estensione quando i divieti alle
posizioni libere non sono tutti uguali. Si usa qui solo
la sua visita ad albero, che assegna tre simboli distinti
in ogni terna. [Criterio delle liste](primal_fixed_offsets_factor-v1.md#3-gruppi-di-terne-con-un-offset-comune)

I divieti provengono da almeno due $H$ distinte. C'è
almeno una posizione con divieto, perché un albero con
$m$ terne ha $3m$ posizioni e $2(m-1)$ estremi di raccordi
interni. Supponiamo che tutti i divieti provengano da una
sola $H$, chiamata $Y$. Ogni altra $H$ di quella parità,
chiamata $Z$, tocca pentagoni solo come contatto interno
di un pentagono foglia con quattro vicini $H$. Infatti
$Z$ non può essere un raggio di una terna né un contatto
intermedio di una posizione di terna. Se fosse un estremo
di un cammino di quattro vicini $H$ di un pentagono
foglia, sarebbe il raggio di minoranza della relativa
terna. Nell'albero, ciascuno di quei cammini che passa
per $Z$ deve raggiungere l'unico estremo $Y$ di offset
$a$. Da $Z$ verso $Y$ c'è un solo primo lato.

Sul contorno di $Z$, ogni lato verso un pentagono è
compreso fra due lati verso $H$, uno dei quali è proprio
il lato verso $Y$ appena individuato. Due lati verso $H$
non possono essere consecutivi, perché darebbero tre $H$
attorno a un vertice. I lati verso $H$ e verso pentagoni
si alternano, e ogni coppia consecutiva di lati verso $H$
nell'ordine ristretto contiene quello in direzione di $Y$.
Ci sono al più due lati verso $H$, quindi $Z$ avrebbe al
più quattro lati. Ogni $H$ di quella parità deve dunque
coincidere con $Y$. L'albero delle $H$ sarebbe una stella,
in contraddizione con l'esistenza di raccordi a distanza
almeno tre.

Scegliamo due $H$ che danno divieti e un lato dell'albero
fra di esse. Diamo fase $a$ alle $H$ di quella parità da
una parte del lato e fase $c$ a quelle dall'altra parte.
Per ogni terna foglia, al più uno dei cammini da $Y$ alle
due $Z_i$ attraversa il lato scelto. Quindi almeno una
delle due $Z_i$ conserva la fase di $Y$. I divieti alle
posizioni libere prendono entrambi i valori $a,c$, per la
scelta delle due $H$. La visita dell'albero delle terne
completa l'assegnazione.

## Costruzione e portata

Si scrive su ciascun arco lo XOR degli offset e simboli
delle sue due facce. Le tre facce incidenti a un vertice
sono a due a due adiacenti e hanno valori distinti. I loro
tre XOR sono quindi i tre elementi non nulli di
$\mathbb F_2^2$.

La parità di un raccordo si legge dagli offset binari.
Per ciascun raccordo dispari si controllano i due
pentagoni ai suoi lati. Quando serve il cammino di tre
lati nell'albero, basta risalire al più tre volte verso
la radice per confrontare le due estremità. Si visitano
le sponde una volta sola se si sceglie il taglio.
Altrimenti la scelta delle due fasi, le visite
dell'albero delle terne e la scrittura degli XOR costano
tempo lineare. Tutte le scelte possono seguire un ordine
fissato dei semiarchi.

Il diametro quattro restringe i raccordi dispari a
quelli di distanza tre. In quel ramo, se si rende
necessario scegliere le fasi, l'albero delle terne è
privo di foglie di parità mista, perché richiederebbero
una coppia di $H$ a distanza sei. Per alberi di diametro
maggiore, un raccordo dispari senza il pentagono
dell'eccezione può dare una curva di più di cinque
attraversamenti. La riduzione di quel caso resta aperta.

## Una foresta con equazioni di parità compatibili

Supponiamo che i contatti fra le $H$ formino una foresta
con $h\ge2$ componenti. Possiamo imporre che ogni lato
$H$–$H$ abbia offset binari opposti e che ogni raccordo
fra due alberi diversi abbia offset uguali. Si prova la
compatibilità con una visita, propagando un bit secondo
le uguaglianze e disuguaglianze. Per i raccordi interni
a un albero, la parità è già fissata. Se tutti quelli
dispari hanno il pentagono con quattro vicini $H$, gli
offset binari ottenuti si estendono.

Infatti i dischi degli alberi delle $H$ sono disgiunti.
Il complementare ha caratteristica di Eulero $2-h$.
Se $L$ è il numero totale dei vertici sulle sue componenti
di bordo, la suddivisione in pentagoni ha $L+t$ vertici,
$L+R+3t$ archi e $p$ facce. Dunque $p-R-2t=2-h$. Dopo la
contrazione delle terne il grafo dei pentagoni resta
connesso e ha $h-1$ cicli indipendenti.

Una componente di terne con un raccordo pari verso un
pentagono singolo usa la scelta radicata. Una componente
che non lo ha può avere all'esterno solo foglie con
quattro vicini $H$. Per connessione sarebbe tutto il
grafo contratto, salvo quelle foglie, e contiene pertanto
un ciclo. Il criterio per offset binari estende allora
l'assegnazione anche su quella componente. La prova
usa la parità dei cicli pentagonali residui e vale anche
se qualche pentagono singolo ha due vicini pentagonali.
[Criterio per offset binari](primal_pentagon_triples-v1.md#5-criterio-esatto-per-due-offset-fissati)

## Un ciclo di parità corto produce un taglio

Nel caso della foresta, una variante delle equazioni
impone l'uguaglianza solo lungo i raccordi fra due terne,
anche se gli estremi sono nello stesso albero.
Rappresentiamo i lati $H$–$H$ con
peso uno e quei raccordi con peso due. Un ciclo semplice
con un numero dispari di lati $H$–$H$ è un certificato
d'incompatibilità. Se pesa al più cinque, produce un
taglio di cinque archi con più di cinque vertici sulla
sponda minore.

Le sole possibilità sono un raccordo e tre lati $H$–$H$,
oppure due raccordi e un lato $H$–$H$. La prima è il
caso della curva a distanza tre. Entrambi i pentagoni del
raccordo appartengono a terne e perciò l'eccezione con
quattro vicini $H$ è esclusa.

Nel secondo caso i raccordi collegano una $H$, chiamata
$D$, a due $H$ adiacenti $A,C$. Da ciascun raccordo
prendiamo un pentagono incidente, rispettivamente $P,Q$.
I quattro pentagoni sui due raccordi sono distinti,
perché una posizione di terna ha al più un raccordo.
La sequenza $A,C,Q,D,P$ dà la curva che taglia cinque
archi. Su uno dei lati della curva i due estremi del
raccordo di $P$ hanno entrambi grado interno almeno
due. Sull'altro lato, il cammino di due lati di $P$
attraversa il vertice della terna. Il terzo arco di quel
vertice è fra pentagoni e rimane sulla stessa sponda,
che contiene così più dei tre vertici del cammino.
Nessuna sponda è il cammino che sarebbe richiesto da
una sponda aciclica di un taglio di cinque archi.

Una sponda con cinque vertici sarebbe un pentagono
facciale. L'argomento dei due lati in comune con $P$
lo esclude sul lato del cammino di due lati di $P$.
Sul lato del raccordo dovrebbe essere l'altro pentagono
sul raccordo di $P$. Ripetendo il ragionamento con $Q$
si ottiene l'altro pentagono sul raccordo di $Q$, che è
distinto. Anche la sponda da cinque vertici è esclusa.

Il certificato si legge direttamente dalla sequenza.
Per cercare questi cicli corti, il primo tipo si trova
scorrendo i raccordi e controllando la distanza tre
nell'albero. Il secondo è un triangolo nella rete
planare delle $H$ e dei raccordi. La rete si disegna
prolungando ogni raccordo e ogni attraversamento
$H$–$H$ fino a punti interni alle rispettive facce,
nell'ordine del contorno. È semplice, per il lemma sui
vicini comuni e l'unicità del raccordo fra due contorni.
Eliminando ogni volta un punto di grado al più cinque
si enumerano al più dieci coppie di vicini per punto.
Gli archi fra quelle coppie si possono controllare
con ordinamento per conteggio sugli indici delle $H$.
Si trovano così tutti i certificati di questi due tipi
in tempo lineare. Un ciclo di parità più lungo non dà
qui una chiusura certificata.

## Un cammino di $H$ che richiede un terzo offset

I contorni in ordine di faccia, partendo dall'indice zero,
sono i seguenti. Ogni arco orientato ha il suo inverso,
ogni vertice ha grado tre e $36-54+20=2$.

```text
1 0 2 3 4
0 1 6 7 8 5
2 0 5 10 9
3 2 9 12 13 11
4 3 11 15 14
1 4 14 17 16 6
7 6 16 19 18
8 7 18 21 22 20
5 8 20 23 10
9 10 23 25 24 12
13 12 24 27 26
11 13 26 28 15
14 15 28 29 17
16 17 29 31 30 19
18 19 30 32 21
22 21 32 34 33
20 22 33 25 23
24 25 33 34 35 27
26 27 35 31 29 28
30 31 35 34 32
```

Le dodici facce pentagonali e le otto esagonali sono
connesse. Ciascun arco vede almeno un esagono fra le
quattro facce ai suoi estremi, quindi manca il diamante
di Birkhoff. Le $H$ formano il cammino
$7,1,5,13,18,17,9,3$. I valori binari sono forzati a
meno di rinomina. La terna di pentagoni $4,11,12$ vede
le coppie o successioni di $H$ $3,5$, $3,18$ e
$18,13,5$. Ognuno dei tre pentagoni vede entrambi gli
offset binari e resta con gli stessi due simboli. La
terna richiede tre simboli distinti. Lo stesso vale
per la terna $14,15,19$.

Le sequenze cicliche di facce distinte, passando per
lati comuni, danno i conteggi seguenti. Per ottenerli
si parte dall'indice più piccolo di ogni sequenza e
si conserva il verso con il secondo indice minore
dell'ultimo. Ogni taglio ciclico minimale si legge da
una di queste curve. [Curve e tagli minimali](primal_catalogue_obstruction-v1.md)

| Archi attraversati | Sponda minore | Conteggio |
|---:|:---|---:|
| 3 | Un vertice | 36 |
| 4 | Due vertici adiacenti | 54 |
| 5 | Tre vertici in un cammino | 108 |
| 5 | Un pentagono | 12 |

Quindi l'ostacolo agli offset binari è presente anche
senza un taglio ciclico di taglia al più cinque con
entrambe le sponde di più di cinque vertici. Cambiando
il solo offset della $H$ numero 13 da $0$ a $2$ si
ottiene la parola `20303131213202023013` nell'ordine
dei contorni. Ogni lato separa valori distinti.
