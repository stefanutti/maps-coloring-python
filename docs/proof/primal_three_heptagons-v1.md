# Il bordo delle regioni con tre eptagoni

Si lavora in una mappa cubica sferica connessa, con facce di
taglia almeno cinque e senza tagli ciclici di meno di cinque
archi. Su un lato comune a due eptagoni, supponiamo che a un
estremo ci sia un pentagono e che questo apra un tratto di
tre pentagoni consecutivi lungo ciascuno dei due eptagoni.
Questo dà una riduzione, un diamante oppure un taglio ciclico
non banale di cinque archi. Il certificato del disco toglie
20 vertici netti e richiede al più due giri di Kempe.
All'altro estremo del lato può esserci il terzo eptagono.
Con più lati di questo tipo attorno a un vertice si ottengono
anche quattro configurazioni certificabili in lotti.

## 1. Quanti lati escono dalle regioni di facce grandi

Sia $S$ l'insieme dei $\tau$ vertici con tutte e tre le
facce di taglia almeno sette. Il sottografo indotto da $S$
ha girth almeno sette. Infatti, ogni 5-ciclo è facciale.
Se avesse vertici da entrambe le parti, una delle due
regioni aperte avrebbe
al più due archi uscenti. Una sponda aciclica non vuota
in un cubico ha almeno tre archi di taglio, quindi si
avrebbe un taglio ciclico vietato. Le corde sono escluse
dalla girth della mappa. Un 5-ciclo facciale ha sui suoi
vertici un angolo pentagonale, quindi non sta in $S$.

Anche un eventuale 6-ciclo è privo di corde. Se avesse
vertici da entrambe le parti, avrebbe tre gambe per parte.
Ciascuna delle due sponde aperte sarebbe un albero di un
solo vertice, per il conto delle gambe e l'assenza di
tagli ciclici di tre archi. Due dei tre attacchi di un
vertice sul 6-ciclo distano al più due lungo il contorno.
Si otterrebbe un triangolo o un quadrilatero. Pertanto un
6-ciclo sarebbe facciale e i suoi vertici non starebbero
in $S$.

In un grafo planare di girth almeno sette, al più
$7|S|/5$ archi hanno entrambi gli estremi in $S$. Per
vederlo si tolgono prima i vertici di grado zero o uno.
Nel resto ogni contorno facciale ha lunghezza almeno
sette, e si applica Eulero a ogni componente. Ciascun
vertice tolto ha fatto perdere al più un arco. Ne segue

$$
|\delta(S)|=3\tau-2|E(G[S])|\ \ge\ \tau/5 .
$$

