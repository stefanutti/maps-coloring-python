# Ricostruzione della colorazione di Tait da Theta

*Versione 1 · 4 dicembre 2026*

Il reinserimento di un digono è sempre possibile. Il mezzo scambio proposto
per una fusione singola e i due scambi su archi di ciclo per una fusione
doppia producono una colorazione di Tait quando il perimetro di partenza è
bicolore. Per risalire l'intero filo di Arianna occorre anche garantire la
condizione cromatica per la mossa successiva. Il quadrilatero dell'esempio
della v8 è tricolore in ogni colorazione di Tait. Una fusione ammessa fra
due esagoni mostra inoltre che, su alcune tracce, nemmeno uno scambio su
un ciclo bicolore più ampio permette il reinserimento. [Riduzione v8](wave_to_theta-v8.md) · [Criterio e controesempio in v5, §§4–5](wave_to_theta-v5.md#4-when-a-tait-colouring-lifts)

## 1. Il filo di Arianna e lo schema

Sia $G_0\to\cdots\to G_m=\Theta$ una traccia ammessa dalla v8. Tutti i
grafi sono cubici, connessi, senza cappi né ponti e immersi sulla sfera.
Una colorazione di Tait assegna a ogni arco uno dei tre colori $R,G,B$,
con tutti e tre distinti a ogni vertice. In $\Theta$ si assegna un colore
diverso a ciascuno dei tre archi paralleli. Per una mossa $G\to H$ il filo
deve identificare gli archi cancellati $X$, i cammini che la soppressione
ha sostituito con archi di $H$ e le facce coinvolte. Gli archi paralleli
si distinguono per identità.

![Schizzo della riduzione per onde e del percorso inverso da Theta, con i colori R, G e B.](figures/reconstruction-from-theta.jpeg)

Lo schizzo si legge dal basso verso l'alto nel verso inverso. I due disegni
in basso mostrano $\Theta$ con i tre colori, seguiti dagli schemi con i
digoni. Nei passaggi superiori le etichette numeriche indicano le lunghezze
delle facce. L'avvertenza sul ponte riguarda l'ammissibilità di una
cancellazione nel verso diretto. Per il verso inverso formalizzo il mezzo
scambio come nella descrizione scritta. La nota «1 merge don't swap» può
riferirsi all'assenza di uno scambio aggiuntivo dopo il mezzo scambio. Un
reinserimento singolo con i soli colori ereditati lascia due archi dello
stesso colore a ciascun estremo ripristinato. [Riduzione v8, Lemma 4](wave_to_theta-v8.md#lemma-4-single-and-double-mergers)

## 2. Criterio di parità per il reinserimento

In una colorazione di Tait, il sottografo degli archi di due colori è
2-regolare. Le sue componenti sono cicli alternanti, inclusi i digoni.
Scambiare i due colori su un ciclo intero conserva la colorazione di Tait.

Data la colorazione di $H$, espandiamo ogni arco sostitutivo nel suo
cammino di $G-X$ e diamo a tutti i segmenti il colore di quell'arco. Gli
archi non soppressi ereditano il proprio colore. I
vertici ripristinati, cioè gli estremi degli archi di $X$, sono i
**vertici marcati**. Ciascuno ha due segmenti dello stesso colore
ereditato. Un arco di $H$ può corrispondere a un cammino che contiene
più vertici marcati.

**Lemma.** Esiste una colorazione di Tait di $G$ ottenuta scambiando
esclusivamente $R$ e $G$ nei segmenti e dando colore $B$ a tutti gli archi
di $X$ se e solo se valgono entrambe le condizioni.

1. Tutti i cammini con vertici marcati ereditano $R$ oppure $G$.
2. Ogni ciclo $R$–$G$ di $H$, una volta espanso, contiene un numero pari
   di vertici marcati.

*Dimostrazione.* A ogni vertice di $H$ sul ciclo si devono scambiare o
entrambi i colori incidenti o nessuno dei due. A ogni vertice marcato si
deve scambiare esattamente uno dei due segmenti per avere $R,G,B$ dopo
l'aggiunta dell'arco blu. Il colore ereditato deve quindi essere $R$ o $G$.
Percorrendo ogni ciclo espanso, si passa da segmenti scambiati a segmenti
con il colore ereditato, o viceversa, esattamente ai marcatori. Il numero
di transizioni in un giro è pari. Viceversa, se le condizioni valgono,
si accoppiano i marcatori consecutivi su ogni ciclo e si scambiano $R,G$
sui tratti fra i marcatori di ogni coppia. Questo realizza esattamente
le transizioni richieste. Aggiungere gli archi blu completa la
colorazione. $\square$

Il **mezzo scambio** con due marcatori è lo scambio lungo uno dei due
tratti di ciclo compresi fra i marcatori. I tratti possono avere lunghezze
diverse. Se il bordo della faccia fusa è bicolore, quel bordo è un intero
ciclo bicolore di $H$. La sua espansione contiene tutti gli estremi degli
archi cancellati, perché ogni soppressione ha abbreviato quel bordo
lungo il cammino registrato nel filo. Ci sono due marcatori per una
fusione singola e quattro per una doppia. Il lemma si applica al bordo
in entrambi i casi. [Criterio di parità in v5, Proposizione 9](wave_to_theta-v5.md#proposition-9-parity-criterion)

## 3. Reinserimento di un digono

Sia $ab$ l'arco sostitutivo del cammino $a-u-v-b$. Se il suo colore è $c$,
si dà $c$ a $au$ e $vb$ e si assegnano gli altri due colori ai due archi
paralleli fra $u$ e $v$. I tre archi a ciascuno dei nuovi vertici hanno
colori distinti e ai vertici $a,b$ arriva ancora il colore $c$. L'inverso
vale quindi per qualunque colorazione di $H$.

Se il digono era l'onda appena chiusa, il suo bordo ripristinato è già
bicolore. Se invece $ab$ sta sul bordo bicolore dell'onda da conservare,
di colori $c,d$, si assegna $d$ al parallelo sul lato di quell'onda. Sul
bordo il segmento di colore $c$ diventa il tratto $c,d,c$. Questo copre
anche l'inverso dell'assorbimento di un digono da parte dell'onda. Se il
reinserimento è lontano dal bordo dell'onda, il bordo eredita tutti i suoi
colori.

## 4. Reinserimento di una fusione singola

Sia $e=uv$ l'arco da ripristinare e supponiamo che nessuna delle due
facce originarie sia un digono. I marcatori $u,v$ appartengono a due
archi sostitutivi distinti $p,q$. Se fossero nello stesso cammino, il
segmento fra loro sarebbe parallelo a $e$, che apparterrebbe a un digono
per il Lemma 1 della v8.

Se il bordo fuso è $R$–$G$, lo espandiamo, scambiamo $R,G$ su uno dei due
tratti fra $u$ e $v$ e diamo $B$ a $e$. Il criterio di parità dimostra
che la regola funziona. Le due facce ripristinate hanno ciascuna un tratto
$R$–$G$ lungo almeno due archi, quindi contengono entrambi i colori del
tratto e il blu di $e$. In particolare, anche quando si ripristinano due
facce pari, **entrambe risultano tricolori con questa regola**.

La condizione esatta per un reinserimento con un solo mezzo scambio,
partendo dalla colorazione data, è che $p$ e $q$ appartengano a uno stesso
ciclo bicolore di $H$. Infatti i due marcatori devono trovarsi sullo
stesso ciclo per soddisfare la parità. Quel ciclo può percorrere archi
esterni al bordo fuso. [Riduzione v8, Lemma 1](wave_to_theta-v8.md#lemma-1-faces-corners-and-parallel-edges) · [v5, Lemma 10](wave_to_theta-v5.md#lemma-10-single-mergers)

## 5. Reinserimento di una fusione doppia

Siano $W$ l'onda prima della fusione, $O_1,O_2$ le vicine dispari assorbite
ed $e_1,e_2$ gli archi cancellati. I quattro estremi sono distinti.
Poniamo $P_i=\partial O_i-e_i$. I due cammini $Q_1,Q_2$ sono i tratti
rimasti di $\partial W$ dopo aver tolto $e_1,e_2$. Il bordo fuso, espanso
prima di ripristinare gli archi, ha l'ordine ciclico

$$
P_1\,Q_1\,P_2\,Q_2.
$$

Questo segue dalla disposizione delle facce nella v8. Ogni $O_i$ incontra
$W$ solo lungo $e_i$ e ai suoi estremi, e le due facce assorbite sono
disgiunte anche ai vertici. I quattro marcatori sono i punti di raccordo
fra i cammini. [Riduzione v8, Lemmi 1–2](wave_to_theta-v8.md#2-faces-and-safe-mergers)

Se il bordo di partenza è $R$–$G$, si scambiano $R,G$ su $Q_1$ e $Q_2$
e si danno entrambi gli archi $e_1,e_2$ al blu. Ogni marcatore ha
esattamente un segmento scambiato. Per il lemma del §2 questo è un
reinserimento valido. Il filo determina entrambi i tratti, anche quando
un solo arco sostitutivo contiene due marcatori.

**L'onda ripristinata usa tutti e tre i colori.** Ogni $P_i$ ha
$|O_i|-1$ archi, un numero pari. Il suo primo e ultimo arco hanno quindi
colori opposti. Agli estremi di $e_i$, i due archi di $W$ che proseguono
nei $Q_j$ devono avere rispettivamente il colore opposto a quello di
$P_i$ in quel vertice, poiché $e_i$ è blu. Su $W$ compaiono così $B,R,G$.

Uno scambio successivo di un ciclo $B$–$R$ o $B$–$G$ è una mossa di Kempe
ben definita dopo il reinserimento. Se si aggiungessero solo gli archi
blu ai segmenti ereditati, ai marcatori comparirebbero due archi dello
stesso colore e uno blu, e la componente dei due colori potrebbe avere
grado tre. Dopo il reinserimento corretto, lo scambio di cicli interi di
una sola coppia non rende bicolore $W$.

- Con $B$–$R$, a un estremo di $e_i$ il bordo di $W$ ha due archi
  consecutivi con quei due colori. Appartengono allo stesso ciclo e
  continuano a mostrare entrambi i colori dopo lo scambio. Sul bordo
  compare anche il verde, che la coppia scelta lascia come prima.
- Con $B$–$G$ vale lo stesso argomento scambiando i ruoli di $R$ e $G$.
- Con $R$–$G$, tutto il perimetro espanso $P_1Q_1P_2Q_2$ è ancora un
  solo ciclo $R$–$G$. Il suo scambio permuta i due colori lungo entrambi
  i $Q_j$, mentre $e_1,e_2$ restano blu.

Il prossimo esempio esclude anche la possibilità generale di ottenere
un'onda bicolore con una successione di scambi su coppie diverse.

## 6. Il quadrilatero della traccia v8

Nell'esempio della v8 la traccia è
$G_{12}\to G_{10}\to G_6\to K_4\to\Theta$. In $G_{10}$ l'onda è
$W=(0,1,4,3)$ e il doppio passo assorbe i due triangoli $(0,2,1)$ e
$(3,4,5)$ cancellando $01$ e $34$. L'inverso parte dal digono di $G_6$,
che ha bordo bicolore. [Esempio svolto della v8](wave_to_theta-v8.md#5-worked-reduction-to-theta)

In ogni colorazione di Tait di $G_{10}$ i tre archi del triangolo
$(0,2,1)$ hanno colori distinti. Al vertice $0$ l'arco $03$ deve avere
il colore di $12$. Al vertice $1$ l'arco $14$ deve avere il colore di
$02$. Perciò il bordo di $W$ contiene i tre colori già sugli archi
$03,14,01$. Nessuna colorazione di Tait di $G_{10}$ ha $W$ bicolore.

Il successivo reinserimento $G_{10}\to G_{12}$ suddivide $03$ e $14$.
Si può eseguirlo sulla stessa traccia con il criterio più debole del §4.
Per esempio, colorando di $R$ e $G$ rispettivamente i due paralleli di
$G_6$ che espandono i cammini $2-0-3-5$ e $2-1-4-5$, il reinserimento
doppio scambia i colori su $03$ e $14$. Nel risultato entrambi gli archi
stanno sul ciclo $R$–$G$ $(0,3,5,4,1,2)$, che permette il mezzo scambio.
[Colorazione esplicita di tutta la traccia in v5](wave_to_theta-v5.md#6-worked-trace-with-a-full-colouring-lift)

## 7. Una fusione fra esagoni senza alcun mezzo scambio

Il criterio del ciclo comune può fallire per **ogni** colorazione del
grafo ridotto, anche per una fusione iniziale pari–pari ammessa dalla v8.
Riprendo la costruzione della Proposizione 13 di v5 e ne esplicito il
controllo cromatico. [v5, §5](wave_to_theta-v5.md#5-a-safe-merger-with-no-two-colour-lift) · [Configurazione di Tilley, §5 e figura 2](https://www.mdpi.com/2227-7390/6/12/309)

Nella triangolazione icosaedrica si chiamino $N,S$ i poli e
$A_0,\ldots,A_4$ e $B_0,\ldots,B_4$ i due anelli. Gli indici sono modulo
cinque. $N$ è unito agli $A_i$, $S$ ai $B_i$, e $A_i$ è unito a $B_i$ e
$B_{i-1}$, oltre agli archi dei due anelli. Togliendo $NA_0$ si ottiene
$T'$ con un quadrilatero $(N,x,A_0,y)$, dove $x=A_1$ e $y=A_4$.
Aggiungendo $xy$ si ottiene la triangolazione $T$.

Il duale $G=T^*$ è cubico, connesso e semplice. Le facce triangolari di
$T$ attorno a ciascun vertice di $T$ formano un ciclo in $G$, e quindi
ogni arco di $G$ è su un ciclo. I vertici $x,y$ hanno grado sei, per cui
l'arco $e$ duale di $xy$ separa due esagoni $x^*,y^*$ che condividono
solo $e$.
La fusione è un avvio ammesso dalla v8. Per il grafo ridotto $H$, il
duale $H^*$ si ottiene da $T'$ identificando $x,y$ nel vertice $w$ della
faccia fusa e unificando i due paralleli verso $N$ e i due verso $A_0$.
Questi due nuovi archi di $H^*$ sono i duali dei sostitutivi $p,q$.

**Vincolo cromatico in $T'$.** In una colorazione propria dei vertici di
$T'$ con $x,y$ entrambi di colore $0$, nessun cammino da $N$ ad $A_0$
usa solo due colori fra $1,2,3$.

*Dimostrazione.* Supponiamo che esista un tale cammino. Rinominiamo i
suoi colori $1,2$, con $N$ di colore $1$ e $A_0$ di colore
$t\in\{1,2\}$. Gli adiacenti $A_2,A_3$ vedono ciascuno $0$ e $1$ e
prendono $2,3$ in un qualche ordine. Per la riflessione
$A_i\mapsto A_{-i}$, $B_i\mapsto B_{-i-1}$, possiamo assegnare $2$ ad
$A_2$ e $3$ ad $A_3$. Gli adiacenti $B_4,B_0$ usano i due colori
diversi da $0,t$, quindi $S$ ha colore $0$ o $t$. I colori possibili
per $B_1,B_2,B_3$ sono, rispettivamente, $\{1,3\}$, $\{0,1\}$ e
$\{1,2\}$, dalle loro adiacenze all'anello $A$.

- Se $S$ ha colore $0$, allora $B_2$ ha colore $1$ e $B_1$ ha colore
  $3$. Segue che $B_0$ ha colore $3-t$ e $B_4$ ha colore $3$. Gli altri
  vicini dei due estremi di $A_0B_0$ hanno colore $0$ o $3$.
  Nel sottografo dei colori $1,2$ la componente di $A_0$ è il solo arco
  $A_0B_0$.
- Se $S$ ha colore $t=1$, le adiacenze a $S$ forzano $B_1$ di colore
  $3$ e $B_2$ di colore $0$. Se $S$ ha colore $t=2$, allora $B_3$ ha
  colore $1$, che forza $B_2$ di colore $0$ e $B_4$ di colore $3$.
  Segue $B_0$ di colore $1$ e $B_1$ di colore $3$. In entrambi i casi
  la componente di $N$ nei colori $1,2$ è il solo arco $NA_2$, perché
  gli altri vicini dei suoi estremi hanno colore $0$ o $3$.

Le due possibilità escludono il cammino. $\square$

**Conseguenza per il reinserimento.** Ogni colorazione di Tait di $H$
induce una colorazione propria dei vertici di $H^*$ con $w$ di colore
$0$. Basta identificare i tre colori degli archi con gli elementi
non nulli di $\mathbb F_2^2$ e sommare il colore dell'arco attraversato
a ogni passo duale. La somma su un taglio di $H$ è zero perché la somma
dei tre colori a ogni vertice è zero. Ogni ciclo duale attraversa un
taglio e ogni passeggiata duale chiusa si decompone in cicli e ritorni.
Il colore così assegnato è dunque indipendente dal percorso. La
colorazione si trasferisce a $T'$ dando ad $x,y$ il colore $0$.

Se $p,q$ stessero sullo stesso ciclo di colori $a,b$, la faccia $w$
starebbe da un lato di quel ciclo. Seguendo il lato opposto da $p$ a
$q$ si incontrano le facce da $N$ ad $A_0$. A ciascun vertice del ciclo
la faccia su quel lato resta la stessa o cambia attraversando il terzo
arco, di colore $a+b$. Cominciando in $N$ con colore $a$ o $b$ si
visita così solo una faccia di colore $a$ o $b$ a ogni passo. Si
otterrebbe un cammino bicolore da $N$ ad $A_0$ in $T'$, escluso dal
vincolo appena dimostrato. Dunque nessuna colorazione di Tait di $H$
consente un mezzo scambio per ripristinare $e$.

Le colorazioni proprie dei duali nella tabella danno colorazioni di Tait
sia di $H$ sia di $G$. A ogni arco del grafo cubico si assegna la
differenza in $\mathbb F_2^2$ dei colori delle facce ai suoi lati. A
ogni vertice le tre facce incidenti formano un triangolo nel duale,
quindi le tre differenze sono distinte. La riga per $H^*$ è scritta su
$T'$ con $x,y$ dello stesso colore. [Colorazioni in v5, §5](wave_to_theta-v5.md#5-a-safe-merger-with-no-two-colour-lift)

| Duale | $N$ | $S$ | $A_0,\ldots,A_4$ | $B_0,\ldots,B_4$ |
|---|---:|---:|---|---|
| $H^*$ | 1 | 0 | $(1,0,2,3,0)$ | $(2,3,1,2,3)$ |
| $T=G^*$ | 1 | 2 | $(1,0,2,3,2)$ | $(3,1,0,1,0)$ |

La v8 garantisce che la traccia che comincia con questa fusione possa
proseguire fino a $\Theta$. Qualunque sia il suffisso scelto, se il
percorso inverso arriva a $H$ con una colorazione di Tait, lì il
criterio del §4 fallisce anche dopo scambi su cicli interi in $H$. Lo
stesso ostacolo può comparire durante un'onda. Si suddividono due lati
opposti dell'esagono $x^*$ diversi da $e$ e si uniscono i nuovi vertici
all'interno della faccia. La fusione iniziale dei due pentagoni
risultanti recupera $G$ con $x^*$ come onda attiva, che può poi assorbire
l'esagono $y^*$ attraverso $e$.

## 8. Ricostruzione deterministica su una traccia compatibile

Si fissano ordini per i colori e per gli identificativi di archi e
vertici. Si colora $\Theta$ secondo questi ordini. Per ogni digono si
usa la regola del §3, assegnando i due colori residui in ordine ai
paralleli quando il lato dell'onda lascia libera la scelta. Per una
fusione si sceglie la prima coppia che soddisfa il criterio del §2 fra
le tre coppie possibili. Su ogni ciclo espanso con marcatori si parte
dal marcatore di identificativo minore e si segue il segmento incidente
di identificativo minore, poi si accoppiano i marcatori consecutivi.
Quando si usa il bordo bicolore di una fusione doppia, si possono
scegliere direttamente i due tratti $Q_1,Q_2$ del §5.

**Teorema condizionale.** Se il criterio è soddisfatto a ogni fusione
per le colorazioni via via ottenute, questa procedura deterministica
ricostruisce una colorazione di Tait di $G_0$. La base è la colorazione
di $\Theta$. Ogni passo induttivo ripristina il grafo registrato nel
filo e lo colora per il lemma del §2 o per la regola del digono.

La v8 garantisce la traccia strutturale e la parità del bordo di ogni
onda attiva. Il §6 esclude il bordo bicolore come invariante
generale. Il §7 esclude il mezzo scambio come inverso di ogni fusione
ammessa, anche potendo scegliere la colorazione del grafo ridotto. Per
estendere la ricostruzione a tutti gli input con queste mosse resta da
dimostrare che si può sempre scegliere una traccia le cui colorazioni
successive soddisfano il criterio, oppure dare una regola di
ricolorazione più ampia per le fusioni che lo violano.
