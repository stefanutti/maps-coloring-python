# Scelta deterministica di un disco o di un taglio nel primale

La regola usa la rotazione della mappa cubica sferica. In un
passo trova una faccia piccola, un disco di un catalogo finito
oppure un taglio ciclico corto. Il passo si può iterare fino
a basi $\Theta$, usando due soli sottoproblemi quando si apre
un taglio. La copertura generale usa il lemma geometrico di
inevitabilità pubblicato da Inoue e altri. La riducibilità e
i raccordi si formulano sulle gambe del primale. Il limite
di questa regola a singola mossa è quadratico.
[Lemma geometrico e catalogo, teorema 3.3 e corollario 3.4](https://arxiv.org/html/2603.24880v3#S3)

## 1. Dal catalogo a dischi con gambe

Per una famiglia di facce specificata dal catalogo, si registra
per ciascuna la lista ciclica delle facce incontrate lungo i
suoi lati. Un angolo è identificato dalle tre facce incidenti.
Ogni coppia di angoli successivi dà un arco. Una coppia di
facce conservate descrive un arco interno, mentre un lato
con una sola faccia conservata appartiene al contorno. Ai
vertici di grado due del disco stanno le gambe, in ordine
lungo il contorno. Questa è la rappresentazione compilata
dalle 8.200 schede per le facce di taglia almeno cinque.
[Archivio delle schede, revisione c2ce7a96](https://github.com/near-linear-4ct/reducible-configurations/tree/c2ce7a96e35256201526e2abb51a39d04a588b53/D)

Per riconoscere un disco basta fissare una faccia, un suo
semiarco di partenza e uno dei due versi. In ogni
successivo lato che incontra un'altra faccia del disco, il
semiarco opposto fissa la prossima faccia e l'allineamento
della sua lista. Si controllano le taglie, la corrispondenza
degli angoli e il contorno. Posizioni distinte del bordo
possono affacciarsi sulla stessa faccia esterna. Anche un
arco esterno fra due porte è ammissibile. Si conserva come
segmento con due estremi sul contorno.

Il costo del riconoscimento su una mappa è $O(n)$ con
catalogo fissato. Il numero di schede, l'estensione delle
liste e il numero di partenze per faccia candidata hanno
un limite costante. Si possono indicizzare le schede per
la taglia della prima faccia e di alcuni suoi vicini.
Sul disco riconosciuto, se $v$ è il numero di vertici,
$k$ quello delle gambe e $f$ quello delle facce interne,
la cubicità e la formula di Eulero per il disco danno
$v-k=2(f-1)$. Un ciclo di $k$ nuovi vertici chiude tutte
le gambe in ordine, conserva planarità e assenza di ponti
e diminuisce il numero di vertici quando $f\ge2$.
[Chiusura a ciclo](primal_five_large_faces-v1.md#2-riduzione-con-un-ciclo-sulle-porte)

### Equivalenza del test sul contorno

Scriviamo i colori degli archi come elementi non nulli di
$\mathbb F_2^2$. A una parola di bordo $w$ associamo le sue
somme parziali $s_i$, al ritorno a zero per parità. Sono
etichette degli intervalli fra le gambe. Il colore di una
gamba è la differenza di due etichette consecutive. Il
rango zero è lo stesso nelle due rappresentazioni. Infatti
una colorazione interna propria si integra localmente
attraversando gli archi con lo XOR dei loro colori. L'integrale
lungo una curva chiusa nel disco è zero, perché è la somma
delle incidenze dei vertici interni alla curva. Viceversa,
prendere le differenze delle etichette dà i tre colori
distinti attorno a ogni vertice.

Se si esclude $c$, le gambe di colore diverso da $c$
sono i passaggi tra i due coset di $\{0,c\}$ nella parola
delle somme parziali. Un accoppiamento non incrociato di
quelle gambe è una parentesizzazione degli stessi
passaggi. Le sue regioni raggruppano gli intervalli del
contorno come nel test pubblicato. Aggiungere $c$ alle
etichette di una regione cambia precisamente i colori
agli estremi dei cammini del suo bordo. Poiché i cammini
disgiunti tagliano il disco uno alla volta, ogni sottoinsieme
di cammini si ottiene con una scelta di bit sulle regioni.
Le due enumerazioni raggiungono quindi lo stesso insieme
di parole. Si possono calcolare i ranghi direttamente
sulle gambe, come nel controllo del §4.
[Test pubblicato, algoritmi 1 e 3 dell'appendice A.1](https://arxiv.org/html/2603.24880v3#A1)

## 2. Scelta e raccordo di un taglio

Si comincia con le facce da due a quattro lati. Due archi
con la stessa coppia di facce ai lati indicano un taglio
da due. Si possono raggruppare le coppie di indici di
faccia con due passaggi di ordinamento per conteggio.
Sulle mappe senza tali tagli, la condizione
geometrica del catalogo garantisce un disco indotto
oppure una sequenza ciclica di tre, quattro o cinque
facce di taglia al più dodici, con lati comuni che
tagliano due sponde cicliche. Nel caso da cinque,
entrambe le sponde hanno almeno sette vertici.
Questo è il solo passo di copertura generale importato.
La corrispondenza con la formulazione pubblicata riguarda
le incidenze facciali e le terne attorno ai vertici.
Nel selettore basta leggere semiarchi e rotazioni.
[Corollario geometrico 3.4](https://arxiv.org/html/2603.24880v3#S3)

Si enumerano le sequenze di facce di lunghezza al più
cinque nei due versi. Una sequenza di facce distinte
definisce una curva semplice. I soli archi che attraversa
formano un taglio con entrambe le sponde connesse.
Infatti un sottoinsieme proprio non vuoto di questi
archi darebbe a qualche faccia della sequenza un unico
lato attraversato, mentre un taglio ne attraversa un
numero pari. Una visita limitata a pochi vertici da
ciascuna parte basta a scartare sponde acicliche e,
nel caso da cinque, il solo pentagono. Si sceglie in
ordine fisso dei semiarchi.

Prima di usare una chiusura si visitano le sponde. Un
eventuale ponte interno a una sponda di taglia $k$ indica
un taglio più corto. Si aggiunge il ponte alle gambe
da una delle sue parti. Entrambe portano almeno una
gamba perché la mappa è senza ponti. Per $k=3,4,5$, se entrambe
le parti del ponte portano almeno due gambe, il
lato da al più due gambe dà al più tre archi di taglio.
Se quello è un solo vertice, si usa l'altra parte,
che contiene un ciclo e ha un taglio di taglia
$k-1$. Se una parte porta una sola gamba, il suo
taglio di taglia due è ciclico. In ciascun caso il
lato opposto contiene il ciclo dell'altra sponda
originaria. Si ripete fino a sponde senza ponti o
fino al caso da due. Le gambe di ogni sponda finale
hanno attacchi distinti, salvo il caso da due
che è già gestito dal raccordo diretto. Su una sponda
connessa e senza ponti ogni cap della tabella sotto
è ammissibile.

| Gambe | Chiusura e raccordo |
|---:|:---|
| 2 | Una coppia. La parità impone lo stesso colore sulle due gambe. |
| 3 | Un vertice. La parità impone tutti i colori distinti. |
| 4 | Chiusura di una sponda con due archi, poi cap scelto dal suo testimone. |
| 5 | Chiusura di una sponda con un pentagono, poi cap scelto dalla tabella delle firme. |

Con quattro gambe, numerate $0,1,2,3$, siano $S$
la parola uniforme, $P,Q$ i tipi a due colori dei
due accoppiamenti planari e $X$ il tipo alternato.
Chiudiamo la prima sponda secondo $P$. Se la parola
è $S$, uno scambio lungo un cammino dà $P$ o $Q$.
Il rispettivo cap sulla seconda sponda ammette
esattamente $S$ e quel tipo. Se la parola è $P$ e
l'accoppiamento bicolore è $P$, uno scambio dà $S$
e si usa $P$ anche come secondo cap. Se invece
l'accoppiamento bicolore è $Q$, lo scambio dà $X$.
Si usa un albero di due vertici, ciascuno con le
due porte di una coppia di $Q$. L'albero ammette
esattamente $P$ e $X$. Basta perciò **una colorazione
ricorsiva per sponda**. Il caso da cinque ha
la stessa proprietà usando le firme dei due
colori singoli.
[Firme sulle cinque gambe](primal_five_edge_cut-v1.md)

## 3. Copertura e limite della regola

Ogni chiusura diminuisce l'ordine. Per ciascun ramo
si ripete la regola e si parte infine dai tre colori
sugli archi di $\Theta$. Sui tagli, la sponda e l'ordine
si scelgono dalla rotazione. Il cap della seconda
sponda può dipendere dai colori già ricostruiti
sulla prima. La traccia è quindi un albero di
riduzioni con una scelta deterministica alle
interfacce. I colori iniziali della mappa non
intervengono.

Ogni nodo della ricorsione costa $O(n)$ nel suo
ordine corrente, anche quando si seguono
esplicitamente i cammini. Il numero di nodi è
$O(n)$ nell'ordine iniziale. Per vederlo, due
chiamate su una chiusura di taglio sommano al
più l'ordine del padre più dieci vertici, e
ciascuna perde almeno due vertici rispetto al
padre. Sopra una soglia fissa, il potenziale
ordine meno dieci paga quindi i nodi con un
solo figlio sopra soglia e i nodi terminali.
I nodi con due figli sopra soglia sono al più
i terminali. Sotto soglia il numero di passi
resta costante. Ne segue il limite $O(n^2)$
per la regola a singola mossa.

Quando si scelgono dischi disgiunti in numero
lineare, la risalita compressa dà il passo
lineare già discusso. Sui tagli lamellari si
possono riusare testimoni di bordo invece di
rileggere gli stessi cammini nelle sponde.
Per estendere la stima lineare a tutte le mappe
serve una selezione di tagli che mantenga le
ipotesi geometriche delle chiusure e riduca
di un fattore costante gli ordini ricorsivi.
[Scambi simultanei](primal_batched_kempe-v1.md) · [Raccordo lamellare](primal_laminar_cut_assembly-v1.md)

## 4. Certificati ed esperimento riproducibile

Il selettore compila tutte le 8.200 schede. La
doppia corona di dieci esagoni si genera anche
dalla tassellazione e si ricontrollano le sue
199.291 parole nel primale. Sul testimone da
180 vertici, il selettore trova due dischi
separati del catalogo, D1777 con 25 vertici e
11 gambe, D4747 con 33 vertici e 13 gambe.
Le loro parole sono ricontrollate dal verificatore
dei ranghi. Le due chiusure riducono a 146 vertici.
Il ridotto si colora da $\Theta$ con i blocchi
già disponibili e i due dischi si reinseriscono
con la risalita simultanea. L'esperimento chiude
un solo lotto e usa la traccia esistente sul
ridotto.
[Testimone](primal_catalogue_obstruction-v1.md) · [Selettore](../../ct/experiments/primal_disk_selector.py)

Da `ct/`, indicando la cartella `D` del catalogo
alla revisione sopra, si ripetono i controlli.

```bash
../.venv/bin/python experiments/primal_disk_selector.py --certify-flat
../.venv/bin/python experiments/primal_disk_selector.py experiments/data/primal_catalogue_obstruction_1801.json --catalogue /percorso/al/catalogo/D --replay --limit 1
```
