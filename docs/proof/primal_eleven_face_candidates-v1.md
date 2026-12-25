# Riduzioni attorno agli endecagoni della scarica nel primale

Riprendiamo la scarica $\sigma''$ per le mappe cubiche
sferiche. In un nucleo residuo ogni candidata di taglia
undici è isolata dalle altre facce grandi. In questa
nota si certificano tutte le sue corone con al più
quattro esagoni e si trovano due nuovi dischi attorno a
esagoni adiacenti che versano carica alla stessa grande.
Si ottiene anche una chiusura per un centro dispari
quando i pentagoni si succedono in tratti pari.
[Scarica e ipotesi sul nucleo](primal_hexagon_residual_profiles-v1.md#6-tutta-la-carica-positiva-si-può-attribuire-a-facce-grandi)

## 1. Due esagoni che versano allo stesso angolo

Scriviamo $A=HPPEEE$ e $B=HEPPEE$. In questa
sezione ogni esagono chiamato $A$ o $B$ ha
un pentagono all'estremo esterno del lato fra
i propri due pentagoni. È il caso $Y=P$
della scarica $\sigma''$. Tali esagoni versano
2 all'angolo $E,E,H$ in cui incidono.
Con una grande isolata, gli altri profili
non versano a quegli angoli.

Siano dati due di questi esagoni adiacenti lungo
una stessa grande $H$. Il lato comune ha un
estremo su $H$. Con $A,A$ si applica il disco a
undici porte preesistente. Se un $B$ si incontra
con l'altro esagono su un lato che termina in
$P$, l'altro esagono non può essere un $A$,
perché il lato di un $A$ verso l'unico esagono
lungo $H$ termina in $E$. Se è un $B$, compare
la corona a otto porte di profilo $HPEEP$.
Rimangono i casi $A,B$ e $B,B$ con un esagono
$X$ al secondo estremo del loro lato comune.
[Dischi precedenti](primal_hexagon_residual_profiles-v1.md#due-hppeee-accoppiati-lungo-la-grande) ·
[Corona $HPEEP$](primal_hexagon_residual_profiles-v1.md#4-la-carica-residua-si-concentra-sui-lati-fra-pentagoni)

Numeriamo i contorni centrali $(0,1,2,3,4,5)$ e
$(2,1,6,7,8,9)$. Leggiamo, nell'ordine, i settori
sui tratti

$$
(0,1,6),\ (6,7),\ (7,8),\ (8,9),\
(9,2,3),\ (3,4),\ (4,5),\ (5,0).
$$

Il primo settore è $H$, quello sul tratto $9,2,3$
è $X$. I pentagoni da aggiungere si trovano
al capo dei raggi da $8,5$ nel caso $A,B$ e
da $8,4$ nel caso $B,B$. Per la geometria
è comodo conservare inizialmente tutti i
settori piccoli.

| Coppia | Settori piccoli della corona | Raggi dei due pentagoni aggiunti |
|:---:|:---:|:---:|
| $A,B$ | 06556655 | $8,5$ |
| $B,B$ | 06556556 | $8,4$ |

### Geometria dei due pentagoni esterni

I settori piccoli attorno ai due esagoni formano
un disco. Due settori non consecutivi di uno
stesso centro non possono toccarsi, per il
taglio di tre attraverso quel centro. Due
settori esclusivi di centri diversi non possono
toccarsi, per la curva da quattro che attraversa
tre lati disgiunti, compreso quello comune ai
due centri. I soli vicini comuni sono le terze
facce ai due estremi del lato comune.
[Geometria della doppia corona](primal_double_hexagon-v1.md#1-geometria-della-doppia-corona)

Il pentagono al capo di un raggio incontra
solo i due settori che lo definiscono fra
quelli del proprio esagono. Se incontra un
settore esclusivo dell'altro esagono, si
ottiene una curva da cinque attraverso i
due esagoni, il settore esclusivo, il
pentagono esterno e il suo settore opposto
al lato comune. Quel settore esiste in
entrambi i profili. La curva attraversa
due lati opposti sul primo esagono e
almeno un lato tutto esterno al suo
contorno. Ciascuna sponda contiene un
cammino di due lati del primo esagono
e ha almeno cinque vertici, per parità.
Una sponda costituita da un pentagono
facciale condividerebbe due lati col
primo esagono. Si ha dunque un taglio
ciclico non banale di cinque.

Un contatto fra i due pentagoni aggiunti
può usare soltanto il lato mediano dei tre
lati esterni di ciascuno, perché un altro
lato imporrebbe anche un contatto con un
settore esclusivo. Tracciando quel contatto,
il complemento del blocco avrebbe due
dischi. Sul disco opposto ad $H$ rimarrebbe
una porta nel caso $B,B$ e tre porte nel
caso $A,B$. In quest'ultimo caso due delle
tre porte sono consecutive sul lato esterno
mediano del settore esagonale sopra $3,4$.
Per ripetere il conteggio si numerano $10+i$
gli estremi esterni dei raggi da $i$.
I vertici interni dei tratti esterni di
ciascun settore si numerano da 20, seguendo
l'ordine della tabella dei tratti. Si
numerano poi due nuovi vertici per
pentagono aggiunto, prima quello da 8.
Al contatto si identificano in ordine
inverso i due nuovi vertici del secondo
coi due nuovi vertici del primo.

| Coppia | Bordo del disco opposto a $H$ | Porte |
|:---:|:---|:---|
| $A,B$ | $13,25,26,14,27,30,23,19,24$ | $25,26,24$ |
| $B,B$ | $13,25,30,23,19,24$ | $24$ |

La regione da una porta darebbe un ponte.
Quella da tre porte richiede un solo vertice
esterno con tre gambe. Infatti le tre porte
non possono essere accoppiate tutte da
segmenti, e una componente di vertici
esterni ha almeno tre gambe. Un ciclo in
quella componente darebbe un taglio
ciclico di tre, perché il blocco contiene
i due cicli centrali. Il vertice con
tre gambe e le due porte consecutive
formerebbero un triangolo. In entrambi
i casi il contatto è escluso.

### I dischi di reinserimento

Si omettono ora i settori indicati con 0
nella tabella. I pentagoni aggiunti restano
attaccati lungo i due lati fra i loro
settori. Si chiude con un ciclo sulle porte.

| Coppia | Settori conservati | Porte | Vertici tolti | Nuove parole ai ranghi da zero in poi |
|:---:|:---:|---:|---:|:---|
| $A,B$ | 00556655 | 10 | 18 | $858,676,495,302,115,15$ |
| $B,B$ | 00556550 | 9 | 16 | $342,219,143,106,10$ |

I ranghi esauriscono le 2461 parole di
parità su dieci porte e le 820 su nove.
Si ripete l'enumerazione della nota
precedente sui contorni appena descritti.
In particolare in un nucleo residuo una
grande isolata riceve al più 2 in ogni
angolo $E,E,H$. Se riceve 2, uno solo
dei due esagoni è un $A$ o un $B$ con $Y=P$.
[Regola dei ranghi](primal_hexagon_residual_profiles-v1.md#3-chiusure-con-un-ciclo-per-tutti-e-sette-i-profili)

## 2. Cosa impone la carica a un endecagono

In una grande isolata, i pesi aggiornati
degli angoli sono almeno 20. Quelli di tipo
$EE$ valgono 22 oppure 24 per il §1.
Un esagono versante è un $A$ a un estremo
di un tratto di esagoni oppure un $B$ in
una posizione interna. I versanti
sono indipendenti lungo il tratto.

Con dieci esagoni e un pentagono, ci
sono nove angoli $EE$ e due angoli $PE$.
Già i nove angoli $EE$ aggiungono 18
alla base $20\cdot11$. Se tutti pesano
22, i versanti alternano e solo un
estremo del tratto versa. L'esagono
versante all'estremo è un $A$ con $Y=P$.
L'altro estremo non può essere un $A$.
Infatti i due $A$ ai fianchi dello
stesso singolo pentagono impongono che
quel pentagono abbia vicini in ordine
$H,A,P,P,A$. Gli ultimi due
pentagoni sono allora ciascuno il
pentagono all'estremo esterno del
lato della coppia dell'altro $A$.
Quindi verserebbero entrambi.

All'angolo $PE$ dell'estremo che
non versa, l'esagono incidente può
cedere al più 2. Il contributo
esterno da 6 richiederebbe un
pentagono oltre quello singolo.
Quello da 4 richiederebbe invece
un $HPPHPP$ dall'altro lato del
pentagono, dove c'è $A$. Il peso
di quell'angolo è almeno 24 e
la somma supera 240.

Se un angolo $EE$ pesa 24, la
somma è già almeno 240. Per
raggiungere esattamente 240
occorrono entrambi gli angoli
$PE$ di peso 20 e un solo
angolo $EE$ di peso 24. Ciò
richiede due $A$ versanti
ai due estremi. Nel tratto
di dieci esagoni la sequenza
alterna versante e non
versante, salvo una coppia
di non versanti consecutivi.
La coppia comincia nella
posizione 2, 4, 6 o 8,
contando da 1. A meno di
riflessione rimangono due
disposizioni di carica zero.

Un endecagono positivo ha
quindi al più nove esagoni
adiacenti. La configurazione
tutto $E$ era già esclusa
dalla regola sui due $B$
rivolti verso lo stesso
esagono.

## 3. Corone con al più quattro esagoni

Le corone con al più tre esagoni sono
certificate nella nota precedente.
Per quattro esagoni ci sono venti contorni
ciclici, a meno di rotazione e riflessione.
Cinque erano già certificati perché
comparivano per $\sigma'$. Gli altri
quindici ammettono la stessa chiusura
a ciclo della corona intera. In ogni
riga ci sono quindici porte, si tolgono
22 vertici e la somma è 597.871.
[Corone già certificate](primal_hexagon_residual_profiles-v1.md#taglie-dei-nuovi-centri-grandi)

| Vicini | Nuove parole ai ranghi da zero in poi |
|:---:|:---|
| 55555565666 | $64639,75974,88011,114589,139425,99917,15313,3$ |
| 55555566566 | $65049,70117,85040,108656,136895,109923,22131,60$ |
| 55555655666 | $63661,81008,88641,113661,138259,99597,13044$ |
| 55555656566 | $65432,64497,76213,106008,136925,118374,30376,46$ |
| 55555656656 | $65655,62805,77501,106910,140246,119223,25518,13$ |
| 55555665566 | $63965,78490,86373,108660,136737,104476,19170$ |
| 55556555666 | $64522,79245,89449,114437,138727,99104,12387$ |
| 55556556566 | $64905,70019,80904,111049,140678,113334,16982$ |
| 55556556656 | $64962,69884,79734,112252,142334,112466,16239$ |
| 55556565566 | $64801,72463,79307,112936,141661,109071,17632$ |
| 55556655566 | $64766,75900,87485,109578,136367,105423,18352$ |
| 55565556566 | $65919,65106,80051,107951,139921,117151,21772$ |
| 55565565566 | $64136,72588,79858,110407,144198,112135,14549$ |
| 55565566556 | $64186,72774,79065,109045,141062,113574,18163,2$ |
| 55565655566 | $65728,67473,80171,109913,139051,113020,22507,8$ |

## 4. Centro dispari con tratti pentagonali pari

Sia data una corona intera, con centro dispari,
settori pentagonali ed esagonali e almeno due
pentagoni. Supponiamo pari la lunghezza di
ogni tratto di pentagoni. Si accoppiano le
due gambe di ogni esagono e i pentagoni a
coppie nei propri tratti. Le coppie occupano
porte consecutive. La prova geometrica per
la chiusura a coppie vale con qualsiasi
parità del centro. Questo dà la riduzione
prima di scegliere i colori.
[Ammissibilità della chiusura a coppie](primal_hexagon_residual_profiles-v1.md#corone-pari-con-tratti-pentagonali-pari)

Nel reinserimento ordinario ogni coppia ha
colore $x$. Ogni settore di quella coppia
richiede sul suo lato centrale un colore
diverso da $x$, quindi ha una lista di due
colori. Se almeno due liste sono diverse
si colora il ciclo scegliendo un inizio in
cui la prima lista differisce dall'ultima.
Si parte dal colore assente nell'ultima.
Perciò basta trattare il caso in cui tutte
le gambe hanno lo stesso colore $x$.

Fissiamo $y\ne x$ e leggiamo i cammini
bicolori $x,y$ nell'esterno della corona.
Siano $M$ il loro accoppiamento delle
porte e $C$ l'accoppiamento delle coppie
della chiusura. Se $M\cup C$ ha almeno
due componenti, si scambiano tutti i
cammini di $M$ di una sola componente.
Ogni coppia conserva due colori uguali
e le liste adesso sono diverse.

Se $M\cup C$ è connesso, $M$ accoppia
soltanto le porte consecutive fra due
coppie successive. Infatti un cammino di
$M$ divide le altre porte in due intervalli.
Uno dei due è unione di coppie intere di
$C$, dato che gli estremi sono in posizioni
di parità opposta. Se quell'intervallo
fosse non vuoto, per non incrocio sarebbe
anche unione di coppie intere di $M$.
Ciò darebbe una componente separata.
Quindi ogni cammino di $M$ separa un
intervallo vuoto dalla parte delle coppie
intere e unisce due porte consecutive
che appartengono a coppie diverse.

Scegliamo uno di questi cammini incidente
a una coppia di pentagoni e lo scambiamo.
Indichiamo con $u_i$ il colore, ora $x$
o $y$, delle due porte lungo il confine
fra la coppia $i$ e la coppia successiva.
Nella coppia $i$ le due gambe hanno
quindi colori $u_{i-1},u_i$. Il colore
sul lato centrale di un esagono della
coppia deve evitare entrambi. Nei due
pentagoni si evitano rispettivamente
$u_{i-1}$ e $u_i$ sui due lati centrali.
Queste liste si ottengono tenendo
l'offset del bordo uguale a $u_{i-1}$
all'ingresso della coppia. Attraversata
la prima gamba l'offset diventa zero
e attraversata la seconda diventa $u_i$.
Il raggio prende sempre lo XOR di due
colori centrali adiacenti.

Se il cammino scambiato è fra due coppie
pentagonali, tutte le liste hanno due
colori e almeno due sono diverse.
Se è fra una coppia pentagonale e una
esagonale, il lato centrale esagonale
ha il solo colore $x\oplus y$. Il lato
pentagonale adiacente con lista che
evita $y$ può prendere $x$. Tutti
gli altri lati hanno la lista che
evita $x$. Li si colora alternando
a partire dal lato esagonale nell'altro
verso.

Si conclude con un solo giro di scambi
nel caso uniforme. La scelta dei
cammini segue un ordine fissato.
Il lavoro è lineare nella lunghezza
dei cammini letti, che in un giro
sono a due a due disgiunti.
