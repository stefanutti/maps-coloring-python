# Riduzione a Θ da un arco scelto, con e senza oracolo

**Teorema.** In ogni multigrafo cubico piano finito, connesso, senza cappi
e senza ponti, si può scegliere un arco qualsiasi $e$ e ridurre la mappa
a $\Theta$. Ogni mossa cancella un arco e sopprime i suoi due estremi.
Gli stati intermedi sono ancora cubici, connessi, senza cappi e senza
ponti. Uno dei tre archi di $\Theta$ discende da un cammino che contiene
$e$. La costruzione usa soltanto il grafo primale. Parte dai due cicli
di Kempe attraverso $e$ quando è disponibile un oracolo, oppure da due
cicli leggibili dai bordi della mappa quando l'input è senza colori.

La [v1](wave_to_theta_from_colored_cycles-v1.md) trasporta anche una
colorazione fissando un fattore bicolore. Il §4 dà una prova nel primale
per la scelta delle mosse di quella variante. La ricostruzione delle
incidenze per la nuova riduzione e la ricostruzione dei colori hanno
condizioni diverse, precisate nel §5.

## 1. Dai due cicli a tre cammini

Con una colorazione di Tait si può rinominare globalmente il colore di
$e$ in $R$. L'arco sta quindi in un ciclo $R$–$G$ e in uno $R$–$B$.
I loro archi comuni sono rossi. Ogni vertice comune è l'estremo di uno
di quegli archi, perché entrambi i cicli usano l'unica incidenza rossa.
Se l'unico arco comune è $e$, l'unione è già una suddivisione di
$\Theta$ con i due estremi di $e$ come vertici di diramazione.

