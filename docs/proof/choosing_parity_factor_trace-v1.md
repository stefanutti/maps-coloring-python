# Scelta delle fusioni con gli stati di parità

Lo studio parte dalle [tabelle di parità](reconstruction_with_parity_signatures-v1.md).
Una fusione ordinaria impone che l’arco tolto appartenga al matching.
Dato un matching con la parità richiesta, tutte le mosse si possono
programmare in tempo lineare nel primale. Qui si danno due ostacoli a
regole di scelta più deboli e una condizione per correggere più cicli
dispari insieme. Le prove usano soltanto grafi e incidenze.

## 1. Le sole quattro tabelle raggiungibili

Un arco ammette al più una parità come arco del fattore. Se ammette
sia il matching sia il fattore, la sua parità nel fattore è uno.
Gli insiemi non vuoti sono dunque

$$
\{M\},\qquad \{F_0\},\qquad \{F_1\},\qquad \{M,F_1\}.
$$

La proprietà vale sugli archi iniziali. Una fusione ordinaria raccorda
due archi $F$ sommando le loro uniche parità. Nel digono, per lo stato
$F$ del raccordo, si sceglie un parallelo $M$ e l’altro $F$.
Se si possono scambiare i due ruoli, entrambi ammettono anche $M$
e hanno quindi parità uno. Le due scelte danno la stessa parità.
Se il raccordo ammette anche $M$, entrambi gli archi esterni ammettono
$M$ e $F$ e hanno parità uno. I due paralleli hanno uguale parità,
perché si possono chiudere entrambi come $F$. Uno dei due ammette
anche $M$, quindi la parità comune è uno. La parità del raccordo
come $F$ è $1+1+1=1$ modulo due. Questo chiude l’induzione.

## 2. Quando una mossa conserva una chiusura

Un *completamento* è un matching perfetto del grafo corrente che
rispetta gli stati ammessi e il cui complemento ha somma zero dei
bit su ogni ciclo. I bit descrivono le lunghezze dopo l’espansione.

**Fusione ordinaria.** Se la cancellazione di $e$ è strutturalmente
ammissibile, la sua tabella proietta esattamente i completamenti in
cui $e$ appartiene al matching. In ciascuno, le altre quattro
incidenze ai due estremi sono $F$ e si raccordano sommando le
parità. Inversamente, i testimoni delle tabelle sostituiscono ogni
raccordo con due segmenti $F$ e recuperano $e$ con stato $M$.
La parità dei cicli è conservata in entrambi i versi.

**Digono.** La sua riduzione proietta tutti i completamenti.
I due archi esterni hanno lo stesso stato di appartenenza al
matching. Se sono $M$, il digono è un ciclo del fattore e la
tabella verifica la sua parità. Se sono $F$, la tabella trasporta
la parità del cammino attraverso il parallelo scelto.

Si possono quindi ridurre i digoni e cancellare gli archi sicuri
che sono già obbligatori per $M$. A un vertice con due archi
obbligatori per $F$, per esempio, il terzo è obbligatorio per $M$.
Lo stesso vale per un arco che compare in tutti i matching ammessi
dalle liste ignorando i bit. Queste mosse conservano ogni completamento.
All’inizio, se esiste una colorazione di Tait, ogni prima cancellazione
singola ammissibile è possibile. Basta chiamare $M$ la classe del
colore dell’arco scelto.

Un controllo più forte della sola esistenza del matching tiene
tutti gli archi che appartengono ad almeno un complemento di un
matching ammesso dalle liste. Sia $S$ una componente di questo
sottografo. In un completamento, $F$ copre $S$ con $|S|$ archi.
Tutti gli archi con bit zero sono obbligatori per $F$. Deve valere

$$
|S|+\#\{ e\text{ con stato }F_0\text{ in }S\}\equiv 0\pmod 2.
$$

Il conteggio è lineare una volta fissato il sottografo. L’esempio
seguente passa il test anche prendendo tutti i matching ordinari.

## 3. Due fusioni sicure possono perdere tutti i completamenti

Si consideri la mappa di dieci vertici con i seguenti bordi orientati.
Ogni lista si chiude tornando al primo vertice.

