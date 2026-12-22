# Scambi di Kempe simultanei nel primale

Si possono reinserire contemporaneamente blocchi che hanno un rango
per tutte le parole di parità. Il punto è assegnare un bit a ogni
componente della superficie tagliata dai cammini della coppia
scelta. Il bit decide uno scambio lungo il contorno della
componente. Questo conserva la parità su ciascun buco anche
quando un cammino collega due buchi diversi.

Su $m$ blocchi disgiunti, di taglia e rango limitati, la procedura
esplicita usa $O(\log(m+1))$ giri deterministici, ciascuno con
una scansione lineare. La struttura dati di Inoue e altri per
raggruppare scambi ammette questa formulazione sulla rotazione
primale. Con una scelta che rimuova una frazione costante dei
vertici a ogni livello, il costo con la rappresentazione compressa
è lineare nel modello word RAM.
[Inoue e altri, sezioni 2 e 3](https://arxiv.org/html/2610.39753v1#S2)

## 1. Parità per ogni buco

Togliamo $m$ blocchi in dischi disgiunti. Per inizializzare si chiude
ciascun disco con un ciclo sulle porte. Quando il ridotto è colorato,
si tolgono i cicli e si conservano i colori sulle gambe. Ogni
vertice esterno ha i tre colori distinti. Su ogni buco i conteggi
dei tre colori hanno la stessa parità del numero di porte, per
la legge di parità sul ciclo di chiusura.

Fissiamo il colore escluso $c$. Gli archi negli altri due colori
formano cicli e cammini disgiunti, con estremi sulle gambe dei
buchi. Tagliamo la superficie lungo questi cicli e cammini. Alle
componenti risultanti assegniamo bit $b_R$. Ogni cammino e ciclo
ha due lati, ciascuno contenuto in una stessa componente per
tutta la sua lunghezza. Scambiamo i due colori se i bit sui due
lati differiscono. Lo scambio conserva la colorazione ai vertici
esterni. Si può calcolare su ogni arco in base ai due lati, senza
seguire il cammino che lo contiene.

Percorrendo il bordo di un buco, il bit cambia soltanto agli
estremi scambiati. Al ritorno al punto di partenza ci sono stati
un numero pari di cambi. I due colori scambiabili cambiano
molteplicità della stessa quantità modulo due e il terzo colore
resta fisso. Perciò ogni buco conserva la sua parità.

### Ogni blocco di rango positivo ammette un miglioramento

Fissiamo il buco da migliorare e la coppia prescritta dal suo
rango. Per ciascun altro buco, le porte della coppia sono in
numero pari. Sul disco di quel buco tracciamo corde fittizie
che accoppiano quelle porte senza incroci. Servono soltanto come
curve. Insieme ai cammini esterni, le corde producono un
accoppiamento non incrociato sul bordo del buco scelto.

Il certificato indica un sottoinsieme dei cammini così ottenuti
che fa diminuire il rango. Ciascuno di questi archi semplici
separa il disco complementare al buco scelto. Alle regioni
tagliate assegniamo il bit dato dalla parità degli archi scelti
che le separano da una regione fissata. I bit differiscono
attraverso tutti e soli i cammini selezionati. Una componente
della superficie di partenza, con tutti i buchi, è contenuta
in una di queste regioni. Le si assegna lo stesso bit. I
cammini effettivi si scambiano allora secondo la previsione
del certificato sul buco scelto. Su tutti gli altri la parità
resta valida per l'argomento al bordo.

Questa costruzione usa le corde soltanto per provare l'esistenza
dei bit. Con al più $k$ porte, per il calcolo basta enumerare
i bit delle al più $k$ componenti che compaiono fra le porte
sul bordo e leggere il rango risultante.

## 2. Scelta deterministica e costo della scansione

Siano $k$ il massimo numero di porte e $s$ il rango massimo,
entrambi costanti. Proviamo le tre coppie e scegliamo quella
che consente un miglioramento sul maggior numero di blocchi
ancora in esame. Ne copre almeno un terzo. Per ognuno fissiamo
una combinazione migliorante dei bit incidenti. Con bit
indipendenti, una combinazione di $j\le k$ bit avrebbe
probabilità $2^{-j}$. Decidiamo invece i bit in ordine fisso,
scegliendo a ogni passo il valore che massimizza la somma
condizionata di tali probabilità. Per un blocco coinvolto,
la scelta coerente raddoppia il suo contributo e quella
incoerente lo annulla. Basta aggiornare le incidenze della
componente corrente. Almeno una frazione $1/(3\cdot2^k)$
dei blocchi in esame abbassa il rango.

In una fase consideriamo tutti i buchi rimasti. Dopo ogni
giro teniamo nella fase quelli che hanno seguito la
combinazione fissata e riempiamo subito quelli che hanno
raggiunto rango zero. I riempiti contano come successi già
acquisiti. Dopo al più $s$ giri ha chiuso almeno una frazione
$(3\cdot2^k)^{-s}$ dei buchi presenti all'inizio. Gli altri
conservano la parità e tornano in esame nella fase seguente.
Quindi il reinserimento richiede $O(\log(m+1))$ giri.

Il riproduttore identifica le componenti usando i semiarchi.
Da un semiarchio si può avanzare lungo la sua faccia tramite
rotazione e involuzione. Si può attraversare l'arco passando
al semiarchio opposto se l'arco è presente e porta il colore
escluso. Questo unisce i settori raggiungibili nella superficie
tagliata. Le facce interamente interne a un buco non forniscono
gambe. Infine una scansione degli archi applica lo XOR sui
lati che hanno bit diversi. Un giro costa $O(n)$ e il lotto
si reinserisce in $O(n\log(m+1))$.

## 3. Quando il lavoro sui lotti è lineare

La compressione si può formulare su una struttura planare
ausiliaria tracciata negli intorni dei vertici e degli archi
originali. Si tengono i tre settori attorno a un vertice e
due passaggi lungo i lati di ogni arco. Un collegamento
trasversale è attivo quando l'arco è presente e del colore
escluso. Tagliando le strisce alle porte si registra il bordo
di ogni buco. I passaggi interni a un blocco si attivano quando
lo si reinserisce. Le componenti di questi passaggi sono
esattamente le regioni cui si assegnano i bit.

Per una regione della scomposizione planare basta ricordare
quali settori di bordo sono connessi all'interno e come si
raccordano alle regioni figlie. I riassunti si ricompongono
dal basso e, dal bordo esterno, dall'alto. Un blocco ancora
aperto dipende da al più $k$ bit. Per contare i blocchi
con le stesse dipendenze si può disegnare una stella nel disco
di ciascun buco, con un ramo verso ogni componente incidente.
Contraendo le componenti si ottiene un'incidenza planare fra
componenti e buchi. La stella si usa soltanto mentre il buco
è aperto ed è interna alla regione foglia che lo contiene.

Dopo aver unito i buchi con lo stesso insieme non vuoto di
componenti incidenti, $q$ componenti danno $O(q)$ insiemi.
Quelli di taglia uno sono al più $q$. Quelli di taglia due
danno un grafo planare semplice sulle componenti, quindi sono
al più $3q-6$ per $q\ge3$. Per quelli di taglia almeno tre,
il limite di Eulero per il grafo bipartito planare dà al più
$2q-4$. Per ogni insieme basta tenere un numero costante di
contatori distinti per la combinazione di bit richiesta e per
il numero di bit ancora indecisi fuori dalla regione. Queste
sono le informazioni usate per le scelte condizionate.
[Incidenza planare e contatori, Inoue e altri §3](https://arxiv.org/html/2610.39753v1#S3)

Si può quindi applicare ai passaggi primali la tabulazione del
preprint. Si fissa una scomposizione ricorsiva in regioni di
taglia $t$ con $O(\sqrt t)$ incidenze di bordo e si prende
$L=\Theta(\log n)$, con costante abbastanza piccola. Sulle
foglie di taglia $L$ il codice include topologia, colori,
blocchi aperti e stato della fase. Ai livelli con $t\ge L^2$
si elaborano esplicitamente i riassunti in $O(\sqrt t)$ per
regione. La somma geometrica è $O(n/L)$. Sotto
$L^2/(\log L)^2$ il riassunto e i contatori stanno in $O(L)$
bit e si aggiornano per tabella. Nella fascia intermedia
si trasferiscono i contatori in blocchi da $O(L)$ bit.
Il costo per regione è $O((\log L)^2)$ e la somma è
$O(n(\log L)^4/L^2)=o(n/L)$. Queste stime comprendono la
scelta dei bit, il loro trasferimento alle foglie e
l'aggiornamento della colorazione e dei buchi.
[Tabulazione e trasferimento dei contatori](https://arxiv.org/html/2610.39753v1#S3.SS1)

Il calcolo di un lotto costa dunque $O(n)$ dopo la
preparazione lineare della scomposizione e delle tabelle.
[Scomposizioni ricorsive, Inoue e altri, teorema 8](https://arxiv.org/html/2610.39753v1#S2)
I blocchi incontrati dai bordi delle foglie si possono
escludere dal lotto. Per blocchi disgiunti di taglia
limitata sono al più $O(n/\sqrt{\log n})$. Se ogni ridotto
ammette una scelta strutturale di $\Omega(n)$ blocchi
separati, riconoscibili in tempo lineare e con chiusure
che tolgono un numero positivo di vertici ciascuna e
mantengono le ipotesi, le dimensioni
dei ridotti formano una successione geometrica. Ne segue
il costo totale $O(n)$ fino alla base $\Theta$. Rimane
da dimostrare questa scelta per tutti i nuclei nel primale,
oppure da trovare una regola complementare che garantisca
lo stesso ammortamento.

Il limite è visibile già nei fullereni grandi. Fra le corone
certificate per tutte le parole e i diamanti, i blocchi di
questo catalogo che vi possono comparire contengono ciascuno
un pentagono. Eulero dà dodici pentagoni, quindi si possono
scegliere al più dodici blocchi disgiunti del catalogo. In
quella classe servono anche altre mosse. Le corone esagonali
con raccordi settoriali forniscono una possibile mossa
diretta. [Chiusura settoriale esagonale](primal_isolated_wheels_and_minimal_core-v1.md#1-i-raccordi-allinterno-dei-settori)

## 4. Prova sulle mappe oracolo

Il riproduttore seleziona diamanti e varianti con un
esagono dalla rotazione, con intorni disgiunti. Usa
l'oracolo per inizializzare la colorazione dell'esterno,
poi la perturba con otto assegnazioni di bit riproducibili.
La scelta dei bit durante la risalita è deterministica.
Si verificano tutti gli archi e le incidenze finali.
Il codice esegue la versione a scansioni del §2.
[Riproduttore](../../ct/experiments/primal_batched_kempe.py)

```bash
../.venv/bin/python experiments/primal_batched_kempe.py maps_3000_maps_of_8000_faces.colored.planar --limit 151
```

Le 151 mappe hanno dato 50.455 blocchi, di cui 27.233 con
rango positivo dopo le perturbazioni. La risalita è riuscita
in tutte le mappe, con un minimo di 11 e un massimo di 23
giri per lotto.

Con `--from-theta` il riproduttore chiude un lotto e colora
il ridotto con la traccia a facce piccole, diamanti e
varianti con un esagono. Tutti i colori sono ricostruiti
da $\Theta$. Sulle prime tre mappe i ridotti hanno 14.096,
14.082 e 14.066 vertici e per la risalita del lotto
servono rispettivamente 18, 19 e 19 giri.

```bash
../.venv/bin/python experiments/primal_batched_kempe.py maps_3000_maps_of_8000_faces.colored.planar --from-theta --limit 3
```

In una prova separata ho ripetuto i lotti di diamanti con
chiusure a ciclo, pulendo le facce da due a quattro lati
prima di ogni lotto. Sulle prime dodici mappe, la quarta
arriva a $\Theta$ con 23 lotti. Le altre undici si fermano
su residui fra 800 e 2.476 vertici, privi dei due blocchi
del selettore. Questa regola ripetuta perde dunque la
copertura prima di poter fornire una traccia lineare.
