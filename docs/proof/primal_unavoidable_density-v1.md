# Densità delle configurazioni inevitabili nel primale

L'inevitabilità di un catalogo finito non implica che si possa
togliere una frazione costante della mappa. Una famiglia esplicita
di fullereni senza tagli ciclici corti non banali ha sempre e solo
dodici pentagoni. Una stima quantitativa collega facce
corte, vertici a curvatura positiva e coppie esagonali pure. Per i
tagli corti dati, la compressione delle catene funziona anche con
atomi sconnessi e tagli di taglie diverse. Una famiglia densa di
tagli separati fino a cinque archi dà una riduzione di frazione
costante quando si possono colorare basi di taglia limitata.

## 1. Dodici occorrenze in mappe arbitrariamente grandi

Da una mappa cubica sferica semplice e connessa $G$, con contorni
semplici di lunghezza cinque o sei, costruiamo $L(G)$ nel primale.
Per ogni faccia $F$ si disegna all'interno un anello $R_F$ con un
vertice per ciascun suo lato, nell'ordine del contorno. Per ogni
lato vecchio si collega la
coppia di vertici nuovi che lo rappresentano nelle sue due facce.
Questi raccordi attraversano i lati vecchi in intorni disgiunti.
Si scartano quindi i lati e i vertici vecchi.

Le facce di $L(G)$ sono gli anelli $R_F$ e un esagono $H_v$ per
ogni vertice vecchio $v$. Quest'ultimo alterna tre lati degli
anelli e tre raccordi. Gli anelli sono disgiunti. $H_v$ e $R_F$
hanno un lato comune se $v$ è su $F$. $H_u$ e $H_v$ hanno un
lato comune se $uv$ è un arco vecchio, e quel lato è il raccordo
che lo attraversava. Due facce nuove hanno dunque al più un lato
in comune. La mappa nuova è connessa, cubica e semplice. Ha
$3|V(G)|$ vertici e lo stesso numero di pentagoni di $G$.

Per il taglio valgono due osservazioni primali.

- In una mappa cubica con contorni semplici e al più un lato in
  comune fra due facce, ogni arco è su un ciclo facciale. Un
  taglio da due archi obbligherebbe entrambe le facce di un arco
  a incontrare anche l'altro, per parità lungo il bordo. Quindi
  la mappa è 3-connessa per archi. In una tale mappa semplice con
  facce di lunghezza almeno cinque la girth è almeno cinque e ogni
  5-ciclo è facciale. Infatti un eventuale ciclo minimo di
  lunghezza tre o quattro e ogni 5-ciclo sono privi di corde.
  Se avessero vertici da entrambe le parti, una delle sponde
  aperte avrebbe al più due archi verso il ciclo.
- Un taglio con entrambe le sponde connesse incontra ogni faccia
  in zero o due lati. Con quattro attraversamenti ci sarebbero
  quattro vertici alternati delle due sponde sul contorno. I
  cammini nelle due sponde che uniscono le rispettive coppie
  dovrebbero incrociarsi nel disco complementare alla faccia.
  Uniamo i punti medi dei due lati attraversati dentro ogni
  faccia incontrata. Si ottiene una sola curva di Jordan, perché
  una sua componente offrirebbe altrimenti un taglio proprio
  contenuto nel taglio dato. La curva attraversa facce distinte
  in sequenza ciclica.

Dimostriamo che $L(G)$ ha solo tagli ciclici banali fino a cinque
archi se $G$ ha girth almeno cinque, due facce di $G$ condividono
al più un lato e $G$ è privo di tagli ciclici di tre archi.
L'ultimo requisito può essere omesso quando tutte le facce di
$G$ sono pentagoni. Basta considerare tagli con sponde connesse.
Infatti, da un taglio che separa due cicli si può prendere un
sottoinsieme minimale che continua a separarli. Questo è il
taglio fra due sponde connesse.

**Nessun anello nella sequenza.** Gli $H_v$ incontrati danno un
ciclo vecchio della stessa lunghezza. L'unico caso fino a cinque
è un pentagono facciale. I raccordi tagliati sono proprio le
cinque gambe dell'anello di quel pentagono.