$$
\begin{gathered}
(0,8,9,3),\ (8,4,5,7,9),\ (2,6,7,5),\ (6,1,3,9,7),\\
(4,2,5),\ (0,1,6,2,4,8),\ (1,0,3).
\end{gathered}
$$

Si cancelli $3$–$9$. Le due facce ai suoi lati condividono solo
quell’arco. Un taglio di due archi è attraversato da ogni bordo
facciale un numero pari di volte. Quindi $3$–$9$ è fuori dai
tagli di due e cancellarlo conserva l’assenza di ponti. La
soppressione produce $0$–$1$ e $7$–$8$, entrambi $F_0$. Il
primo passo conserva almeno un completamento. Nell’originale,
il matching $\{(3,9),(0,1),(4,8),(2,5),(6,7)\}$ ha come
complemento il ciclo $(0,8,9,7,5,4,2,6,1,3)$.

Si cancelli poi $5$–$7$. Le facce correnti $(8,4,5,7)$ e
$(2,6,7,5)$ condividono solo quell’arco, quindi anche questa
cancellazione è sicura. I raccordi sono $2$–$4$ con stato
$F_0$ e $6$–$8$ con stato $F_1$. Il secondo sostituisce il
cammino $(6,7,9,8)$, di lunghezza tre.

Restano due digoni, $0$–$1$ e $2$–$4$. In ciascuno il lato
originale ammette $M,F_1$ e il raccordo ha stato $F_0$.
Gli altri archi liberi sono $0$–$8$, $1$–$6$, $2$–$6$, $4$–$8$.
L’arco $6$–$8$ è $F_1$ obbligatorio. Un matching deve quindi
usare esattamente un lato originale dei due digoni.

| Matching ammesso dalle liste | Cicli del complemento | Somme dei bit |
| --- | --- | --- |
| $0$–$8$, $1$–$6$, $2$–$4$ originale | Digono $0$–$1$ e ciclo $(2,4,8,6)$ | $1,1$ |
| $0$–$1$ originale, $2$–$6$, $4$–$8$ | Digono $2$–$4$ e ciclo $(0,1,6,8)$ | $1,1$ |

I due matching sono disgiunti, perciò nessun arco è obbligatorio
per $M$. I tre archi obbligatori per $F$ sono disgiunti. Il
sottografo di tutti i possibili archi $F$ è connesso e il test
del §2 passa con $6+2=8$. Entrambi i matching lasciano due cicli
dispari. Il conflitto riguarda la combinazione delle scelte.

### Variante senza digoni

Sostituiamo ciascuno dei vertici $0$ e $2$ con un cubo da cui
si è tolto un vertice. Etichettando il cubo da 0 a 7 in binario
e togliendo 0, i terminali sono 1, 2 e 4. Si inserisce il
pezzo in un disco e si attaccano gli archi nell’ordine della
rotazione originaria. Le stesse cancellazioni restano sicure.
Il ridotto è semplice, perché i due lati di ciascun vecchio
digono attaccano terminali distinti.

Il pezzo bipartito ha quattro vertici da una parte e tre
dall’altra. I tre terminali sono dalla parte più grande.
Ogni matching deve quindi usare esattamente un arco esterno
del pezzo, e proietta un matching del ridotto precedente.
Ogni ciclo del fattore che passa nel pezzo usa un cammino di
lunghezza pari fra gli altri due terminali. Le parità della
tabella rimangono quelle indicate.

Fissando il terminale 4 come esterno $M$, i tre matching interni
sono $(13,26,57)$, $(15,23,67)$ e $(15,26,37)$. Per gli altri
terminali si permutano le coordinate del cubo. Nessun arco interno
compare in tutti e tre. Gli archi interni fuori da tutti e tre
sono soltanto i due incidenti al terminale scelto. Nei due matching
del ridotto precedente il terminale scelto cambia in entrambi
i pezzi. Ne risultano 18 matching ordinari, con gli stessi tre
archi $F$ obbligatori e nessun $M$ obbligatorio. Tutti mantengono
due cicli dispari.

### Variante su una sola onda pari

I seguenti bordi danno una mappa semplice di 14 vertici.

