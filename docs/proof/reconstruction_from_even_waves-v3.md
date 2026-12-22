# Reinserimento con un solo difetto e tagli ciclici corti

La [riduzione a Theta con sole onde pari](wave_to_theta_only_even_waves-v1.md)
fissa l’ordine dei reinserimenti. Qui si dimostra un passo di induzione
per risalire quella traccia. Se il grafo da ripristinare ha un taglio
ciclico di due, tre o quattro spigoli, il reinserimento si riconduce a
reinserimenti con un solo difetto su grafi strettamente più piccoli.
Lo stesso vale quando lo spigolo da reinserire attraversa un taglio
ciclico di cinque spigoli con almeno sette vertici per lato. Le chiusure
dei pezzi ereditano il difetto e i colori. Si raccordano le risposte
usando la parità e i cammini bicolori effettivamente presenti.

## 1. L’ipotesi di induzione

Sia $G$ un multigrafo cubico piano, connesso, senza cappi né ponti. Usiamo
$K=\mathbb F_2^2$. Espandendo la colorazione ridotta sui cammini del filo
di Arianna e assegnando $0$ allo spigolo da reinserire, otteniamo un
campo $\phi:E(G)\to K$ a somma zero in ogni vertice e con un unico zero,
sullo spigolo $e$. Ai due estremi di $e$ gli altri spigoli hanno lo
stesso valore. A ogni altro vertice i tre valori sono non nulli e
distinti. Un campo a somma zero che ha tutti i valori non nulli è una
colorazione di Tait.

L’ipotesi, per induzione forte, è che un campo di questo tipo si sappia
riparare su ogni grafo della stessa classe con meno vertici di $G$.
La formulazione permette qualunque posizione dello zero, anche su uno
spigolo aggiunto per chiudere un pezzo. Su $\Theta$ basta assegnare i tre
valori non nulli ai tre spigoli. Una riparazione generale di questi
campi, applicata dopo ogni espansione lungo il filo, completerebbe la
dimostrazione con le onde.

## 2. Chiusure e conservazione dei colori