**Un anello nella sequenza.** Le facce $H_v$ danno un cammino
vecchio di al più tre archi fra due vertici di $F$, la faccia
corrispondente all'anello. Il cammino sta sul contorno di $F$.
Per verificarlo, consideriamo una sua escursione con estremi sul
contorno e interno fuori da $F$. L'arco più corto del contorno
fra gli estremi ha al più tre lati. Una corda di $F$ darebbe
un ciclo di lunghezza al più quattro. Un'escursione di due o
tre archi darebbe un ciclo di lunghezza al più cinque, salvo
quando sia lunga tre e unisca vertici opposti di un esagono.
Se il ciclo fosse di lunghezza cinque sarebbe facciale e
condividerebbe almeno due lati con $F$.

Nel caso eccezionale il cammino divide il disco esterno a $F$
in due regioni delimitate da 6-cicli. Ciascuna regione ha due
gambe dai vertici interni del suo arco di $F$. Quei vertici
sono consecutivi. I due vertici interni del cammino forniscono
fra le due regioni altre due gambe. Una regione ha quindi al
più tre gambe. La girth esclude corde sui 6-cicli, quindi
la sua parte interna è non vuota. Dai vincoli sui tagli la
parte interna ha esattamente tre gambe ed è una foresta.
Una foresta con $v$ vertici e $r$ componenti in un cubico ha
$v+2r$ gambe, quindi qui c'è un solo vertice. Le due gambe dai
vertici consecutivi produrrebbero un triangolo. Questo esclude
l'escursione. Il taglio in $L(G)$ attraversa quindi i raccordi
dei lati del cammino e i due lati d'anello alle sue estremità.
Isola un cammino di vertici di $R_F$.

**Due anelli nella sequenza.** Con quattro attraversamenti la
sequenza è $R_F,H_u,R_J,H_v$. Le facce $F,J$ contengono entrambi
i vertici $u,v$. In un cubico due facce che toccano lo stesso
vertice condividono un lato incidente. $u,v$ devono quindi
essere gli estremi del loro lato comune. Il taglio isola il
raccordo corrispondente a quel lato e i suoi due estremi.

Con cinque attraversamenti si può scrivere la sequenza
$R_F,H_a,R_J,H_b,H_c$. Le facce $F,J$ condividono il lato $ad$
e $bc$ è un arco vecchio. Se $b=d$ oppure $c=d$, $bc$ è un
lato di $F$ o $J$ distinto da $ad$. Il taglio isola un cammino
di tre vertici, costituito dal raccordo di $ad$ e da un lato
di anello verso il vertice indicizzato da $bc$.

Altrimenti $b,c$ stanno sui due archi aperti del contorno di
$F\cup J$, uno per ciascuna faccia. L'arco $bc$ è esterno al
disco $F\cup J$. Divide il suo complementare in due regioni
i cui archi sul contorno del disco sommano al più dieci lati.
L'arco più corto ne ha al più cinque. Se ne ha al più quattro,
con $bc$ formerebbe un ciclo di lunghezza al più cinque. Un
5-ciclo dovrebbe essere facciale e condividere almeno due
lati con $F$ o $J$. Se l'arco più corto ha cinque lati, $F,J$
sono entrambi esagoni. La regione scelta ha un 6-ciclo sul
bordo. Esattamente tre vertici del bordo forniscono gambe
verso l'interno. Il vertice comune incontrato sull'arco
fornisce invece il lato $ad$ verso $F\cup J$. Almeno due delle
tre gambe partono da vertici consecutivi. Come prima, la
regione avrebbe un solo vertice interno e produrrebbe un
triangolo. Restano così soltanto i tagli aciclici su una sponda.

Tre anelli nella stessa sequenza richiederebbero almeno sei
attraversamenti, perché gli anelli non si toccano. Questo
esaurisce i tagli fino a cinque archi. I due casi eccezionali
con regioni a sei lati richiedono un esagono già in $G$.

Si parte dal dodecaedro, le cui facce sono pentagoni semplici e
condividono a due a due al più un lato. Le osservazioni sopra
danno la girth richiesta. La prima espansione usa il caso con
sole facce pentagonali. Per induzione, per ogni $t\ge1$,
$L^t(G)$ ha $20\cdot3^t$ vertici, dodici pentagoni e nessun
taglio ciclico di taglia inferiore a cinque. Ogni suo taglio
ciclico da cinque archi isola un pentagono.

Il catalogo dei contorni di taglia al più cinque è inevitabile
per Eulero, anche sul nucleo con questi vincoli sui tagli. Sulla
famiglia costruita ha dodici occorrenze. Più in generale, se
ogni occorrenza di un catalogo locale richiede che il suo centro
sia entro una distanza limitata da una faccia non esagonale,
qui i centri possibili sono in numero limitato. Una stima di
densità richiede quindi configurazioni o mosse che coprano
anche interi intorni esagonali.

