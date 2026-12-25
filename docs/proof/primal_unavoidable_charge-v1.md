# Facce dispari e angoli misti inevitabili nel primale

In una mappa cubica sferica connessa, senza cappi né ponti, con
al più quattro facce dispari, si possono scegliere digoni e quadrati
fino a raggiungere Θ oppure una mappa con quattro triangoli e tutte
le altre facce esagonali. I reinserimenti di digoni e quadrati sono
locali. Nel secondo caso la rotazione ai vertici determina una
Tait-colorazione per propagazione. Il matching di un colore dà
anche una traccia compatibile fino a Θ. Il reinserimento è diretto.
Nel nucleo di girth almeno cinque senza esagoni e senza diamanti di
Birkhoff, il §5 forza un angolo di taglie $(5,5,h)$ con $7\le h\le10$.
La famiglia del §6 raggiunge la soglia anche con i vincoli sui tagli
ciclici del nucleo.

## 1. La scelta del quadrato

Il bordo di una faccia è semplice. In un cubico due angoli dello
stesso vertice condividono un arco. Una faccia ripetuta a un vertice
avrebbe quindi entrambi i lati di un arco, che sarebbe un ponte.
In particolare le facce esterne a due lati consecutivi di un
quadrato sono distinte. Il quadrato non ha corde. Una corda fra
vertici opposti dividerebbe il disco esterno in due regioni, ciascuna
con una sola uscita dal quadrato. Quell'uscita sarebbe un ponte.
Una corda fra vertici consecutivi è esclusa dopo aver tolto tutti
i digoni. Due archi paralleli in un cubico senza ponti delimitano
un digono da almeno un lato. Altrimenti ciascuno dei due dischi
avrebbe una sola uscita dagli estremi degli archi paralleli.

Numeriamo i lati del quadrato $s_0,s_1,s_2,s_3$ e indichiamo con
$F_i$ la faccia esterna a $s_i$. La cancellazione simultanea di
$s_1,s_3$ conserva connessione e assenza di ponti **se e solo se**
$F_1,F_3$ sono distinte e non condividono un arco. Infatti, se la
cancellazione disconnette o crea un ponte, c'è un taglio della mappa
iniziale che contiene almeno uno dei lati cancellati e al più un
altro arco rimasto. Ogni bordo di faccia attraversa un taglio un
numero pari di volte. Se il taglio contenesse solo uno dei due lati
cancellati, dovrebbe contenere anche $s_0$ o $s_2$ per la parità sul
quadrato. La faccia esterna del lato cancellato incontrerebbe allora
il taglio una sola volta. Il taglio contiene perciò entrambi i lati
cancellati. Se ha solo due archi, la parità impone $F_1=F_3$.
Se ne ha tre e $F_1\ne F_3$, il terzo è un lato comune a $F_1,F_3$.

Viceversa, un contatto fra $F_1,F_3$ permette di congiungere i punti
medi di $s_1,s_3$ fuori dal quadrato, attraversando soltanto un
eventuale arco comune. Richiudendo la curva dentro il quadrato si
ottiene un taglio che, dopo la cancellazione, ha al più un arco.
Le due sponde contengono ciascuna due dei vertici del quadrato.
Se anche $F_0,F_2$ fossero uguali o adiacenti, una seconda curva
nel disco esterno collegherebbe i punti medi di $s_0,s_2$.
Le due curve nel disco esterno userebbero interni di facce distinti
e lati comuni distinti. I loro estremi si alternano sul bordo del
disco, quindi le curve devono incontrarsi. Ne segue che almeno una
delle due coppie opposte si può cancellare.

Sopprimiamo i quattro vertici di grado due dopo aver cancellato
$s_1,s_3$. Le quattro gambe del quadrato sono così raccordate a
coppie presso $s_0$ e $s_2$. La soppressione conserva la rotazione,
la connessione e l'appartenenza di ogni arco a un ciclo. Un cappio
nel cubico risultante renderebbe il terzo arco al suo vertice un
ponte. Un quadrato senza corde lasciava almeno due vertici fuori,
quindi il ridotto ha almeno due vertici.

