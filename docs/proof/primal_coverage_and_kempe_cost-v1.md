# Copertura e costo dei cammini nel primale

La riduzione di riferimento alterna le facce di taglia da due a quattro
con il diamante di Birkhoff e la variante a un esagono. I due certificati
sul bordo rimangono validi. La copertura cresce con le corone negli
stessi grafi cubici. Per il costo, una famiglia con tagli di due archi
smentisce il limite lineare per la scansione usata nella prima versione.
Una visita simultanea permette di omettere il cammino più lungo di ogni
giro. [Riduzione di riferimento](choosing_primal_reduction_restarts-v1.md)

## 1. I tagli ciclici di al più quattro archi

Sia $G$ una mappa cubica sferica connessa, senza ponti e senza cappi.
Per un taglio ciclico di taglia al più quattro, prendiamo un taglio
minimale che separi due cicli già separati dal taglio dato. Le due
sponde sono connesse. Infatti, se rimanesse una terza componente, si
potrebbe ripristinare un arco che la raggiunge conservando separati i
due cicli. La connettività di entrambe le sponde permette di disegnare
una circonferenza che attraversa una sola volta le gambe del taglio
nell'ordine in cui incidono sulla regione esterna di ciascuna sponda.

Per due gambe si chiude ogni sponda con un arco. Per tre si usa un nuovo
vertice cubico. Le chiusure sono connesse e senza ponti. Ogni ponte della
sponda ha gambe da entrambe le parti e la chiusura le ricollega. Nel caso
di due gambe, se avessero lo stesso vertice nella sponda, il terzo arco
incidente sarebbe stato un ponte di $G$. La legge di parità impone
rispettivamente due colori uguali e tre distinti. Si allineano dunque
due colorazioni delle sponde con una permutazione dei colori, poi si
ricollegano le gambe.

Per quattro gambe possiamo supporre assenti i tagli ciclici di due e
tre archi, avendo appena trattato quelli. Se un ponte della sponda
lasciasse due gambe per parte, ognuna delle due parti avrebbe un
taglio di tre archi in $G$. Appena una di esse contiene un ciclo,
quel taglio è ciclico, perché dall'altro lato c'è la seconda sponda
del taglio da quattro. Se entrambe sono alberi, ognuna ha un solo
vertice e la prima sponda è aciclica. Quindi ogni ponte della sponda
separa le gambe come $1+3$ ed è aggirato da entrambi gli accoppiamenti
planari $01|23$ e $03|12$. Due gambe sullo stesso vertice isolerebbero
quel vertice con un ponte che separa $2+2$. Le due chiusure sono
perciò entrambe ammissibili. Qui $0,1,2,3$ sono le gambe in ordine
lungo il contorno.

Chiamiamo $S$ il tipo tutto uguale e $P,Q,X$ i tipi a due colori in cui
le uguaglianze seguono rispettivamente $01|23$, $03|12$, $02|13$. A meno
di permutazioni sono le sole parole di parità del taglio. Se il ridotto
di ciascun accoppiamento è Tait-colorabile, ogni sponda realizza $S$
oppure realizza sia $P$ sia $Q$. Da $S$ si può anche ottenere $P$ o
$Q$. Si prende il colore delle quattro gambe e un altro colore. I due
cammini risultanti accoppiano le gambe senza incroci, e lo scambio su
uno dei cammini dà $P$ o $Q$. Le due sponde hanno quindi almeno un
tipo in comune e si incollano dopo una permutazione.

Le chiusure hanno meno vertici di $G$ perché ciascuna sponda contiene
un ciclo. Perciò in un ipotetico controesempio minimo basta studiare
il nucleo con connettività ciclica almeno cinque. Questo argomento a
quattro porte usa la colorabilità dei due ridotti di una sponda e non
assegna un costo lineare alla procedura di scelta.

## 2. Un solo scambio per blocco nei nuclei a connettività alta

Supponiamo che il ridotto corrente abbia girth almeno cinque e nessun
taglio di meno di cinque archi che separi due cicli. Nei due blocchi
della nota precedente la distanza sul bordo tra due porte consecutive
è uno o due. Ne segue che l'esterno di ciascuno è connesso e senza ponti.

Se l'esterno fosse disconnesso, una componente con al più tre gambe
sarebbe un albero, perché dall'altro lato c'è il ciclo del blocco. Un
albero cubico parziale con $v$ vertici ha $v+2$ gambe. Una componente
con due gambe è quindi impossibile. Restano due componenti, e una ha
tre gambe e un vertice. Le due componenti non si alternano sul bordo.
Quel vertice tocca dunque due porte consecutive e chiude un ciclo di
taglia al più quattro.