## 2. Un criterio quantitativo di copertura

Per una mappa cubica sferica connessa senza cappi né ponti,
poniamo $n=|V(G)|$. Un vertice con angoli in facce di taglie
$a,b,c$ ha carica $\kappa=6/a+6/b+6/c-3$. La somma è 12.
Siano $\mathcal B$ i vertici su facce di taglia al più quattro
e $\mathcal P$ i vertici a carica positiva con tutte e tre
le taglie almeno cinque. Scriviamo $B=|\mathcal B|$,
$P=|\mathcal P|$ e $p$ per il numero di pentagoni.

Fra le triple con $5\le a\le b\le c$, le sole triple di
carica zero sono $(6,6,6)$ e $(5,5,10)$. Nei sette casi di
carica positiva, la carica è al più $3/5$. Un pentagono che
evitasse $\mathcal B$ e avesse solo cariche zero dovrebbe
alternare, lungo i propri lati, vicini di taglia cinque e
dieci. L'alternanza è impossibile su cinque lati. Ogni
pentagono ha quindi un'incidenza in $\mathcal B$ oppure a carica
diversa da zero.

Sia $t(v)$ il numero di angoli pentagonali del vertice $v$.
Fra i vertici con tutte le taglie almeno cinque, se $t(v)=1$
e la carica è negativa, la carica è al più $-1/20$.
Il massimo negativo per le altre due taglie è raggiunto a
$(6,8)$, perché $(6,6)$ e $(6,7)$ danno carica positiva e
$(7,7)$ dà una carica minore. Se $t(v)=2$ e la carica è
negativa, la terza taglia è almeno undici e la carica è al
più $-3/55$. Perciò su ciascun vertice negativo fuori da
$\mathcal B$ vale $t(v)\le -(110/3)\kappa(v)$. La stessa disuguaglianza
vale con $t(v)=0$. Sommando le incidenze che possono servire
ai pentagoni e usando la carica totale si ottiene

$$
p \le \sum_{v\in \mathcal B\,\cup\,\mathcal P}\bigl(t(v)+(110/3)\kappa(v)\bigr)-440
  \le 222B+25P-440.
$$

Su $\mathcal B$ si usa $t(v)\le2$ e $\kappa(v)\le6$. Su
$\mathcal P$ si usa $t(v)\le3$ e $\kappa(v)\le3/5$. In particolare, senza facce
corte, una densità positiva di pentagoni forza una densità
positiva dei sette tipi di curvatura positiva, senza un
argomento di discharging aggiuntivo.

Sia $D=\sum_{|F|\ne6}|F|$ il numero di incidenze non esagonali.
Per $k\ge7$ si ha $k\le7(k-6)$. Da Eulero segue

$$
D\le 12p-84 + \sum_{|F|\le4}\bigl(|F|+7(6-|F|)\bigr)
  \le 12p-84+45B.
$$

