# Un lato del diamante richiede quattro scambi sul bordo

Le due condizioni proposte nella [v5](general_closed_core_reduction_pen_and_paper-v5.md#1-una-scelta-puramente-geometrica)
sono false come condizioni necessarie. Nel nucleo qui sotto, di
25 vertici, una colorazione del ridotto di un lato del diamante
richiede esattamente quattro scambi sul bordo. Una delle quattro
posizioni $p,q,r,s$ è un pentagono. Fra $x,y$ il solo pentagono è $x$,
e il suo unico vicino nell’esterno fuori dal bordo ha grado sette.
Lo stesso esempio realizza la riconnessione che restava aperta
nell’ultimo ramo della v5.

## 1. Il nucleo e la colorazione

Il grafo $T$ ha vertici da $0$ a $24$. Le facce orientate seguenti ne
descrivono l’immersione. Gli spigoli sono le coppie consecutive nelle
terne, comprese l’ultima e la prima voce.

```text
(0,1,5)    (0,2,1)    (0,3,2)    (0,4,3)    (0,5,4)
(1,2,7)    (1,6,5)    (1,7,6)    (2,3,8)    (2,8,7)
(3,4,9)    (3,9,8)    (4,5,10)   (4,10,9)   (5,6,11)
(5,11,24)  (5,24,10)  (6,7,14)   (6,12,11)  (6,13,12)
(6,14,13)  (7,8,15)   (7,15,14)  (8,9,16)   (8,16,15)
(9,10,16)  (10,21,16) (10,24,21) (11,12,17) (11,17,23)
(11,23,24) (12,13,18) (12,18,17) (13,14,19) (13,19,18)
(14,15,19) (15,16,20) (15,20,19) (16,21,22) (16,22,20)
(17,18,20) (17,20,22) (17,22,23) (18,19,20) (21,23,22)
(21,24,23)
```

Ogni spigolo ricorre due volte in versi opposti. Attorno a ogni
vertice le terne danno un solo ciclo, quindi descrivono una superficie
orientabile chiusa e connessa. Poiché $25-69+46=2$, la superficie è
la sfera. Tutti i 46 triangoli sono facciali. Non ci sono quadrilateri
senza corde. I soli cicli di cinque senza corde sono i contorni dei
15 vertici di grado cinque. Per controllare gli ultimi due conteggi
si parte dal minimo vertice $i$ del ciclo e si aggiungono soltanto
vertici maggiori di $i$. Si scarta ogni lato verso un vertice già
scritto diverso dal predecessore, salvo il lato di chiusura verso $i$.
Si conta un solo verso, quello in cui il secondo vertice è minore
dell’ultimo. Per i cicli di cinque i conteggi non nulli sono i seguenti.

| Minimo $i$ | 0 | 1 | 3 | 5 | 6 | 10 | 11 | 12 | 13 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Cicli | 4 | 1 | 1 | 1 | 3 | 1 | 1 | 1 | 1 | 1 |

I gradi sono tutti almeno cinque. I vertici di grado cinque sono
$0,1,2,3,4,9,12,13,14,18,19,21,22,23,24$. Le loro stelle danno già
15 contorni distinti senza corde. I conteggi certificano che $T$ è
internamente 6-connesso.

Togliamo $u=23$ e $v=24$. In $E=T-\{u,v\}$ il bordo è

$$
(x,p,q,y,r,s)=(21,22,17,11,5,10).
$$

I quattro vertici $21,22,23,24$ formano il diamante, col lato comune
$21\text{–}23$. Il lato tolto è $23\text{–}24$. Si assegnano ai vertici
di $E$, in ordine crescente, i colori `23103120212030313212001`.
La parola è propria e assegna $0$ a entrambi $x,y$, quindi è una
colorazione del quoziente ottenuto identificandoli. Il bordo è
`012012`. I gradi delle sei posizioni, nello stesso ordine, sono
$(5,5,6,6,7,6)$. Il solo vicino di $x$ fuori dal bordo in $E$ è
$z=16$, di grado sette in $T$. Questo verifica direttamente il
fallimento di entrambe le condizioni sui gradi.

## 2. La riconnessione nell’ultimo ramo

Nel disco piccolo, ottenuto togliendo $x,p$, il bordo è
$(16,20,17,11,5,10)$, ossia $(z,w,q,y,r,s)$. Le partizioni iniziali
$01/23$, $02/13$, $03/12$, numerando queste posizioni da 1 a 6,
sono $2\mid45\mid136$, $234\mid15\mid6$, $12\mid4\mid356$.

Lo scambio $02$ in $x$ tocca solo $\{10,21\}$. Dopo lo scambio
le prime e le ultime partizioni sono $1\mid3\mid2456$ e
$4\mid35\mid126$, proprio il ramo aperto. Scambiando $03$ in $y$
sulla componente $\{1,7,11,12,13,14\}$ si ottiene il cammino $23$

$$
21,16,8,7,6,11,17.
$$

Prima del secondo scambio $x$ era separato da $q$ nei colori $2,3$.
Il cammino li collega dopo lo scambio. In particolare, lo scambio
successivo $23$ in $x$ coinvolgerebbe anche $q,y$. La riconnessione
avviene effettivamente in un nucleo, quindi l’alternanza degli estremi
prima dello scambio, anche con la connettività del nucleo, non la
esclude.

## 3. Certificato del limite inferiore

Uno scambio sul bordo agisce su una componente che incontra almeno
una delle sei posizioni di $(x,p,q,y,r,s)$. Si può rinominare la
palette dopo ogni scambio, perché la rinomina conserva le componenti
e la possibilità di estendere. Nelle tabelle si assegnano i nomi
$0,1,2,3$ nell’ordine della prima occorrenza, leggendo prima le sei
posizioni del bordo e poi i vertici in ordine crescente.

La prima tabella elenca il risultato di ogni scambio da uno stato
a distanza zero o uno dalla partenza. Ogni casella elenca le righe
ottenibili con quella coppia di colori. Per controllarla si parte,
una volta per componente, da un vertice di bordo del colore adatto
e si seguono gli spigoli nei due colori sulle facce del §1.

| Stato | $01$ | $02$ | $03$ | $12$ | $13$ | $23$ |
| ---: | ---: | ---: | --- | ---: | --- | ---: |
| 0 | 1 | 2 | 3, 4 | 0 | 5 | 0 |
| 1 | 0 | 1 | 6 | 1 | 7, 8 | 1 |
| 2 | 2 | 0 | 9 | 2 | 10 | 11 |
| 3 | 12 | 13 | 0, 14 | 3 | 6, 15 | 3 |
| 4 | 16 | 11 | 0, 14 | 4 | 17 | 4 |
| 5 | 18 | 10 | 19, 20 | 5 | 0 | 5 |

| Stato | Colori di $E$ | Bordo |
| ---: | --- | --- |
| 0 | `23103120212030313212001` | `012012` |
| 1 | `23103020212130313212001` | `012102` |
| 2 | `03123102012232313010201` | `010212` |
| 3 | `20130123212303013212001` | `012312` |
| 4 | `20103123212303013212001` | `012312` |
| 5 | `23103120212010313232001` | `012012` |
| 6 | `20130323212103013212001` | `012132` |
| 7 | `21303020212310313232001` | `012302` |
| 8 | `23103020212310313232001` | `012302` |
| 9 | `20130123013303012212301` | `012313` |
| 10 | `03123102012212313030201` | `010212` |
| 11 | `03132102013232312010301` | `010213` |
| 12 | `21031023202303013212001` | `012302` |
| 13 | `20130123012303013212001` | `012312` |
| 14 | `23130120212030313212001` | `012012` |
| 15 | `20130323212101013232001` | `012132` |
| 16 | `21013023202303013212001` | `012302` |
| 17 | `20103123212301013232001` | `012312` |
| 18 | `23103020212101313232001` | `012102` |
| 19 | `23130120212310313232001` | `012312` |
| 20 | `23103120212310313232001` | `012312` |

Nessuna di queste parole si estende direttamente. Infatti, servono
due colori distinti, uno assente nelle posizioni $1234$ e l’altro
assente in $1456$. Per escludere un ultimo scambio basta la tabella
seguente, che distingue le otto parole di bordo. Per ogni coppia
di colori elenca quali sottoinsiemi delle posizioni darebbero un
bordo proprio ed estendibile se esattamente quelle posizioni
cambiassero colore. È sufficiente provare le unioni dei tratti
consecutivi nei due colori. Uno scambio su una componente intera
non può dividere un tratto. L’ultima colonna, nello stesso ordine,
dà invece il sottoinsieme incontrato dalla componente effettiva
in **tutti** gli stati della parola corrispondente. Per le coppie
indicate, tutti i terminali dei due colori sono collegati.

| Bordo | Coppie e sottoinsiemi che servirebbero | Sottoinsiemi effettivi |
| --- | --- | --- |
| `012012` | $13\ (2,5)$ · $23\ (3,6)$ | $25$ · $36$ |
| `012102` | $02\ (3,156)$ · $12\ (234,6)$ · $23\ (3,6)$ | $1356$ · $2346$ · $36$ |
| `010212` | $01\ (123,5)$ · $12\ (2,456)$ · $13\ (2,5)$ | $1235$ · $2456$ · $25$ |
| `012312` | Nessuna coppia | |
| `012132` | $01\ (12,4)$ · $12\ (234,6)$ | $124$ · $2346$ |
| `012302` | $02\ (3,156)$ · $03\ (1,45)$ | $1356$ · $145$ |
| `012313` | $03\ (4,16)$ · $13\ (2,456)$ | $146$ · $2456$ |
| `010213` | $01\ (123,5)$ · $02\ (1,34)$ | $1235$ · $134$ |

Ad esempio, nella prima riga, per la coppia $13$ servirebbe cambiare
la posizione $2$ oppure la posizione $5$ da sola, ma l’unica
componente sul bordo contiene entrambe. In nessuna riga un
sottoinsieme che serve coincide con quello effettivo. Gli stati
della seconda tabella esauriscono le partenze possibili dell’ultimo
scambio, quindi tre scambi sul bordo non bastano.

## 4. Quattro scambi bastano

La sequenza seguente usa i colori originali senza rinominarli.
Ogni insieme è un’intera componente nei due colori indicati e
incontra il bordo originale di $E$.

| Coppia | Vertici della componente | Nuovo bordo |
| --- | --- | --- |
| $01$ | $\{2,3,7,9,13,15,18,20,21,22\}$ | `102012` |
| $13$ | $\{16,20,21\}$ | `302012` |
| $23$ | $\{0,1,4,6,10,12,14,17,19,20,21\}$ | `203013` |
| $03$ | $\{6,11,15,17,18,19,22\}$ | `230313` |

Alla fine si dà $1$ a $u$ e $0$ a $v$. Il limite di quattro
della v5 per un lato fissato del diamante è quindi esatto. Se si
ammette una componente interna, dopo il primo scambio della tabella
si può scambiare $03$ su $\{1,2\}$ e poi $23$ su $\{0,2,4,8,10,16\}$.
Il bordo diventa `102013` e si reinseriscono $u,v$ con $3,2$.
La componente $\{1,2\}$ evita il bordo e rende possibile la
sequenza in tre scambi per la stessa partenza.

Resta aperta la domanda globale, cioè se in ogni nucleo esista
comunque una coppia che si reinserisca con al più tre scambi sul
bordo da qualunque colorazione del suo ridotto.