$$
\begin{gathered}
(0,12,13,11,7,2,4),\ (12,6,13),\ (6,10,11,13),\ (10,1,7,11),\\
(1,10,6,12,0,8,9),\ (8,3,9),\ (0,4,5,3,8),\ (4,2,5),\ (2,7,1,9,3,5).
\end{gathered}
$$

Si cancella $2$–$4$ fra l’eptagono e il triangolo, ottenendo
l’esagono attivo $(0,12,13,11,7,5)$. Si cancella poi $7$–$11$
fra quell’esagono e il quadrilatero $(10,1,7,11)$. In ciascun
caso le facce condividono un solo arco. Gli stati rimangono
semplici. Dopo il primo passo è ancora possibile il matching
originale
$\{(0,12),(1,7),(2,4),(3,5),(6,13),(8,9),(10,11)\}$,
il cui complemento è un ciclo di 14.

Dopo il secondo passo gli obblighi nuovi sono $0$–$5$ e
$10$–$13$ con stato $F_0$, e $1$–$5$ con stato $F_1$.
Al vertice 5 è quindi obbligatorio $3$–$5$. Il vertice 13
deve accoppiarsi a 6 o a 12, perché $10$–$13$ è $F_0$.
Nel primo caso 10 si accoppia a 1 e 12 a 0, quindi 8 a 9.
Nel secondo caso 6 si accoppia a 10, 0 a 8 e 1 a 9.

| Matching | Cicli del fattore | Somme dei bit |
| --- | --- | --- |
| $(0,12),(1,10),(3,5),(6,13),(8,9)$ | $(0,5,1,9,3,8)$ e $(6,10,13,12)$ | $1,1$ |
| $(0,8),(1,9),(3,5),(6,10),(12,13)$ | $(3,8,9)$ e $(0,5,1,10,13,6,12)$ | $1,1$ |

Tutti i possibili archi $F$ formano il grafo senza $3$–$5$,
ancora connesso. Il test delle componenti passa con $10+2=12$.
La sola prosecuzione di un’onda pari, anche accompagnata dal
controllo del matching e delle componenti, può perdere tutti
i completamenti alla seconda fusione.

## 4. Scelta lineare delle mosse una volta fissato il matching

Dato un matching perfetto $M$, anche con complemento dispari,
si contraggono i cicli del fattore nel quoziente $H$. Un arco
del matching attraversa un taglio di $H$ se e solo se attraversa
il corrispondente taglio fra unioni di cicli del primale. Il
quoziente è connesso e senza ponti. Può avere cappi e vertici
di articolazione.