Se l'esterno connesso avesse un ponte, il suo lato con meno porte ne
avrebbe al più tre. Contando anche il ponte, il lato è separato dal
ciclo del blocco da al più quattro archi, quindi è un albero di al più
due vertici. Una foglia dalla parte opposta al ponte ha due porte.
Queste due porte sono consecutive, poiché una coppia di porte su un
lato di un ponte non può alternarsi con porte dell'altra parte
connessa. Si avrebbe ancora un ciclo di taglia al più quattro.

Con esterno connesso e senza ponti le porte hanno vertici esterni
distinti e ogni chiusura planare della tabella precedente è ammissibile.
Si può quindi dare precedenza alle chiusure seguenti. La numerazione
parte da zero nella lista delle porte dei modelli del certificatore.

| Blocco | Stella | Coppie | Parole di rango 1, a meno di permutazioni |
|---|---|---|---|
| Diamante | — | $03,12,45$ | `111111` |
| Esagono A | $123$ | $04,56$ | `1123122`, `1213111`, `1231133` |
| Esagono B | $056$ | $14,23$ | `1122132`, `1222232`, `1233223` |

Le altre parole ammesse dalle chiusure hanno rango zero. La verifica
enumera un colore per coppia e tre colori distinti sulla stella.
Con sei o sette gambe si hanno al più tre cammini per la coppia di
colori scelta. Un sottoinsieme e il suo complemento danno la stessa
parola normalizzata, perché i due esiti differiscono per lo scambio
globale della coppia sul contorno. Quando il rango iniziale è uno,
si può quindi scegliere un solo cammino che lo porti a zero. La scelta
del cap è fatta sulla struttura e sulla tabella precalcolata.
[Certificato e ordinamento delle chiusure](../../ct/experiments/birkhoff_primal_patch.py)

## 3. Cammini visitati e permutazioni sulle sponde

Nella famiglia descritta nella nota sul limite inferiore, il medesimo
insieme di sponde da due porte ricompare in molti cammini. Il totale dei
semiarchi visitati dalla scansione originaria è $\Theta(n^2)$ anche
se ogni diamante richiede un solo giro. La possibilità di cambiare
strategia di visita va considerata nel lemma di ammortamento.
[Famiglia quadratica](quadratic_kempe_traces-v1.md)

Per un giro con $m$ cammini, si avanzano simultaneamente le ricerche
avviate dalle porte. Appena si scoprono $m-1$ cammini, l'ultima coppia è
determinata per esclusione. Tra una scelta di cammini che abbassa il
rango e il suo complemento se ne usa una che evita il cammino ancora
ignoto. La correttezza segue dall'equivalenza sotto permutazione dei
colori sul bordo. Ci si può fermare prima se un cammino appena trovato
abbassa da solo il rango. Con sei o sette gambe, il lavoro del giro è
$O(1+\ell_{m-1})$, dove $\ell_{m-1}$ è la seconda maggiore lunghezza.
Infatti ci sono al più sei ricerche, ciascuna procede in tempo costante
per arco, e a quella profondità sono già identificati $m-1$ cammini.
Questo argomento vale per tutti i ranghi dei due certificati.