Infatti per $2\le k\le4$ il coefficiente $k+7(6-k)$ è al
più $15k$, e ogni vertice di $\mathcal B$ registra al più tre
incidenze.
Sia $E$ il numero di archi con due esagoni puri, cioè esagoni
i cui vicini sono tutti esagoni. Il conteggio delle incidenze
dà $E\ge 3n/2-6D$. [Coppie esagonali pure](primal_double_hexagon-v1.md#3-densità-e-tagli-come-alternativa)
Combinando le disuguaglianze, anche scartando le costanti
additive, si ha

$$
E+1800P+16254B\ \ge\ \tfrac32 n.
$$

La conta fornisce $\Omega(n)$ candidati fra i tre tipi, prima
di provare la riducibilità. Su un nucleo senza facce corte
bastano i vertici a curvatura positiva e le coppie esagonali
pure. Se per ogni candidato si trova entro raggio fisso un
blocco riducibile o il supporto di un taglio corto utile, si
possono scegliere avidamente $\Omega(n)$ testimoni separati.
La ragione è che un intorno di raggio fisso in un cubico ha
taglia limitata. Ogni arco candidato può essere ancorato a
uno dei suoi estremi, con al più tre archi per vertice.
Se un lotto di blocchi così ottenuto ammette chiusure che
tolgono almeno un vertice per blocco e risalita lineare,
quel ramo ha costo lineare per somma geometrica.
[Risalita per lotti](primal_batched_kempe-v1.md)

L'ipotesi sui testimoni è locale e più forte dell'inevitabilità
di almeno una configurazione. Il conteggio da solo lascia
da certificare le mosse ai sette tipi positivi e da gestire
il ramo che restituisce tagli corti.

## 3. Compressione di catene con atomi sconnessi

Sia data una famiglia lamellare di $m$ tagli, esibiti da curve
di Jordan disgiunte. Ogni curva attraversa da due a $K$ archi,
$K$ costante. I supporti come insiemi di archi sono disgiunti
e le due sponde di ciascun taglio dato sono connesse. Sono
dati l'albero delle regioni tagliate, l'assegnazione dei
vertici agli atomi e gli ordini ciclici delle porte. Un atomo
è l'insieme dei vertici in una regione fra le curve e può
essere sconnesso. È non vuoto, perché un arco che attraversa
una curva ha i propri estremi nelle regioni adiacenti e non
attraversa altre curve.

### Raddrizzamento di un anello

Prendiamo due curve che delimitano un anello e attraversano
lo stesso numero di archi. Si può togliere tutto ciò che sta
fra le curve e collegare in ordine le due liste di porte,
orientate nello stesso senso attraverso l'anello. I raccordi
sono disgiunti. Le sponde esterne sono connesse, per l'ipotesi
sui due tagli. Ogni nuovo arco è su un ciclo che usa un secondo
raccordo. Se un arco superstite è un ponte della propria
sponda, entrambe le parti hanno una porta, perché il grafo
prima della sostituzione è senza ponti. Una deviazione
attraverso l'altra sponda connessa aggira il ponte. Il grafo
risultante è quindi cubico sferico, connesso, senza cappi né
ponti. La connessione dei pezzi tolti nell'anello è irrilevante.

Ogni taglio conservato fuori dall'anello mantiene connesse
entrambe le sponde. Sia tale taglio nella sponda sinistra
esterna all'anello. La sua sponda che evita l'anello resta
intatta. Nell'altra, ogni componente della parte sinistra
raggiungeva l'anello tramite almeno una porta, dato che la
sponda intera era connessa. Il nuovo raccordo su quella porta
fa raggiungere la sponda destra esterna, che resta connessa.
Quindi il raddrizzamento può essere ripetuto.

### Relazioni esatte lungo una catena

Si consideri un cammino dell'albero i cui atomi interni hanno
grado due e taglia al più una costante $B_0$. Il pezzo fra
due tagli consecutivi ha due parole sulle gambe, ordinate
sulle rispettive curve. Si calcola la relazione esatta fra
le parole che ammettono una Tait-colorazione del pezzo,
conservando un testimone per coppia. La verifica locale
ha costo costante anche quando il pezzo è sconnesso.

La relazione di un prefisso è la composizione booleana
delle relazioni dei suoi pezzi. Il suo stato contiene la
relazione e la larghezza dell'ultimo taglio. Ci sono al
più $M=K\cdot2^{3^{2K}}$ stati per una data catena. Quando
uno stato si ripete, si toglie l'anello fra i due tagli
corrispondenti, che hanno uguale larghezza. Si uniscono
le porte con lo stesso indice. La relazione del prefisso
resta identica e quindi anche quella della catena intera.
Si usa una pila di stati distinti, a partire dall'identità.
Si conservano al più $M$ atomi interni. Ogni passo di
sostituzione è ammesso dal raddrizzamento, anche se le
larghezze successive cambiano o le regioni hanno più componenti.

Dalla colorazione del ridotto si leggono le parole ai due
estremi di ogni catena. La relazione esatta garantisce un
testimone sulla catena originaria. Una scansione delle
relazioni originarie e dei loro puntatori lo ricostruisce
in tempo lineare. La pila e la scrittura dei raccordi hanno
lo stesso costo. [Composizione sui ponti e sulle catene](primal_laminar_cut_assembly-v1.md#6-contrazione-delle-catene-fra-atomi-grandi)

### Un caso denso con poche foglie

Supponiamo $m\ge\alpha n$ per una costante $\alpha>0$.
Sia $\ell$ il numero di foglie dell'albero. Marchiamo i
nodi di grado diverso da due e gli atomi di taglia superiore
a $B_0$. I marchi sono al più $q=2\ell-2+n/B_0$. Fra
i nodi marcati ci sono al più $q-1$ catene da comprimere.
Dopo la compressione si conservano al più $q+M(q-1)$ atomi
originari. Se

$$
\ell\le \frac{m}{8(M+1)},\qquad
B_0\ge \frac{4(M+1)}{\alpha},
$$

si conservano al più $m/2$ atomi, da un totale di $m+1$.
Poiché ciascun atomo è non vuoto, si tolgono almeno $m/2$
vertici e la sola mappa ricorsiva ha taglia al più
$(1-\alpha/2)n$. La costruzione conserva la colorabilità
esattamente. Le sole tabelle sono relazioni su pezzi di
taglia limitata, ottenute enumerando le assegnazioni di
colori e senza un'ipotesi di colorabilità delle basi chiuse.

## 4. Una famiglia densa di tagli separati

Riprendiamo le ipotesi del §3, con $2\le K\le5$. Supponiamo
che i supporti di tagli distinti distino più di $K$ archi e
che i tagli da cinque siano non banali. La distanza è la
minima distanza fra estremi di archi nei due supporti. Da
$m\ge\alpha n$ tagli si ottiene, in tempo lineare, uno dei
seguenti risultati.

- Una mappa strettamente equivalente per le Tait-colorazioni,
  con almeno $\varepsilon n$ vertici in meno e risalita lineare.
- Almeno $\varepsilon n$ sponde cicliche disgiunte, ciascuna
  di taglia limitata, il cui complementare comune è connesso.

Qui $\varepsilon>0$ e i limiti di taglia dipendono solo da
$K,\alpha$. Il secondo caso ammette chiusure che tolgono
vertici, come indicato nel §5. L'argomento seguente adatta il
conteggio delle sponde per i tagli minimi dispari e usa una
discesa sulle taglie per i tagli di taglia mista.
[Conteggio per i tagli minimi dispari](primal_laminar_odd_cuts-v1.md#3-molte-sponde-disgiunte)

### Dalle foglie al quoziente

Si conserva la classe di taglia $k$ più frequente, con ancora
$\Omega(n)$ tagli. Se il nuovo albero ha poche foglie, valgono
le stime del §3. Altrimenti le sponde verso le foglie sono
disgiunte e sono $\Omega(n)$. Scartando quelle sopra una
soglia costante $B_0$ sufficientemente grande rimangono
$s\ge\beta n$ sponde $A_i$, per qualche $\beta>0$ costante.
Scriviamo $H$ per il quoziente bipartito fra le sponde
$A_i$ (bianche) e le componenti $C_j$ del loro complementare
(nere). Il peso $w_{ij}$ è il numero di archi fra le due
parti. Ogni bianco ha grado pesato $k$. Un nero tocca almeno
due bianchi, perché togliendo una sola sponda il suo
complementare è connesso. Se il grado pesato $d_j$ di un
nero è al più $k$, quel nero contiene un ciclo. Infatti un
albero con $d_j$ gambe ha $d_j-2$ vertici e non raggiunge due
supporti a distanza maggiore di $K$.

Chiamiamo difettoso un nero con $d_j<k$ oppure con qualche
$w_{ij}>d_j/2$. Nel primo caso $X_j=C_j$ ha frontiera
di taglia inferiore a $k$. Nel secondo, se $d_j\ge k$, si
prende $X_j=C_j\cup A_i$, con frontiera di taglia
$k+d_j-2w_{ij}<k$. In entrambi i casi $X_j$ è connesso,
contiene un ciclo e tutte le componenti del complementare
contengono un'altra sponda bianca. Per quest'ultima proprietà,
ogni nero rimasto aveva almeno due vicini bianchi e ne ha
perso al più uno.

Se ci sono $\Omega(s)$ neri difettosi, si scelgono avidamente
quelli con insiemi di vicini bianchi disgiunti. Sono ancora
$\Omega(s)$, perché $d_j<2k$ per i neri difettosi e ogni
bianco ha al più $k$ vicini. Le frontiere degli $X_j$ scelti
usano solo archi di tagli associati ai rispettivi vicini
bianchi. Quindi distano più di $K$. Si contraggono gli
$X_j$ scelti, che sono disgiunti, e si radica una visita
in profondità fuori da essi, scartandone al più uno per
avere la radice. Se il nodo contratto è di articolazione,
si prende come sponda un suo sottoalbero DFS separato dalla
radice quando si elimina il nodo. Altrimenti si prende
$X_j$ stesso. Il taglio ottenuto usa un sottoinsieme della
frontiera di $X_j$ ed è ciclico con sponde connesse.
Le sponde scelte, sottoalberi DFS o nodi singoli, sono
lamellari. Gli intorni regolari delle sponde, riempiti
nei dischi che non contengono la radice, danno curve
disgiunte. La DFS e gli ordini ciclici dei tagli si leggono
in tempo lineare. Si ripete la selezione con questa famiglia
densa di tagli tutti più corti. La taglia massima scende a
ogni ripetizione.

### Sponde staccabili oppure serie a due interfacce

Sia $b$ il numero dei neri e $\Delta=s-b$.
Un albero ricoprente del quoziente, potato delle foglie
bianche, collega tutti i neri con al più $b-1$ bianchi.
Si possono staccare tutti i bianchi scartati. Se si conserva
prima un lotto di $q$ bianchi, ciascuno con almeno tre vicini
neri e con tali vicinati disgiunti, questi collegano i neri
in al più $b-2q$ gruppi. Al più altri $b-2q-1$ bianchi
bastano a collegare i gruppi. Si staccano quindi almeno
$\Delta+q+1$ sponde.

Fissiamo $\eta>0$ piccola e $0<\delta\le\eta/(16k^2)$.
Se i difettosi sono almeno $\delta s$ si scende come sopra.
Se $\Delta\ge\delta s$ basta l'albero ricoprente. Negli altri
casi si hanno le stime

$$
\sum_j(k-d_j)_+\le k\delta s,\qquad
\Delta\ge-\delta s,\qquad
\sum_j(d_j-k)_+\le 2k\delta s.
$$

L'ultima segue dalla somma dei gradi pesati $ks$. Se almeno
$\eta s$ bianchi hanno tre o più vicini, si scartano da
questi quelli incidenti a neri di grado pesato oltre $2k$.
Si perdono al più $2\sum_j(d_j-k)_+\le4k\delta s$ bianchi.
Avidamente si prendono almeno $\eta s/(4k^2)$ dei bianchi
rimasti con vicinati disgiunti. Infatti ciascuno incontra
al più $k$ neri, ognuno con al più $2k$ vicini. Si ottiene
così $\Delta+q+1\ge\eta s/(8k^2)$ sponde staccabili.

Resta il caso con meno di $\eta s$ bianchi con almeno tre
vicini. Si marcano i bianchi che toccano un nero difettoso
o con $d_j\ne k$, oltre a quelli con almeno tre vicini.
Le incidenze pesate dei neri in quest'ultima condizione
di difetto o grado sono al più $2k(k+2)\delta s$. Infatti
i gradi sopra $k$ sommano al più $(k+1)\sum_j(d_j-k)_+$,
e gli altri difettosi hanno grado al più $k$. Un bianco
non marcato ha due vicini, ciascuno di grado pesato $k$,
con pesi $k/2$ e $k/2$. Il caso con un solo vicino avrebbe
peso $k>d_j/2$. Per $k$ dispari questa parte è impossibile,
perché rimangono bianchi non marcati.

Per $k$ pari si marcano inoltre i neri difettosi, quelli
con $d_j\ne k$, quelli adiacenti a un bianco marcato e
quelli con più di $B_0$ vertici. I neri non marcati hanno
anch'essi due vicini con due fasci da $k/2$ archi. Il grado
pesato totale dei marcati è al più $C_k\eta s+kn/B_0$,
per una costante $C_k$. Per il conteggio, i bianchi marcati
sono al più $\eta s+2k(k+2)\delta s$, ognuno con al più
$k$ vicini. I neri marcati rimanenti hanno grado pesato
$k$ e taglia superiore a $B_0$. Il quoziente senza i marcati
è un insieme di cammini. Se tutto il quoziente è un ciclo,
si marcano due nodi qualsiasi. Ci sono dunque al più
$C_k\eta s+kn/B_0+2k$ cammini, che contengono tutti i
bianchi non marcati.

Lungo ciascun cammino le interfacce sono tutte ponti di
$H$ o tutte non ponti. Infatti un ciclo del quoziente
deve attraversare per intero un tratto di nodi di grado
due. Se i tratti di ponti contengono almeno $s/4$ bianchi,
si prende un fascio incidente per ciascuno di questi
bianchi. Ogni fascio è un taglio di taglia $k/2$ con
sponde connesse e cicliche. Le due celle incidenti sono
cicliche, anche se il nero è marcato, perché sul bianco
non marcato $d_j=k$. I fasci sono distinti e separati,
essendo sottinsiemi dei supporti dei rispettivi bianchi.
I tagli dei ponti, orientati rispetto a una radice di
$H$, sono lamellari. Si scende ancora a una taglia minore.

### Compressione esatta delle serie residue

I tratti non ponte sono serie di celle connesse. Si tengono
la prima e l'ultima cella di ciascun tratto. Ogni intervallo
interno ha due fasci di bordo e complementare connesso.
Nel quoziente, un ciclo che usa un lato dell'intervallo
esce dall'altro e offre un cammino all'esterno. Ogni
componente esterna deve toccare almeno un fascio, quindi
quel cammino connette tutto il residuo. Si può prendere
un contorno di disco. Le porte dei due fasci sono in due
tratti consecutivi del bordo. Altrimenti due porte per
ciascun fascio si alternerebbero, mentre ciascun fascio
ha la propria cella esterna connessa, disgiunta dall'altra.
Si orientano le liste lungo il cammino in modo che un
raccordo da una lista alla successiva rispetti l'ordine
planare. La composizione di questi raccordi dà l'ordine
planare per ogni intervallo. [Regioni fra contorni](#raddrizzamento-di-un-anello)

Per una serie in un disco, alla relazione esatta di colore
si aggiunge una firma strutturale. Si rappresentano le
porte con terminali di grado uno. La firma registra la
partizione dei terminali per componenti e il numero di
componenti senza terminali, troncato a due. Si registra
anche l'insieme di tali firme ottenibili togliendo un
singolo arco, compresi gli archi dei terminali. Sono
informazioni finite a taglia di frontiera fissata.
Si compongono identificando i terminali che si raccordano,
unendo le relative classi e contando le classi diventate
chiuse. Un arco tolto appartiene a uno dei due pezzi.
I terminali interni identificati sono suddivisioni di
archi, e la loro soppressione conserva connessione e ponti.

L'uguaglianza di queste firme implica che, nello stesso
complementare, le due serie raccordate siano entrambe
connesse e senza ponti, oppure abbiano lo stesso difetto.
Si può quindi usare la pila del §3 con gli stati allargati,
che hanno ancora un limite costante $M'$. Per uno stato
ripetuto si cancella l'intervallo e si uniscono i due fasci
in ordine. Gli estremi degli archi nuovi stanno in celle
distinte, grazie alle due celle tenute agli estremi della
serie. I tagli dei singoli intervalli cancellati ammettono
dischi disgiunti per le sostituzioni. La relazione e la firma
dell'intera serie restano identiche, quindi si possono fare
tutte le sostituzioni preservando gli invarianti. La
risalita usa le relazioni e i testimoni locali originari.

Si sceglie $\eta$ abbastanza piccola e poi $B_0$ abbastanza
grande in funzione di $K,\beta,M'$. Così il numero di
bianchi marcati è al più $s/8$, e il numero di cammini,
moltiplicato per $M'+2$, è al più $s/4$ per $n$ abbastanza
grande. Le serie residue contengono almeno $5s/8$ bianchi,
perché le serie di ponti ne contengono meno di $s/4$.
Ogni serie conserva al più $M'+2$ celle. Vengono quindi
eliminate almeno $3s/8$ celle bianche, ciascuna non vuota.
Tutte le soglie valgono per costanti fissate. I pochi ordini
inferiori alle soglie possono essere trattati come basi.

Il quoziente si costruisce visitando gli atomi del
complementare. Le DFS, la scelta avida e la pila costano
$O(n)$, poiché il numero di discesce sulle taglie è al più
$K-2$. In nessun punto si richiede che $k$ sia la minima
taglia ciclica della mappa. Le nuove famiglie di taglia
minore conservano la separazione perché usano sottoinsiemi
di diversi supporti originali. Se si dà la famiglia con i
soli archi attraversati, gli ordini e l'albero possono
anche essere letti dalla rotazione. Si suddivide ciascun
arco attraversato alla sua intersezione con la curva, si
tracciano gli archi delle curve dentro le facce e si
visitano i settori senza attraversare le curve. Si ricavano
così le regioni, le porte e le incidenze dell'albero con
una scansione dell'unione dei due disegni.

## 5. Chiusure sulle sponde staccabili

Quando il §4 consegna le sponde staccabili, il residuo
comune è connesso. Si scelgono chiusure che scavalcano i suoi
ponti. Un ponte separa il residuo in due parti e deve avere
almeno una sponda staccata con porte su entrambe, per
l'assenza di ponti nella mappa originaria. Una chiusura
connessa scavalca ogni ripartizione non vuota delle sue
porte. Una disconnessa è vietata se i suoi due gruppi di
porte sono separati da un ponte. Le ripartizioni indotte
dai ponti sono compatibili. A quattro porte si può quindi
vietare al più un accoppiamento $2+2$. A cinque porte si
possono vietare al più due gruppi adiacenti da due, che
devono essere disgiunti. I divieti si leggono in tempo
lineare nell'albero dei ponti del residuo.
[Divieti e scelta a quattro porte](primal_laminar_cut_assembly-v1.md#2-chiusure-che-coprono-i-ponti-dellatomo)

La parità dà un arco di chiusura a due porte e una stella
a tre. A quattro porte, si chiude la sponda staccata con
l'albero che esclude l'accoppiamento vietato, e si usa il
testimone e uno scambio di cammino per ottenere l'intero
linguaggio di una chiusura ammessa. A cinque porte si
colora la sponda staccata chiusa con un pentagono.
Se nessuna chiusura è vietata, basta la regola da una
firma adiacente. [Regola da un lato](primal_five_edge_cut-v1.md#2-da-una-coppia-adiacente-alla-scelta-della-seconda-chiusura)

Se qualche chiusura è vietata, possiamo chiamare $01$ e
$23$ le due coppie vietate, completandole con una coppia
disgiunta se ne è vietata una sola. Le loro chiusure
ammettono i triangoli di firme sulle triplette $234$ e
$014$. Come secondo seme si colora la sponda con l'albero
$T_4$, che ha le coppie $01,23$ e dà una firma fra
$02,03,12,13$. Si consideri la famiglia di firme così
ottenuta chiusa per gli scambi di cammino. Contiene anche
un lato, dal seme con pentagono. Se contiene $12$, la
regola da un lato dà l'intero linguaggio di una chiusura
che include quel lato e quindi è ammessa.

Altrimenti, in assenza di una chiusura ammessa, valgono
tre implicazioni, tutte lette dalla regola che permette
di spostare un indice verso uno dei suoi vicini quando
si tiene fisso l'altro.

- $02$ forza $24$. Se ci fosse anche $01$, questo forzerebbe
  $14$. Le quattro firme $01,02,14,24$ danno l'albero $T_3$.
  Quindi $02$ esclude $01$ e forza $03$.
- Per riflessione, $13$ esclude $23$ e forza $03$.
- Con $03$ e $04$, la firma $04$ forza $34$ o $14$.
  Nel primo caso si ottiene il triangolo ammesso $034$.
  Senza $34$, la firma $03$ forza $13$, e le firme
  $03,04,13,14$ danno l'albero $T_2$. Quindi $03$ esclude
  $04$ e, per riflessione, $34$. Forza allora $02$ e $13$.

Il seme dell'albero, escluso $12$, forza dunque $03,02,13$
ed esclude anche tutti e quattro i lati rimanenti. Questo
contraddice il seme con pentagono. Si ottiene una chiusura
ammessa con al più cinque vertici senza enumerare le
famiglie astratte di firme.

Le basi qui usate sono chiusure connesse di sponde di taglia
limitata. Ogni loro ponte interno è aggirato dalla chiusura,
perché entrambe le parti del ponte hanno porte. Una volta
provata la colorabilità di tali basi, si trovano le tavole
dei testimoni in costo costante per sponda. I cap ammessi
mantengono il ridotto senza ponti e senza cappi. A cinque
porte le sponde iniziali sono non banali e una sponda ha
almeno sette vertici per parità. A due, tre o quattro
porte le chiusure hanno rispettivamente zero, uno o al
più due vertici, meno della taglia delle sponde cicliche.
Ogni chiusura elimina perciò un numero positivo di vertici.
Il ridotto si colora con una sola chiamata. Le sue parole
di bordo selezionano i testimoni registrati per le sponde
originarie e la risalita è lineare.

Questo completa il ramo dei tagli corti sotto le ipotesi di
densità, separazione e colorabilità delle basi. Per un
algoritmo universale resta da garantire che i candidati
del §2 forniscano blocchi cromaticamente riducibili o
testimoni dei tagli con queste proprietà.
