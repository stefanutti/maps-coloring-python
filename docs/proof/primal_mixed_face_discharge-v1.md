# Scarica nel primale per facce di taglie miste

Sia data una mappa cubica sferica connessa, senza cappi né
ponti. Si scelgono prima le facce di meno di cinque lati
e i tagli ciclici corti già trattati. Nel nucleo residuo,
una scarica con sei pesi limita le facce da esaminare.
Dopo le riduzioni di questa nota, rimangono sette profili
di esagono, i centri di taglia da sette a nove che
soddisfano una disuguaglianza sul contorno, e alcuni
decagoni isolati con almeno quattro vicini esagonali.
La scelta dei candidati usa soltanto le rotazioni. La
scarica e la geometria sono prove nel primale.

## 1. Le riduzioni che precedono il conteggio

Supponiamo che il nucleo abbia facce di taglia almeno
cinque, nessun taglio ciclico con meno di cinque archi
e nessun taglio ciclico non banale di cinque archi.
Chiamiamo $P,E,H$ le facce pentagonali, esagonali e di
taglia almeno sette. Due facce possono condividere al
più un lato. I contorni sono semplici.
[Pulizia e tagli](primal_coverage_and_kempe_cost-v1.md#1-i-tagli-ciclici-di-al-più-quattro-archi) ·
[Raccordo su cinque archi](primal_five_edge_cut-v1.md)

Teniamo come riduzioni le corone intere di un pentagono
o un esagono con soli vicini piccoli. Teniamo anche
le corone parziali di un pentagono o un esagono con
un solo vicino grande e almeno tre vicini pentagonali.
Infine, tre pentagoni consecutivi attorno a $P$ o $E$
danno il diamante o la sua variante con un esagono.
Nel seguito si lavora in assenza di tali mosse.
Ogni $P$ o $E$ tocca quindi almeno una $H$. Se ne
tocca una sola, ha al più due vicini pentagonali.
Nessun pentagono ha tre vicini pentagonali consecutivi.
[Corone e conteggio precedente](primal_isolated_wheels_and_minimal_core-v1.md#4-conteggio-nel-possibile-controesempio-minimo) ·
[Diamante e variante esagonale](choosing_primal_reduction_restarts-v1.md#3-due-blocchi-interamente-nel-primale)

## 2. Distribuzione ai tre angoli di un vertice

Diamo a un vertice la carica
$-1/2+\sum_{F}1/|F|$, dove la somma è sulle
tre facce incidenti. Sommando su tutti i vertici si
ottiene 2 per Eulero. La tabella distribuisce questa
carica ai tre angoli. Sia $g(f)=240/f$ per una
faccia grande di taglia $f$. Le quantità in tabella
sono tutte moltiplicate per 240.

| Facce al vertice | Per ogni $P$ | Per ogni $E$ | Per ciascuna $H$ di taglia $f$ |
|---|---:|---:|---:|
| $P,P,P$ | 8 | | |
| $P,P,E$ | $-2$ | 20 | |
| $P,P,H$ | $-2$ | | $g(f)-20$ |
| $P,E,E$ | 0 | 4 | |
| $P,E,H$ | $-2$ | $-4$ | $g(f)-26$ |
| $P,H,H$ | $-2$ | | $g(f)-35$ |
| $E,E,E$ | | 0 | |
| $E,E,H$ | | $-8$ | $g(f)-24$ |
| $E,H,H$ | | $-8$ | $g(f)-36$ |
| $H,H,H$ | | | $g(f)-40$ |

Su una faccia grande $F$ si sommano i pesi
$20,26,24,35,36,40$ per le coppie consecutive
di vicini del tipo $PP,PE,EE,PH,EH,HH$,
rispettivamente, includendo il passaggio dall'ultimo
al primo lato. Chiamiamo $\sigma(F)$ questa somma.
La carica di $F$, moltiplicata per 240, è
$240-\sigma(F)$ perché il termine $g(|F|)$
compare esattamente $|F|$ volte.

## 3. Carica finale delle facce piccole

**Pentagoni.** Un pentagono può avere al più un
vertice con tre pentagoni. Se ne ha uno e ha tre
vicini pentagonali, gli altri quattro vertici
ricevono tutti $-2$, che compensano gli 8.
Se ha soltanto i due vicini pentagonali della
terna, i due altri estremi dei rispettivi lati
ricevono $-2$. Nei due angoli rimanenti si
riceverebbero altri $-2$, salvo che entrambe
le altre facce dell'angolo siano esagoni.

Per ciascun angolo eccezionale trasferiamo
2 dal pentagono all'esagono che condivide il lato del
pentagono fra quell'angolo e l'altro estremo
del lato pentagono–pentagono. In tale estremo
si incontrano i due pentagoni e l'esagono.
Così ogni pentagono ha carica finale non
positiva. L'addebito a un esagono è al più
4 per suo angolo con due pentagoni, uno per
ciascuno dei due pentagoni.

**Esagoni.** Su un esagono $F$ scriviamo
$a$ per il numero dei vicini pentagonali,
$s$ per il numero delle coppie consecutive
$PP$ e $b$ per il numero degli angoli che
incidono su almeno una grande. Siano
$u,v,w,t$ i numeri di coppie $PE,PH,EH,HH$
attorno a $F$. Si ha
$u+v+2s=2a$ e $v+w+t=b$.
La tabella dà la carica

$$
4u-4v-8w-8t+20s=8(a-b)+12s .
$$

Aggiungendo gli addebiti dei pentagoni, la
carica è al più $8(a+2s-b)$.
Un esagono con almeno tre vicini grandi
ha $a+2s-b\le0$. Infatti, con tre vicini
grandi si ha $b\ge4$. Il solo caso da
controllare è $a=3,s=1$, che richiede
$b\ge5$. Se le tre grandi fossero
consecutive, lo sarebbero anche i tre
pentagoni, già esclusi. Con almeno
quattro vicini grandi si ha $a\le2$
e $b\ge5$, salvo che tutti i vicini
siano grandi, dove $a=s=0$.

I casi $a+2s>b$ con uno o due
vicini grandi si leggono dalla
tabella seguente. I profili sono
considerati a meno di rotazione e
riflessione. Con un solo $H$ si ha
$b=2$ e $a\le2$. Con due $H$ si
ha $b=3$ se sono consecutivi e
$b=4$ altrimenti.

| Vicini grandi | Profilo positivo | $a+2s-b$ |
|---:|:---:|---:|
| 1 | $HPPEEE$ | 2 |
| 1 | $HEPPEE$ | 2 |
| 2 | $HHPPEE$ | 1 |
| 2 | $HHEPPE$ | 1 |
| 2 | $HHPPEP$ | 2 |
| 2 | $HPHPPE$ | 1 |
| 2 | $HPPHPE$ | 1 |
| 2 | $HPPHPP$ | 4 |

Il profilo $HHPPEP$ ammette la
corona parziale certificata al §5.
Le altre sette righe sono i casi
residui sugli esagoni.

## 4. Le facce grandi che possono ricevere carica positiva

Sia $F$ di taglia $d$, con $h$ vicini
grandi e $z$ vicini esagonali. Siano
$m_{PE},m_{PH}$ i numeri di coppie dei
due tipi lungo il contorno e $j_H$
il numero di tratti di grandi, ovvero
metà delle transizioni fra grandi e
piccole. La somma dei sei pesi si
riscrive nella forma

$$
\sigma(F)=20(d+h)+4(z+m_{PE})+8j_H+m_{PH}.
$$

Per verificarla si contano i due
estremi di ogni lato esagonale e di
ogni lato grande. Questo dà
$2z=2m_{EE}+m_{PE}+m_{EH}$ e
$2h=2m_{HH}+m_{PH}+m_{EH}$. Inoltre
$m_{PH}+m_{EH}=2j_H$. Sostituendo
queste tre uguaglianze nei sei
addendi di $\sigma$ si ottiene
la formula.

Per la selezione in lotti teniamo
anche le facce di carica zero, cioè
$\sigma(F)\le240$. Se $h>0$, un
centro del genere ha $d+h\le11$.
Infatti almeno un tratto di grandi
dà $8j_H>0$, a meno che tutti i
vicini siano grandi. In quel caso
$\sigma=40d>240$.

**Centri da undici o più lati.**
Per $d\ge13$ si ha $\sigma\ge20d>240$.
Per $d=12$ la sola possibilità è
che tutti i vicini siano pentagonali.
Un endecagono con $\sigma\le240$ ha
$h=0$. Sia $j$ metà delle transizioni
$PE$ sul suo contorno. Si ha
$z+2j\le5$. Se $z>0$ allora $j\ge1$.
Quindi $z$ è al più tre e, se
$z=2$ o 3, gli esagoni sono in un
solo tratto. L'endecagono ha almeno
otto pentagoni consecutivi. I due
centri da undici e dodici si
trattano con la chiusura del §5.

**Decagoni.** Un decagono con
$\sigma\le240$ tocca al più una
grande. Se ne tocca una, i nove
lati rimanenti sono una striscia di
piccole. Sia $j$ il numero dei
tratti di esagoni nella striscia
e $\ell$ il numero degli estremi
esagonali della striscia. Allora
$m_{PE}=2j-\ell$ e $m_{PH}=2-\ell$.
Si ha $\sigma=230+4z+8j-5\ell$.
Il limite 240 permette $z=0$ oppure
$z=1$ con l'esagono a un estremo.
Ci sono quindi almeno otto
pentagoni consecutivi.

Se il decagono è isolato dalle
grandi, resta $z+2j\le10$, con
$j=m_{PE}/2$. Le corone del §5
trattano tutti i profili con al
più tre esagoni. Rimangono quindi
soltanto i decagoni isolati con
almeno quattro esagoni e
$z+2j\le10$.

**Centri da sette a nove.** Si
controlla direttamente il vincolo
$\sigma\le240$ leggendo i lati.
Per un centro che tocca almeno una
grande, il numero massimo di
quei contatti è rispettivamente
quattro, tre e due.

## 5. Corone con ciclo di chiusura

Si conserva il contorno del centro
e ciascuno dei settori indicati.
Nella lista dei vicini, 0 significa
che si lascia fuori quel settore,
qualunque sia la sua taglia. I
settori consecutivi si incontrano
su un raggio. Settori disgiunti
nell'ordine non si incontrano,
per il taglio primale di tre
attraversamenti. Si ottiene un
disco. Un arco nel complementare
fra due sue porte si registra
come segmento esterno con due
estremi, senza identificarli.

Si mette un nuovo vertice a ogni
porta e si chiude con un ciclo
seguendo l'ordine del bordo. Il
ciclo è connesso e sostituisce
ogni transito attraverso il disco.
Ogni vecchio arco era su un
ciclo. I suoi passaggi all'interno
del disco si possono deviare sul
nuovo ciclo. I segmenti esterni
fra due porte hanno attacchi
distinti e non generano cappi.
Ogni arco del ciclo nuovo è già
su un ciclo. Si mantiene così
la classe di mappe cubiche
sferiche connesse e senza ponti.
Con $q$ settori conservati si
tolgono $2q$ vertici netti,
per la formula di Eulero nel
disco. Il conto vale anche
per dischi disgiunti.

Per il controllo finito si
enumerano le colorazioni proprie
degli archi interni e si legge
il colore mancante a ogni
porta. Queste parole hanno
rango zero. Per i ranghi
successivi si legge la solita
condizione sui cammini. Per
una coppia di colori, si
generano gli accoppiamenti
non incrociati accoppiando
la prima porta con ciascuna
porta di indice dispari e
ricorrendo sui due intervalli.
Per ogni accoppiamento si
provano i sottoinsiemi dei
cammini da scambiare. Una
parola entra al nuovo rango
se una coppia di colori
permette un miglioramento
per ogni accoppiamento.
In risalita si sceglie la
prima coppia certificata e,
letti i cammini effettivi,
il primo sottoinsieme che
abbassa il rango.

| Centro | Settori conservati | Porte | Nuove parole ai ranghi da zero in poi |
|---:|:---:|---:|---|
| 6 | $005565$ | 8 | $98,46,39,48,40,3$ |
| 10 | $0005555555$ | 11 | $1467,1293,963,824,1220,1054,416,144$ |
| 11 | $00055555555$ | 12 | $3666,3298,2714,2550,3314,3181,2126,864,430,1$ |
| 12 | $000555555555$ | 13 | $9114,9249,8772,7677,9397,10735,7724,3230,532$ |

I conteggi esauriscono le parole
con la parità del numero di
gambe, a meno di rinominare i
colori. Per 8, 11, 12 e 13
porte i totali sono rispettivamente
$274,7381,22144,66430$.
Per un decagono isolato con
al più due esagoni si può
usare la corona intera.
[Certificato precedente per al più due esagoni](primal_six_large_faces-v1.md#4-certificato-dei-ranghi)

Per tre esagoni su un decagono
isolato ci sono otto profili
ciclici, a meno di riflessione.
La corrispondenza seguente dà
un disco per ciascuno. Si può
ruotare o riflettere il
profilo prima di applicare
la colonna dei settori.

| Vicini del decagono | Settori conservati | Porte | Nuove parole ai ranghi da zero in poi |
|:---:|:---:|---:|---|
| $5555555666$ | $0005555555$ | 11 | $1467,1293,963,824,1220,1054,416,144$ |
| $5555556566$ | $0055555565$ | 12 | $3802,3014,2769,3191,3500,3492,2049,327$ |
| $5555565566$ | $0055555655$ | 12 | $3818,3117,2720,3043,3706,3176,2091,420,53$ |
| $5555565656$ | $5555565656$ | 13 | $12419,11399,14310,18604,9300,398$ |
| $5555655566$ | $0055556555$ | 12 | $3804,3334,2979,3061,3514,3291,1778,381,2$ |
| $5555655656$ | $0005555655$ | 12 | $3130,2261,1438,1232,1334,1817,2295,2467,2579,1892,931,698,70$ |
| $5556555656$ | $0005556555$ | 12 | $3132,2172,1512,942,1035,1230,1683,2107,2717,2611,2235,757,11$ |
| $5556556556$ | $5556556556$ | 13 | $12213,12539,14660,18437,8385,196$ |

## 6. Densità e parte della copertura che resta

Sotto le ipotesi del §1, la
carica totale fornisce

$$
480\ \le\
\sum_{H}(240-\sigma(H))+
8\sum_E(a(E)+2s(E)-b(E)).
$$

Sia $A$ il numero delle grandi
con $\sigma\le240$, e $B$ quello
degli esagoni con $a+2s>b$.
Una grande contribuisce al più
100, perché ha almeno sette
lati e ogni peso è almeno 20.
Una grande fuori da $A$
contribuisce al più $-1$.
La tabella degli esagoni dà
un contributo al più 32
per esagono in $B$. Con $r$
facce grandi risulta

$$
101 A+32 B\ \ge\ r+480.
$$

In assenza delle corone del
§1, $p$ pentagoni e $z$
esagoni soddisfano entrambi
$p,z\le6r-12$. Infatti ogni
piccola ha un contatto grande
e la somma dei lati grandi
è $6r+p-12$. Siano $D$ il
numero dei contatti pentagono–grande
oltre al primo per ogni pentagono,
$Z$ il numero dei lati esagono–grande
ed $e$ il numero dei lati fra
grandi. Contando i lati delle
grandi si ottiene
$D+Z=6r-12-2e$. In particolare
$z\le Z\le6r-12$. La somma dei
deficit non negativi
$z(P)+2h(P)-4$ su $P$ e
$2h(E)-a(E)$ su $E$ è
$2(D+Z-p)$. Nel conto si
cancellano i lati pentagono–esagono.
Qui $h(F)$ è il numero dei vicini
grandi e $z(P)$ quello dei vicini
esagonali. Segue anche $p\le6r-12$.
[Conteggio dei deficit](primal_six_large_faces-v1.md#1-deficit-agli-estremi-dei-lati-tra-facce-grandi)

Poiché $n=2(p+z+r)-4$, si
ha $r\ge(n+52)/26$. I centri
che restano da esaminare hanno
quindi densità lineare e
contorni di taglia limitata.
Se mancano anche le corone
del §5, sono esattamente i
tipi residui descritti ai
§§3–4. Certificarli tutti,
oppure dimostrare per questi
tipi una seconda scarica
che selezioni sempre un
blocco già certificato,
chiuderebbe il lemma di
copertura. Il conteggio
garantisce il numero di
candidati, e il tempo
lineare richiede inoltre
un ammortamento della
risalita sui lotti e sui
tagli.

## 7. Controlli

I conteggi di rango del §5 sono
stati riprodotti con un secondo
calcolo del rango zero. Si è
colorato prima il ciclo centrale,
si sono assegnati i raggi per
XOR e si è formato il contorno
leggendo i colori mancanti
alle porte. Si sono anche
controllate per enumerazione
le otto righe degli esagoni
e le rotazioni dei decagoni
con tre esagoni.

Nelle prime dodici mappe del
file degli oracoli si sono
riconosciuti 678 dischi
con esagono centrale e
16 con decagono centrale,
secondo le famiglie del §5.
La faccia 12 della prima
mappa, contando da zero,
ha dato una riduzione da
16.064 a 16.056 vertici.
Per provare la risalita
si è inizializzato l'esterno
con l'oracolo e si è
ottenuta una colorazione
della chiusura di rango 2.
Si è passati al rango zero
e si sono controllate le
incidenze di tutti i
16.064 vertici.