Per $G\ne\Theta$, se si vuole usare $e$ come prima **cancellazione**, il test
strutturale è che esistano due cicli qualunque con il solo $e$ in
comune. Infatti, ogni ponte di $G-e$ separerebbe gli estremi di
$e$, altrimenti sarebbe già un ponte di $G$. In assenza di ponti
in $G-e$, il teorema di Menger per archi fornisce due cammini
disgiunti per archi fra gli estremi. Insieme a $e$ danno i due
cicli. Viceversa, se esistono i due cicli, i due cammini di
ritorno escludono un ponte in $G-e$. L'intersezione singola dei
due cicli di Kempe basta per questo test, mentre con un'intersezione
più grande si possono cercare altri cicli. La riduzione qui
usa $e$ come guida e vale anche quando fa parte di un
taglio di ampiezza due. [Diestel, *Graph Theory*, §3.3](https://www.prip.tuwien.ac.at/staffpages/yll/docs/graph_theory_book_diestel.pdf#page=67)

Se ci sono $k>1$ archi rossi in comune, l'unione ha $2k$ vertici di
grado tre. La sola soppressione di vertici di grado due lascia intatti
quei vertici. Per estrarre una suddivisione di $\Theta$ prendiamo un
ciclo come $K$ e seguiamo l'altro a partire da $e$. Alla prima uscita da
$K$, prendiamo il tratto $P$ fino al successivo ritorno su $K$. Il
cammino $P$ ha interni fuori da $K$ ed estremi distinti $x,y$ su $K$.
I due tratti $Q,S$ di $K$ fra $x,y$ e il cammino $P$ formano tre
cammini internamente disgiunti. Chiamando $Q$ il tratto che contiene
$e$, i due cicli guida sono $Q\cup S$ e $Q\cup P$. Il secondo
conserva il tratto $P$ dell'altro ciclo dell'oracolo.

Con un input senza colori si fa lo stesso con i **due bordi facciali
incidenti a $e$**. Un arco di un grafo senza ponti giace su un ciclo
semplice, che separa i suoi due lati nella sfera. Le facce ai suoi
lati sono quindi distinte. In un cubico, due angoli dello stesso
vertice condividono un arco. Una faccia che visitasse due volte il
vertice occuperebbe entrambi i lati di quell'arco. I bordi facciali
sono dunque cicli semplici, compresi i digoni. I due bordi incidenti
a $e$ sono distinti anche come cicli, perché escono da ciascun
estremo di $e$ su archi diversi. La costruzione di $P,Q,S$ si applica
senza supposizioni di parità o di alternanza cromatica.

## 2. Come ridurre tutto ciò che sta fuori dai tre cammini

Sia $T=P\cup Q\cup S$. Dimostriamo che si può partire da questa
qualsiasi suddivisione di $\Theta$ e costruire tutta la mappa per
aggiunta di **orecchie aperte**, cioè cammini con due estremi distinti
già presenti e con tutti gli archi e i vertici interni nuovi.

Partiamo con $H_0=T$. Se manca un arco fra due vertici di $H_i$, lo
aggiungiamo come orecchia di lunghezza uno. Altrimenti, se mancano
vertici, prendiamo una componente del grafo indotto da quelli ancora
fuori da $H_i$. Ha almeno due archi verso $H_i$, perché un'unica
uscita sarebbe un ponte. Le uscite toccano vertici distinti di $H_i$.
Infatti ogni vertice già presente ha almeno due archi in $H_i$ e può
avere al massimo un arco verso l'esterno. Le due uscite e un cammino
semplice nella componente danno la prossima orecchia. Ogni orecchia
sta su un ciclo insieme a un cammino in $H_i$. Tutti gli archi dei
passi precedenti conservano i propri cicli. Si arriva al grafo
completo dopo aver aggiunto ogni arco mancante.

Ora, a ogni $H_i$ associamo il cubico $G_i$ che si ottiene
sopprimendo i vertici di grado due di $H_i$. La soppressione conserva
l'immersione, la connessione e l'appartenenza di ogni arco a un ciclo.
Un eventuale cappio occuperebbe due incidenze del suo vertice e
renderebbe il terzo arco un ponte. Ogni $G_i$ è quindi senza cappi e
senza ponti. Gli estremi di una nuova orecchia avevano grado due in
$H_i$ e diventano di grado tre. I suoi interni hanno grado due in
$H_{i+1}$. In $G_{i+1}$ l'orecchia è dunque un solo arco. Cancellarlo
e sopprimere i suoi estremi restituisce esattamente $G_i$.

Leggendo la sequenza a ritroso dal grafo completo si ottiene
$G_0=\Theta$. I vertici $x,y$ sopravvivono e il ramo di $Q$ porta la
discendenza di $e$, anche quando uno dei suoi estremi iniziali viene
soppresso. Con $n$ vertici iniziali e $F$ facce il numero di mosse è
$(n-2)/2=F-3$. Ogni cancellazione fonde le due facce ai lati dell'arco
cancellato.

### Calcolo delle orecchie

Il prototipo adatta la decomposizione in catene di Schmidt. Nella DFS
si trattano tutti i vertici di $T$ come un'unica radice, conservando
l'identità effettiva di ogni estremo. Per ogni arco fuori dall'albero,
in ordine di scoperta del suo estremo antenato, si percorre l'arco
verso il discendente e si risale lungo i padri fino al primo vertice
già aggiunto. Gli archi fra vertici di $T$ sono orecchie di un arco.
[Schmidt, *A Simple Test on 2-Vertex- and 2-Edge-Connectivity*](https://arxiv.org/abs/1209.0700)

Quando si elabora un antenato $u$ fuori da $T$, $u$ è già presente.
Infatti l'arco di albero che lo collega al padre è attraversato da
almeno un ciclo, quindi un arco fuori dall'albero collega il suo
sottoalbero a un antenato stretto di $u$. Tale arco è stato
elaborato prima. I vertici aggiunti fino a quel momento contengono
tutti i propri antenati, perché ogni risalita si ferma su un vertice
già aggiunto. Il cammino prodotto ha estremi distinti nel grafo
originale. Chiuderlo sullo stesso vertice già aggiunto richiederebbe
due incidenze libere in quel vertice, che ne ha al massimo una.
Ogni arco di albero viene risalito una volta. Calcolo e applicazione
della traccia usano tempo e spazio lineari, a parte i controlli
globali facoltativi sugli stati intermedi.

## 3. Risultati sulle mappe oracolo

Il file `ct/maps_3000_maps_of_8000_faces.colored.planar` contiene 151
mappe da 8.019 a 8.054 facce. Ho scelto in ciascuna il primo arco in
ordine lessicografico degli estremi, sempre $0$–$1$ in questo file.
Il primo ciclo era il più corto dei due. In caso di parità ho usato
l'ordine delle occorrenze orientate. Ho eseguito la stessa costruzione
con i due bordi facciali e con i due cicli di Kempe. Nella prima
esecuzione il programma ha ricevuto soltanto le coppie di estremi.

| Misura | Bordi facciali | Cicli di Kempe |
| --- | ---: | ---: |
| Mappe arrivate a $\Theta$ | 151/151 | 151/151 |
| Mappe invertite con le stesse incidenze e gli stessi bordi orientati | 151/151 | 151/151 |
| Riduzioni singole | 1.213.413 | 1.213.413 |
| Vertici iniziali nei tre cammini, min / mediana / max | 8 / 11 / 18 | 8 / 88 / 8.084 |

Nella mappa 1, i bordi facciali hanno lunghezze 5 e 6 e condividono
solo $0$–$1$. I cicli di Kempe hanno lunghezze 52 e 158 e condividono
19 archi. Il ramo che contiene $0$–$1$ sopravvive in entrambi i casi.
I vertici terminali sono rispettivamente $0,1$ e $1,8$. La mappa 82
raggiunge il massimo di 1.101 archi comuni sullo stesso arco scelto.

Sull'arco $0$–$1$ i due cicli di Kempe condividono soltanto
quell'arco in 9 mappe su 151. Contando ogni arco di ciascuna mappa
una volta, l'intersezione singola ricorre per 179.855 archi su
3.640.692 (4,94%). Per 92.663 di questi gli estremi sono anche sullo
stesso ciclo dei due colori complementari. Questa seconda proprietà
è il criterio della corda della v1 quando si vuole cancellare un
singolo arco mantenendo quel fattore. Anche sull'oracolo, la sola
intersezione dei due cicli che contengono $e$ non dà questo criterio.

Ho controllato anche tutti i 156 archi orientati di sette mappe
piccole, con verifica a ogni stato. I casi includono $\Theta$, due
digoni collegati da un taglio di due archi, $K_4$, il prisma
triangolare, il cubo, due copie di $K_4$ congiunte da un taglio di
due archi e il dodecaedro. Sulla prima mappa della raccolta
`.planar` a coppie il risultato coincide con quello della modalità
facciale.

Da `ct/`, per ripetere il confronto e i controlli intermedi

```bash
../.venv/bin/python experiments/rooted_theta_ears.py \
  maps_3000_maps_of_8000_faces.colored.planar --oracle --check-every 1000
```

Per eseguire la sola riduzione senza colori, anche scegliendo l'arco

```bash
../.venv/bin/python experiments/rooted_theta_ears.py \
  examples/planar/maps_3000_maps_of_8000_faces.planar \
  --first 1 --last 1 --edge 0 1
```

## 4. La scelta delle cancellazioni della v1 nel primale

Possiamo anche mantenere un ciclo di Kempe prescritto attraverso
$e$, quando la colorazione è nota. Si fissa la sua coppia di colori
e si contraggono i cicli della coppia nel quoziente piano $H$ della
v1. Dopo aver trattato corde, digoni diversi dalla guida e il caso
terminale, $H$ è connesso, senza cappi, con tutti i gradi pari e
almeno quattro eccetto al più il grado due del vertice guida $r$.
Ogni taglio è pari, dunque per cancellare un digono o un triangolo
intero basta che i suoi archi evitino i tagli di ampiezza due.

Se $H$ è privo di tali tagli, la formula di Eulero dà una faccia di
lunghezza due o tre. Infatti, con $n$ vertici e $m$ archi,
$m\ge 2n-1$, mentre facce tutte di lunghezza almeno quattro
imporrebbero $m\le 2n-4$. Un bordo così corto è un ciclo semplice,
eventualmente un digono, perché $H$ è senza cappi e senza ponti.

Se ci sono tagli di ampiezza due, si scelga una sponda $S$ di
cardinalità minima fra quelle che escludono $r$. Nessun arco interno
a $S$ appartiene a un taglio di ampiezza due. Se un tale arco
attraversasse un secondo taglio di sponda $U$ con $r\notin U$, si
avrebbe

$$
|\delta(S\cap U)|+|\delta(S\cup U)|\le
|\delta(S)|+|\delta(U)|=4 .
$$

Il taglio di $S\cap U$ è non banale perché l'arco interno ha un
solo estremo in $U$. Quello di $S\cup U$ è non banale perché
esclude $r$. Entrambi hanno quindi ampiezza due. La sponda
$S\cap U$ è strettamente più piccola di $S$, una contraddizione.

Le due sponde sono connesse, perché ogni loro componente avrebbe
bisogno di almeno due archi uscenti. Inoltre $H[S]$ è senza ponti.
Un suo ponte dividerebbe $S$ in due pezzi, ciascuno con almeno due
uscite in $H$. Ciascun pezzo dovrebbe quindi usare esattamente una
delle due uscite da $S$, creando un taglio di ampiezza due che
contiene il ponte interno. Il resto di $H$ si trova in una sola
faccia di $H[S]$, che prendiamo come esterna. Poiché ogni vertice
in $S$ ha grado almeno quattro in $H$ e da $S$ escono solo due
archi, $m_S\ge 2|S|-1$. Se tutte le facce interne avessero
lunghezza almeno quattro, il conteggio dei lati darebbe
$2m_S\ge 4(m_S-|S|+1)$, cioè $m_S\le 2|S|-2$.
Esiste quindi un digono o triangolo interno i cui archi evitano
tutti i tagli di ampiezza due.

In entrambi i casi la cancellazione del ciclo corto conserva la
connessione, perché un eventuale taglio contenuto nei suoi due o
tre archi dovrebbe essere pari e quindi avere ampiezza due. Si
continua con gli scambi e i raccordi della v1. Ogni ciclo
interessato perde due vertici e il digono guida, una volta
raggiunto, resta protetto. Se si conoscono soltanto gli estremi
di $e$, assegnargli simbolicamente un colore lascia da determinare
il fattore bicolore. [Costruzione colorata della v1](wave_to_theta_from_colored_cycles-v1.md#3-come-proseguire-con-la-stessa-coppia-di-colori)

Ho ripetuto l'esperimento colorato della v1 sulle mappe 1, 106 e 151,
fissando come guida il ciclo di Kempe più corto attraverso $0$–$1$
e partendo dalle mosse generali. In tutti e tre i casi l'inversione
ha recuperato anche i colori originali. La guida misurava
rispettivamente 52, 144 e 28 archi.

## 5. Che cosa si può reinserire partendo da Θ

La traccia delle orecchie reinserisce esattamente archi, vertici e
rotazioni. In $\Theta$ si può chiamare $R$ il ramo discendente di
$e$. Per sollevare una data colorazione con **un solo mezzo
scambio di Kempe**, nella mossa con due raccordi distinti serve un
ciclo bicolore che contenga entrambi i raccordi nel grafo ridotto.
Si suddividono i due archi, si scambiano i due colori su uno dei
tratti fra i vertici ripristinati e si reinserisce l'arco col terzo
colore. Viceversa un mezzo scambio diretto deve seguire un tratto
bicolore fra quei vertici, che proviene da un ciclo comune nel
ridotto. Per l'inverso di una riduzione di digono si conserva il
colore dei due segmenti esterni e si assegnano gli altri due
colori ai due lati del digono.

Il cubo fornisce un esempio con due raccordi incompatibili. Si
alternano rosso e verde sulle due basi quadrate e si colorano di
blu le quattro traverse. Si scelgono due lati opposti della
stessa faccia laterale, uno sulla base superiore rosso e quello
corrispondente sulla base inferiore verde. Si suddividono questi
due lati e si uniscono i nuovi vertici all'interno della faccia.
Cancellare il nuovo arco è una riduzione strutturale valida. Per
invertirla dalla colorazione indicata, l'unica coppia che contiene
i colori dei due raccordi è rosso–verde, ma i raccordi stanno
sulle due basi distinte. In questo esempio si può preparare il
reinserimento con uno scambio intero su una base. La garanzia per
una traccia generale richiede ancora una regola cromatica di
reinserimento.
