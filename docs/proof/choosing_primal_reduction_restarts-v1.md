# Scelta della riduzione nel primale e riavvio dalla mappa originale

Per una mappa cubica sferica connessa, senza cappi e senza ponti, una
riduzione può scegliere un arco, una faccia intera o un disco formato da
più facce. Le tre scelte impongono condizioni diverse alla ricostruzione.
Qui confronto le partenze per arco con una riduzione per blocchi che
verifica l'estensione da qualunque Tait-colorazione del ridotto.

Ogni tentativo riceve di nuovo la mappa originale, compresa la rotazione
degli archi a ogni vertice. Un conflitto di parità o l'assenza di un blocco
ammissibile chiude il tentativo. Il successivo ha una nuova traccia e può
eliminare per primi altri archi o intere regioni. Le scelte usano incidenze
del primale. Le colorazioni del file oracolo servono al controllo separato
con un matching dato. [Script del confronto](../../ct/experiments/compare_primal_starts.py)

## 1. Partenze da archi

Le orecchie conservano un arco di ancoraggio. Ho provato l'arco di
etichetta minima, un arco della faccia più piccola, un arco della faccia
più grande e il contorno pari di due pentagoni adiacenti con un solo lato
in comune. Per quest'ultimo parto da un arco sul contorno esterno e uso
come secondo ciclo il pentagono che lo contiene. In assenza della coppia
uso una faccia pari, se presente.

Per cambiare anche l'ordine effettivo delle cancellazioni, ho provato tre
regole che ricalcolano la prossima faccia dopo ogni mossa. La prima cerca
un arco ammissibile nella faccia più piccola, la seconda privilegia il suo
vicino più grande, la terza parte dalla faccia più grande. Un arco è
ammissibile se le due facce che lo contengono non hanno altri lati comuni.
Una volta cancellato l'arco le due facce si fondono. Ogni altro lato che
esse condividevano diventerebbe incidente due volte alla faccia fusa,
quindi un ponte. Le soppressioni dei vertici di grado due preservano
l'assenza di ponti.