Con i colori $x,y$ dei due raccordi si reinseriscono le gambe
nell'ordine $x,x,y,y$. Rappresentiamo i colori con i tre elementi
non nulli di $\mathbb F_2^2$. Scegliamo $t$ diverso da $x$ e $y$.
Assegniamo $t$ a $s_1,s_3$, $t\oplus x$ a $s_0$ e $t\oplus y$ a
$s_2$. Ogni vertice ha tre colori distinti.

Per un digono diverso da Θ si collegano le estremità delle sue
due gambe. L'esterno è connesso, perché ogni componente deve
ricevere almeno due gambe. Ogni ponte dell'esterno separa le due
gambe, perché sarebbe altrimenti un ponte anche nella mappa
iniziale. Le due estremità sono distinte, perché un vertice che
riceve entrambe avrebbe un solo arco verso il resto e questo arco
sarebbe un ponte. Il raccordo aggira tutti i ponti esterni e sta
su un ciclo. Al ritorno si copia il colore del raccordo sulle
gambe e si assegnano gli altri due colori ai paralleli.

## 2. Vincolo sulle facce dispari

I due contorni esterni al digono si accorciano di due lati. Nella
riduzione del quadrato le due facce $F_1,F_3$ e il quadrato si
fondono. La faccia risultante ha taglia $|F_1|+|F_3|-4$ dopo le
soppressioni. Le facce $F_0,F_2$ perdono due lati ciascuna, o
quattro in tutto se coincidono. Infatti al posto delle due gambe
e di un lato del quadrato passa un solo raccordo. Anche il
contorno fuso perde sei occorrenze fra gambe e lati cancellati
dai raccordi e ne acquista due. Le altre facce conservano la
taglia. Il numero di facce dispari può soltanto diminuire o restare
costante.

Quando mancano digoni e quadrati, le facce pari hanno taglia almeno
sei e le dispari almeno tre. Per Eulero,

$$12=\sum_F(6-|F|)\le3\,\#\{F: |F|\text{ dispari}\}\le12.$$

Le uguaglianze impongono quattro triangoli e solo esagoni per le
altre facce.

## 3. Propagazione quando ogni taglia è multipla di tre

Numeriamo gli archi incidenti a ogni vertice $v$ in ordine ciclico
con $i_v(e)=0,1,2$ in $\mathbb Z/3\mathbb Z$, usando lo stesso
verso su tutta la sfera. Cerchiamo un valore $x(v)$ per vertice.
Su un arco orientato $e=uv$ imponiamo

$$x(v)-x(u)=i_u(e)-i_v(e).$$

Lungo un bordo facciale orientato, la somma dei membri destri è
la somma, a ogni vertice, della differenza fra l'indice dell'arco
in uscita e quello in entrata. Tutte le differenze valgono $1$
oppure tutte $-1$, secondo il verso. La somma è zero modulo tre
per ogni faccia. Su un ciclo semplice si sommano i bordi delle
facce di una sponda. Gli archi interni si cancellano due a due.
Ogni passeggiata chiusa si scompone in cicli e ritorni lungo uno
stesso arco, dunque anche su di essa la somma è zero.

