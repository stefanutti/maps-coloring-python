# Sette facce grandi senza esagoni

Un eventuale controesempio minimo con sette facce grandi deve
avere almeno un esagono. Con zero o un lato fra grandi vale la
colorazione per terne di pentagoni. Nei §§1–3, il caso di due
lati si riduce a otto disposizioni in una rete di raccordi nel
primale, ciascuna con un'assegnazione esplicita di simboli. Il
§4 esclude tre o più lati fra grandi.
[Colorazione per terne](primal_pentagon_triples-v1.md)

## 1. I pentagoni ai lati fra grandi

Usiamo la girth almeno cinque, l'assenza di tagli ciclici di meno
di cinque archi e l'esclusione del diamante di Birkhoff. Due facce
distinte condividono al più un lato. Se due grandi condividono un
lato, i loro soli vicini comuni sono le terze facce ai suoi estremi.
Fra due contorni con un lato comune, ogni arco tocca al più uno
dei due insiemi di vertici esclusivi. Due grandi disgiunte
hanno al più un arco fra i contorni. Se hanno
due vicini comuni, questi incidono su lati consecutivi su ciascun
contorno. Sono le conseguenze delle curve di tre o quattro
attraversamenti nel primale.
[Geometria dei contorni](primal_two_large_faces-v1.md#1-connessione-fuori-dalle-due-facce) ·
[Reinserimento del diamante a mano](primal_pentagon_triples-v1.md#4-reinserimento-del-diamante-verificabile-a-mano)

Indichiamo con $p$ il numero dei pentagoni e con $u$ la somma
degli eccessi di taglia delle sette grandi rispetto a sette.
Eulero dà $p=19+u$. Nessun pentagono ha tre vicini pentagonali
consecutivi, per il diamante, quindi ciascuno tocca almeno due
grandi. Quattro grandi attorno a un pentagono richiederebbero
almeno tre lati fra grandi. Restano tre tipi di pentagono,
dati dall'ordine circolare dei loro vicini. Le lettere $H$ e $P$
indicano una faccia grande e un pentagono.

| Tipo | Vicini in ordine | Estremi di lati fra grandi |
|:---:|:---:|---:|
| $A$ | `HPHPP` | 0 |
| $B$ | `HHHPP` | 2 |
| $C$ | `HHPHP` | 1 |

Siano $b,c$ il numero dei pentagoni dei tipi $B,C$. Il numero
dei lati fra grandi e pentagoni è $49+u-4$ dal lato delle grandi
e $2p+b+c$ dal lato dei pentagoni. I quattro estremi dei due
lati fra grandi incidono su pentagoni, perché tre grandi a un
vertice richiederebbero tre lati fra grandi. Si ottiene

$$b+c=7-u,\qquad 2b+c=4,\qquad b=u-3.$$

Un pentagono $B$ usa entrambi i lati fra grandi, che devono
quindi formare un cammino di due lati fra tre facce grandi.
Sulla grande centrale la successione dei vicini contiene un
estremo del cammino, il pentagono $B$ e l'altro estremo. Due
pentagoni $B$ imporrebbero la stessa successione sui due
intervalli circolari fra gli estremi, dando una grande di
quattro lati. Dunque $b\le1$.

## 2. La rete di raccordi

Chiamiamo raccordo un arco fra pentagoni con entrambi gli
estremi su contorni grandi. I due contorni sono distinti e
disgiunti per la geometria dei contorni. Prolunghiamo ogni
raccordo nei dischi delle due facce grandi fino a un punto
interno in ciascuna. Aggiungiamo un collegamento trasversale
a ciascuno dei due lati comuni fra grandi, prolungandolo allo
stesso modo. Dentro una faccia grande disponiamo i tratti
nell'ordine dei loro estremi sul contorno. Ne risulta una rete
sferica semplice $S$ di sette punti.

Un pentagono $A$ incide su un raccordo, un $B$ su nessuno e un
$C$ su due, contando i lati verso un pentagono stretto fra due
lati verso grandi. Quindi $S$ ha $2+(p-b+c)/2$ archi. Siano
$d$ la taglia di una grande $H$, $k$ il numero di suoi lati
verso altre grandi, $c'$ il numero dei vicini $C$ in cui $H$
è la grande isolata nell'ordine `HHPHP` e $b'$ il numero dei
vicini $B$. Ogni $A$ vede un raccordo a un solo estremo del
proprio lato su $H$. Un $C$ ne vede due se $H$ è la grande
isolata, uno se appartiene alla coppia. Un $B$ ne vede zero.
Se $m$ dei pentagoni $B$ vedono $H$ come grande centrale,
ci sono $2k-b'-m$ pentagoni $C$ che vedono $H$ nella coppia
e $d-3k+m-c'$ pentagoni $A$ vicini. Ogni raccordo compare
due volte nel conteggio degli estremi. Dunque

$$\deg_S(H)=k+\frac{d-k+c'-b'}2=\frac{d+k+c'-b'}2.$$

**Esclusione di $b=1$.** Si ha $u=4$, $p=23$, $c=2$. Le
due grandi estreme del cammino hanno $k=b'=1$ e la centrale
ha $k=2$, $b'=1$. Le grandi isolate dei due pentagoni $C$
stanno fuori dal cammino. In caso contrario un $C$ sarebbe
vicino di entrambe le grandi su ciascuno dei due lati comuni
e avrebbe due coppie consecutive di grandi. Le due grandi
isolate in questione sono distinte. Altrimenti la grande
centrale e una grande disgiunta avrebbero come vicini comuni
i due $C$. Sulla grande centrale i lati verso $C$ sono
separati da due grandi e dal pentagono $B$ su un intervallo,
e da almeno due settori sull'altro. La successione li tiene
quindi distanti in entrambi i versi.

La formula di grado impone taglia pari per le due estreme del
cammino e per le due grandi isolate che evitano i $C$. Le
altre tre taglie sono dispari. Poiché $u=4$, le prime hanno
tutte taglia otto e le altre taglia sette. La rete ha grado
quattro ovunque. È connessa e rimane connessa togliendo un
punto, perché una componente richiederebbe almeno cinque
punti, o almeno quattro dopo la rimozione. Con 14 archi ed
Eulero si hanno nove facce. Le lunghezze sommano a 28, quindi
si hanno otto triangoli e un quadrilatero. Almeno una
diagonale del quadrilatero è assente, perché due archi con
estremi alternati si incrocerebbero nel disco esterno. Si
può aggiungere quella diagonale nella faccia quadrangolare,
ottenendo una triangolazione con due punti adiacenti di grado
cinque e tutti gli altri di grado quattro.

**Triangolazioni su sette punti.** L'unica con grado minimo
quattro è la bipiramide pentagonale. Un punto di grado sei
lascerebbe nell'altro disco una triangolazione di un esagono
senza punti interni. I quattro triangoli sono collegati
attraverso le tre diagonali in un albero. Un triangolo foglia
lascerebbe sul bordo un punto di grado due nel disco e di
grado tre nella rete. Rimangono due punti di grado cinque e
cinque di grado quattro. Preso un punto di grado cinque, il
disco fuori dalla sua corona ha cinque punti al bordo e uno
interno. Se il punto interno toccasse solo quattro punti del
bordo, i due che precedono e seguono quello omesso sarebbero
uniti dal lato del triangolo alla svolta. Quel lato taglierebbe
un orecchio e il punto omesso avrebbe grado tre nella rete.
Il punto interno tocca quindi tutti e cinque i punti al bordo.
I due poli di grado cinque sono separati dalla cintura.
Questo esclude $b=1$.

**Caso $b=0$.** Si ha $u=3$, $p=22$ e $c=4$. La rete $S$
ha 15 archi e grado minimo quattro per la formula, quindi
è una triangolazione ed è la bipiramide pentagonale.

## 3. Assegnazioni locali sulla bipiramide

Ogni pentagono $A$ ha un solo vertice fra tre pentagoni. I suoi
due archi da quel vertice portano ai due contorni grandi che
esso tocca. Attorno a un vertice fra tre pentagoni, le tre
gambe raggiungono tre grandi distinte. Fra le due grandi
raggiunte da un $A$ passa il suo raccordo. Nella rotazione di
$S$ ogni coppia dei tre raccordi è consecutiva dal lato della
gamba verso quel vertice. I tre raccordi delimitano dunque
uno dei triangoli di $S$. Ogni pentagono $C$ delimita a sua
volta un triangolo di $S$ con un lato comune fra grandi e due
raccordi, leggendo in ordine `HHPHP`. Una sponda di un raccordo
determina il pentagono che lo contiene da quella parte. Il
pentagono determina a sua volta la terna o il settore $C$.
Si ottengono quindi tutti i triangoli, cioè $(22-4)/3=6$ del
primo tipo e quattro del secondo.

Diamo ai punti di $S$ valori in $\{0,1,2,3\}$ e assegniamo
un simbolo dello stesso alfabeto a ciascun pentagono. Nel
triangolo delle tre gambe le tre posizioni sui lati
rappresentano tre pentagoni e ricevono simboli distinti. Nel
triangolo di un $C$ i due raccordi rappresentano lo stesso
pentagono e ricevono lo stesso simbolo. Il simbolo evita i
due valori agli estremi del lato. Sulle due sponde di un
raccordo i simboli sono distinti. Ai due estremi di un lato
fra grandi i valori sono distinti.

Indichiamo con $U,V$ i poli e con $0,1,2,3,4$ la cintura.
Per due lati fra grandi incidenti, in un polo gli estremi
sulla cintura distano due, perché nessun triangolo contiene
due di questi lati. Su un punto della cintura i due lati
sono opposti nell'ordine dei quattro incidenti. Due lati
disgiunti possono stare entrambi sulla cintura. Un raggio
e un lato della cintura hanno due posizioni relative. Due
raggi hanno poli opposti ed estremi a distanza uno o due.

I triangoli $U_i=(U,i,i+1)$ e $V_i=(V,i,i+1)$ hanno i lati
letti nell'ordine indicato, con indici modulo cinque. Il
valore è $1$ nei punti della seconda colonna e $0$ negli
altri. Il trattino indica un lato fra grandi. Nelle parole
si confrontano la prima voce di $U_i$ con l'ultima di
$U_{i-1}$, analogamente per $V$, e le due voci centrali di
$U_i,V_i$.

| Lati fra grandi | Punti di valore 1 | $U_0$–$U_4$ | $V_0$–$V_4$ |
|:---|:---|:---|:---|
| $U0,U2$ | $U$ | `-22 33- -22 312 33-` | `132 123 132 123 123` |
| $0U,0V$ | $0$ | `-22 123 123 123 22-` | `-33 132 132 132 33-` |
| $01,04$ | $0$ | `2-2 123 123 132 3-3` | `2-2 132 132 312 3-3` |
| $01,23$ | $1,3$ | `2-2 321 2-2 321 213` | `3-3 231 3-3 231 231` |
| $U0,12$ | $2,U$ | `-22 3-3 023 213 22-` | `132 3-3 231 231 213` |
| $U0,23$ | $3,U$ | `-22 312 3-3 023 22-` | `132 132 3-3 231 213` |
| $U0,V1$ | $1,U$ | `-22 023 213 213 22-` | `33- -33 123 123 132` |
| $U0,V2$ | $0,2$ | `-22 123 231 231 33-` | `231 33- -22 123 123` |

Identifichiamo le quattro quantità con $\mathbb F_2^2$ e
coloriamo ogni arco originale con lo XOR delle quantità sui
suoi due lati. Le quantità sono il valore del punto per
una grande e il simbolo assegnato per un pentagono. La
tabella garantisce che ogni XOR è non nullo. A ogni vertice
le tre coppie di quantità danno tre XOR distinti. Si ottiene
la Tait-colorazione sugli archi originali.

## 4. Da tre a cinque lati fra grandi

Indichiamo con $e$ il numero dei lati fra grandi, con $v_3$
il numero dei vertici fra tre grandi e con $i$ il numero di
grandi isolate. Ai tipi $A,B,C$ si aggiungono soltanto i
pentagoni $D$ di ordine `HHHHP` e $E$ di ordine `HHHHH`.
Siano $d_0,f_0$ i loro numeri. Il conteggio dei lati fra
grandi e pentagoni e quello degli estremi dei lati fra
grandi danno

$$X=11-2e-u=b+c+2d_0+3f_0,\qquad
T=2e-3v_3=2b+c+3d_0+5f_0.$$

Quindi $e\le5$ e $c\le 2X-T$. Una grande isolata di taglia
dispari tocca almeno un pentagono $C$ nella sua posizione
grande singola. Infatti lungo il contorno, a ciascun settore
$A$ un raccordo si alterna a un raggio verso tre pentagoni,
mentre un settore $C$ conserva il tipo raccordo a entrambi gli
estremi. Tutti gli altri tipi richiedono un lato fra grandi.
Segue $i-u\le c$.

Un vertice fra tre grandi determina tre lati fra grandi.
Terne distinte possono condividere al più un lato. Con cinque
lati disponibili, se vi sono due terne queste consumano tutti
i lati, formando due triangoli con un lato comune. Gli stessi
cinque lati ammettono solo quei due triangoli. Una stessa
terna compare al più a un vertice, perché due occorrenze
costringerebbero due delle facce a condividere due lati.
Dunque $e=5$ dà $v_3\le2$, quindi $T\ge4$ e $2X\le2$.

Con $e=4$, due terne richiederebbero almeno cinque lati,
quindi $v_3\le1$. Allora $T\le2X$ impone $v_3=1$ e $u=0$.
I tre lati della terna coinvolgono tre grandi. Il quarto
lato ne aggiunge al più due e lascia almeno due grandi
isolate. Essendo eptagoni, richiedono ciascuna un pentagono
$C$ nella posizione singola. Ogni $C$ può servire una sola
isolata, ma $c\le2X-T=1$.

Consideriamo $e=3$. Se i lati formano un triangolo fra tre
grandi, la curva a tre attraversamenti isola il vertice fra
essi. Nessun pentagono tocca tutte e tre le grandi del
triangolo. Le tre coppie dovrebbero essere consecutive sulla
rotazione del pentagono. Restano $c=T=3$, $X=3$, $u=2$.
Su ciascuna delle tre grandi le due grandi vicine sono
consecutive e sono bordate da due settori $C$. Fuori da essi
ci sono $|H|-4$ settori $A$ che alternano raccordo e raggio
fra due raccordi. La taglia $|H|$ è pari per tutte e tre e
servirebbe $u\ge3$.

Se i tre lati formano una foresta, $T=6$ e $f_0=0$. Un settore
$B$ collega due lati che condividono una grande, lasciando
esattamente un settore fra di essi sulla grande comune. Una
coppia di lati può farlo una sola volta, perché altrimenti
la grande comune avrebbe quattro lati. Un $D$ usa entrambi
i settori centrali su un cammino di tre lati fra quattro
grandi, quindi è unico ed esclude ogni $B$. Costruiamo $S$
come nel §2, con un collegamento trasversale per ciascun
lato fra grandi. Per i gradi vale la stessa formula, sottraendo dal
numeratore un'unità se $H$ è una delle due grandi interne
incontrate dal $D$. Questo perché $D$ contribuisce un raccordo
sulle due grandi estreme e nessuno sulle due interne.

Con un $D$ si hanno $u=0$, $c=3$ e tre grandi isolate.
Ciascuna è un eptagono e riceve uno dei tre $C$ nella posizione
singola. Dalla formula i sette gradi in $S$ sono tutti quattro.
È il caso a 14 archi del §2, già escluso.

Senza $D$, si ha $b=u+1$ e $c=4-2u$. Per tre lati disgiunti
non ci sarebbe alcun $B$. Per una stella al più due $B$
sono possibili, perché tre lascerebbero solo sei lati sulla
grande centrale. I $C$ non possono toccare una foglia come
grande singola, in quanto la foglia tocca la grande centrale.
Almeno due foglie vedono un solo $B$ e la formula impone loro
taglia pari, contro $u\le1$.

Rimangono i cammini, con i seguenti conteggi.

- Un cammino di due lati e un lato separato danno $b=1$,
  $u=0$. Alle due foglie del cammino serve un $C$ nella
  posizione singola per la parità. Li forniscono gli estremi
  del lato separato. Gli altri due $C$ vanno alle due grandi
  isolate, una per ciascuna. I sette gradi in $S$ sono quattro.
- Un cammino di tre lati con $b=1$ dà ancora $u=0$. La foglia
  del cammino che vede il $B$ necessita di un $C$ nella
  posizione singola. Alle tre isolate servono gli altri tre
  $C$. Di nuovo tutti i gradi in $S$ sono quattro.
- Con un cammino di tre lati e $b=2$, il budget è $u=1$.
  Le due $C$ nella posizione singola raggiungono due isolate
  distinte. La terza isolata usa l'unico eccesso passando a
  otto lati. Nessuna $C$ rimane per le due foglie, ciascuna
  con un $B$. Le loro taglie dovrebbero essere pari.

I casi in cui $S$ ha sette gradi quattro sono esclusi dalla
diagonale del §2. Tutti i casi con almeno tre lati fra grandi
portano quindi a una contraddizione.