Scegliamo un taglio ciclico di ampiezza minima. Ciascun lato è connesso.
Se fosse sconnesso, una sua componente ciclica avrebbe un taglio più
corto, perché ogni altra componente ha almeno due spigoli uscenti.
Il lato opposto contiene ancora un ciclo. Nel duale il taglio minimo
determina l’ordine circolare dei terminali di entrambi i pezzi.
[Taglio e ordine circolare dei terminali](reconstruction_from_theta-v3.md#1-condizioni-di-raccordo)

La *chiusura* è il piccolo grafo aggiunto a un pezzo aperto e collegato
ai suoi terminali. Numeriamo i terminali secondo l’ordine del taglio, con
la stessa corrispondenza sui due lati. La somma dei colori dei terminali
è zero, per cancellazione dei contributi degli spigoli interni.

Per un taglio di taglia $k$ con $k=4,5$, entrambi i lati hanno almeno $k$
vertici. Infatti un lato ciclico e connesso con $v$ vertici ha almeno
$v$ spigoli interni e $3v=2m+k$. I terminali di ogni lato sono distinti.
Un vertice con due spigoli uscenti sarebbe una foglia del pezzo. Spostarlo
all’altro lato darebbe un taglio ciclico di taglia $k-1$, perché il lato
senza la foglia conserva il suo ciclo. Per un taglio a due, due spigoli
uscenti dallo stesso vertice renderebbero ponte il suo terzo spigolo.

Le chiusure connesse usate sotto collegano tutti i terminali. Un ponte
interno del pezzo deve avere terminali da entrambe le parti, altrimenti
sarebbe un ponte di $G$. La chiusura ricollega le parti. Gli spigoli
aggiunti sono anch’essi su cicli perché il pezzo è connesso e ogni parte
della chiusura raggiunge il pezzo anche dopo la cancellazione di uno dei
suoi spigoli. Le sole chiusure sconnesse usate sotto hanno due componenti
di taglia $2+2$ o $2+3$ sui terminali. Un eventuale ponte interno
separerebbe intere componenti della chiusura. Una delle sue parti avrebbe
quindi due terminali del taglio. In $G$ quei due spigoli e il ponte
formerebbero un taglio di tre spigoli. La parte con i due terminali ha
almeno due vertici distinti e, per parità, almeno tre. Ha quindi un ciclo
per il conteggio dei gradi. Il lato opposto contiene l’altro pezzo
ciclico. Questo contraddice la scelta del taglio più corto. Tutti i pezzi
chiusi usati nell’induzione restano dunque connessi, senza cappi né ponti.

## 3. Tagli di due e tre spigoli

**Due spigoli.** La somma zero dà due colori uguali sul taglio, entrambi
non nulli. Quindi $e$ è interno a un lato. Si chiude solo quel lato
unendo i due terminali con uno spigolo di quel colore. È un grafo più
piccolo con un solo zero. Dopo la riparazione induttiva, si permutano i
colori del pezzo riparato per allineare il colore comune del taglio con
quello del pezzo esterno, che conserva la colorazione ereditata.

**Tre spigoli.** Se il taglio evita $e$, i suoi tre valori sono non nulli
e distinti. Si chiude il lato del difetto con un nuovo vertice collegato
ai tre terminali. L’induzione ripara questo pezzo. Si permutano i suoi
tre colori per riallinearli al bordo ereditato del pezzo esterno. Se il
taglio contiene $e$, i valori sono $(0,a,a)$ in un ordine. Si chiudono
entrambi i lati con un vertice ciascuno, ereditando in ciascuno il solo
zero sullo spigolo corrispondente a $e$. Dopo le due chiamate induttive,
i tre colori distinti ai due bordi coincidono mediante una permutazione.
Ogni chiusura aggiunge un vertice, mentre l’altro lato ciclico ha almeno
tre vertici.

## 4. Tagli di quattro spigoli

Con i terminali numerati $1,2,3,4$ in ordine circolare ci sono due
appaiamenti non incrociati, $12\mid34$ e $14\mid23$. Per una colorazione propria
aperta, le firme del bordo a meno di permutazione sono

| Firma | Parola | Significato |
| --- | --- | --- |
| $U$ | $aaaa$ | Un solo colore |
| $A$ | $aabb$ | Uguali nelle coppie $12\mid34$ |
| $B$ | $abba$ | Uguali nelle coppie $14\mid23$ |
| $C$ | $abab$ | Uguali nelle coppie $13\mid24$ |

Per ogni appaiamento planare $M$ ci sono due chiusure. Si possono unire
direttamente i due terminali di ciascuna coppia di $M$. In alternativa,
si collega ogni coppia al proprio nuovo vertice e si uniscono i due
nuovi vertici con uno spigolo. Nella prima chiusura ogni coppia ha
colori uguali, nella seconda ha colori distinti. Da questo si leggono
le firme delle colorazioni proprie delle chiusure.

| Appaiamento $M$ | Due spigoli separati | Due vertici uniti |
| --- | --- | --- |
| $12\mid34$ | $U,A$ | $B,C$ |
| $14\mid23$ | $U,B$ | $A,C$ |

### Lo spigolo da reinserire è interno a un lato

Il pezzo esterno è già colorato propriamente. Si considerano i due
colori presenti sul suo bordo, o il colore presente e un altro se la
firma è $U$. I quattro terminali sono gli estremi di due cammini
disgiunti di quei colori nel pezzo esterno, con un appaiamento $M$
non incrociato. Se una coppia di $M$ ha terminali uguali, li ha anche
l’altra per la parità dei conteggi. Altrimenti entrambe hanno terminali
distinti.

Nel pezzo che contiene $e$ si usa la chiusura secondo $M$ con due spigoli
separati nel primo caso, con due vertici uniti nel secondo. Nel secondo
caso lo spigolo che unisce i due vertici aggiunti riceve la somma non
nulla dei colori di una coppia, che è anche la somma dell’altra. La
chiusura eredita così un solo zero, sempre su $e$. Ha al più due vertici
aggiunti, mentre il pezzo esterno ne ha almeno quattro.

L’induzione produce una delle **due** firme della casella scelta nella
tabella. Il pezzo esterno ha già una di quelle firme. Scambiando sul
primo dei suoi due cammini bicolori si ottiene esattamente l’altra.
Con una permutazione del pezzo riparato si fanno coincidere le parole
di bordo. Basta dunque **una sola riparazione più piccola**, e al più uno
scambio su un cammino effettivo del pezzo esterno.

### Lo spigolo da reinserire è sul taglio

I valori del taglio sono $0,a,b,c$ in un ordine, con $a,b,c$ distinti.
Entrambe le chiusure con due vertici uniti, una per ciascun
appaiamento, ereditano il campo con un solo zero. La coppia che
contiene il terminale zero ha somma uguale a quella della seconda
coppia, ed entrambe le somme sono non nulle. Si chiudono e si riparano
induttivamente i due pezzi con ciascuno dei due appaiamenti.

Ciascun lato ottiene una firma di $\{B,C\}$ e una di $\{A,C\}$. Se le
firme dei due lati hanno un elemento in comune, si raccordano. L’unico
caso senza intersezione è un lato con il solo $C$ e l’altro con $A,B$.
Dal bordo $abab$, uno scambio su un cammino $a,b$ dà $A$ oppure $B$,
perché l’appaiamento è non incrociato. Si ottiene comunque un raccordo.

## 5. Uno zero su un taglio ciclico non banale di cinque spigoli

Entrambi i lati hanno almeno sette vertici. Si suppongono già trattati
i tagli ciclici minori. Numeriamo i cinque terminali in ordine circolare
con indici modulo cinque. Dopo una riparazione propria, la parità
impone tre occorrenze di un colore e una per ciascuno degli altri due.
La firma è la coppia dei terminali con colori singoli. Indichiamo con
$E$ le cinque coppie adiacenti e con $D$ le cinque diagonali.

### Tre chiusure che possono ereditare il difetto

1. **$T_i$.** Si uniscono i terminali adiacenti $i,i+1$ con uno spigolo.
   Gli altri tre si collegano a un nuovo vertice. La chiusura è compatibile
   con i valori iniziali se i primi due hanno lo stesso valore non nullo.
   Le firme proprie sono le tre coppie fra gli altri tre terminali.
2. **$R_i$.** Si usano tre nuovi vertici in un cammino. I due estremi
   portano rispettivamente le coppie $(i+1,i+2)$ e $(i+3,i+4)$, e il
   centro porta il terminale $i$. Si eredita il campo con un solo zero
   quando le due coppie hanno ciascuna valori distinti. I due spigoli
   interni ricevono le due somme non nulle. In una colorazione propria
   ciascuna coppia deve avere un colore singolo, quindi le firme sono
   i quattro archi del bipartito completo fra le due coppie.
3. **Pentagono.** Si collega un nuovo pentagono ai cinque terminali,
   rispettandone l’ordine. Le firme proprie sono in $E$. In effetti i
   lati del pentagono hanno molteplicità $2,2,1$ e i colori singoli
   escono agli estremi del lato di colore unico.

La chiusura a pentagono può essere usata su entrambi i lati. I valori
sul taglio, iniziando dal terminale zero, hanno uno dei quattro ordini
$0aaaa$, $0aabb$, $0abba$, $0abab$, a meno di rinomina. La ricorrenza
sui lati del pentagono somma a ogni passo il valore del terminale. Nei
primi tre ordini le somme parziali occupano al massimo tre elementi di
$K$, perciò si sceglie un colore iniziale che evita lo zero su tutti
i lati. Per $0abab$ si scambia prima su un cammino dei colori $a,b$ nel
pezzo aperto. Il cammino unisce due terminali diversi per planarità e
rende il loro ordine non alternato. Lo zero rimane al suo posto. Al
vertice che lo porta il cammino passa per entrambi i due spigoli di
uguale colore oppure li evita entrambi, quindi conserva la somma zero.
La chiusura a pentagono aggiunge cinque vertici e resta più piccola di
$G$. L’induzione, applicata separatamente a ciascun lato, fornisce
dunque una firma in $E$ da ciascuna parte.

### Un fatto combinatorio sulle firme

Per ciascun pezzo si riparano le chiusure compatibili e si conserva una
colorazione per ogni firma. Da una firma $ij$ si può muovere ciascun
singolo con uno scambio sul cammino del suo colore e del colore ripetuto.
Il terminale $j$ resta fisso quando si muove $i$. Per planarità il nuovo
posto di $i$ è uno dei suoi due vicini in ordine circolare omettendo $j$.
Aggiungendo le firme ottenute finché possibile, la famiglia ha questa
proprietà. Nel grafo delle firme, per ogni vicino $i$ di $j$ è presente
anche almeno un vicino consecutivo a $i$ nell’ordine che omette $j$.

Ogni famiglia non vuota con questa proprietà contiene un $T_i$, un $R_i$,
$E$ oppure $D$. Infatti, se ha due lati consecutivi, il loro triangolo
è presente oppure la condizione ai due estremi forza i due lati
successivi. In assenza di triangoli consecutivi, iterare forza $E$.
Se ha un lato isolato fra i lati presenti, la condizione ai suoi due
estremi forza le due diagonali incidenti verso l’interno e poi la
diagonale che le collega. Queste tre diagonali con quel lato formano un
$R_i$. Se la famiglia ha solo diagonali, la condizione impone entrambe
le diagonali a ogni vertice che ne abbia una, dando $D$.

Se due tali famiglie sono disgiunte, una è esattamente un $T_i$, una è
esattamente un $R_i$, oppure sono $E$ e $D$. Per vederlo, se una contiene
$E$ o $D$, l’altra deve essere l’intero ciclo complementare. Due
$R_i$ hanno sempre una diagonale in comune, poiché ciascuno ne ha tre
su cinque. Se entrambe contengono un triangolo, i due triangoli
disgiunti si possono scrivere $123$ e $345$. Restano le quattro coppie
fra $\{1,2\}$ e $\{4,5\}$. Ogni coppia aggiunta dal lato di $123$ impone
anche l’altra con lo stesso estremo in $\{4,5\}$. Simmetricamente ogni
coppia aggiunta dal lato di $345$ impone l’altra con lo stesso estremo in
$\{1,2\}$. Le due aggiunte si intersecherebbero. Una famiglia è quindi
esattamente il suo triangolo. Infine, se una famiglia contiene un
$R_i$ e l’altra un triangolo, possiamo scriverli
$\{13,14,23,24\}$ e $345$. Se la prima famiglia contiene anche un
triangolo siamo nel caso precedente. Altrimenti dei tre archi rimanenti
$12,15,25$ può aggiungere solo $15$ e $25$ insieme. Se li aggiunge,
l’altra famiglia resta il triangolo perché non può aggiungere il solo
$12$. Se non li aggiunge, la prima famiglia è esattamente il suo $R_i$.

### Raccordo dei due lati

Le due famiglie contengono una firma di $E$ e incontrano tutti i $T_i$
e $R_i$ compatibili col bordo iniziale. La tabella mostra le
compatibilità. Un trattino indica che la chiusura della colonna è
compatibile. Ogni altra casella indica una chiusura compatibile con
insieme di firme disgiunto da quello della colonna. Gli insiemi delle
firme si leggono dalle due definizioni di $T_i,R_i$.

| Bordo | $T_1$ | $T_2$ | $T_3$ | $T_4$ | $T_5$ | $R_1$ | $R_2$ | $R_3$ | $R_4$ | $R_5$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $0aaaa$ | $T_3$ | – | – | – | $T_2$ | $T_2$ | $T_3$ | $T_4$ | $T_2$ | $T_3$ |
| $0aabb$ | $T_4$ | – | $R_2$ | – | $T_2$ | $T_2$ | – | $T_4$ | $T_2$ | – |
| $0abba$ | $T_3$ | $R_1$ | – | $R_1$ | $T_3$ | – | $T_3$ | – | – | $T_3$ |
| $0abab$ | $R_3$ | $R_1$ | $R_2$ | $R_1$ | $R_2$ | – | – | – | – | – |

Di conseguenza una famiglia ridotta al solo $T_i$ o $R_i$ deve
corrispondere a una chiusura compatibile, che anche l’altra famiglia
incontra. Il caso $E,D$ è escluso perché entrambe incontrano $E$. Le
famiglie hanno quindi una firma comune. Si permutano i colori di una
delle due colorazioni testimone per raccordare i bordi. La tabella
richiede al massimo cinque chiusure compatibili più il pentagono per
lato, quindi al massimo dodici chiamate su un solo difetto più piccolo.

## 6. Dove proseguire l’induzione

Un eventuale controesempio di ordine minimo deve essere privo di tagli
ciclici fino a quattro. Se ha un taglio ciclico di cinque con almeno
sette vertici per lato, si può chiudere anche il caso in cui il difetto
è interno a un lato. Si usano su entrambi i pezzi i cinque $T_i$ e il
pentagono. Queste chiusure sono tutte di ordine strettamente minore. Si
colorano riducendole a Theta e applicando l’ipotesi induttiva a ogni
reinserimento. Ciascuna famiglia di firme incontra quindi ogni $T_i$ e
anche $E$. Dalla classificazione del §5, due famiglie disgiunte
richiederebbero che una fosse esattamente un $T_i$ o un $R_i$, oppure
che una fosse $D$. Ogni $T_i$ e ogni $R_i$ è disgiunto da qualche $T_j$,
e $D$ è disgiunto da $E$. In tutti i casi si ha una contraddizione.
Si raccordano dunque i pezzi su una firma comune. Il §5 dà un raccordo
che eredita invece il campo con un solo zero quando il difetto è
proprio sul taglio.
[Raccordo a cinque terminali](reconstruction_from_theta-v3.md#3-cinque-semiarchi)

Una volta raccordato il campo proprio $\psi$ di $G$, si può applicare
alla colorazione espansa $\phi$ il campo di differenza $\phi+\psi$ sulla
sola componente del supporto contenente $e$. A ciascun vertice tutte
le incidenze non nulle della differenza appartengono alla stessa
componente. La restrizione conserva quindi la somma zero. Fuori da
quella componente si conservano i colori ereditati. Il reinserimento
resta quello del filo di Arianna anche quando il calcolo usa chiusure
ausiliarie più piccole.

Resta il nucleo in cui i soli tagli ciclici di cinque isolano un
pentagono, oppure mancano anche quei tagli. Infatti le taglie dei lati
sono dispari e almeno cinque. Un lato di cinque vertici ha un terminale
per vertice e quindi grado interno due dappertutto. Essendo connesso è
un pentagono. Chiudendo un lato con un pentagono quando l’altro lato è
già un pentagono, la dimensione non diminuisce.

Se $e$ è un lato del pentagono isolato, si può precisare l’ostacolo. Si
numerano i suoi vertici da $0$ a $4$, con $e$ fra $4$ e $0$. Nei valori
ereditati sui quattro spigoli rimasti del pentagono, i primi due colori
sono distinti. Rinominiamoli $a,b$ e chiamiamo $c$ il terzo colore. I
colori sui cinque terminali si ottengono sommando i due lati incidenti,
compreso il lato di valore zero.

| Colori dei quattro spigoli rimasti | Colori dei terminali | Firma |
| --- | --- | --- |
| $abab$ | $acccb$ | $\{0,4\}$ |
| $abac$ | $accbc$ | $\{0,3\}$ |
| $abca$ | $acaba$ | $\{1,3\}$ |
| $abcb$ | $acaab$ | $\{1,4\}$ |

Solo la prima firma è già adiacente. Se il pezzo esterno raggiunge una
firma adiacente mediante scambi sui suoi cammini, il pentagono si può
colorare per raccordarla. Se invece nessuno di questi scambi porta a
una firma adiacente, la famiglia raggiungibile è esattamente il ciclo
delle cinque diagonali. Infatti, limitata alle diagonali, la condizione
del §5 forza entrambe le diagonali attorno a ogni terminale coinvolto.
Questo individua un problema preciso del nucleo. Occorre uscire da
quella famiglia con una riparazione autorizzata dall’induzione, oppure
trovare una diversa correzione che completi il reinserimento.