Le due facce di un arco di $\delta(S)$ sono grandi.
All'estremo esterno a $S$ la terza faccia è un pentagono
o un esagono. Nel caso di sole facce pentagonali ed
eptagonali, $S$ è esattamente l'insieme dei vertici con
tre eptagoni e la terza faccia è un pentagono. Se ci
sono $r$ eptagoni e $\tau>r/126$, si hanno quindi più di
$r/630=(n-20)/2520$ lati di questo tipo. Se $\tau\le r/126$,
il conteggio precedente offre già almeno $r/12$
candidati in assenza delle altre mosse.
[Conteggio per pochi vertici con tre eptagoni](primal_adjacent_heptagons-v1.md#5-estensione-del-conteggio)

## 2. Due tratti di tre pentagoni allo stesso estremo

Siano $A,B$ due eptagoni con lato comune $xy$. In $y$ la
terza faccia è un pentagono $P$. Lungo $A$, a partire da
$xy$ verso $P$, seguono due pentagoni $U_1,U_2$. Lungo $B$
seguono analogamente $V_1,V_2$. Le sette facce hanno i
contorni seguenti. In questa numerazione $x=0$ e $y=1$.

| Faccia | Contorno |
|---|---|
| $A$ | $(0,1,2,3,4,5,6)$ |
| $B$ | $(1,0,7,8,9,10,11)$ |
| $P$ | $(2,1,11,12,13)$ |
| $U_1$ | $(3,2,13,14,15)$ |
| $U_2$ | $(4,3,15,16,17)$ |
| $V_1$ | $(12,11,10,18,19)$ |
| $V_2$ | $(18,10,9,20,21)$ |

Si usa il fatto che le sole due facce vicine sia ad $A$
sia a $B$ sono le terze facce in $x,y$. Due settori di
una faccia sono disgiunti quando i loro lati non sono
consecutivi. Due facce disgiunte hanno al più due vicini
comuni. Queste proprietà seguono dalle curve primali da
tre e quattro attraversamenti e dal conto delle gambe
di una foresta.
[Geometria dei contorni](primal_adjacent_heptagons-v1.md#1-il-disco-oppure-un-taglio)

In particolare $U_i$ non tocca $B$ e $V_j$ non tocca $A$.
Un contatto $U_iV_j$ darebbe la curva attraverso
$U_i,A,B,V_j$. I tre lati tagliati $AU_i,AB,BV_j$ hanno
estremi distinti, quindi ogni sponda contiene almeno tre
vertici. Il taglio da quattro sarebbe ciclico. In assenza
di questi contatti, ciascuno dei cinque pentagoni si
attacca lungo due lati alla volta, dando il disco in
tabella.

Un arco in più fra due porte dello stesso settore
sarebbe una corda di un pentagono o di un eptagono,
esclusa dalla girth. Per due settori adiacenti, almeno
una terza faccia a un estremo del lato comune è nel
disco. Per settori disgiunti con un vicino comune nel
disco, un arco fra due porte richiederebbe due ulteriori
vicini comuni esterni. Rimane il caso di $U_i,V_j$
senza un vicino comune nel disco, cioè $i+j\ge3$.
Un vicino comune esterno $R$ dà la curva attraverso
$U_i,A,B,V_j,R$.

La sponda di $y$ contiene i due cammini sui contorni
di $A,B$ lunghi $i,j$, uniti in $y$. La sponda di $x$
contiene i cammini complementari lunghi $5-i,5-j$.
Entrambe le sponde sono connesse, per parità sui
contorni attraversati, e contengono cicli. La sponda
di $x$ ha almeno sette vertici. Se quella di $y$
ne avesse cinque, sarebbe un pentagono facciale,
perché la girth è cinque e il taglio ha cinque archi.
Con $i+j\ge3$ condividerebbe almeno due lati con uno
degli eptagoni. Si ha dunque un taglio ciclico non
banale di cinque archi, oppure il disco è indotto.
[Raccordo sul taglio di cinque archi](primal_five_edge_cut-v1.md)

## 3. Chiusura del disco a dieci porte

Il bordo orientato ha ordine
$(17,16,15,14,13,12,19,18,21,20,9,8,7,0,6,5,4)$.
Le porte si numerano $0,\ldots,9$ sui vertici
$(17,16,14,19,21,20,8,7,6,5)$. Le distanze consecutive
sono $(1,2,3,2,1,2,1,2,1,2)$.

Si chiudono con archi le coppie $01,45,89$. Due nuovi
vertici uniti fra loro raccolgono le coppie $27$ e $36$.
La chiusura è planare. I tre raccordi fra porte
consecutive hanno distanza uno, quindi i loro estremi
esterni non coincidono per la girth.

**Connessione dell'esterno.** Se l'esterno è disconnesso,
una delle sue componenti occupa un intervallo contiguo
di al più cinque porte, perché le componenti sono
disgiunte e la loro partizione non è incrociata.
Una componente aciclica ha al più tre vertici, per il
conto delle gambe. Ha un vertice con due gambe
consecutive nell'intero bordo. Infatti le due foglie di
un albero con due o tre vertici portano coppie consecutive
fra le porte della componente, e al più una usa gli
estremi dell'intervallo. Un solo vertice porta tre gambe.

Due gambe consecutive da uno stesso vertice danno un
ciclo troppo corto, salvo alla distanza tre fra le porte
2 e 3. In quel caso si ottiene un 5-ciclo facciale che
tocca $U_1,P,V_1$ su tre lati consecutivi. È un diamante.
Una componente ciclica con al più cinque porte dà invece
un taglio ciclico non banale di cinque oppure un
pentagono esterno con cinque gambe. Le gambe di questo
pentagono arrivano nell'ordine alle cinque porte
consecutive. Fra le quattro distanze intermedie almeno
una è uno, quindi con le due gambe e il lato del
pentagono si formerebbe un quadrilatero. Si può
proseguire con l'esterno connesso se non è comparsa
una delle alternative.

**Ponti dell'esterno.** Una sponda di un ponte con
al più quattro porte ha un'uscita in più per il ponte.
Se è un albero, una foglia dalla parte opposta al ponte
porta due gambe consecutive sul bordo, come pure il
vertice dell'albero di taglia uno. Si trova un ciclo
troppo corto o il diamante appena descritto. Se la
sponda contiene un ciclo, si ha un taglio ciclico non
banale di cinque o un pentagono. Nel pentagono i quattro
vertici con gamba occupano quattro posizioni consecutive
e le loro porte sul disco sono consecutive. Si vede
l'ordine tracciando nell'anello anche un percorso dal
ponte a una porta dell'altra sponda.

L'unico gruppo di quattro porte senza una distanza
uno fra le tre distanze intermedie è $1,2,3,4$.
Il ponte che separa questo gruppo è aggirato dai
raccordi verso le porte 0 e 5. Ogni ripartizione
$5+5$ è aggirata, perché le componenti della chiusura
hanno ciascuna un numero pari di porte. Gli archi
nuovi stanno su cicli grazie alla connessione
dell'esterno. Il ridotto è cubico, sferico, senza
cappi né ponti e perde $22-2=20$ vertici.
[Riduzione del diamante](primal_pentagon_triples-v1.md#4-reinserimento-del-diamante-verificabile-a-mano)

## 4. Reinserimento in al più due giri

I colori $1,2,3$ sono gli elementi non nulli di
$\mathbb F_2^2$. Un codice di sette cifre $abcdstq$
assegna $a,b,c,d$ agli archi del cammino interno
$3,2,1,11,10$, $s$ a $3-4$ e $t$ a $10-9$.
Si richiedono $a\ne b$, $b\ne c$, $c\ne d$, $a\ne s$
e $d\ne t$. I raggi verso i vertici $15,13,0,12,18$
hanno rispettivamente colori $a\oplus s$, $a\oplus b$,
$b\oplus c$, $c\oplus d$, $d\oplus t$. Il codice
inizia con $q$ sull'arco $4-17$. Si percorre il bordo
del §3 usando lo XOR del colore in ingresso con
quello del raggio o della gamba. Tutti i colori
ottenuti devono essere non nulli e l'ultimo deve
valere ancora $q$.

Nel ridotto si assegna nome 3 all'arco che unisce
i due nuovi vertici e nomi 1 e 2 alle porte 2 e 7.
Le 54 parole iniziali hanno forma
$(a,a,1,e,b,b,3\oplus e,2,c,c)$, con $a,b,c$
arbitrari ed $e$ uguale a 1 o 2. Nella prima
tabella un codice di sette cifre si applica alla
parola così scritta. Una parola di dieci cifre è
il rappresentante normalizzato da cercare nella
seconda tabella. Si rinominano i colori in ordine
di prima occorrenza e si prende il minimo con la
parola ottenuta applicando prima la riflessione
$i\mapsto 5-i\bmod 10$ alle porte. La riflessione
scambia $A,B$ e le due catene di pentagoni, fissando
$0,1$ fra i vertici.

| $a,b$ | $e=1,c=1$ | $e=1,c=2$ | $e=1,c=3$ | $e=2,c=1$ | $e=2,c=2$ | $e=2,c=3$ |
|---|---|---|---|---|---|---|
| 1,1 | **1111111122** | **1111112222** | **1111112233** | **1112111211** | **1112111222** | **1112111233** |
| 1,2 | **1111222211** | `2131322` | `2131322` | **1112221211** | **1112221112** | **1112221233** |
| 1,3 | **1111223311** | `2131322` | `2131322` | **1112331211** | **1112331222** | **1112331233** |
| 2,1 | `1212331` | `1312231` | `1212331` | `1213311` | `1313211` | `1213311` |
| 2,2 | `1213321` | `1313221` | `1213321` | `1213311` | `1313211` | `1213311` |
| 2,3 | `1212331` | `1312231` | `1212331` | **1121332122** | **1121332111** | **1121332133** |
| 3,1 | `1212331` | `1312231` | `1212331` | `1213311` | `1313211` | `1213311` |
| 3,2 | `1213321` | `1313221` | `1213321` | `1213311` | `1313211` | `1213311` |
| 3,3 | `1212331` | `1312231` | `1212331` | **1123112322** | **1123112223** | **1123111123** |

In ogni riga di rango positivo si leggono i cammini
esterni della coppia indicata. Una voce $J$ è
utilizzabile se ogni cammino ha entrambe le porte
in $J$ oppure entrambe fuori. Si scambiano insieme
i cammini inclusi, poi si normalizza. Un eventuale
codice nella voce estende direttamente il risultato.
Negli altri casi si passa a una riga di rango minore.

| Rango | Parola | Coppia | Porte da scambiare e codice eventuale | Minimi per primo compagno |
|---:|:---:|:---:|:---|:---:|
| 1 | `1111111122` | 13 | `0123 2131322`, `012367 2121332`, `012567 2313312`, `014567 2123312` | 1111 |
| 1 | `1111112222` | 12 | `01 2131322`, `01236789 2131322`, `01256789 2313312`, `01456789 2132312`, `03456789 2313312` | 11111 |
| 1 | `1111112233` | 13 | `01 2131322`, `014589 2132312`, `0189 2121332`, `034589 2313312` | 1111 |
| 1 | `1111222211` | 13 | `01 2312132`, `0189 2312132`, `0389 3121123` | 111 |
| 1 | `1111223311` | 13 | `01 2121332`, `016789 2312132`, `0189 2321132`, `036789 3121123` | 1111 |
| 1 | `1112111211` | 13 | `01 3121133`, `015689 2312112`, `0189 3121133`, `045689 3212113` | 1111 |
| 1 | `1112111222` | 12 | `01 2323122`, `01234569 3232213`, `01234589 3212233`, `01234789 2131322`, `012789 2131322`, `0167 3121133` | 21111 |
| 1 | `1112111233` | 13 | `01 3121133`, `015689 2312112`, `0189 3121133`, `045689 3212113` | 1111 |
| 1 | `1112221112` | 12 | `012349 2313312`, `01235689 3212233`, `01236789 3232213`, `01256789 2323322`, `02356789 1231322` | 11111 |
| 1 | `1112221211` | 13 | `01 3212233`, `0189 3212233`, `0689 2131332` | 111 |
| 1 | `1112221233` | 13 | `01 3212233`, `0189 3212233`, `0689 2131332` | 111 |
| 1 | `1112331211` | 12 | `0136 2121332`, `013678 2121332`, `013689 2321132`, `016789 3121133`, `036789 3131133` | 1111 |
| 1 | `1112331222` | 12 | `012369 3232213`, `012389 3212233`, `012789 2121332`, `0167 3121133` | 1111 |
| 1 | `1112331233` | 12 | `0123 3212233`, `0127 2121332`, `0167 3121133` | 111 |
| 1 | `1121332111` | 12 | `012369 3131123`, `012389 3121133`, `012789 2321132`, `0167 3212233` | 1111 |
| 1 | `1121332122` | 12 | `012789 2121332`, `0129 2121332`, `016789 3212233`, `036789 3131123` | 1111 |
| 1 | `1121332133` | 12 | `0123 3121133`, `0127 2121332`, `0167 3212233` | 111 |
| 1 | `1123112223` | 13 | `01 3131123`, `0159 3131123`, `0459 2313312` | 111 |
| 1 | `1123112322` | 12 | `012689 3121133`, `0129 3131123`, `015689 2313312`, `045689 3131123` | 1111 |
| 2 | `1123111123` | 13 | `01 3121133`, `0134 3121133`, `013679`, `015679 3232113`, `09 3121123` | 1111 |

L'ultima colonna permette di verificare la copertura
per tutte le possibilità planari. Si tengono solo le
porte dei due colori. Si può accoppiare la prima
con ciascuna successiva di indice dispari, partendo
da indice zero. Per una coppia si cancellano le voci
$J$ che ne contengono un solo estremo. Poi si ricorre
sull'intervallo interno alla coppia e su quello
successivo, intersecando gli insiemi delle voci
sopravvissute. I numeri della colonna sono, per
ciascun primo compagno in ordine, i minimi di
queste cardinalità. Sono tutti positivi. Si sceglie
sempre la prima voce utilizzabile. Bastano quindi
al più due giri e una scansione lineare per giro.

## 5. Tre eptagoni e due o tre pentagoni alle uscite

Il vertice centrale è $15$. I tre eptagoni hanno
contorni $(0,1,2,3,4,5,15)$, $(5,6,7,8,9,10,15)$
e $(10,11,12,13,14,0,15)$. Il bordo iniziale ha
vertici da 0 a 14 in quest'ordine. Per ciascuno
dei tre raggi, alle posizioni $0,5,10$, si descrive
quali pentagoni conservare. Una voce $-$ omette
la terza faccia all'estremo del raggio. Una voce
$(a,b)$ conserva il pentagono su quell'estremo,
poi $a$ pentagoni ulteriori lungo l'eptagono
verso indici decrescenti e $b$ verso indici
crescenti. Si può ruotare o riflettere la
disposizione. Nei quattro casi della tabella,
le due catene lungo uno stesso eptagono
occupano porzioni separate del suo bordo.

**Geometria.** Il disco dei tre eptagoni si ottiene
unendoli lungo i tre raggi. Un pentagono con
due eptagoni in comune è necessariamente la
terza faccia al loro estremo esterno. Ogni
altro pentagono conservato ha un solo eptagono
conservato come vicino. I pentagoni con uno
stesso eptagono in comune si incontrano
esattamente quando sono settori consecutivi.
Per pentagoni $P,Q$ con insiemi disgiunti di
eptagoni vicini, scegliamo un vicino $A$ di
$P$ e uno $B$ di $Q$. I lati $AP,AB,BQ$
sono a due a due disgiunti. Un contatto
$PQ$ darebbe un taglio ciclico di quattro,
perché su ciascuna sponda ci sarebbero
almeno tre vertici. Questo esclude altre
identificazioni. Ogni pentagono si attacca
lungo un cammino di due lati. Per costruire
il suo contorno al posto del cammino
$(u,v,w)$ del bordo si percorre
$(u,a,b,w)$ con due nuovi vertici e si
sposta $v$ all'interno. Il numero di porte
resta dodici.

Per escludere un arco aggiuntivo, si
considerano le due facce conservate alle
porte. Se sono adiacenti, hanno almeno
un vicino comune nel disco, come si vede
sul lato condiviso. Se sono disgiunte e
hanno un vicino comune nel disco, due
ulteriori vicini esterni non sono possibili.
Rimangono due pentagoni senza alcun vicino
comune nel disco. Con un loro vicino esterno
$R$ si usa la curva attraverso $P,A,B,Q,R$,
con $A,B$ gli eptagoni scelti sopra.

Su ciascuna sponda la curva lascia un
cammino di $A$ e uno di $B$, uniti a un
estremo di $AB$. Ogni cammino è lungo
almeno un lato. Alla sponda del vertice 15
potrebbero avere entrambi lunghezza uno
soltanto se $P,Q$ fossero i pentagoni dei
due altri raggi, entrambi vicini del terzo
eptagono. Alla sponda opposta ciò accadrebbe
soltanto se $P,Q$ fossero i due pentagoni
subito dopo quello sul raggio $AB$, che
sarebbe un loro vicino comune nel disco.
In entrambi i casi si ha una contraddizione.
Le sponde contengono dunque almeno quattro
vertici ciascuna. Sono connesse e di taglia
dispari. Una sponda di cinque sarebbe un
pentagono facciale che condivide due lati
con $A$ o $B$. Quindi si trova un taglio
ciclico non banale di cinque oppure il
disco indotto.

**Certificato a parità piena.** Si rimpiazza il
disco con un ciclo di dodici vertici, uno per
porta. I contorni danno una chiusura planare.
Per ogni arco esterno rimasto, un cammino
alternativo nel grafo originale si può
deviare sul ciclo nuovo nei tratti interni
al disco. Quindi non si creano ponti, anche
per più dischi separati. Per la legge di
parità, ogni colore compare un numero pari
di volte sulle gambe del ciclo.

Si rinominano i colori in ordine di prima
apparizione. Le 22.144 parole di parità
si contano partendo dalle $(3^{12}+3)/4$
parole con colori nominati. L'orbita
monocroma ha tre elementi e le altre
hanno sei. Per il rango zero si colorano
gli archi interni e i raggi in modo
proprio e si usa lo XOR sul bordo. Poi si
aggiungono le parole per le quali esiste
una coppia di colori tale che, per ogni
accoppiamento non incrociato, uno scambio
di un sottoinsieme dei cammini raggiunge
una parola già ammessa. Si usa la stessa
ricorrenza a intervalli del §4. I numeri
seguenti sono le nuove parole a ciascun
rango, a partire da zero.

| Settori all'estremo dei tre raggi | Vertici tolti al netto | Conteggi in ordine di rango |
|---|---:|---|
| $-,(1,0),(0,2)$ | 14 | $3127,2532,1313,1337,1612,2019,2499,2466,2306,1807,1026,100$ |
| $-,(1,0),(1,1)$ | 14 | $3141,2427,1322,1078,996,1167,1313,1473,1629,1920,2398,2067,1064,149$ |
| $(0,0),(0,1),(0,1)$ | 14 | $3225,2111,1576,1453,1570,1949,2151,2426,2391,1866,1173,253$ |
| $-,(0,2),(0,2)$ | 16 | $3736,3120,2531,2243,2260,2531,2699,2089,917,18$ |

La stessa verifica esaustiva sul disco a dieci
porte del §2 dà i conteggi
$584,476,288,368,360,286,99$. La sua chiusura
a ciclo toglie dodici vertici netti.

## 6. Quando il conteggio forza il nuovo disco

Torniamo alle mappe con sole facce pentagonali
ed eptagonali, senza diamanti e senza quattro
pentagoni consecutivi attorno a un eptagono.
Con $P$ un vicino pentagonale e $H$ un
vicino eptagonale, attorno a un pentagono
restano le cinque parole seguenti, a meno
di rotazione e riflessione.

| Numero di pentagoni | Parola | Coppie consecutive $HH$ | Contrassegni | $H$ fra due $P$ |
|---|---|---:|---:|---:|
| $a$ | `HHPHP` | 1 | 2 | 1 |
| $b$ | `HHHPP` | 2 | 2 | 0 |
| $c$ | `HPHPP` | 0 | 0 | 2 |
| $d$ | `HHHHP` | 3 | 2 | 0 |
| $e$ | `HHHHH` | 5 | 0 | 0 |

Una coppia $HH$ sul pentagono dà
l'estremo pentagonale di un lato fra eptagoni.
Un contrassegno conta un lato della coppia
dopo il quale si incontra un altro pentagono
sul suo eptagono. Nel contorno del pentagono
è un $P$ che precede o segue la coppia $HH$.
Un $H$ fra due $P$ significa invece che
il pentagono centrale è in mezzo a tre
settori pentagonali consecutivi su $H$.

Se $u_2,u_3$ contano i tratti di due
e tre pentagoni su tutti gli eptagoni,
segue $u_3=a+2c$. Ciascun tratto di
lunghezza due o tre produce due
contrassegni, uno a ogni estremo.
Quindi $u_2+u_3=a+b+d$ e $u_2=b+d-2c$.
Ogni pentagono del tipo $a$ ha due
contrassegni allo stesso estremo di un
lato fra eptagoni. Se entrambi vengono
da tratti di lunghezza tre, si ha il
disco del §2 o il taglio corrispondente.
Altrimenti almeno uno viene da un
tratto di lunghezza due. Ciascuno di
questi tratti può contare al più due
pentagoni del tipo $a$. Il numero $L$
di candidati del §2 soddisfa quindi

$$
L\ \ge\ a-2(b+d-2c).
$$

Scriviamo $p=a+b+c+d+e$ e $r$ per i
numeri di pentagoni ed eptagoni.
Le incidenze fra $P$ e $H$ sono
$3a+3b+2c+4d+5e$. Sottraendole da $7r$
si conta due volte ogni lato fra eptagoni.
Ogni estremo di quel lato è o un vertice
con tre eptagoni, contato tre volte,
o un vertice con una coppia $HH$ su
un pentagono, contato una volta.
Usando $p-r=12$ si ottiene

$$
3\tau=3a+2b+5c-3e-84,\qquad
6L\ \ge\ 3(\tau+p)+84-17b-15d+16c.
$$

Per esempio, se $b+d\le p/8$ ci sono
almeno $7p/48$ candidati, anche con molti
vertici con tre eptagoni. Viceversa,
in assenza del disco e dei tagli del §2
si ha $17b+15d\ge 3(\tau+p)+84+16c$.
I pentagoni con i vicini nell'ordine
`HHHPP` o `HHHHP` hanno dunque densità
positiva nel nucleo residuo.

## 7. Selezione e costo

I riconoscimenti si fanno nel primale
seguendo i lati dei contorni, in ordine fisso.
Con un numero lineare di occorrenze si possono
scegliere avidamente $\Omega(n)$ dischi con
intorni disgiunti. Ogni scelta esclude soltanto
un numero costante di altri centri, per il grado
tre e la taglia limitata dei dischi.
Se non interviene il ramo dei tagli, le chiusure
a ciclo tolgono una frazione costante dei vertici.
La risalita esplicita per lotti costa
$O(n\log(m+1))$ per $m$ dischi. La stima del §1
garantisce la densità dei lati uscenti da $S$.
Per applicare il lotto ogni volta resta da
provare che una frazione costante di quei
lati ricada in configurazioni certificate,
oppure da certificare le altre disposizioni.
[Risalita per lotti](primal_batched_kempe-v1.md#2-scelta-deterministica-e-costo-della-scansione)

## 8. Un ostacolo con i soli tre eptagoni

Sul disco formato dai tre eptagoni senza altri
settori, ciascuno dei tre cammini di bordo fra
raggi ha quattro porte. Da una parola monocroma
un solo giro di scambi non basta per tutti gli
accoppiamenti esterni. Per una coppia che
contiene il colore della parola, scegliamo
l'accoppiamento non incrociato che attorno
a ogni raggio appaia le ultime due porte di
un cammino con le prime due del successivo,
in ordine inverso. Dopo qualsiasi insieme
di scambi, i quattro colori presso ogni
raggio sono allora nell'ordine $a,b,b,a$.

Su ogni cammino di quattro porte si consideri
il colore dell'arco fra la seconda e la terza.
Per passare da questo arco al raggio, sui due
lati del raggio si attraversano i colori
$a,b$ nell'ordine. Se $a\ne b$, l'unico
colore iniziale che evita lo zero ai due
passi è $b$. I due lati del raggio
riceverebbero lo stesso colore. Quindi in
una possibile estensione ogni raggio ha
$a=b$. Il colore dell'arco in mezzo a
ciascun cammino deve allora evitare i
colori comuni delle due coppie di porte
agli estremi, e i tre colori degli archi
in mezzo devono essere distinti.

Dopo un giro si usano al più due colori
sulle porte. Se il colore dei gruppi presso
i raggi è lo stesso per tutti, gli archi
in mezzo hanno solo due colori disponibili.
Se si usano due colori, due dei tre
cammini hanno estremi di colori diversi
e il loro arco in mezzo è forzato allo
stesso terzo colore. Questo esclude
un'estensione dopo quel giro. Il caso
di una coppia che omette il colore
iniziale lascia la parola invariata.

## 9. Verifica delle tabelle e risalita su una mappa oracolo

Un controllo indipendente delle 20 righe
ha verificato i 34 codici delle parole
iniziali di rango zero, le 80 istruzioni
di scambio e 310 accoppiamenti non
incrociati contati riga per riga. I
conteggi del §5 sono stati riprodotti
enumerando direttamente la colorazione
dell'albero interno e dei raggi verso
il bordo. Per ogni accoppiamento si
raggruppano le parole secondo l'uguaglianza
o la disuguaglianza dei colori a ciascuna
coppia di estremi. Cambiare cammini
equivale a muoversi in uno di questi
gruppi, che si può quindi usare per
controllare i ranghi con una seconda
enumerazione.

Nelle prime dodici mappe del file degli
oracoli si sono riconosciuti 809 vertici
con tre eptagoni, 140 dischi del §2
(19 con un terzo eptagono in $x$) e,
rispettivamente, 54, 51, 59 e 33
occorrenze dei quattro dischi del §5.
Le occorrenze possono sovrapporsi.

Nella decima mappa si sono usati i
contorni delle facce con indici
$5221,5259,5280,5325,5347,5518,5541$
a partire da zero. Si è usato l'oracolo
per inizializzare l'esterno e ottenere
una colorazione della chiusura di
rango 2. Il ridotto da 16.064 vertici
è risultato cubico, connesso, planare
e privo di cappi e ponti. La risalita
ha seguito i ranghi $2,1,0$, scambiando
complessivamente cinque cammini.
La Tait-colorazione ripristinata è
stata controllata su tutti i 16.084
vertici.