Fissato un valore a un vertice, una visita del grafo determina
tutti gli altri. Il colore di $e$ è $x(u)+i_u(e)=x(v)+i_v(e)$.
I tre colori a un vertice sono distinti. Nel terminale dato da
Eulero i triangoli e gli esagoni rispettano l'ipotesi. Fissando
uno dei colori come matching, la costruzione con orecchie dei
cicli dà una traccia fino a Θ e il complemento pari permette
di leggere i colori in risalita. [Traccia e costo lineare](choosing_parity_factor_trace-v1.md#4-scelta-lineare-delle-mosse-una-volta-fissato-il-matching)

## 4. Costo della scelta e del reinserimento

Quando mancano i digoni e ci sono $s>0$ quadrati, almeno un
quadrato ha un vicino di taglia al più dodici. Supponiamo il
contrario. Le $4s$ incidenze lungo i quadrati terminano su facce
di taglia $d\ge13$, per cui $d-6\ge7d/13$. Indichiamo con $U$
la somma dei deficit $d-6$ di tutte queste facce. I contributi
positivi delle facce dispari sommano al più dodici. Da Eulero
segue allora

$$12\le12+2s-U\le12+2s-\frac{28s}{13}<12.$$

Per scegliere il raccordo si prova la coppia opposta che contiene
il vicino piccolo. Si percorrono al più dodici lati per sapere
se l'altra faccia è la stessa oppure è adiacente. Se il test
fallisce va usata l'altra coppia. Il risultato del §1 ne garantisce
l'ammissibilità.

Le liste di rotazione e dei contorni, con puntatori ai due versi
di ciascun arco, permettono di rifare localmente i raccordi.
Si memorizza la taglia per faccia. Dopo una mossa si aggiornano
le taglie e si accodano i digoni creati, i quadrati con un vicino
piccolo creati e i quadrati che toccano una faccia cambiata di
taglia al più dodici. Ogni mossa cambia un numero costante di
facce. La coda contiene un riferimento a un semiarco per voce.
Quando si estrae una voce, si verifica che il semiarco esista
ancora e che il contorno abbia tuttora la proprietà richiesta.
I nuovi archi hanno entrambi i contorni aggiornati, quindi ogni
nuovo candidato viene accodato. In tutto si fanno $O(n)$
operazioni locali sulle liste e $O(n)$ richieste o unioni di
identificatori di contorno. Non si percorrono contorni grandi.

Con una struttura di insiemi disgiunti a compressione dei cammini
il costo totale è $O(n\alpha(n))$, con spazio lineare. Per il
limite $O(n)$ si può usare l'unione e ricerca su un grafo planare
fissato. Si pone un punto su ciascun semiarco originale, nel
proprio lato della faccia. Si collegano i punti consecutivi
lungo ogni contorno e i due punti ai lati di ogni arco. Questo
grafo di incidenze si disegna in una fascia intorno ai contorni
originali e si può semplificare eliminando lati paralleli. All'inizio
si uniscono gli identificatori di ogni
contorno attraverso le sue coppie consecutive. Dopo le
soppressioni ciascun arco conserva un rappresentante fra i suoi
archi originali. Una fusione sui suoi lati unisce dunque le
classi dei due punti a cavallo di quell'arco originale.
Le unioni sono tutte lungo il grafo planare fissato. Il teorema
di Gustedt dà tempo lineare per le $O(n)$ operazioni. [Unione e ricerca per grafi planari](https://doi.org/10.1016/S0304-3975(97)00291-0)

La propagazione sul terminale e la risalita delle mosse si fanno
in tempo e spazio lineari. Per una mappa generale, la stessa pulizia
può fermarsi con più di quattro facce dispari e con taglie diverse
da multipli di tre. Il conteggio qui non garantisce un blocco in
quel nucleo.

## 5. Due pentagoni accanto a una faccia da sette a dieci lati

Sia $G$ una mappa cubica sferica connessa, senza cappi né ponti,
di girth almeno cinque. Supponiamo assenti gli esagoni. Usiamo
come ipotesi locale che nessun pentagono abbia tre settori
pentagonali consecutivi. Nel nucleo senza tagli ciclici fino a
quattro archi, quei settori e il centro darebbero un diamante
di Birkhoff. [Geometria e reinserimento del diamante](primal_pentagon_triples-v1.md#4-reinserimento-del-diamante-verificabile-a-mano)

Chiamiamo grande ogni faccia di taglia almeno sette. Per assurdo
supponiamo che ogni vertice con esattamente due pentagoni incida
su una grande di taglia almeno undici. A ogni vertice assegniamo
la carica $\kappa=-1/2+\sum_F 1/|F|$, sommando sulle tre facce
incidenti. Sommando sulle facce si ottiene $|F(G)|-|V(G)|/2=2$.
Distribuiamo la carica secondo il numero di pentagoni al vertice.

| Pentagoni al vertice | Carica data a ciascun pentagono | Carica data alla grande di taglia $h$ |
|---:|---:|---:|
| 3 | $1/30$ | — |
| 2 | $-1/120$ | $1/h-1/12$ |
| 1 | $-1/70$ | $1/h-1/7$ |
| 0 | — | $1/h-1/7$ |

La somma delle assegnazioni è $\kappa$ nelle prime tre righe.
Nell'ultima si lascia inoltre $-1/14$ al vertice. Un pentagono
può appartenere a una sola terna di pentagoni, perché sul suo
contorno ci sono al più tre lati verso pentagoni e al più una
coppia consecutiva. Se appartiene a una terna e ha tre vicini
pentagonali, gli altri quattro vertici del contorno incontrano
esattamente due pentagoni. La sua carica è zero. Se appartiene a
una terna e ha due vicini pentagonali, gli altri quattro vertici
sono due con due pentagoni e due con un pentagono. La sua carica
è $1/30-2/120-2/70<0$. Un pentagono fuori dalle terne riceve
soltanto cariche negative.

Tra le grandi, soltanto quelle di undici lati possono ricevere
carica positiva. A ciascun vertice di una tale faccia con due
pentagoni spettano $1/132$. A ciascun altro vertice spettano
$1/11-1/7=-4/77$. Se la faccia condivide un lato con un'altra
grande, almeno i due estremi di quel lato ricevono $-4/77$.
Da ciascuno di quei due vertici bastano $-3/88$ per compensare
la carica positiva totale, al più $9/132=2\cdot3/88$. Presso
ogni vertice con al più un pentagono di una grande di taglia
almeno undici rimangono disponibili almeno $1/56$ unità di
carica negativa. Per un endecagono questo segue da
$4/77-3/88=1/56$. Per $h\ge12$ la faccia aveva già carica
non positiva e $1/7-1/h\ge5/84$.

Resta un endecagono isolato dalle altre grandi. Su ogni suo
vertice ci sono due pentagoni. Seguiamo il lato fra i due
pentagoni e registriamo se all'altro estremo c'è una terna.
Lungo un lato dell'endecagono, se il pentagono adiacente ha tre
vicini pentagonali, uno dei due estremi vede il lato verso la
terna e l'altro no. Infatti i due lati pentagonali della terna
sono consecutivi e il terzo lato pentagonale è isolato. Se il
pentagono ha al più due vicini pentagonali, i due lati ai capi
del contatto con l'endecagono li esauriscono. Entrambi sono
pentagonali perché l'endecagono è isolato. I due lati sono
disgiunti e nessuno dei due porta a una terna. Il pentagono ha
quindi vicini in ordine $H_1,H_2,P,H,P$, dove $H$ è
l'endecagono e $H_1,H_2$ sono grandi adiacenti. Per la
lunghezza dispari del contorno almeno un pentagono deve essere
di questo secondo tipo. Altrimenti la scelta fra terna e
assenza di terna cambierebbe a ogni passo.

Il pentagono così trovato ha quattro vertici con due pentagoni
e uno con un solo pentagono. La sua carica negativa ha modulo
$4/120+1/70=1/21$. Il vertice con un pentagono tocca le due
grandi $H_1,H_2$, ciascuna di taglia almeno undici perché
tocca un vertice con due pentagoni all'altro estremo del suo
lato su questo pentagono. Da ciascuna rimane $-1/56$ in
quel vertice. Insieme danno una carica di modulo

$$1/21+2/56=1/12=11/132.$$

Questa compensa la carica dell'endecagono isolato. Il pentagono
ha un unico contatto grande isolabile in quell'ordine ed è
l'unico pentagono al vertice che fornisce i due $-1/56$.
Due endecagoni isolati usano quindi pentagoni e riserve distinti.
Tutte le cariche residue sono non positive, contro la somma
iniziale due. Esiste allora un vertice con due pentagoni e una
faccia di taglia fra sette e dieci.

## 6. La soglia dieci nel nucleo senza tagli corti

Partiamo dal dodecaedro. In ogni faccia di taglia $d$ tracciamo
un ciclo di $2d$ vertici, uno per ciascun lato e uno per ciascun
angolo in ordine alterno. A ogni vecchio arco colleghiamo i due
vertici che lo fronteggiano nei due cicli. A ogni vecchio
vertice colleghiamo i tre vertici dei rispettivi angoli a un
nuovo vertice interno alla loro regione. La costruzione si
disegna nella vecchia rotazione. Oltre ai cicli di taglia $2d$,
si ottengono due pentagoni per ogni vecchio arco, uno per
estremo. Il pentagono comprende il raccordo del vecchio arco,
un lato su ciascuno dei due cicli e i due archi verso il nuovo
vertice. Ha quindi tre vicini pentagonali, due presso quel
vertice e uno dall'altro lato del raccordo. I suoi due lati
verso facce grandi sono disgiunti.

La nuova mappa è cubica e connessa. Ogni arco giace su un
contorno, perciò la mappa è senza ponti. Due facce distinte
condividono al più un lato. Due grandi sono disgiunte, una
grande dà un solo lato a ciascun pentagono e due pentagoni si
incontrano presso il loro centro comune oppure su un raccordo.
Un ciclo breve esterno ai grandi contorni alternerebbe tratti
su questi contorni e passaggi fra due di essi. Ogni passaggio
su un raccordo costa almeno due archi contando il tratto di
contorno che lo segue. Un passaggio attraverso il nuovo vertice
di un vecchio angolo ne costa almeno tre. Per una lunghezza
minore di cinque resterebbero due raccordi fra le stesse due
facce vecchie, esclusi dal loro unico lato comune. I grandi
contorni sono senza corde per costruzione e i pentagoni sono
senza corde per la girth.

Verifichiamo i tagli di al più cinque archi, supponendo che la
mappa vecchia sia di girth almeno cinque, senza corde facciali
e senza tagli di due archi. Il dodecaedro ha queste proprietà.
In particolare un taglio di due archi forzerebbe, per parità,
due facce ai lati di uno di quegli archi a condividere anche
l'altro. Dopo l'espansione si manterranno le ipotesi per
iterare la costruzione.

Per un taglio dato, un contorno grande è intero se tutti i
suoi vertici stanno sulla stessa sponda. Gli altri contorni
costano almeno due archi tagliati ciascuno, quindi sono al più
due. Se due contorni interi su sponde opposte condividono un
vecchio arco, il taglio usa il raccordo e almeno un arco verso
ciascuno dei nuovi vertici ai suoi estremi. Ciò costa almeno
tre archi esterni ai contorni.

- **Nessun contorno diviso.** Se i contorni interi occupano
  entrambe le sponde, i vecchi archi fra le rispettive facce
  formano un insieme non vuoto di cicli, perché nel vecchio
  cubico il loro grado a ogni vertice è zero o due. Almeno
  cinque raccordi e almeno cinque archi verso i centri
  attraversano il taglio. Se invece i contorni interi stanno
  tutti dalla stessa parte, l'altra sponda ha solo centri.
- **Un contorno diviso.** Restano al più tre archi di taglio
  fuori dai contorni. I vecchi archi che separano facce intere
  di segno opposto formano cicli o cammini con estremi sul
  contorno della faccia vecchia divisa. Un ciclo costa almeno
  cinque raccordi. Un cammino di $k$ archi costa $k$ raccordi
  e almeno $k-1$ archi verso i centri interni al cammino.
  Un cammino da un arco sarebbe una corda. Un cammino da due
  archi esterno al contorno lo divide in due dischi, prendendo
  come disco iniziale l'esterno della faccia. I due tratti sul
  contorno hanno almeno tre archi ciascuno per la girth. Nel
  disco che evita il terzo arco al vertice interno del cammino,
  i vertici diversi dai tre del cammino hanno esattamente due
  archi verso il resto, sui due estremi del tratto del
  contorno. Sarebbe un taglio da due archi della vecchia mappa.
  Restano quindi solo cammini da almeno tre archi, anch'essi
  incompatibili con il costo disponibile. Le facce intere
  hanno tutte lo stesso segno, perché l'esterno del disco
  tolto è connesso e si può passare fra i loro interni per i
  lati comuni. Sull'altra sponda restano tratti del contorno
  diviso e centri che vi si attaccano in al più un punto.
  La sponda è aciclica.
- **Due contorni divisi.** Resta al più un arco di taglio
  fuori dai contorni. I contorni interi hanno tutti lo stesso
  segno. Lo prova il costo di tre di un contatto opposto e
  la connessione dell'esterno delle due facce vecchie divise.
  Esse sono disgiunte oppure condividono esattamente un lato,
  quindi il loro esterno è connesso. Se sulla sponda opposta
  non ci sono centri, gli unici vertici dei contorni divisi
  che possono starvi senza tagliare un arco esterno sono i
  due estremi del raccordo fra quei contorni. Con un solo arco
  esterno tagliato resta al più un altro vertice, dunque il
  sottografo è aciclico. Se sulla sponda opposta c'è un centro,
  esso tocca entrambi i contorni divisi e il suo arco verso
  una faccia intera usa tutto il budget esterno. Gli altri
  centri sono dalla parte delle facce intere. Il centro in
  questione è a un estremo del vecchio lato comune ai due
  contorni. La sponda comprende i due vertici degli angoli
  collegati al centro e, se stanno su quella sponda, i due
  estremi del raccordo. Con questi ultimi si ottiene il solo
  pentagono presso quel centro, altrimenti un cammino di tre
  vertici.

I tagli ciclici di al più cinque archi hanno dunque cinque
archi e una sponda pentagonale. In particolare non ci sono
tagli di due archi, perché in un cubico una sponda aciclica
con $v>0$ vertici in $c$ componenti avrebbe $v+2c\ge3$ archi
di taglio. L'espansione si può pertanto ripetere. Dal
dodecaedro dà una prima mappa di 140 vertici e poi mappe di
ordine moltiplicato per sette a ogni passo. Tutte le facce
sono pentagonali o hanno taglia pari almeno dieci. In ciascuna
compaiono angoli $(5,5,10)$ e nessuno $(5,5,h)$ con $7\le h\le9$.
Il lemma del §5 localizza quindi un tipo di blocco misto.
Il suo reinserimento richiede un ulteriore argomento.

## 7. Eliminazione della soglia dieci mediante una riduzione

Per un decagono con al più un vicino grande sono
disponibili le chiusure dirette della nota sui
settori appaiati. In assenza di esagoni ci sono
infatti dieci settori pentagonali oppure nove
consecutivi. Prima di applicare la chiusura si
scelgono eventuali diamanti o tagli ciclici
non banali di taglia al più cinque.
[Riduzione dei due decagoni](primal_even_center_paired_sectors-v1.md#6-ammissibilità-per-i-due-decagoni)

In assenza dei due decagoni e del diamante,
un nucleo senza esagoni deve contenere un
angolo $(5,5,h)$ con $7\le h\le9$. Per
assurdo supponiamo che tutti gli angoli
misti con due pentagoni abbiano $h\ge10$.
Usiamo la distribuzione del §5. Nei
vertici senza pentagoni diamo anche
$-1/42$ a ciascuna delle tre grandi,
suddividendo la carica $-1/14$ che
era rimasta al vertice.

Al decagono un angolo con due
pentagoni assegna $1/60$. Un angolo
con un solo pentagono assegna
$-3/70$. Ne riserviamo $-1/56$ per
gli endecagoni isolati e restano
$-1/40$ per il decagono stesso.
Un angolo senza pentagoni assegna
$-1/15$. Ciascun decagono ha almeno
due lati verso grandi. Se due di
questi sono disgiunti, otteniamo
quattro angoli che ricevono carica
negativa disponibile di modulo
almeno $1/40$. Compensano al più
sei angoli da $1/60$. Se due di
questi lati sono consecutivi,
all'estremo comune c'è un angolo
senza pentagoni e agli altri due
estremi ci sono al più un pentagono
ciascuno. Il modulo disponibile
è almeno $1/15+2/40=7/60$,
sufficiente per gli altri
sette angoli.

Per gli endecagoni con almeno
un vicino grande vale la
compensazione del §5, che
lascia la stessa riserva
di $1/56$ a ogni angolo con
un solo pentagono. Per una
faccia di almeno dodici lati
la carica locale è già non
positiva con la stessa
riserva disponibile. Un
endecagono isolato usa
il pentagono speciale
del §5. Le due grandi
ai lati di quell'unico
vertice con un pentagono
hanno almeno dieci lati,
perché ciascuna tocca
anche un angolo con due
pentagoni. Forniscono
ancora $1/56$ ciascuna.
Tutte le cariche finali
sono non positive, contro
la somma due.

Una volta trattati i tagli corti,
una scansione lineare del nucleo
trova un diamante, un decagono
riducibile oppure un angolo con
due pentagoni e una faccia da
sette, otto o nove lati. Il
solo angolo residuo richiede
un ulteriore sviluppo
certificato.