Si fissa un ciclo guida $r$ e si calcola una decomposizione in
orecchie di $H$, ammettendo anche orecchie chiuse e cappi.
Si fa una DFS da $r$. Si percorrono gli archi fuori dall’albero
dall’antenato al discendente, in ordine di scoperta dell’antenato.
Si risale poi l’albero fino al primo vertice già aggiunto.
Un vertice non radice è già aggiunto quando si elaborano i suoi
archi. Infatti, poiché l’arco che lo collega al padre non è un
ponte, esiste un arco fuori dall’albero fra il suo sottoalbero
e un antenato stretto. È stato elaborato prima, e ogni risalita
conserva la chiusura dell’insieme dei vertici aggiunti rispetto
agli antenati. Ogni arco di albero viene risalito una volta.
Si usa la stessa costruzione della
[riduzione a Θ](wave_to_theta_from_colored_cycles-v2.md#calcolo-delle-orecchie)
sul quoziente dei cicli.

Ogni prefisso non vuoto di orecchie è connesso e senza ponti,
perché aggiunge un ciclo o un cammino fra due vertici già
collegati. Normalizziamo ogni prefisso sopprimendo i vertici
di grado due diversi da $r$. Nel prefisso normalizzato l’ultima
orecchia è un solo arco. Al ritorno si cancella quell’arco
e si sopprimono i vertici diversi da $r$ che tornano di grado
due. Il primo prefisso normalizzato è il solo $r$ con un
cappio, che nel primale è $\Theta$.

Nel primale, cancellare un arco del quoziente significa
cancellare l’arco $M$ e sopprimere i due estremi sui loro cicli.
Sopprimere un vertice di grado due del quoziente significa
ridurre un digono del fattore. I cicli superstiti restano
chiusi, e gli archi fra cicli conservano la mancanza di ponti
del quoziente. DFS, normalizzazione e raccordi costano $O(n)$
in totale, a parte i controlli globali facoltativi.

Se il matching è un completamento, questa costruzione
produce una traccia compatibile. Le parità del testimone sono
conservate a ogni raccordo e a ogni ciclo chiuso. L’argomento
vale anche da uno stato già compresso con liste e bit.
Se il fattore iniziale è dispari, le scelte dei digoni possono
qualche volta produrre un matching diverso e un fattore pari.
Il quoziente garantisce sempre la validità strutturale.

## 5. Cambiare il matching prima di impegnare un arco

Un arco libero può cambiare stato con uno scambio su un ciclo
alternato. Per un insieme di candidati la cui lunghezza totale
è lineare, si possono calcolare in tempo lineare le variazioni
del numero di cicli dispari. Si ordinano gli archi da togliere
su ciascun ciclo del fattore. Fra due tagli consecutivi si
conserva solo la parità del segmento. Si aggiungono quindi
gli archi che entrano nel fattore e si contano i nuovi cicli
sui segmenti raccordati. Un ciclo evitato conserva la sua parità.

Il prototipo prova i bordi facciali alternati e due insiemi di
circuiti ottenuti appaiando i quattro semiarchi del fattore
attorno a ciascun arco $M$. I due appaiamenti collegano sempre
un estremo dell’arco $M$ all’altro. In ciascun insieme gli
archi del fattore sono percorsi una sola volta. Si scartano
i circuiti che usano due volte lo stesso arco $M$. I bordi
facciali usano ogni arco al più due volte. Il costo di un
giro di queste prove è perciò lineare.

### Un caso in cui nessun ciclo alternato migliora da solo

La seguente mappa ha 18 vertici.

$$
\begin{gathered}
(0,16,17,5),\ (16,11,2,6,7,17),\ (4,14,15,5,17,7),\ (14,9,3,15),\\
(0,12,13,10,11,16),\ (12,1,13),\ (10,8,2,11),\ (2,8,9,14,4,6),\\
(8,10,13,1,3,9),\ (6,4,7),\ (1,12,0,5,15,3).
\end{gathered}
$$

Si parta da $M_0$ con archi
$(0,12),(1,3),(2,6),(4,14),(5,15),(7,17),(8,9),(10,13),(11,16)$.
Il complemento ha lunghezze $3,3,4,4,4$. Per controllare a mano
tutti i matching si sceglie ogni volta il vertice libero di
indice minimo, lo si accoppia a ciascuno dei vicini ancora
liberi e si prosegue sui vertici rimasti. La tabella raggruppa
i 19 risultati per l’arco incidente a 0 e per il numero di
cicli nella differenza simmetrica con $M_0$.

| Vicino di 0 nel matching | Numero di cicli nella differenza | Lunghezze del complemento e molteplicità |
| ---: | ---: | --- |
| 5 | 1 | $(3,4,11)$ una volta, $(9,9)$ due volte |
| 5 | 2 | $(18)$ due volte |
| 12 | 0 | $(3,3,4,4,4)$ una volta |
| 12 | 1 | $(3,4,11)$ quattro volte, $(9,9)$ due volte |
| 12 | 2 | $(18)$ due volte |
| 16 | 1 | $(3,4,11)$ una volta, $(9,9)$ due volte |
| 16 | 2 | $(18)$ due volte |

Uno scambio singolo produce esattamente una delle righe con
un ciclo nella differenza. Tutti e 12 gli esiti lasciano
due cicli dispari e aumentano anche la somma delle loro
lunghezze. Per uscire si può scambiare prima lungo
$(0,5,15,14,4,7,17,16,11,10,13,12)$, ottenendo due cicli
di nove. Sul matching così ottenuto si scambia lungo
$(1,3,15,14,9,8,2,6,4,7,17,16,11,10,13,12)$, ottenendo
un ciclo di 18. Questo esclude un criterio di progresso che
richieda di diminuire il numero di cicli dispari a ogni
singolo scambio.

### Una condizione costruttiva con più quadrati

Un quadrato alternato i cui due lati $F$ stanno su cicli
distinti del fattore fonde quei due cicli. La parità del
ciclo fuso è la somma delle due parità. In uno stato con
liste, basta che tutti e quattro gli archi del quadrato
siano liberi, così il passaggio da $M$ a $F$ e viceversa
rispetta le liste e i cambiamenti di parità si compensano.

Si prendano quadrati disgiunti per vertici. Li si consideri
come archi fra i cicli del fattore che collegano. Per ogni
albero di questo grafo, eseguire tutti i suoi scambi produce
un solo ciclo con la somma delle parità dei nodi. Quando si
tratta un lato dell’albero, i suoi estremi appartengono ancora
a gruppi distinti. I quadrati rimasti conservano le incidenze
perché sono disgiunti. Se ogni albero contiene un numero pari
di nodi dispari, il risultato è un fattore pari.

Si trovano tutti i quadrati alternati con un numero costante
di visite per arco in un cubico. Il prototipo sceglie
deterministicamente quadrati disgiunti e poi una foresta
ricoprente dei collegamenti risultanti. Applica la foresta
nelle componenti che perdono almeno due cicli dispari.
Il passo costa $O(n)$. Su due pentagoni collegati da traverse
ai due blocchi consecutivi del ciclo centrale di dieci vertici,
due quadrati singolarmente neutri producono insieme un ciclo
di venti. Il ritorno da $\Theta$ restituisce una colorazione
di Tait.

## 6. Riscontro sugli oracoli

| Matching usato per scegliere la traccia | Mappe | Esito |
| --- | ---: | --- |
| Una classe dell’oracolo, scelta in modo che l’arco iniziale stia nel fattore | 151 | 151 tracce compatibili e colorazioni verificate al ritorno |
| Lo stesso matching, dopo uno scambio che introduce cicli dispari | 151 | 6 tracce compatibili senza altri scambi di preparazione |
| Matching calcolato dalle sole incidenze, poi miglioramenti singoli in gruppi disgiunti | 5 | I cicli dispari scendono complessivamente da 968 a 666. Le cinque tracce restano incompatibili |

Nel primo gruppo la riduzione fa 1.213.413 mosse. Di queste
404.962 tolgono archi fra due cicli distinti, usando quindi
anche stati intermedi di parità dispari. Nel secondo gruppo
le 6 colorazioni provengono dalle scelte alternative dei
digoni nella traccia. Ho confrontato 1.029 predizioni di
uno scambio singolo sulla prima mappa con il ricalcolo
indipendente di tutti i cicli del fattore modificato.

Da `ct/`, per ripetere

```bash
../.venv/bin/python experiments/factor_guided_trace.py \
  maps_3000_maps_of_8000_faces.colored.planar --seed oracle --check-every 1000
../.venv/bin/python experiments/factor_guided_trace.py \
  maps_3000_maps_of_8000_faces.colored.planar --seed odd-oracle --check-every 1000
../.venv/bin/python experiments/factor_guided_trace.py \
  maps_3000_maps_of_8000_faces.colored.planar --seed blind --first 1 --last 5 --rounds 32
```

Il ramo `--seed blind` usa un calcolo ordinario del matching e
ignora le colonne dei colori. Il tempo lineare riguarda la
costruzione e il ritorno della traccia una volta noto un
completamento, e ciascuna visita dei candidati separatamente.

Il passo aperto è scegliere un arco strutturalmente sicuro
che appartenga ad almeno un completamento prima di fissarlo
in $M$, oppure cambiare la scelta di matching conservando
un testimone di parità con costo totale lineare. Il caso del §3 esclude la sola
fattibilità del matching anche con il controllo delle
componenti. Il caso del §5 esclude una discesa stretta
che usa un singolo ciclo alternato per passo.

Lo studio successivo tratta [più fasi aperte di matching](matching_phases_for_parity_trace-v1.md).
Dimostra anche che uno stato ancora compatibile può richiedere
una fusione fra facce di parità diversa.