La coppia di colori può cambiare senza toccare la traccia di riduzione.
Per la parola corrente si tengono tutte le coppie per cui il test
certifica la discesa. Si prova ciascuna con lo stesso budget di visita
e poi si raddoppia il budget. Il costo di un giro è così un fattore
costante del tempo di arresto della più rapida fra queste coppie.
La somma dei budget delle prove precedenti è geometrica. Nella
famiglia quadratica questa scelta trova sempre una coppia che esclude
il colore delle quattro porte corte del diamante a destra, quando
quel diamante è già stato reinserito. I due cammini da scambiare
rimangono corti e la risalita di quella famiglia diventa lineare.
[Prova sulla famiglia](quadratic_kempe_traces-v1.md#3-scelta-adattiva-della-coppia-sulla-stessa-traccia)

Si può inoltre conservare ogni sponda già colorata attraverso due o tre
gambe sotto forma di arco o vertice. Un cammino bicolore esterno che
attraversa il pezzo usa due delle porte della coppia. Per un pezzo a due
gambe la parità impone lo stesso colore su entrambe, per uno a tre
impone tutti e tre i colori distinti. In entrambi i casi lo scambio
uniforme della coppia nell'intero pezzo ha esattamente l'effetto voluto
sulle sue porte. Si può registrare la permutazione sulla sponda e
andare avanti dal raccordo. Con una gerarchia di sponde disgiunte o
annidate, una visita finale compone le permutazioni lungo l'albero e
scrive i colori una volta per arco. Il costo di attraversare sponde
congelate è proporzionale agli attraversamenti dei loro raccordi.

Una condizione sufficiente per la risalita lineare con questi blocchi
è che la somma delle seconde maggiori lunghezze sul grafo compresso sia
$O(n)$. Il numero di blocchi e il numero di giri per blocco forniscono
già il termine $O(n)$ di base. La regola di scelta della traccia deve
controllare quella somma sul nucleo che resta dopo le compressioni.

### Visite osservate sulle prime dodici mappe oracolo

In tutte queste prove si scartano i colori d'ingresso. La seconda riga
conserva la traccia di riduzione della prima. La terza preferisce le
chiusure con rango massimo minore e può scegliere una traccia diversa.
La quarta conserva la traccia della terza e cambia la scelta della
coppia durante la risalita. Tutte le regole hanno verificato la
Tait-colorazione in 12 casi su 12.

| Regola | Semiarchi visitati, minimo / mediana / massimo | Massimo giri in un blocco |
|---|---:|---:|
| Visita di tutti i cammini, ordine di chiusura originario | 913.266 / 1.151.482 / 1.445.518 | 6 |
| Visita simultanea, ordine di chiusura originario | 76.726 / 104.881 / 140.466 | 6 |
| Visita simultanea, precedenza al rango minore | 28.137 / 41.282 / 63.022 | 1 |
| Coppie adattive, precedenza al rango minore | 22.122 / 38.615,5 / 55.761 | 1 |

Da `ct/`, per la quarta riga si esegue il comando seguente.
Sostituendo `--adaptive-kempe` con `--probe-kempe` si riproduce la
terza riga. Togliendo l'opzione di precedenza al rango e poi anche
quella di visita simultanea si ottengono la seconda e la prima.

```bash
../.venv/bin/python experiments/compare_primal_starts.py maps_3000_maps_of_8000_faces.colored.planar --mode patches --last 12 --adaptive-kempe --prefer-low-rank-caps
```

## 4. Da un nucleo di facce piccole a nuclei con facce più lunghe

Per i fullereni, le corone certificate e la propagazione per gruppi di
al più tre vertici offrono una copertura deterministica nel primale.
Il procedimento considera semigambe verso le parti ancora rimosse e
risale dal grafo aperto vuoto. La dimostrazione della copertura è quindi
una via alternativa alle chiusure intermedie che portano a Θ.
[Copertura per i fullereni](primal_fullerene_coverage-v1.md)

### Facce grandi lontane fra loro

Lo stesso argomento copre un nucleo senza tagli ciclici di meno di
cinque archi in cui le facce di taglia almeno sette hanno contorni a
distanza almeno sette nel grafo. Con zero o una faccia grande la
condizione sulle distanze è vacua. Si usano le corone centrate in un
pentagono o in un esagono, con sole facce da cinque o sei attorno e
almeno un pentagono vicino.

Per la scelta della corona basta un pentagono $P$, che esiste per
Eulero. Se $P$ è adiacente a una faccia grande $H$, i suoi due lati
esterni nella corona di $H$ incontrano facce che non sono adiacenti a
$H$. Infatti i due vicini di $P$ nella corona toccano già $P$ sui
raggi di $H$, e fra facce non consecutive della corona non ci sono
lati comuni. Ognuna delle due facce esterne è piccola e non è
adiacente a un'altra faccia grande $H'$. Altrimenti, passando per
una di queste facce e per $P$, vi sarebbe un cammino di lunghezza
al più quattro tra $H$ e $H'$. Una faccia di cinque o sei lati
porta infatti da qualunque suo vertice a uno degli estremi di un
lato fissato in al più due passi. Una delle due facce esterne è
quindi un centro adatto, con $P$ come vicino.

Se $P$ non è adiacente a una faccia grande e ha un altro pentagono
adiacente, si sceglie $P$ come centro. Altrimenti i suoi cinque
vicini sono esagoni. Se tutti toccassero facce grandi, dovrebbero
toccare la stessa faccia $H$. Due facce grandi diverse così raggiunte
distano al più sei archi, contando due passi in ciascun esagono e
al più due lungo $P$. Una faccia che evita $H$ può però toccare
al più due vicini di $H$. Due vicini non consecutivi, insieme a
$P$ e $H$, formerebbero una curva che taglia quattro archi. Il lato
aciclico di quel taglio conterrebbe due vertici di $H$ uniti dal
lato fra i due raggi e imporrebbe che $P$ fosse la faccia adiacente
a quel lato. Dunque almeno uno dei cinque esagoni è un centro
adatto.

Togliamo temporaneamente dal primale i vertici delle facce grandi.
Il grafo dei vertici rimanenti è connesso. La corona di ogni faccia
grande ha tutti vicini piccoli. Il suo bordo esterno è un ciclo a
distanza al più due dalla faccia centrale e contiene tutti i
vicini esterni di quella faccia. Qualunque tratto di un cammino
che entrava e usciva da una faccia grande si può deviare lungo il
bordo esterno senza toccare altre facce grandi. Il centro della
corona certificata è già fra i vertici rimanenti e ha attorno tre
facce marcate in ogni vertice. La propagazione raggiunge quindi
tutti i vertici rimanenti marcando solo facce piccole. Ciascun
vertice su una faccia grande è a sua volta raggiunto attraverso
il proprio raggio e viene tolto quando si marcano le facce
piccole ai lati di quel raggio.

Una coda di facce da marcare costruisce questa traccia in tempo
lineare. Ogni volta che si marca una faccia piccola si aggiornano
i suoi vertici. Al raggiungimento di due facce marcate a un vertice
si accoda la terza, se piccola. Si elabora ciascuna incidenza al più
un numero costante di volte. Il costo della risalita conserva un
termine per i cammini bicolori.

### Il passo da tre a quattro vertici

Con una faccia da sette lati, due lati consecutivi già rimossi possono
lasciare quattro vertici da reinserire. Il certificato per tre non si
estende a quattro usando soltanto la parola dei colori fissati e un
accoppiamento non incrociato per volta. Consideriamo un cammino con
quattro vertici e una gamba fissata per vertice, tutti sullo stesso lato.
Le due gambe alle estremità sono libere. Dato il colore iniziale della
prima gamba libera, i colori successivi sono dati da XOR con le somme
parziali dei quattro colori fissati. C'è un'estensione diretta se le
somme parziali, contando lo zero, occupano al più tre elementi di
$\mathbb F_2^2$.

Le cinque parole qui sotto occupano tutti e quattro gli elementi. Nella
tabella una coppia di cifre indica un cammino fra due gambe numerate da
uno a quattro. Una cifra indica un cammino verso un'altra gamba del
semigrafo. In ciascuna casella, tutti gli scambi sui cammini indicati
lasciano la parola nell'insieme delle cinque, a meno di rinominare i
colori. Lo schema è quindi chiuso nel test che quantifica su tutti gli
accoppiamenti plausibili.

| Parola | Colori 1,2 | Colori 1,3 | Colori 2,3 |
|---|---|---|---|
| `1121` | $14,23$ | $1,24$ | $3$ |
| `1211` | $14,23$ | $13,4$ | $2$ |
| `1213` | $12,3$ | $13,4$ | $24$ |
| `1223` | $12,3$ | $14$ | $2,34$ |
| `1232` | $1,24$ | $13$ | $2,34$ |

La copertura con facce da sette in poi richiede gruppi diversi, più
informazione sul contorno o un ordine che faccia rientrare insieme al
più tre nuovi vertici. Il limite lineare richiede inoltre un controllo
sui cammini lungo tutte le mosse scelte.

## 5. Confronto con il limite algoritmico noto

Il preprint di Inoue e altri del 29 ottobre 2026 presenta un algoritmo
deterministico lineare per la colorazione con quattro colori. Rappresenta
implicitamente gli scambi per gruppi di configurazioni tramite una
decomposizione in regioni e tabelle. Il suo limite riguarda il lavoro
effettuato dalla rappresentazione, mentre una visita esplicita di ogni
cammino può costare di più. Qui i certificati, i controesempi di costo
e le riduzioni sopra sono formulati direttamente sugli archi del
primale. [Inoue e altri, sezioni 1.3, 2.2 e 3](https://arxiv.org/html/2610.39753v1)

Gli scambi per lotti si possono formulare assegnando bit alle
componenti della superficie tagliata dai cammini della coppia.
Il lemma di parità vale su ogni buco e porta a una scelta
deterministica dei bit.
[Risalita simultanea nel primale](primal_batched_kempe-v1.md)
