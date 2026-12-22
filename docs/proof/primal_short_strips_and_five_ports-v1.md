# Facce grandi vicine, residui delle strisce e riduzione a cinque porte

La copertura con al più due facce grandi vale anche quando queste
condividono un lato. L'argomento sottostante estende la copertura a
tre facce grandi con una condizione sulle loro distanze. Per la
risalita, gli anelli con cinque gambe su ciascun lato danno una
riduzione chiusa a Θ con costo lineare per un'intera famiglia. Le
costruzioni e i reinserimenti usano gli archi del primale.
[Due facce grandi](primal_two_large_faces-v1.md)

## 1. Propagazione quando le facce grandi formano una foresta

Il nucleo ha facce di taglia almeno cinque e nessun taglio ciclico
di meno di cinque archi. Sulle facce di taglia almeno sette si
registra la relazione di vicinanza che unisce due facce quando i
loro contorni hanno distanza al più sei nel grafo. Supponiamo che
questa relazione formi una foresta. Per ogni albero scegliamo una
radice. Togliamo i vertici delle facce grandi in un ordine in cui
ciascun genitore precede i propri figli.

Dopo ogni rimozione il grafo rimanente è connesso. Per la nuova
faccia $H$ l'unico vicino nella foresta che può essere già stato
tolto è il padre $K$. Il contorno esterno della corona di $H$
connette gli estremi dei suoi raggi. Per i settori piccoli, ogni
vertice su un cammino di quel contorno dista al più due da $H$.
Questi cammini possono quindi incontrare soltanto $K$ fra le facce
tolte. Per un settore grande, la faccia che lo occupa è un figlio
ancora presente. Essa evita tutte le facce tolte, perché il suo unico
vicino che la precede nella foresta è $H$. Quando il padre è vicino,
si omettono gli stessi settori che nella prova per due facce grandi.
La catena residua connette tutti gli estremi esterni ancora presenti.
Ogni componente fuori da $H$ ne contiene uno, per la connessione
prima della rimozione. Il grafo dei vertici fuori da tutte le facce
grandi è dunque connesso. [Dettaglio dei settori omessi](primal_two_large_faces-v1.md#1-connessione-fuori-dalle-due-facce)

Ogni faccia piccola incontra al più due facce grandi. Tre incontri
renderebbero le tre facce grandi a due a due vicine lungo la faccia
piccola, formando un triangolo nella foresta. Poiché ogni incontro
occupa al più due vertici, la faccia piccola conserva almeno un
vertice esterno alle facce grandi. Anche ogni vertice del nucleo
incide ad almeno una faccia piccola, poiché tre facce grandi che
incidono allo stesso vertice formerebbero un triangolo.

Un pentagono $P$ disgiunto da tutte le facce grandi dà sempre un
seme. Se ha un vicino pentagonale, si usa la sua corona. Altrimenti
i suoi cinque vicini sono esagoni. Le facce grandi che toccano
questi esagoni sono a due a due a distanza al più sei, passando
per due esagoni e per $P$. Quindi sono al più due. Ognuna ha al
più due vicini in comune con $P$, per il lemma della curva che
attraversa quattro archi. Uno dei cinque esagoni evita tutte le
facce grandi e ha una corona certificata. Da questo seme si
propaga dal centro nel grafo connesso fuori dalle facce grandi,
marcando solo facce piccole. Tutti i vertici sono rimossi.

### Tre facce grandi

Se ogni pentagono tocca una delle tre facce grandi, si ottiene un
seme anche in questo caso. Indichiamo con $p$ il numero di pentagoni
e con $h_1,h_2,h_3$ le tre taglie. Per Eulero

$$p=h_1+h_2+h_3-6\ge15.$$

Sia $q$ il numero di incidenze lungo i lati delle facce grandi
verso facce diverse da pentagoni. Sia $d$ il numero di incidenze
in eccesso rispetto a una per pentagono. Allora $q+d=6$. Al più
$d$ pentagoni toccano più di una faccia grande. Fra quelli che ne
toccano una sola, al più $2q$ hanno un vicino non pentagonale
subito prima o subito dopo di loro lungo la corona della faccia
grande. Infatti ogni tale vicino può togliere la condizione ad
al più due pentagoni sulla propria corona. Se nessun pentagono
toccasse una sola faccia grande con due pentagoni ai lati nella
sua corona, avremmo $p\le d+2q\le12$. Quindi un pentagono con
queste proprietà esiste.

Si omette il suo settore grande. Rimangono quattro settori, i
due estremi pentagonali e i due centrali pentagonali o esagonali.
Il controllo sul bordo usa lo stesso ciclo centrale e lo stesso
cammino del blocco a cinque pentagoni. Ogni settore di taglia
$s$ allunga il cammino di $s-3$ lati. I ranghi in ordine sono i
seguenti, a meno di riflettere il blocco.

| Settori conservati | Parole di bordo | Conteggi in ordine di rango |
|---|---:|---|
| $5,5,5,5$ | 31 | 19, 4, 3, 4, 1 |
| $5,5,6,5$ | 91 | 43, 11, 14, 12, 9, 2 |
| $5,6,6,5$ | 274 | 100, 34, 28, 18, 34, 35, 21, 4 |

I tre vertici del pentagono centrale lontani dal lato omesso
evitano tutte le facce grandi e incidono solo su facce del blocco.
La propagazione parte da loro. Quindi la copertura è completa
anche con tre facce grandi quando la relazione di vicinanza sopra
definita è una foresta. Per un numero qualsiasi di facce grandi,
rimane valido il caso della foresta con un pentagono disgiunto da
tutte. [Certificati riproducibili](../../ct/experiments/primal_five_pentagons.py)

## 2. Strisce scelte senza guardare le facce

Tolto un blocco certificato, si chiami $R$ il sottografo indotto
dai vertici ancora presenti. Una mossa toglie un vertice di grado
al più uno in $R$, oppure un arco con entrambi gli estremi di
grado due, oppure un cammino di tre vertici con entrambi gli
estremi di grado due. Si possono ammettere anche gli estremi di
grado uno nelle ultime due regole. In tutti i casi ciascun
vertice tolto ha al più un arco verso il sottografo che sarà già
colorato al momento del suo reinserimento. Su un nucleo senza
triangoli si applica quindi la risalita per al più tre vertici.
[Reinserimento delle strisce](primal_fullerene_coverage-v1.md#3-propagazione-fino-al-grafo-vuoto)

Il residuo dipende dal blocco iniziale e si può determinare senza
esplorare le sequenze di mosse. Infatti sia $S$ un insieme di al
più tre vertici in cui ciascun vertice ha al più un vicino ancora
presente fuori da $S$. Per un qualunque indotto $K$ del grafo
corrente, $S\cap V(K)$ ha la stessa proprietà in $K$. Ciascuna
componente non vuota di questa intersezione è una striscia
ammissibile. Un indotto stabile, cioè senza mosse, rimane dunque
intatto sotto qualunque rimozione. Ogni sequenza massimale arriva
allo stesso residuo, che è il massimo indotto stabile. Una coda
aggiorna le candidature al diminuire del grado di ciascun
vertice. Per candidare un estremo si esaminano i suoi vicini e i
vertici a distanza due. Il costo è lineare in una mappa cubica.

Ogni residuo non vuoto ha grado minimo due e i suoi vertici di
grado due sono a distanza almeno tre fra loro. Dopo le loro
soppressioni rimane un grafo cubico. Gli archi soppressi formano
un matching nel senso che gli archi appena ottenuti non hanno
estremi in comune. Nei grafi iniziali senza triangoli, tali
soppressioni non creano cappi né archi paralleli. La stessa
descrizione individua esattamente quando la coda si ferma.

### Chiusura del residuo

Ogni striscia connessa di $b\le3$ vertici ha $b-1$ archi interni e
al più $b$ archi verso la parte ancora presente. Ha dunque almeno
due archi verso la parte già tolta. L'insieme $U$ dei vertici tolti
resta connesso. Ciascuna componente di $R$ ha tutte le gambe verso
$U$ nella stessa faccia, perché $U$ è connesso. Si può chiudere ogni
componente separatamente inserendo un ciclo sulle sue gambe, in
ordine attorno a quella faccia. Con due gambe si usa il digono.
La chiusura mantiene la planarità e non lascia ponti. Infatti un
ponte della componente ha gambe da entrambe le parti, altrimenti
sarebbe un ponte originale. Le nuove gambe appartengono a cicli
che passano per il ciclo di chiusura e per la componente connessa.

Siano $r=|U|$ ed $e(U)$ gli archi interni di $U$. Il blocco iniziale
ha almeno due cicli indipendenti, dunque $e(U)\ge r+1$ anche dopo
le strisce. Le gambe del taglio sono $3r-2e(U)\le r-2$. In tutto,
anche contando i nuovi vertici sui cicli, le componenti chiuse
hanno quindi al più $n-2$ vertici. Una loro colorazione si apre
togliendo i cicli e mantenendo i colori delle gambe. Si risale
poi con le strisce e con il blocco iniziale. La chiusura gestisce
così uno stallo successivo alla scelta di un blocco certificato
tramite sottoproblemi cubici sferici più piccoli.

Sulle 151 mappe oracolo, scartando i colori d'ingresso, il primo
tentativo con una corona raggiunge il vuoto in 141 casi. Nei
rimanenti dieci, la chiusura del residuo e la risalita verificano
la Tait-colorazione. Confrontando anche la partenza da un diamante
o dalla sua variante e scegliendo il residuo più piccolo, si
raggiunge il vuoto in 145 casi. Restano sei chiusure, di cui tre
con residui da 26, 47 e 67 vertici e tre con residui da circa
16.000 vertici. Tutte le 151 colorazioni sono state verificate in
entrambe le prove. [Riproduttore](../../ct/experiments/primal_short_strips.py)

```bash
../.venv/bin/python experiments/primal_short_strips.py maps_3000_maps_of_8000_faces.colored.planar
../.venv/bin/python experiments/primal_short_strips.py maps_3000_maps_of_8000_faces.colored.planar --prefer-smaller-residue
```

## 3. Una riduzione chiusa a cinque porte

Consideriamo un anello $C_{10}$ con vertici $L_i,R_i$ alternati,
$i$ modulo cinque. Ogni $L_i$ ha un arco verso una sponda e ogni
$R_i$ verso l'altra. Le due sponde sono connesse e occupano i due
lati dell'anello. Si elimina l'anello e si collegano direttamente
le estremità esterne corrispondenti a $L_i,R_i$. I cinque nuovi
archi si disegnano in ordine attraverso l'anello. Congiungono
sponde disgiunte. Ogni ponte di una sponda ha gambe da entrambe
le parti e viene aggirato attraverso l'altra sponda. Anche i
nuovi archi stanno su cicli. Il ridotto è cubico, sferico e senza
cappi o ponti.

In una Tait-colorazione del ridotto, la parità del taglio di
cinque archi impone molteplicità $3,1,1$. Chiamiamo $\tau$ lo
scambio dei due colori che compaiono una volta sola. Dentro una
sponda il sottografo della coppia ha un solo cammino che tocca
le sue gambe, perché ne usa esattamente due. Scambiarlo porta
la parola di quella sponda da $w$ a $\tau w$ mantenendo fissa
l'altra sponda.

Per il reinserimento si usano i simboli non nulli di
$\mathbb F_2^2$. A meno di rotazione e rinomina, i due colori
rari sono adiacenti o a distanza due nel ciclo delle cinque
gambe. La tabella dà i colori in ordine sui lati
$L_0R_0,R_0L_1,\ldots,R_4L_0$. Il passaggio da un lato al
successivo è lo XOR col colore della gamba incontrata, quindi
la verifica è locale.

| Gambe sinistre $w$ | Gambe destre $\tau w$ | Colori del ciclo |
|---|---|---|
| `11123` | `11132` | `2323231213` |
| `11213` | `11312` | `2323123213` |

Per scambiare sulla sponda sinistra invece che sulla destra,
si applica $\tau$ anche alla riga del ciclo. Questo reinserisce
l'anello a partire da qualunque Tait-colorazione del ridotto.

### Una traccia lineare di ordini arbitrari

Si concatenano $t$ anelli così fatti fra due calotte uguali.
Ciascuna calotta contiene un pentagono centrale e cinque
pentagoni adiacenti. Ha quindici vertici e cinque gambe. Si
riconosce una calotta come corona di sei pentagoni e si segue
l'ordine delle cinque gambe. Fra due estremi consecutivi sul
lato entrante di un anello c'è un unico vicino comune sul lato
uscente. Questo determina l'anello successivo usando solo le
incidenze. L'ultimo bordo è riconoscibile perché i cinque
raggi al suo interno arrivano al pentagono centrale dell'altra
calotta. L'estrazione degli strati costa $O(n)$.

Si tolgono gli anelli a partire da quello adiacente alla prima
calotta. Le due calotte collegate direttamente costituiscono
una base fissa di 30 vertici. Il riproduttore riduce la base a
Θ con un diamante e sei mosse sulle facce piccole. In risalita
si reinseriscono gli anelli in ordine inverso e si scambia
sempre soltanto il cammino dentro la prima calotta. Ha lunghezza
al più 15 vertici, perciò la somma delle visite è $O(t)=O(n)$.
La stima vale anche contando gli archi materialmente ricolorati.
Su 1.024 anelli e 10.270 vertici si sono effettuate 14.336 visite
di semiarchi negli anelli, con 14 a ogni reinserimento.
[Riproduttore](../../ct/experiments/primal_five_port_tube.py)

```bash
../.venv/bin/python experiments/primal_five_port_tube.py 0 1 4 16 64 256 1024
```

Questi nanotubi hanno connettività ciclica almeno cinque. I vertici
si partizionano nei due pentagoni centrali e in una successione di
cicli di dieci vertici, compresi i bordi delle calotte. Ogni giunzione
è un matching di cinque archi. Su ogni ciclo da dieci le gambe verso
le due giunzioni sono alternate. Un taglio di al più quattro archi
può dividere al più due cicli. Se non ne divide alcuno, tutti i cicli
stanno sulla stessa sponda. Se divide un solo ciclo, i cicli interi
adiacenti concordano, salvo il caso di un ciclo interno fra due
sponde opposte. Nel caso concorde ogni vertice minoritario costa un
arco di raccordo oltre ai due del ciclo, quindi la sponda minoritaria
ha al più due vertici. Nel caso discorde, se una sponda incontra il
ciclo in $j$ intervalli, lo sbilanciamento fra gambe destre e sinistre
è al più $j$. Il taglio ha almeno $2j$ lati del ciclo e $5-j$
raccordi, quindi almeno sei archi.

Se il taglio divide due cicli, ognuno contribuisce due archi e
nessun raccordo è tagliato. I due cicli devono essere consecutivi.
Infatti un ciclo isolato fra due giunzioni uniformi sarebbe intero
se le giunzioni concordano e alternato se discordano. Su ciascun
ciclo interno dei due consecutivi, la giunzione con il ciclo intero
impone una sponda a cinque vertici alterni. L'altra sponda occupa
un intervallo del ciclo ed è quindi un solo vertice. Le maggioranze
dei due lati concordano, poiché i cinque raccordi fra i due cicli
conservano le sponde e ciascun ciclo interno ha al più un vertice
minoritario. Un pentagono terminale eventualmente diviso copia le
cinque sponde attraverso i propri raccordi. In ogni caso la sponda
minoritaria ha al più due vertici e non contiene cicli.

## 4. Che cosa deve garantire la scelta della traccia

L'albero di diamanti dimostra che una scelta adattiva della coppia
può ancora costare $\Theta(n\log n)$ visite sul grafo esplicito.
Il costo deriva da due rami lunghi che devono assumere colori
diversi, anche scegliendo liberamente una diversa riparazione
esplicita. Le sponde da due porte permettono di risalire
linearmente con colori rappresentati da permutazioni differite.
L'anello a cinque porte dà invece un caso in cui basta un cammino
effettivamente corto a ogni passo, anche in un nucleo senza tagli
ciclici da due, tre o quattro archi.
[Prova dell'albero](kempe_paths_on_diamond_trees-v1.md)

Per una copertura generale resta da garantire un blocco iniziale
nei nuclei fuori dalle classi dimostrate. Per l'ammortamento serve
una condizione strutturale che limiti la somma delle visite sui
cammini realmente percorsi, eventualmente dopo aver compresso
sponde già colorate. La sola scelta adattiva della coppia lascia
aperto quel passaggio.

Il seguito tratta il raccordo dei tagli ciclici di cinque archi
con una sola colorazione ricorsiva per sponda. Le ruote circondate
da esagoni e il conteggio sulle facce grandi restringono ulteriormente
il possibile nucleo minimo. [Ruote e nucleo minimo](primal_isolated_wheels_and_minimal_core-v1.md)
