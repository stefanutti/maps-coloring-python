# Sei settori pentagonali consecutivi attorno a un ottagono

In un nucleo cubico sferico con facce di taglia almeno
cinque, senza tagli ciclici di meno di cinque archi e
senza tagli ciclici non banali di cinque archi, si può
scegliere un diamante quando compare. In assenza di
diamanti, un ottagono con sei pentagoni consecutivi
offre una riduzione con reinserimento diretto. Si
toglono 21 vertici e se ne aggiunge uno. La prova
di reinserimento vale per un centro pari con due
settori omessi consecutivi e tutte le altre facce
vicine pentagonali, se la chiusura è ammissibile.
I §§4–6 danno inoltre una scelta ammissibile e
diretta per un decagono con zero o un vicino di
taglia almeno sette e tutti gli altri pentagonali.

## 1. Il disco e la chiusura

Sia il centro lungo $2m+2$ e siano
$v_0,\ldots,v_{2m+1}$ i suoi vertici.
I settori conservati sono quelli dei
lati $v_iv_{i+1}$ per $0\le i<2m$.
Scriviamo $w_i$ per l'estremo del
raggio da $v_i$, per $0\le i\le2m$.
Il bordo dei settori segue il
cammino $w_i,p_i,w_{i+1}$ fra
raggi consecutivi. Chiudono il
disco i due raggi estremi e il
cammino $v_{2m},v_{2m+1},v_0$.
Le porte sono $w_0,p_0,\ldots,
p_{2m-1},w_{2m},v_{2m+1}$.