Ho inoltre scelto l'ancoraggio dopo la pulizia delle facce piccole, usando
un vertice di curvatura positiva di S5 o l'arco centrale di un diamante.
Il diamante si riconosce percorrendo i quattro pentagoni nel primale.
La curvatura totale garantisce che una mappa pulita abbia almeno un vertice
di uno dei sette tipi positivi. Il test di parità resta da fare per la
traccia che ne risulta. [I sette tipi geometrici](../algorithm-unavoidable-sets-method.md#2-perché-i-sette-tipi-sono-inevitabili) · [Invariante verificato](reconstruction_with_parity_signatures-v1.md)

| Regola | Prima mossa in conflitto, minimo / mediana / massimo | Colorate |
|---|---:|---:|
| Orecchie, arco per etichetta | 2 / 8 / 83 | 0 / 151 |
| Orecchie, faccia minima | 2 / 8 / 51 | 0 / 151 |
| Orecchie, faccia massima | 2 / 8 / 44 | 0 / 151 |
| Orecchie, ciclo pari | 2 / 9 / 52 | 0 / 151 |
| Cancellazione, prima faccia piccola ammissibile | 3 / 7 / 28 | 0 / 151 |
| Cancellazione, faccia piccola verso il vicino maggiore | 2 / 2 / 7 | 0 / 151 |
| Cancellazione, prima faccia grande ammissibile | 2 / 3 / 13 | 0 / 151 |
| Orecchie su mappa pulita, angolo positivo | 2 / 8 / 36 | 0 / 151 |
| Orecchie su mappa pulita, centro del diamante | 2 / 9 / 50 | 0 / 151 |
| Quoziente dei cicli con un matching dai colori oracolo | — | 151 / 151 |

Le 151 mappe di `maps_3000_maps_of_8000_faces.colored.planar` hanno tutte
facce di taglia minima cinque. Perciò su questo file la pulizia iniziale
lascia intatta la mappa. La pulizia incide quando si ripete dopo ciascun
blocco o quando la mappa di ingresso contiene già facce piccole.

## 2. La pulizia ripetuta come riduzione per facce intere

Si esauriscono nell'ordine digoni, triangoli e quadrati, ricalcolando le
facce dopo ogni mossa e fermandosi su Θ. Un digono si sostituisce con un
arco, un triangolo si contrae a un vertice, un quadrato si sostituisce con
due archi che accoppiano le quattro estremità esterne in coppie consecutive
nel loro ordine ciclico. L'eliminazione di un triangolo equivale a
cancellarne un lato e sopprimerne gli estremi. Due lati adiacenti di una
faccia non possono formare un taglio di due archi in una mappa cubica
senza ponti, perché in quel caso il terzo lato incidente al loro vertice
comune sarebbe un ponte.

Per un quadrato si prova uno dei due accoppiamenti planari. Tolte le facce
più piccole, un quadrato facciale è privo di corde. Una corda congiungente
due vertici opposti dividerebbe l'esterno in due regioni, ciascuna con
un solo arco disponibile dalla faccia verso quella regione. Ogni regione
popolata da altri vertici produrrebbe un ponte. Se l'esterno del quadrato
ha due componenti, ciascuna ha due estremità e c'è un accoppiamento che
fa attraversare entrambe le coppie. Se è connesso, i suoi ponti che
separano le estremità (1+3) sono chiusi da entrambi gli accoppiamenti.
I ponti (2+2) danno al più una bipartizione, poiché i tagli dell'albero
dei ponti sono compatibili. Si sceglie un accoppiamento che la attraversa.

Il reinserimento è costante per faccia. Scritti i colori come gli elementi
non nulli di $\mathbb F_2^2$, sia $s_i$ lo XOR dei primi $i$ colori
sulle gambe esterne della faccia. La somma totale è zero. Ai lati si
assegnano in ordine $x\oplus s_i$, scegliendo $x$ non nullo fuori
dalle somme parziali. Nel digono le due gambe hanno colore uguale, nel
triangolo i tre colori sono distinti e nel quadrato sono uguali a coppie
adiacenti per costruzione. In ciascun caso si incontrano al massimo due
somme parziali non nulle, quindi si trova $x$.

## 3. Due blocchi interamente nel primale

Il diamante di Birkhoff ha quattro pentagoni, dieci vertici sul bordo e
due interni. I vertici interni sono collegati. Percorrendo il bordo da
$0$ a $9$, il primo ha due archi verso $0,3$, il secondo verso
$5,8$. Le altre sei posizioni hanno ciascuna una gamba esterna.
Allungando di un lato una delle due facce interne adiacenti all'arco
centrale si ha una faccia esagonale al posto di un pentagono e sette
gambe. Si verifica che il contorno formi un disco con tutti i vertici
previsti e che le gambe vadano davvero fuori dal blocco.
[Descrizione storica del diamante](https://doi.org/10.1090/noti2781)

Si toglie il blocco e si chiude l'esterno. Per sei estremità si provano i
cinque accoppiamenti planari con tre archi. Per sette si provano le 21
chiusure planari con due archi e un nuovo vertice cubico che raccoglie tre
estremità. Si accetta il primo ridotto connesso, sferico e senza ponti o
cappi. Entrambe le mosse tolgono dodici vertici. Si ripete la pulizia e
si ricomincia dal prossimo blocco del ridotto.

### Esistenza di una chiusura strutturale

Tolto il disco, ogni componente esterna tocca almeno due estremità,
altrimenti la mappa di partenza aveva un ponte. In una componente, ogni
ponte separa due insiemi non vuoti di estremità. I tagli così ottenuti
sono compatibili, perché sono indotti da archi dell'albero dei ponti.
Inoltre due componenti disgiunte, o due parti disgiunte di una componente
separata da un ponte, non possono collegare estremità che si alternano
sul bordo del disco. Due gambe sullo stesso vertice esterno sono separate
dal resto dal suo unico arco esterno rimasto, salvo il caso di un vertice
isolato che porta tre gambe.

Se l'esterno è connesso e ha sei estremità, sono da evitare solo le coppie
di estremità che formano il lato piccolo di un taglio $2+4$. Sono
intervalli di due estremità, disgiunti a due a due. Si completano tali
coppie in un accoppiamento non incrociato e poi si ruota l'accoppiamento di
una posizione. Una corda e la sua preimmagine sotto questa rotazione
avrebbero un estremo comune o si incrocerebbero. L'accoppiamento ruotato
evita quindi tutte le coppie proibite.

Con sette estremità e l'esterno connesso, il lato piccolo di un taglio ha
taglia al più tre. Un taglio a due estremità proibisce al massimo cinque
chiusure, quelle che usano quella coppia. Un taglio a tre ne proibisce al
massimo due, quelle che usano quella terna come stella. Ci sono al massimo
tre tagli piccoli di taglia due e due di taglia tre, perché lati piccoli
distinti della stessa taglia sono disgiunti. Quindi ne vengono proibite
al più $3\cdot 5+2\cdot 2=19$ su 21.

Con due componenti, le estremità di ciascuna sono consecutive nel loro
insieme. Per $3+3$ si collegano tutte le estremità fra componenti in
ordine inverso. Per $2+4$, si lasciano due estremità consecutive della
componente da quattro collegate fra loro e si collegano le altre due alla
componente da due. Fra le tre coppie consecutive possibili almeno una
evita il taglio $2+2$ della componente da quattro, se esiste. Per
$2+5$ si lascia la stella su tre estremità consecutive della componente
da cinque. Fra le tre terne possibili almeno una evita i tagli $2+3$,
perché i loro lati da due sono disgiunti. Per $3+4$, numerando le due
componenti $012$ e $3456$, si usa la stella $234$ con gli archi
$06,15$. In ogni caso ogni parte di una componente separata da un ponte
rimane collegata al resto attraverso la chiusura. Anche gli archi aggiunti
appartengono a cicli.

Per $2+2+2$ si ruota di una posizione l'accoppiamento dato dalle
componenti originarie. La chiusura collega così le tre componenti in
ciclo. Per $2+2+3$ ciascuna coppia esterna cade in uno degli intervalli
fra le tre estremità della terza componente, per non alternarsi con esse.
Restano tre casi a meno di rotazione e riflessione. La stella tocca tutte
le componenti e gli altri due archi collegano quella da tre a ciascuna
delle altre due.

| Componenti esterne | Stella | Coppie |
|---|---|---|
| $01,23,456$ | $125$ | $34,60$ |
| $03,12,456$ | $016$ | $25,34$ |
| $01,236,45$ | $034$ | $12,56$ |

In ambedue i casi con tre componenti la parte della chiusura esterna a
una componente collega le altre due. Ogni ponte interno a una componente
viene quindi aggirato attraverso la chiusura, e le nuove connessioni
stanno su cicli. Questo argomento vale per il disco e il suo contorno,
indipendentemente dalla colorabilità.

### Il certificato del reinserimento

Per la parità del taglio, le molteplicità dei tre colori sulle gambe
sono tutte pari per il diamante, tutte dispari per la variante con
l'esagono. A meno di rinominare i colori le parole ammissibili sono 31
e 91. Il rango zero comprende le parole che si estendono sugli archi
interni del blocco. Si ottiene provando i colori sugli archi del solo
blocco con il vincolo locale di tre colori distinti.

Per una parola ancora senza rango, si prova una coppia di colori. I
cammini bicolori dell'esterno accoppiano in modo non incrociato le
estremità di quei due colori. Il rango successivo è giustificato quando,
per ogni possibile accoppiamento, c'è un sottoinsieme dei suoi cammini
da scambiare che produce una parola di rango già assegnato. Il calcolo
finito nel primale dà la seguente tabella.

| Blocco | Rango 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Diamante | 16 | 5 | 2 | 4 | 3 | 1 | — |
| Tre pentagoni e un esagono | 39 | 7 | 6 | 9 | 12 | 11 | 7 |

Nel reinserimento si seguono i veri cammini esterni per la coppia
certificata e si sceglie il primo sottoinsieme che abbassa il rango.
I cammini della coppia sono disgiunti. Ciascun giro conserva la
Tait-colorazione esterna. Al rango zero si inserisce l'estensione
registrata. La prova usa le rotazioni e gli scambi sugli archi. Il limite
è di cinque giri per il diamante e sei per la variante, anche se
l'esterno è formato da più componenti. [Certificato riproducibile](../../ct/experiments/birkhoff_primal_patch.py)

## 4. Risultati delle riduzioni e dei riavvii

La regola mista colora **151 mappe grandi su 151**. In tutte le esecuzioni
i colori forniti dal file sono stati scartati al caricamento. Come primo
blocco si usa la prima occorrenza ammissibile nell'ordine degli archi del
file. La prima sostituzione seguita dalla pulizia toglie da 6 a 120 facce,
con mediana 17. Sulla prima mappa ho rifatto l'intera riduzione partendo
anche dalla decima e dalla centesima occorrenza. Le tre partenze tolgono
rispettivamente 20, 30 e 15 facce prima di scegliere il blocco successivo,
e tutte e tre ricostruiscono una Tait-colorazione da Θ.

Sulle prime cinque mappe grandi la strategia con i soli diamanti si ferma
dopo la pulizia, con rispettivamente 2.936, 2.937, 2.879, 2.707 e 3.561
facce. Riprendendo ciascuna mappa dall'inizio e ammettendo anche il blocco
con un esagono, tutte e cinque arrivano a Θ. La modalità `restart` con
`--try-diamonds` riproduce il passaggio da cancellazioni singole a soli
diamanti e poi ai due blocchi. In ogni risalita si verifica che la
struttura iniziale sia ripristinata e che ogni vertice abbia i tre colori.

Le due mappe `waterworld-2` e `waterworld-5` partono con facce piccole.
La prima pulizia le porta rispettivamente da 6.635 a 6.558 facce e da
7.860 a 7.793. La riduzione mista da quel punto arriva a Θ e la risalita
verifica la colorazione in entrambi i casi.

Un caso in cui occorre un metodo diverso è l'icosaedro troncato. Ha 32
facce, dodici pentagoni isolati e venti esagoni. La cancellazione da faccia
piccola si blocca per la parità alla quarta mossa. I due tentativi per
blocchi si fermano subito perché non si trovano le configurazioni.
Il riavvio col matching deterministico e le orecchie del quoziente dei
cicli trova un fattore pari e ricostruisce da Θ in 29 mosse. Il matching
si calcola sugli archi originali senza assegnare colori in anticipo.

Da `ct/` si possono ripetere il confronto, il test su tutti gli oracoli
scartando i colori e il riavvio esplicito sulle prime cinque mappe.

```bash
../.venv/bin/python experiments/compare_primal_starts.py maps_3000_maps_of_8000_faces.colored.planar
../.venv/bin/python experiments/compare_primal_starts.py maps_3000_maps_of_8000_faces.colored.planar --mode patches
../.venv/bin/python experiments/compare_primal_starts.py maps_3000_maps_of_8000_faces.colored.planar --mode restart --try-diamonds --last 5
```

## 5. Che cosa manca per il caso generale

Le due configurazioni sono riducibili nel primale. L'icosaedro troncato
mostra che esaurire i quadrati non assicura la presenza di una delle due.
Il fatto che un vertice di curvatura positiva esista dà candidati, ma non
un certificato di reinserimento per almeno uno di essi. Il quoziente del
fattore è una via indipendente. Resta aperto come ottenere sempre una
traccia compatibile a partire da un matching calcolato senza colori.

La pulizia si ricostruisce in tempo lineare. Per la parte a blocchi la
risalita costa $O(n+L)$, dove $L$ è il totale dei segmenti di cammino
esterno visitati. Sulle 151 mappe grandi si sono visitati da 789.974 a
1.487.030 semiarchi, con mediana 1.133.662. I cammini di un giro sono
disgiunti e ogni blocco richiede al più sei giri. Questo dà il limite
$O(n^2)$ per una traccia conclusa e lascia aperto un limite lineare su
$L$. Anche la scelta sperimentale dei blocchi usa scansioni globali del
ridotto. La copertura di tutte le mappe e il limite lineare rimangono
condizioni separate della dimostrazione cercata.

Il seguito dimostra la copertura dei fullereni e dei nuclei con facce
grandi distanti, costruisce una famiglia di tracce quadratiche e
verifica una visita adattiva. [Copertura e costo dei cammini nel primale](primal_coverage_and_kempe_cost-v1.md)
