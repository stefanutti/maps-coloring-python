# Colorazione a mano con terne di pentagoni

Sia $G$ una mappa cubica sferica connessa, senza cappi né ponti.
Nei nuclei senza tagli ciclici di meno di cinque archi e senza
facce da meno di cinque lati vale la seguente alternativa.
Si trova un diamante di Birkhoff, con il reinserimento del §4,
oppure si costruisce in tempo lineare un flusso che ha zeri
soltanto sugli archi compresi fra due facce non pentagonali.

Nel secondo caso il flusso si può rendere ovunque non nullo
se i lati fra le facce non pentagonali costituiscono un
accoppiamento di facce e se si può scegliere un'estremità
per coppia con la condizione di separazione del §2. La
condizione si verifica in tempo lineare dalla rotazione.
Il §5 caratterizza quali assegnazioni di due offset
alle facce non pentagonali si possono estendere.
Il §6 garantisce la costruzione anche quando tutti i lati
fra facce non pentagonali incidono alla stessa faccia
o formano stelle con centri sufficientemente separati.
Questi risultati valgono senza limiti sul numero o sulle
taglie delle facce non pentagonali.

## 1. Le terne e i simboli dei pentagoni

Usiamo la geometria dei contorni semplici. Due facce possono
intersecare i contorni solo su un lato comune con i suoi
estremi. I settori consecutivi attorno a una faccia si
incontrano sul raggio comune e quelli non consecutivi sono
disgiunti. Queste proprietà seguono dai tagli di due e tre
archi disegnati passando per gli interni delle facce.
[Geometria delle intersezioni](primal_fullerene_coverage-v1.md#1-scelta-e-geometria-della-corona)

Indichiamo con $P$ un pentagono e con $H$ una faccia di altra
taglia. Tre settori pentagonali consecutivi attorno a un
pentagono formano il diamante, col lato verso il settore
intermedio come arco centrale. In assenza del diamante,
ogni $P$ ha almeno due vicini $H$. Quando ne ha esattamente
due, i loro lati sono disgiunti, perché due lati consecutivi
lascerebbero tre pentagoni consecutivi.

Un vertice con tre pentagoni incidenti definisce una terna.
Ogni $P$ appartiene ad al più una terna. Infatti, sul suo
contorno ci possono essere al più tre lati verso pentagoni
e, se sono tre, hanno esattamente una coppia consecutiva.
In quest'ultimo caso $P$ appartiene a una terna. Ogni
posizione in una terna ha quindi al più un ulteriore
accoppiamento con una posizione di un'altra terna, dato
dall'eventuale lato comune fra i rispettivi pentagoni.

Assegniamo tre simboli $a,b,c$ alle posizioni di ogni terna,
distinti all'interno della terna e distinti ai capi di ciascun
accoppiamento. Consideriamo la rete che ha una terna per nodo
e un arco per accoppiamento. La rete ha grado al più tre,
ammette paralleli e non ha cappi, perché due pentagoni della
stessa terna condividono già un lato. Scegliamo una posizione
per il simbolo $a$ per ogni nodo, come segue.

- Se qualche nodo ha una posizione libera, lo scegliamo
  come radice e vi usiamo quella posizione. In ogni altro
  nodo si sceglie la posizione verso il padre in un albero
  generatore.
- Altrimenti la componente è cubica e contiene un ciclo.
  Scegliamo il ciclo e orientiamolo. Ogni nodo del ciclo usa
  la posizione verso il successivo. Negli altri nodi si
  usa una posizione che avvicina al ciclo lungo una foresta
  radicata su di esso. Nel caso di due archi paralleli sul
  ciclo, i due nodi scelgono archi diversi.

Nessun accoppiamento riceve $a$ da entrambi i lati. Tra le
posizioni rimanenti si impongono differenze lungo le coppie
interne alle terne e lungo gli accoppiamenti che restano.
Sono due matching, quindi formano cammini e cicli pari.
Basta alternare $b,c$. I pentagoni fuori dalle terne hanno
al più due vicini pentagonali. Formano cammini e cicli,
eventualmente con estremi già fissati dalle terne. Un
cammino con almeno un pentagono libero si colora in ordine,
lasciando l'ultimo libero evitare i due colori ai suoi lati.
Un ciclo si colora allo stesso modo fissando il primo
simbolo. Tutti i passi possono usare l'ordine dei semiarchi.

Interpretiamo $a,b,c$ come i tre elementi non nulli di
$\mathbb F_2^2$. Diamo offset zero a ogni $H$. Sugli archi
$P$–$H$ scriviamo il simbolo del pentagono. Sugli archi
$P$–$P$ scriviamo lo XOR dei due simboli e sugli archi
$H$–$H$ scriviamo zero. Le incidenze a ogni vertice sommano
a zero e tutti gli archi dei primi due tipi sono non nulli.
Se mancano i lati $H$–$H$, questo è già una colorazione di Tait.

## 2. Quando i lati fra le $H$ formano un accoppiamento

Supponiamo che ciascuna $H$ abbia al più un lato verso
un'altra $H$. Siano $r$ le facce $H$, $p$ i pentagoni ed
$e$ i lati $H$–$H$. Se $e=0$ basta il §1. Se $e>0$,
ogni pentagono è di uno dei due tipi seguenti.

- Un pentagono ordinario ha due contatti $H$ su lati
  disgiunti. Ha una sola posizione in una terna. Dei suoi
  tre lati $P$–$P$, due incidono alla terna e il terzo
  collega direttamente i due contorni $H$.
- Un pentagono speciale ha tre contatti $H$, due dei quali
  sono consecutivi e il terzo è separato dagli altri due.
  I due lati $P$–$P$ collegano contorni $H$ e non incidono
  a un vertice di terna.

Infatti, tre contatti $H$ sul ciclo di cinque lati ne
impongono due consecutivi. Un tratto di tre contatti
consecutivi darebbe alla faccia $H$ intermedia due vicini
$H$. Anche quattro o cinque contatti ne darebbero tre
consecutivi. In ciascun vertice di un lato $H$–$H$ si
trova dunque un pentagono speciale, e ogni speciale è
contato una sola volta. Ce ne sono $2e$.

Costruiamo ora una rete $S$ nel primale. Mettiamo un punto
in ciascuna faccia $H$. Un raccordo è un arco $P$–$P$ con
entrambi gli estremi su contorni $H$. Lo prolunghiamo nei
due dischi fino ai rispettivi punti. Per ogni lato
$H$–$H$ tracciamo invece un collegamento trasversale fra
i due punti. I prolungamenti nello stesso disco seguono
l'ordine degli attacchi, quindi $S$ è piana.

La rete è semplice. Un raccordo incontra due $H$ distinte.
Se queste sono disgiunte, due loro vicini comuni danno una
curva di quattro passaggi. La sponda aciclica ha due
vertici, uno per ciascun contorno. In particolare i due
lati verso i vicini comuni sono consecutivi su ciascun
contorno. Tre vicini comuni darebbero due lati non
consecutivi. Due raccordi userebbero dunque gli stessi
due vicini comuni e gli stessi vertici, impossibile perché
a un vertice del contorno c'è un solo arco esterno. Se
due $H$ hanno un lato in comune, i soli vicini comuni
sono le terze facce ai suoi estremi. Lo si vede con una
curva di tre passaggi, che isola uno dei due estremi.
Su ciascuna $H$ i lati verso quei due vicini sono quello
prima e quello dopo il lato comune e sono disgiunti.
Un raccordo richiederebbe un estremo incidente a entrambi.
[Dettagli delle curve di tre e quattro passaggi](primal_two_large_faces-v1.md#1-connessione-fuori-dalle-due-facce)

Contando i contatti fra i pentagoni e le $H$ si ottiene
$\sum_H |H|=2p+4e$. Eulero dà $p=6r-12-4e$.
Ci sono $(p+2e)/2$ raccordi, perché ogni pentagono
ordinario ne conta uno e ogni speciale due. Con gli
$e$ collegamenti trasversali, $S$ ha $3r-6$ archi.
È dunque connessa e tutte le sue facce sono triangoli.

Si possono leggere questi triangoli direttamente nei
contorni originali. Nei tre pentagoni attorno a un
vertice di terna, i tre raccordi collegano tre $H$
distinte. Il prolungamento di un raccordo a una $H$
è seguito da quello dell'altro raccordo della terna,
passando per la gamba verso il vertice della terna.
Quindi il triangolo segue la rotazione facciale di $S$.
Per un pentagono speciale accade lo stesso con i suoi
due raccordi e il collegamento trasversale. Sono
$(p-2e)/3+2e=2r-4$ triangoli, tutti quelli di $S$.
In un triangolo ordinario la posizione di un pentagono
è sul suo lato-raccordo. In un triangolo speciale,
i due lati-raccordo appartengono allo stesso pentagono.

## 3. Scelta delle stelle e ricostruzione

Per ogni lato $H$–$H$ scegliamo una delle due $H$.
Imponiamo che le stelle chiuse delle $H$ scelte in $S$
siano disgiunte per vertici. Una stella chiusa comprende
i triangoli incidenti alla $H$ e i loro lati e vertici.
La condizione equivale a non scegliere due punti a
distanza al più due in $S$. Per verificarla basta
un problema in 2-CNF. Una variabile per lato $H$–$H$
sceglie l'estremo e ogni vicinato chiuso di $S$ ammette
al più un estremo scelto.

Quest'ultimo vincolo si esprime con un numero lineare
di clausole nel numero di candidati del vicinato.
Per una lista $x_1,\ldots,x_t$ di letterali candidati
si introducono indicatori di prefisso $y_i$, con
$x_i\Rightarrow y_i$, $y_{i-1}\Rightarrow y_i$ e
$x_i\Rightarrow\neg y_{i-1}$, prendendo $y_0=0$.
La somma delle lunghezze dei vicinati vale $O(r)$,
perché è $r+2|E(S)|$. La scelta è quindi deterministica
e lineare con l'algoritmo delle componenti fortemente
connesse per 2-CNF. Con un solo lato comune ogni scelta
soddisfa il vincolo.

Ai punti scelti diamo offset $a$, agli altri offset zero.
In ogni stella si va da un triangolo speciale all'altro,
seguendo i lati incidenti al punto scelto salvo il
collegamento trasversale. I pentagoni lungo questo
cammino devono alternare $b,c$. Ci sono due tipi di
passo, il passaggio da un pentagono all'altro nella
stessa terna e quello attraverso un raccordo. Il
cammino inizia e finisce con un raccordo. Il numero
dei passi è dispari, quindi i due pentagoni speciali
agli estremi devono avere simboli opposti. La terza
posizione di ogni terna nella stella riceve $a$.

Fuori dalle stelle restano solo triangoli ordinari.
Formano triangoli di una superficie connessa con buchi,
quindi si raggiungono fra loro attraverso lati interni.
Ogni speciale ha un lato-raccordo opposto al punto
scelto, sul quale incontra una posizione esterna.
Radichiamo un albero generatore delle terne esterne
in una di queste posizioni. Le diamo $a$ e, in ogni
altra terna, diamo $a$ alla posizione verso il padre.
Nessun raccordo ha così due $a$. Il simbolo $a$ cade
lungo un lato interno o sul lato scelto verso uno
speciale, che ha simbolo $b$ o $c$.

Rimangono i simboli $b,c$. Impongono differenza le
seguenti coppie.

- Le due posizioni rimanenti di ciascuna terna esterna
  e i due speciali di ciascuna stella.
- I lati-raccordo fra queste posizioni quando nessuna
  delle due ha simbolo $a$.

Il primo gruppo è un matching e il secondo è un altro
matching. Infatti ogni posizione ordinaria ha un solo
raccordo e ogni speciale ne ha uno solo verso l'esterno
della propria stella. L'unione ha cammini e cicli pari.
Si alternano $b,c$ e si completa di conseguenza ciascun
cammino nella stella. Le stelle disgiunte fanno sì che
due posizioni con simbolo $a$ appartenenti all'interno
di stelle diverse non condividano un raccordo.

Sugli archi originali si scrive lo XOR delle quantità
incidenti, simbolo per un pentagono e offset per una $H$.
Lungo un lato $H$–$H$ solo uno dei due offset è $a$.
I pentagoni verso una $H$ scelta portano $b$ o $c$.
Lungo un lato fra pentagoni i simboli sono distinti
per costruzione. A ogni vertice le tre quantità sono
quindi distinte e i tre XOR sono i tre colori di Tait.
La costruzione usa tempo lineare e nessun cammino di
Kempe.

## 4. Reinserimento del diamante verificabile a mano

Il diamante formato da quattro pentagoni ha due vertici
interni $x,y$ e un bordo di dieci vertici, numerati da
0 a 9. I raccordi di $x$ arrivano a $0,3$ e quelli di
$y$ a $5,8$. Le sei gambe sono ai vertici $1,2,4,6,7,9$,
in quest'ordine. La geometria si ottiene conservando tre
settori pentagonali consecutivi attorno al centro.

Delle sei porte, tre sono sui cammini esterni dei settori
conservati. Fra di esse è esclusa una corda come per la
corona. Una quarta porta sta sul pentagono centrale e
il suo raggio esce dal blocco. Le altre due sono ai raggi
estremi, ciascuna su un diverso settore omesso. Una corda
fra queste due seguirebbe il lato comune ai settori
omessi, che è già il raggio della quarta porta. Una
corda da una di esse a una delle prime tre porte
richiederebbe un ulteriore contatto fra il suo settore
omesso e uno dei settori conservati.
[Geometria della corona](primal_fullerene_coverage-v1.md#1-scelta-e-geometria-della-corona)

L'esterno è connesso e privo di ponti nel nucleo considerato.
Una componente disconnessa avrebbe al più tre gambe.
Per il vincolo sui tagli sarebbe un albero, dunque un
singolo vertice con tre gambe. Le sue porte sarebbero
consecutive sul bordo e chiuderebbero un ciclo di al
più quattro lati. Analogamente un ponte esterno
lascerebbe da un lato al più tre gambe e quindi un
albero di al più due vertici. Una foglia dalla parte
opposta al ponte ha due porte consecutive, dando
di nuovo un ciclo di al più quattro lati. Qui si usa
che porte consecutive sul diamante distano al più
due lati del bordo. Perciò possiamo chiudere con
le tre coppie $03,12,45$ nell'ordine delle sei porte.
Il ridotto è cubico, sferico e senza ponti né cappi.
[Geometria della chiusura](primal_coverage_and_kempe_cost-v1.md#2-un-solo-scambio-per-blocco-nei-nuclei-a-connettività-alta)

La chiusura ammette la parola uniforme e quattro
tipi non uniformi, a meno di permutazioni. Per la parola
uniforme si prendono il colore presente e un altro colore.
I veri cammini accoppiano le sei porte senza incroci.
Nella seguente tabella si indica un cammino da scambiare
per ciascuno dei cinque accoppiamenti possibili.

| Accoppiamento | Cammino | Parola dopo rinomina |
|:---:|:---:|:---:|
| $01,23,45$ | $23$ | `112211` |
| $01,25,34$ | $25$ | `112112` |
| $03,12,45$ | $03$ | `122122` |
| $05,12,34$ | $05$ | `122221` |
| $05,14,23$ | $05$ | `122221` |

Le estensioni seguenti coprono le quattro parole di
partenza e quelle della tabella precedente. L'ordine
degli archi interni è $x0,x3,xy,y5,y8$. Il bordo
parte da $01$ e procede intorno al ciclo.

| Gambe | Archi interni | Lati del bordo |
|:---:|:---:|:---:|
| `111122` | `21312` | `3232323131` |
| `112112` | `31231` | `2323123231` |
| `112211` | `12321` | `3231313232` |
| `122111` | `12321` | `2313132323` |
| `122122` | `32132` | `2313123131` |
| `122133` | `32123` | `2313132121` |
| `122221` | `12321` | `2313131323` |

Ogni riga si controlla leggendo le tre incidenze
di ciascun vertice. La chiusura e il reinserimento
richiedono dunque una sola mossa nel ridotto e
al più uno scambio. Questa prova del diamante basta
per escluderlo da un eventuale controesempio minimo.

## 5. Criterio esatto per due offset fissati

Fissiamo $0,a$ sulle $H$, diversi ai capi di ciascun lato
$H$–$H$. Manteniamo le altre ipotesi del §1, compresa
l'assenza del diamante. Un $P$ può sempre usare $b,c$.
Ha un terzo simbolo disponibile solo se tutte le $H$
che tocca hanno lo stesso offset. In quel caso il terzo
simbolo è l'altro elemento di $\{0,a\}$.

Un $P$ di una terna ha due lati consecutivi verso gli
altri membri della terna. Se ha solo quei due vicini
pentagonali, i suoi tre contatti $H$ sono consecutivi e
includono una coppia con offset diversi. Se ha tre
vicini pentagonali, i suoi due contatti $H$ sono
disgiunti. In questo secondo caso diciamo che la
posizione è disponibile se i due contatti $H$ hanno
lo stesso offset. È esattamente il caso in cui quella
posizione può usare il terzo simbolo.

I tre lati incidenti al vertice di una terna arrivano
ciascuno su un contorno $H$. Infatti, se all'altro
estremo di uno dei lati ci fosse un terzo pentagono,
i due pentagoni incidenti al lato apparterrebbero a due
terne. Le tre $H$ così raggiunte sono distinte, perché
due raggi consecutivi verso la stessa $H$ darebbero due
lati di contatto fra quella $H$ e lo stesso pentagono.
Ogni posizione usa due di queste tre $H$ come contatti.
Quindi tutte le posizioni disponibili di una terna hanno
lo stesso terzo simbolo. Per usare tre simboli distinti,
la terna deve sceglierne esattamente una.

Costruiamo una rete sulle terne. Un lato esterno a una
terna che collega due posizioni disponibili dà un arco
della rete. Ai suoi estremi, i due pentagoni vedono le
stesse due $H$, una a ogni capo del lato. Hanno dunque
lo stesso terzo simbolo e solo uno dei due può usarlo.
Una posizione disponibile senza un tale arco è libera.
Ogni posizione ha al più un lato esterno, perciò ogni
arco della rete è accoppiato a una sola posizione
per estremità.

**Il criterio.** Ogni componente della rete deve contenere
una posizione libera o un ciclo. Questo comprende le
terne isolate, che devono avere almeno una posizione
disponibile. Infatti, in un albero senza posizioni libere
le terne dovrebbero scegliere almeno un arco a testa
senza riutilizzarlo, ma gli archi sono uno in meno dei
nodi. Con una posizione libera o un ciclo, la scelta
si costruisce come nel §1, puntando verso una radice o
lungo un ciclo orientato. Attribuiamo il terzo simbolo
alla posizione scelta in ciascuna terna.

Resta da provare che i vincoli sui simboli $b,c$ non
ostacolano questa scelta. Togliendo le posizioni scelte,
i pentagoni rimanenti hanno al più due vicini pentagonali
rimasti. Un ciclo fra loro può attraversare una coppia
della stessa terna o un pentagono di grado due fuori
dalle terne. Quest'ultimo ha due lati verso pentagoni
disgiunti sul suo contorno, altrimenti sarebbe in una
terna. I suoi settori sono quindi $H,H,P,H,P$. Tutti i
lati fra pentagoni lungo il ciclo, salvo quello che
unisce la coppia interna a una terna, raccordano due
contorni $H$.

A ciascuno di questi raccordi assegniamo il bit che
indica se i due offset ai capi sono diversi. Passando
da un raccordo al successivo attraverso la coppia
interna a una terna, il bit si conserva. Infatti i due
raccordi usano una stessa $H$ e le altre due $H$ sono
quelle della posizione scelta, con offset uguali.
Attraverso un pentagono fuori dalle terne, il bit si
inverte. I due raccordi condividono la $H$ isolata
nell'ordine $H,H,P,H,P$ e le altre due $H$ hanno un
lato comune, dunque offset diversi. In un giro chiuso
ci deve quindi essere un numero pari di pentagoni
fuori dalle terne. Se il giro percorre $t$ coppie
interne e $s$ pentagoni fuori dalle terne, comprende
$t+s$ raccordi e $t$ lati interni e ha lunghezza
$2t+s$, che è pari.

Si alternano ora $b,c$ lungo cammini e cicli.
I vicini a cui è stato attribuito un terzo simbolo
non interferiscono. Anche i lati $P$–$H$ e $H$–$H$
hanno quantità diverse sui due lati. La formula XOR
del §1 conclude. Per offset fissati la decisione e
la costruzione costano $O(|V(G)|)$.

### Una parte della scelta degli offset

Se si cerca una qualunque assegnazione binaria, le
parità imposte dai lati $H$–$H$ devono essere
consistenti. Si può aggiungere alla stessa visita
una condizione che assicura almeno una posizione
disponibile in ogni terna. Con tre pentagoni che
hanno ciascuno tre vicini pentagonali, almeno due
delle tre $H$ raggiunte hanno offset uguale, dunque
c'è sempre una posizione disponibile.

Un pentagono della terna con soli due vicini
pentagonali ha tre $H$ consecutive sui restanti
lati. Le due $H$ agli estremi sono le due raggiunte
dai lati della terna e hanno offset uguali, perché
sono connesse da due lati $H$–$H$. Se un solo
pentagono della terna ha questo tipo, occorre
imporre che la terza $H$ raggiunta abbia lo stesso
offset delle prime due. Con due pentagoni di questo
tipo le due uguaglianze forzate rendono già uguali
i tre offset. Con tre, nessuna posizione può essere
disponibile. Si risolvono così in tempo lineare tutte
le condizioni che riguardano una terna per volta.
Per estendere gli offset resta da evitare le
componenti arboree sature della rete precedente.

## 6. Contatti a stella fra le facce non pentagonali

Supponiamo che i lati $H$–$H$ costituiscano una famiglia
di stelle disgiunte. In ciascuna stella contrassegniamo
la faccia centrale. Quando la stella è fatta di un solo
lato si può scegliere l'estremo da contrassegnare.
Assumiamo che i punti contrassegnati abbiano distanza
almeno tre nella rete dei raccordi $S$ descritta qui
sotto. Diamo loro offset $a$ e zero alle altre $H$.
Mostriamo che vale il criterio del §5.

Non ci sono vertici con tre $H$. Oltre agli ordinari e
agli speciali del §2 compare un terzo tipo di pentagono.
Ha ordine circolare dei vicini $H,B,H,P,P$, dove $B$
è il centro della sua stella. Due lati $H$–$H$ incidono
a $B$ ai due estremi del lato del pentagono verso $B$.
Lo chiamiamo pentagono con tre contatti
consecutivi. Quattro contatti $H$ su un pentagono
richiederebbero un cammino di tre lati fra quattro
$H$ distinte, impossibile in una famiglia di stelle.

Una terna contiene al più un pentagono con tre contatti
consecutivi. Due di essi avrebbero in comune la $H$
all'estremo del loro lato in comune. Questa $H$
sarebbe una foglia di entrambe le stelle, quindi
il loro centro $B$ sarebbe lo stesso. Ma la curva
attraverso i due pentagoni e $B$ obbligherebbe i
loro lati verso $B$ a essere consecutivi a quello
fra loro, mentre $B$ è il contatto intermedio dei tre.
Per lo stesso argomento, in una terna con un
pentagono di questo tipo, la terza $H$ raggiunta
dalla terna è diversa da $B$. Gli altri due pentagoni
sono ordinari.

Usiamo la rete di raccordi $S$ del §2, che resta
piana e semplice per lo stesso argomento. Una terna
con tre pentagoni ordinari e un pentagono speciale
danno ciascuno il triangolo già descritto. Una terna
con un pentagono a tre contatti consecutivi dà invece
un quadrilatero. Se le $H$ estreme della successione
sono $L,R$ e la terza $H$ raggiunta dalla terna è $K$,
il quadrilatero è $B,L,K,R$. I vertici $L,R$ sono
foglie della stella di $B$. Poiché anche $K$ ha
distanza due da $B$ lungo il quadrilatero, $B$ è
l'unico punto contrassegnato. Le due posizioni
disponibili corrispondono ai raccordi $LK,KR$.
Su $B$ i due lati trasversali sono separati dal solo
settore del pentagono con tre contatti consecutivi.
Su $L$ il trasversale e il raccordo sono separati
dai lati verso questo pentagono e verso il pentagono
ordinario che tocca $L,K$. Su $K$ i due raccordi
fiancheggiano il raggio della terna. Su $R$ vale
lo stesso argomento di $L$. Il quadrilatero segue
perciò la rotazione facciale di $S$.

Per completezza, siano $q$ i pentagoni con tre
contatti consecutivi e $s$ gli speciali. Si ha
$2q+s=2e$ per i vertici dei lati $H$–$H$, mentre
$\sum_H|H|=2p+q+s+2e$ dà $p=6r-12-4e+q$.
Gli archi di $S$ sono $(p-q+s)/2+e=3r-6-q$.
Ciascuna sponda di un raccordo appartiene alla
terna o allo speciale del pentagono su quel lato.
Le due sponde di un trasversale corrispondono
ai due estremi del lato $H$–$H$. I cammini
facciali descritti esauriscono quindi la rotazione
di $S$ e sono $(p-s)/3+s=2r-4-q$.
Non ci sono punti isolati in $S$, perché una $H$
senza lati $H$–$H$ vede solo ordinari o speciali
nella posizione $H$ isolata, che danno raccordi.
Se ci sono $t$ componenti, il numero di cammini
facciali è $|E(S)|-r+2t$ per Eulero applicato
alle componenti. I due conteggi danno $t=1$.

Togliamo da $S$ tutti i punti contrassegnati.
La distanza fra essi assicura che ogni triangolo
o quadrilatero ne contenga al più uno. I cammini
sui bordi delle facce attorno a ogni punto tolto
collegano tutti i suoi vicini senza passare per
altri punti tolti. Resta quindi una rete connessa
e i suoi archi sono tutti raccordi.

Ogni raccordo rimasto unisce le due sponde nella
rete delle terne. Quando una sponda appartiene a
un pentagono speciale le diamo provvisoriamente
un nodo di grado uno. Togliendo questi nodi si
ritrovano la rete del §5 e le posizioni libere.

La rete così ottenuta è connessa. Per vederlo,
consideriamo i raccordi incidenti a un punto
rimasto $V$. La distanza fra i punti tolti
assicura che al più uno dei vecchi archi di $V$
vada a un punto tolto. Si possono prendere i
raccordi nell'ordine circolare evitando quella
posizione. Due raccordi consecutivi in
quest'ordine delimitano un settore di una
stessa faccia di $S$. Questa è un triangolo
senza punti tolti oppure un quadrilatero visto
dalla punta opposta al centro. I due raccordi sono
quindi collegati nella rete attraverso il nodo
della stessa terna.

Se ci sono speciali e c'è almeno una terna,
togliendo i nodi foglia degli speciali rimane
una rete connessa con una posizione libera.
Se non ci sono terne, basta alternare come
nel §5. Se mancano gli speciali, ciascun
trasversale è fiancheggiato da due quadrilateri.
Nella rotazione di ciascun centro, passando
da un trasversale al successivo attraverso
il quadrilatero, si vede che tutti gli archi
incidenti al centro sono trasversali. Tutti i
nodi della rete sono allora terne di grado
due o tre. La rete contiene un ciclo.

Il criterio del §5 è soddisfatto. Si possono
scegliere i centri dei singoli lati in tempo
lineare con il test del §3, fissando i centri
già determinati dalle stelle di due o più
lati. Se tutti i lati incidono alla stessa
faccia, il vincolo sulle distanze è automatico
e basta assegnare offset $a$ a quella faccia.

## 7. Vincolo che resta dopo questa costruzione

In un eventuale controesempio minimo i lati
$H$–$H$ devono comprendere due lati che
coinvolgono quattro facce distinte, oppure
i tre lati comuni fra tre facce $H$. Infatti
una famiglia non vuota di coppie a due a due
incidenti è una stella o un triangolo.
Più in generale, se i loro lati comuni formano
un matching, il problema in 2-CNF delle stelle
disgiunte deve essere insoddisfacibile. Per la
copertura generale rimangono i nuclei con
interazioni più strette fra le facce non
pentagonali. Il §5 isola un ostacolo verificabile
per le scelte di due offset. Le mappe in cui i
contatti $H$–$H$ formano un ciclo dispari
richiedono già più di due offset. In tutti
questi nuclei il §1 fornisce comunque un flusso
esplicito, con il luogo degli zeri determinato
prima dei colori.
[Estensione quando si fissano fino a quattro offset](primal_fixed_offsets_factor-v1.md)

## 8. Quando Eulero dà molti diamanti

Prima di escludere il diamante, siano $n$ il
numero dei vertici, $p$ quello dei pentagoni,
$r$ quello delle altre facce ed $e$ il numero
dei lati $H$–$H$. Sia $q$ il numero dei
pentagoni con al più un contatto $H$.
Ogni altro pentagono ne ha almeno due.
La somma delle lunghezze delle $H$ soddisfa

$$
p+6r-12 = \sum_H |H| \ \ge\ 2(p-q)+2e.
$$

Usando $p+r=n/2+2$ si ottiene
$q\ge n/4-(7/2)r+7+e$. Tutti questi $q$
pentagoni offrono un diamante perché hanno
almeno tre settori pentagonali consecutivi.
Per esempio, se $r\le n/20$, si trovano
almeno $3n/40$ centri candidati.

Si sceglie un disco per centro e poi si
percorrono i centri in ordine fissato.
Dopo ogni scelta si escludono gli altri
a distanza minore di una costante dal
disco. Ogni disco ha taglia fissa e il
grado del primale è tre, quindi si
escludono al più un numero costante di
centri per scelta. Il lotto è separato,
ha taglia $\Omega(n)$ nel regime sopra
e si trova in tempo lineare.

Si può chiudere ogni buco con un ciclo
sulle sei porte. Il ridotto perde sei
vertici per diamante. Ogni traversata
di un blocco rimosso lungo un cammino
si sostituisce con una traversata
della sua chiusura. Questo conserva
la connessione e aggira tutti gli
archi esterni che erano aggirabili
nella mappa iniziale. Gli archi di
chiusura appartengono ai loro cicli.
Il reinserimento a lotti usa il
certificato del diamante per tutte
le parole di parità. La chiusura
può cambiare le taglie delle facce
esterne, quindi il conteggio vale
per il lotto corrente. Resta da
garantire un lotto di dimensione
proporzionale al ridotto anche
quando la disuguaglianza su $r$
cessa di valere.
[Certificato completo del diamante](choosing_primal_reduction_restarts-v1.md#il-certificato-del-reinserimento) ·
[Risalita a lotti](primal_batched_kempe-v1.md)
