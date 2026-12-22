# Copertura nel primale delle mappe a pentagoni ed esagoni

Ogni fullerene ammette una Tait-colorazione costruita dagli archi e
dalle rotazioni della sua mappa. Si inizia con una corona di sette
facce attorno a un esagono adiacente a un pentagono. Nel caso di soli
pentagoni si usa una corona di sei facce attorno a un pentagono.
Poi si registra una sequenza di rimozioni di al più tre vertici fino
al grafo vuoto. La risalita usa scambi bicolori nel primale e un
certificato finito per l'ultima corona. Il §4 estende la costruzione
al caso in cui vi sia una sola faccia di taglia superiore a sei.

L'ipotesi strutturale è l'assenza di un taglio di al più quattro archi
con un ciclo su ciascun lato. Vale per i fullereni, cioè le mappe
cubiche semplici, 3-connesse, sferiche, con facce di taglia cinque o
sei. Il risultato sulla connettività ciclica è indipendente dalla
colorazione. L'argomento qui sotto vale direttamente per ogni mappa
cubica semplice, sferica, con quelle taglie e quell'ipotesi sui tagli.
[Connettività ciclica dei fullereni, Qi e Zhang](https://doi.org/10.1007/s10910-006-9185-7)

## 1. Scelta e geometria della corona

Indicando con $|f|$ la lunghezza di una faccia, Eulero e la cubicità
danno $\sum_f (6-|f|)=12$. Ci sono dunque dodici pentagoni. Se esiste
anche un esagono, si prende una curva da un punto interno a un
pentagono a un punto interno a un esagono. Si sceglie la curva in modo
che eviti i vertici e attraversi gli archi trasversalmente. Al primo
cambio di taglia si trova un lato comune a un pentagono e a un
esagono. Si sceglie quest'ultimo come faccia centrale $C$. Se tutte
le facce sono pentagoni, si sceglie $C$ arbitrariamente.

Un lato aciclico di un taglio di taglia $k$ con $v$ vertici e $c$
componenti soddisfa $k=3v-2(v-c)=v+2c$. Un taglio di taglia uno o
due sarebbe quindi ciclico da entrambi i lati. Per $k=3$ l'unico
lato aciclico possibile è un vertice, per $k=4$ due vertici uniti
da un arco. In particolare la mappa è senza ponti e senza vertici
di articolazione, poiché in un grafo cubico un'articolazione avrebbe
una componente collegata con un solo arco. Un taglio di due vertici
creerebbe un taglio di al più due archi. Se in una componente arrivano
al più due archi dai due vertici, basta isolarla. Altrimenti ci sono
esattamente due componenti con tre archi di attacco ciascuna. I due
vertici separatori sono non adiacenti e ognuno tocca entrambe le
componenti. Unendo a una componente il vertice che la tocca con due
archi si ottiene un taglio di due archi. La mappa è dunque
3-connessa. I contorni delle facce sono semplici e un'eventuale corda
nel disco esterno a una faccia separerebbe i due archi del contorno
al cancellarne gli estremi. La girth è almeno cinque. Un ciclo più corto di
lunghezza minima sarebbe privo di corde e avrebbe almeno tre archi
verso ogni lato che contiene vertici fuori dal ciclo. Con al più
quattro archi disponibili, un lato sarebbe vuoto e il ciclo sarebbe
una faccia vietata.

Siano $v_0,\ldots,v_{d-1}$ i vertici di $C$ in ordine, $e_i=v_i v_{i+1}$
i lati, $F_i$ la faccia opposta su $e_i$ e $v_i w_i$ il terzo arco
di $v_i$. Si usano indici modulo $d$. I terzi archi sono i raggi
della corona.

Per ottenere i tagli che seguono, si passa per l'interno di una
sequenza ciclica di facce distinte, attraversando una sola volta un
arco prescelto fra ogni coppia consecutiva. In ciascuna faccia si
congiungono i punti medi dei due archi scelti. La curva di Jordan
risultante taglia esattamente quegli archi.

- Due facce con due lati comuni darebbero un taglio di due archi.
  Dunque le $F_i$ sono distinte e ciascuna incontra $C$ sul solo
  $e_i$, con i suoi estremi.
- Due facce $F_i,F_j$ non consecutive non si incontrano. Se avessero
  un vertice in comune, in un grafo cubico condividerebbero un
  arco. La curva attraverso $C,F_i,F_j$ darebbe un taglio di tre
  archi. Il lato aciclico dovrebbe essere un vertice incidente
  sia a $e_i$ sia a $e_j$, che sono disgiunti.
- Le facce consecutive $F_{i-1},F_i$ si incontrano sul raggio
  $v_i w_i$, con i suoi estremi. Vale qui la stessa esclusione dei
  lati comuni ulteriori. Ogni altro vertice comune implicherebbe
  un altro lato comune per cubicità.

Gli estremi $w_i$ sono fuori da $C$, poiché ciascuna $F_i$ incontra
$C$ solo su $e_i$ e il grafo è semplice. Sono distinti. Se due
raggi non consecutivi finissero nello stesso vertice, quel vertice
avrebbe quattro facce incidenti. Con due raggi consecutivi, due
$F_i$ non consecutive avrebbero un vertice comune. Le stesse
esclusioni sulle intersezioni tengono distinti gli altri vertici
dei cammini esterni di tutte le $F_i$.

Il bordo esterno è quindi un ciclo semplice. Fra $w_i$ e $w_{i+1}$
segue il cammino che rimane in $F_i$ dopo aver tolto il lato $e_i$
e i due raggi. La lunghezza di questo cammino è $\ell_i=|F_i|-3$.
La corona riempie il disco delimitato dal ciclo. I raggi finiscono
sul bordo e ogni altro vertice del bordo ha un terzo arco che esce
dal disco. Chiamiamo *porte* questi ultimi vertici.

**Nessun terzo arco esterno congiunge due porte della corona.** Se
le porte appartengono alla stessa $F_i$, sono consecutive sulla
corona perché $\ell_i\le3$. Un arco in più sarebbe parallelo a
quello del bordo. Altrimenti, siano le porte su $F_i$ e $F_j$ e
siano $A,B$ le due facce incidenti alla presunta corda. Entrambe
sono esterne alla corona e ciascuna condivide un lato di bordo
con $F_i$ e uno con $F_j$.

- Se $F_i,F_j$ sono consecutive, si formano le due curve di tre
  passaggi usando $F_i,F_j$ e rispettivamente $A$ o $B$. Ogni taglio
  dovrebbe isolare un solo vertice sul raggio comune a $F_i$ e
  $F_j$. L'estremo del raggio su $C$ ha già tre facce nella corona.
  All'altro estremo c'è una sola faccia esterna, dunque almeno
  uno dei due tagli non può isolare quel vertice.
- Se $F_i,F_j$ sono non consecutive, la curva attraverso
  $C,F_i,A,F_j$ attraversa quattro archi. Dal lato aciclico ci
  dovrebbero essere due vertici adiacenti, uno all'estremo di
  $e_i$ e uno all'estremo di $e_j$. Poiché $C$ attraversa il taglio
  solo su $e_i,e_j$, i due vertici sarebbero uniti da un lato di
  $C$. I due archi del taglio fra $F_i,A$ e $F_j,A$ sarebbero allora
  i raggi di quei vertici. La faccia $A$ sarebbe quella adiacente
  a questo lato di $C$, in contraddizione con il fatto che è
  esterna alla corona.

Posto $L=\sum_i\ell_i$, la corona contiene $d+L$ vertici e
$k=L-d$ porte, una per arco del taglio. Numerando il bordo da
zero a $L-1$, i raggi arrivano nelle posizioni
$0,\ell_0,\ell_0+\ell_1,\ldots,\sum_{i=0}^{d-2}\ell_i$.
Queste incidenze determinano il certificato. La geometria appena
dimostrata vale anche per $d\ge7$, purché le $F_i$ siano pentagoni
o esagoni.

## 2. Certificato primale di reinserimento

Nella mappa parzialmente rimossa si mantiene la rotazione originale.
Un arco con entrambi gli estremi presenti resta intero. Se ha un
solo estremo presente si conserva, da quell'estremo, un tratto
pendente. Una Tait-colorazione parziale usa tre colori distinti
fra gli archi interi e i tratti pendenti di ogni vertice presente.
Subito prima di reinserire la corona, i soli vertici mancanti sono
i suoi. I tratti pendenti si possono prolungare lungo gli archi
originari fino a un semplice contorno che circonda la corona.
L'ordine ciclico su quel contorno è l'ordine delle $k$ porte.

Poiché ciascun colore compare una volta a ogni vertice presente,
gli archi interi contribuiscono due volte e le gambe una volta
sola. Le molteplicità dei colori sulle porte hanno tutte parità
$k\bmod 2$. Per ogni coppia di colori, i vertici presenti hanno
incidenza due nel sottografo bicolore. Oltre ai cicli vi sono
cammini che accoppiano gli estremi pendenti nei due colori. I
cammini sono disgiunti e si trovano nel disco complementare,
quindi l'accoppiamento delle loro estremità è non incrociato.

Si normalizza ogni parola di colori per ordine di prima
apparizione. Il rango zero raccoglie le parole che si estendono
usando i soli archi interni della corona. Una parola riceve rango
$r>0$ se per una coppia di colori, per ogni accoppiamento non
incrociato delle sue posizioni in quei colori, qualche insieme
di scambi sulle coppie porta a una parola di rango minore di $r$.
Per risalire si leggono i cammini reali nel disco esterno e si
eseguono gli scambi indicati. Ogni giro abbassa il rango.

Il verificatore [primal_fullerene_wheels.py](../../ct/experiments/primal_fullerene_wheels.py)
genera tutte le parole di parità ammessa. Controlla il rango zero
in due modi, assegnando direttamente i colori degli archi oppure
iniziando dal ciclo centrale, che forza i colori dei raggi. I
ranghi successivi usano tutti gli accoppiamenti planari e tutti
i sottoinsiemi dei rispettivi cammini. Le sequenze hanno almeno
un pentagono e sono elencate a meno di rotazione e riflessione.

| Centro | Taglie lungo la corona | Parole | Conteggi in ordine di rango |
|---:|:---|---:|:---|
| 5 | 5,5,5,5,5 | 10 | 10 |
| 5 | 5,5,5,5,6 | 31 | 22, 8, 1 |
| 5 | 5,5,5,6,6 | 91 | 47, 25, 15, 4 |
| 5 | 5,5,6,5,6 | 91 | 52, 24, 15 |
| 5 | 5,5,6,6,6 | 274 | 104, 58, 51, 49, 12 |
| 5 | 5,6,5,6,6 | 274 | 118, 52, 57, 42, 5 |
| 5 | 5,6,6,6,6 | 820 | 257, 109, 89, 72, 118, 156, 19 |
| 6 | 5,5,5,5,5,5 | 31 | 19, 9, 3 |
| 6 | 5,5,5,5,5,6 | 91 | 58, 22, 11 |
| 6 | 5,5,5,5,6,6 | 274 | 135, 62, 64, 13 |
| 6 | 5,5,5,6,5,6 | 274 | 139, 79, 46, 10 |
| 6 | 5,5,5,6,6,6 | 820 | 306, 183, 160, 138, 33 |
| 6 | 5,5,6,5,5,6 | 274 | 131, 73, 49, 21 |
| 6 | 5,5,6,5,6,6 | 820 | 306, 189, 191, 112, 22 |
| 6 | 5,5,6,6,6,6 | 2461 | 645, 527, 357, 456, 336, 140 |
| 6 | 5,6,5,6,5,6 | 820 | 305, 167, 123, 136, 89 |
| 6 | 5,6,5,6,6,6 | 2461 | 647, 512, 385, 386, 333, 182, 16 |
| 6 | 5,6,6,5,6,6 | 2461 | 665, 376, 343, 446, 424, 148, 59 |
| 6 | 5,6,6,6,6,6 | 7381 | 1381, 1241, 657, 758, 1093, 1233, 721, 295, 2 |

Da `ct/` si può riprodurre il controllo completo.

```bash
../.venv/bin/python experiments/primal_fullerene_wheels.py
```

Per ottenere un singolo ridotto cubico chiuso si può sostituire
la corona con un ciclo di $k$ nuovi vertici che si collegano in
ordine alle $k$ gambe. Il ridotto ha $2d$ vertici in meno. Ogni
componente esterna ha almeno due gambe. Ogni ponte interno a una
di quelle componenti ha gambe su ambo i lati, poiché altrimenti
sarebbe un ponte già nell'originale. Il nuovo ciclo aggira tutti
questi ponti. Anche ciascuna gamba appartiene a un ciclo che
usa un'altra gamba della stessa componente. La chiusura mantiene
connettività, cubicità e planarità e il certificato si applica a
qualunque colorazione del ridotto.

## 3. Propagazione fino al grafo vuoto

Per chiudere l'intera prova per questa classe si può usare la
riduzione aperta. All'inizio si marcano le facce della corona e
si tolgono tutti i loro vertici. Se una faccia ancora senza
marca ha due lati consecutivi verso facce marcate, almeno tre
vertici consecutivi sono già stati tolti. Si marca la faccia e
si tolgono in un passo i suoi vertici ancora presenti, al più
tre. Se non ne rimangono, si registra la sola marca.

Questa regola raggiunge tutta la mappa. Due facce marcate attorno
a un vertice consentono di marcare anche la terza. Se tutte le
facce attorno a un vertice sono marcate, lungo ogni arco incidente
si arriva a un vertice adiacente con almeno due facce marcate.
Per connessione, tutte le facce finiscono marcate e il semigrafo
restante è vuoto.

In risalita, i vertici ripristinati in una mossa sono al più tre.
Inducono cammini o vertici isolati, data la girth. Ciascuno ha al
più un arco verso il semigrafo già colorato. Infatti, all'atto
della rimozione sono stati tolti insieme tutti i vertici ancora
presenti della sua faccia. Ciascuno dei due archi facciali porta
quindi a un vertice della stessa mossa o ancora assente. Gli archi
verso questi ultimi vertici danno nuove gambe con colore libero.

Un cammino di due vertici si colora evitando sugli estremi i
colori dei rispettivi archi fissi. Su un cammino di tre vertici
si deve scegliere il colore di ciascuno dei due archi interni,
evitando i colori fissi ai due estremi dell'arco, con due colori
diversi al vertice centrale. L'unico ostacolo ha tutti e tre i
colori fissi, nell'ordine $(b,a,b)$ con $a\ne b$. Infatti, se i
colori all'estremo di un arco differiscono, quel suo arco interno
è forzato al terzo colore. Se sono uguali, c'è scelta fra due.
Una posizione libera si può completare scegliendo un colore che
evita l'ostacolo. Una volta colorati gli archi interni, si usano
i colori mancanti sulle gambe libere a ciascun vertice.

Nel caso $(b,a,b)$ si seguono i cammini dell'esterno nei colori
$a,b$. Le tre gambe considerate sono accoppiate come estremi di
cammini. Una di esse è accoppiata con una gamba diversa dalle
tre, per disparità. Uno scambio su questo cammino cambia il
colore di una sola delle tre gambe, producendo una parola
estendibile. Le eventuali altre gambe ricolorate portano a
vertici che verranno ripristinati in seguito.

Si parte dal semigrafo vuoto, si ripristinano tutte le mosse in
ordine inverso e alla fine si applica il certificato della corona.
Ogni ripristino usa gli archi e le posizioni originarie, perciò il
risultato ha la mappa iniziale e i tre colori distinti a ogni
vertice.

## 4. Una sola faccia di taglia superiore a sei

Con la stessa ipotesi sui tagli, sia $H$ l'unica faccia di taglia
$h\ge7$. Le altre facce sono pentagoni ed esagoni. Eulero dà $h+6$
pentagoni. I vicini di $H$ sono $h$, perciò c'è un pentagono $P$
che non incontra $H$. Se $P$ ha un vicino pentagonale, la sua
corona è certificata dal §2.

Altrimenti i cinque vicini di $P$ sono esagoni. Al più due di essi
sono adiacenti a $H$. Infatti, se $P$ fosse adiacente a due vicini
non consecutivi $F_i,F_j$ di $H$, la curva attraverso $H,F_i,P,F_j$
darebbe un taglio di quattro archi. Il lato aciclico dovrebbe
avere due estremi dei due lati distinti tagliati su $H$. Il
cammino di $H$ fra questi estremi, nel lato aciclico, è il loro
unico arco. Come nel §1, i due raggi appartengono al taglio e
forzano $P$ a essere la faccia sull'altro lato di quell'arco di
$H$. Ciò contraddice la scelta di $P$. Tre vicini di $H$ includono
sempre una coppia non consecutiva, dunque almeno uno degli
esagoni adiacenti a $P$ evita $H$ e ha la corona certificata.

Sia $G-V(H)$ il grafo indotto dai vertici fuori da $H$. La
geometria del §1 applicata a $H$ mostra che le sue facce vicine
disegnano il ciclo esterno passante per tutti gli estremi $w_i$
dei raggi. Ogni componente di $G-V(H)$ contiene uno di questi
estremi, dato che $G$ è connesso, e il ciclo li collega tutti.
Dunque $G-V(H)$ è connesso. Il centro della corona certificata
non è adiacente a $H$, quindi i suoi vertici sono tutti fuori
da $H$. Su questi vertici si inizia la propagazione del §3.
Seguendo gli archi di $G-V(H)$, si marcano tutte le facce incidenti
ai suoi vertici, ciascuna di taglia al più sei. Ogni vertice di
$H$ incide su due di queste facce lungo il proprio raggio ed è
pertanto già eliminato. La risalita del §3 vale per tutte le
mosse registrate.

## 5. Ricostruzioni controllate

Si parte dal dodecaedro. In ogni faccia $f$ si introduce un
ciclo con un vertice $(f,e)$ per ciascun suo lato $e$. Per
ogni arco $e$ della mappa precedente si collegano i due vertici
$(f,e)$ e $(g,e)$ sui lati opposti. Ogni faccia preesistente
conserva la sua taglia e attorno a ogni vertice preesistente
compare un nuovo esagono. Infatti, il suo contorno alterna
tre archi dei nuovi cicli e tre raccordi fra cicli. Tutti gli
archi appartengono a questi contorni e la costruzione è connessa.
Il numero di vertici si triplica e dalla prima iterazione i
dodici pentagoni sono isolati. La prima mappa ottenuta è
l'icosaedro troncato.

Il riproduttore verifica sulla mappa originale il colore di
ogni arco e i tre colori distinti in ogni vertice. Le facce
sono generate senza leggere colorazioni preesistenti.

L'ultimo caso applica una volta la stessa trasformazione a una mappa
con due eptagoni e un anello di quattordici pentagoni. I due eptagoni
risultanti hanno contorni a distanza sette. Il riproduttore trova la
corona e ricostruisce anche questa mappa.

| Vertici | Facce | Pentagoni isolati | Mosse aperte | Scambi nelle mosse | Giri per la corona |
|---:|---:|---:|---:|---:|---:|
| 20 | 12 | 0 | 4 | 0 | 0 |
| 60 | 32 | 12 | 22 | 0 | 0 |
| 180 | 92 | 12 | 83 | 0 | 2 |
| 540 | 272 | 12 | 263 | 4 | 2 |
| 1620 | 812 | 12 | 803 | 22 | 0 |
| 84 | 44 | 14 | 33 | 0 | 1 |

Da `ct/` si può rifare la costruzione e la risalita.

```bash
../.venv/bin/python experiments/primal_fullerene_replay.py
```

## 6. Limite della copertura

La prova assorbe tutti i fullereni, compresi quelli con pentagoni
isolati che non contengono i due blocchi da quattro facce. Più in
generale la risalita aperta funziona, dopo un blocco certificato,
finché si trova una faccia con al più tre vertici ancora presenti.
Per una taglia almeno sette, due lati consecutivi marcati possono
lasciare quattro o più vertici. Il §4 supera questo ostacolo con
una sola faccia grande e l'ipotesi sui tagli. Lo stesso criterio si
estende a più facce grandi se i contorni sono sufficientemente
distanti fra loro. [Prova per facce grandi distanti](primal_coverage_and_kempe_cost-v1.md#facce-grandi-lontane-fra-loro)