La giustificazione del disco è
quella delle corone. Le porte
$p_i$ sono sui settori conservati.
Una corda verso un estremo $w_0$
o $w_{2m}$ darebbe un contatto
ulteriore col settore omesso che
lo tocca. Una corda fra i due
estremi sarebbe un secondo arco
comune ai due settori omessi.
L'unico lato comune di questi
due settori è il raggio da
$v_{2m+1}$, che termina fuori
dal disco. Anche le altre
corde sono escluse dalla
geometria della corona.
[Geometria delle intersezioni](primal_fullerene_coverage-v1.md#1-scelta-e-geometria-della-corona)

La chiusura appaia $p_{2j}$ con
$p_{2j+1}$ per $0\le j<m$.
Un nuovo vertice raccoglie
le tre porte $w_0,w_{2m},v_{2m+1}$.
I raccordi e la stella si
disegnano nel disco senza
incroci. Gli attacchi esterni
delle due porte appaiate sono
distinti, perché un attacco
comune chiuderebbe un ciclo di
quattro archi.

## 2. Ripristino lungo coppie di settori

Dalla chiusura si leggono i colori
distinti $A,B,C$ delle tre porte
$w_0,w_{2m},v_{2m+1}$ e un
colore $x_j$ comune alle due
gambe del settore appaiato $j$.
Poniamo i colori $A,B$ sui
lati $v_{2m+1}v_0$ e
$v_{2m}v_{2m+1}$. Il vertice
$v_{2m+1}$ è già proprio.

Avanziamo sul ciclo centrale
e sul cammino esterno in
parallelo. Prima di ogni
coppia di settori, i colori
in ingresso in alto e in
basso sono uguali a $k$,
con $k\ne B$. All'inizio
$k=A$. Sia $x$ il colore
delle gambe nella coppia.
Se $k\ne x$, scegliamo
$k'=k$. Altrimenti scegliamo
l'unico colore $k'$
diverso da $x$ e $B$.
Poniamo $\ell=k'\oplus x$.
I colori $\ell,k,x$ soddisfano
$\ell\ne k$ e $\ell\ne x$.

Il primo raggio della coppia
riceve $k\oplus\ell$.
L'arco centrale e il primo
arco del cammino esterno
ricevono entrambi $\ell$.
Il secondo arco del
cammino esterno riceve
$k'=\ell\oplus x$. Il
raggio successivo riceve
$x$. Il secondo arco
centrale riceve $k'$ e
il secondo settore ha
di nuovo colori esterni
$\ell,k'$. Quindi si
esce dalla coppia con
$k'$ su entrambi gli
archi e $k'\ne B$.
A ogni vertice risultano
tre colori distinti.

All'ultimo raggio si
mette $k\oplus B$. I
due archi in uscita
sono già entrambi $B$.
Questo conclude in
tempo lineare nella
taglia del disco e
con zero scambi.

## 3. Ammissibilità per l'ottagono

Per $m=3$ ci sono nove porte,
con distanze sul bordo al
più due fra consecutive.
L'esterno è connesso per lo
stesso argomento del disco
eptagonale. Una componente
contigua con al più quattro
gambe sarebbe un albero di
al più due vertici e darebbe
un ciclo di al più quattro
archi. Anche la sponda di
un ponte con al più tre
gambe sarebbe un albero
troppo piccolo.
[Argomento per l'esterno](primal_heptagon_four_pentagons-v1.md#2-la-chiusura)

Resta un ponte con quattro
gambe sulla sponda minore.
Se essa è un albero, una
foglia dalla parte opposta
al ponte ha due porte
consecutive. Se contiene
un ciclo, il taglio dei
quattro raccordi e del
ponte è un taglio ciclico
di cinque archi. Il
disco sta intero sulla
sponda opposta. Per
l'ipotesi sui tagli la
sponda minore è dunque
un pentagono facciale $T$.

Le quattro gambe escono
da quattro vertici consecutivi
di $T$ e arrivano a quattro
porte consecutive del disco
nello stesso ordine o al
rovescio. Infatti si possono
leggere nell'anello fra
i due contorni. Il ponte
esce dall'intervallo
contenente il quinto vertice
di $T$. L'altra sponda
connessa arriva alle cinque
porte rimanenti soltanto
nell'intervallo corrispondente
del disco. I tre archi di
$T$ fra le gambe incontrano
quindi altrettanti intervalli
fra porte successive.

Ciascuna delle tre distanze
lungo il disco deve essere
due. Una distanza uno darebbe
un quadrilatero insieme al
lato di $T$ e alle due gambe.
Con distanza due si ottiene
un pentagono facciale. Infatti
un 5-ciclo è privo di corde
per la girth. Se ci fossero
vertici su entrambi i lati
servirebbero almeno tre archi
uscenti per lato, perché un
taglio di uno o due archi è
escluso. Il ciclo ha soltanto
cinque archi uscenti. Si
trovano quindi tre pentagoni
consecutivi attorno a $T$,
cioè un diamante.

In assenza del diamante
l'esterno è senza ponti.
La chiusura del §1 è allora
connessa e senza ponti
perché ogni arco nuovo
ha un percorso alternativo
attraverso l'esterno. Il
ridotto conserva la
cubicità e l'immersione
sferica. Per centri pari
più lunghi la stessa prova
di reinserimento si può
usare quando si verifica
che il cap è ammissibile.

## 4. Un solo settore omesso

Per un centro pari con un solo settore omesso,
i settori conservati sono in numero dispari.
Le porte del disco sono due estremi $w_0,w_t$
e i portini $p_0,\ldots,p_{t-1}$, dove $t$
è il numero di settori conservati. Il bordo
si chiude con il cammino $w_t,v_t,v_0,w_0$,
che usa il lato centrale verso il settore
omesso. Supponiamo che quel settore abbia
almeno sette lati. Anche qui i contorni
escludono archi aggiuntivi fra porte. In
particolare fra $w_0,w_t$ ci sarebbe una
corda del settore omesso.

Un nuovo vertice raccoglie $w_0,p_0,w_t$.
Appaiamo i portini rimanenti
$p_1p_2,p_3p_4,\ldots$. Indichiamo con
$A,x,B$ i colori delle tre porte della
stella, nello stesso ordine. Il lato
centrale verso il settore omesso riceve
$B$. Entriamo dunque nel primo settore
con $B$ sul ramo centrale e $A$ sul
ramo esterno. Il primo raggio riceve
$x$, il primo lato centrale $A$ e i
due lati esterni del settore $B,A$.
Entriamo nella prima coppia con
$A$ su entrambi i rami. Si applica
la ricorrenza del §2, conservando
$k\ne B$ fino all'ultimo raggio.
Il raggio finale $k\oplus B$
chiude la parte centrale e quella
esterna con il colore $B$ già
fissato. La chiusura riflessa
funziona per simmetria. Per un
decagono si tolgono 29 vertici
e se ne aggiunge uno.

## 5. Tutti i settori conservati

Con un centro pari e tutti i
settori pentagonali, i due
rami della costruzione sono
due cicli. La chiusura
appaia tutti i portini
consecutivi $p_0p_1,p_2p_3,
\ldots$. Si usa la stessa
ricorrenza del §2 sulla
parola delle coppie, ma
stavolta lo stato $k$
deve tornare a se stesso.

Teniamo come stati due
colori fissati, per esempio
1 e 2. Quando il colore
della coppia è 1, lo stato
dopo la coppia è sempre 2.
Con il colore 2 è sempre 1.
Con il colore 3 si conserva
lo stato. Si sceglie come
stato iniziale quello
uscente dall'ultima coppia
che ha colore 1 o 2, oppure
uno stato qualsiasi se
tutte hanno colore 3. Si
chiudono così entrambi i
cicli. Nel decagono ci
sono 30 vertici nel disco
e il cap non ne aggiunge.

## 6. Ammissibilità per i due decagoni

Per entrambe le forme, due porte
consecutive distano al più due
sul bordo, salvo la coppia
$w_t,w_0$ del §4. In quel caso
distano tre. Se avessero un
vicino esterno comune, il
cammino di tre lati e le
due gambe formerebbero un
pentagono sul lato omesso,
contro la taglia del settore.
Inoltre, i loro estremi esterni
non possono essere adiacenti.
L'arco fra gli estremi, le
gambe e il cammino formerebbero
un esagono sul lato omesso.

Qui ogni 5-ciclo o 6-ciclo
è facciale. Una corda darebbe
un ciclo di al più quattro
lati. Se il ciclo avesse
vertici su entrambi i lati,
almeno tre archi uscirebbero
per lato. Per il 5-ciclo
è già impossibile. Per il
6-ciclo, tre archi verso
un lato devono isolare
un vertice per il vincolo
sui tagli ciclici. Due dei
suoi tre attacchi sul
ciclo distano al più due,
dando un ciclo di al più
quattro archi. Il ciclo
breve costruito sul lato
omesso è quindi proprio
il contorno di quel settore.

Se l'esterno è disconnesso,
una componente contigua
ha al più cinque porte.
Se è un albero ha al più
tre vertici. Una foglia
con due porte le ha
consecutive nell'ordine
ciclico della componente,
perché il resto della
componente è connesso.
Con più di un vertice ci
sono almeno due foglie.
Al più una coppia di foglia
può attraversare l'intervallo
occupato dalle altre
componenti. Un'altra usa
due porte consecutive
sull'intero bordo, appena
escluse. Un unico vertice
con tre gambe è escluso
allo stesso modo.

Una componente ciclica
con al più cinque porte
deve essere un pentagono
con cinque gambe, per
l'ipotesi sui tagli. I
cinque raccordi conservano
l'ordine nell'anello fra
i contorni. I quattro
lati fra attacchi
consecutivi nella parte
contigua danno quattro
pentagoni consecutivi
attorno alla componente.
Infatti una distanza uno
darebbe un quadrilatero,
la distanza tre nel §4
è appena esclusa quando
gli estremi esterni sono
adiacenti, e la distanza
due dà un pentagono.
Ne seguirebbe un
diamante. L'esterno è
perciò connesso.

Un ponte con al più
quattro gambe da una
parte isolerebbe, nel
grafo originale, una
sponda con al più cinque
archi di taglio. Se la
sponda è un albero,
una foglia ha due
porte consecutive.
Altrimenti è un
pentagono e il ponte
esce dal suo quinto
vertice. L'argomento
del §3 dà tre pentagoni
consecutivi attorno a
quella sponda. Quindi
ogni ponte ha almeno
cinque gambe per parte.

Nel §5 le parti sono
necessariamente $5+5$.
Un accoppiamento delle
porte attraversa sempre
una bipartizione in due
sponde di taglia dispari.
Ogni ponte è aggirato.

Nel §4 resta il tipo
$5+6$. Numeriamo le porte
da 0 a 10 cominciando con
$w_0$ e finendo con $w_t$.
Per non essere aggirato
il ponte deve avere una
sponda di cinque porte
unione di una stella e
un raccordo. Questa
sponda è un intervallo
ciclico, come nel §2
della nota sull'eptagono.
Con la stella $10,0,1$
i soli intervalli
possibili sono

$$
\{10,0,1,2,3\},\qquad\{8,9,10,0,1\}.
$$

Con la chiusura
riflessa gli intervalli
possibili sono

$$
\{9,10,0,1,2\},\qquad\{7,8,9,10,0\}.
$$

Ogni intervallo della
prima lista interseca
entrambi quelli della
seconda senza coincidere
con essi. L'unione ha
meno di undici porte.
Una tale coppia sarebbe
incompatibile, perché
due ponti di un grafo
connesso non danno una
bipartizione con tutte
le quattro intersezioni
non vuote. Quindi una
delle due chiusure
aggira tutti i ponti.
Si prova prima quella
dettata dall'ordine
dei semiarchi.

Tutti i nuovi archi
sono su cicli poiché
l'esterno è connesso.
I cap sono cubici,
sferici e senza cappi
né ponti. Si riconoscono
i dischi e si controllano
le due chiusure in
tempo lineare nella
mappa. La risalita
usa tempo proporzionale
alla taglia del disco
e zero cammini di
Kempe.
