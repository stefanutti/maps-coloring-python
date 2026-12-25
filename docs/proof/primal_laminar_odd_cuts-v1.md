# Tagli ciclici minimi dispari e atomi connessi

Sia $G$ un grafo cubico connesso senza cappi né ponti, con
connettività ciclica minima $k$ dispari. Da una famiglia lamellare
di $r$ tagli ciclici di taglia $k$ si può scegliere un sottolotto
di almeno $r/(32k^2)$ tagli lasciando connessi tutti gli atomi,
purché i supporti di due tagli della famiglia distino più di $k$
archi in $G$. La scelta è costruttiva nel primale e usa soltanto
gli archi dei tagli. L'ipotesi sulla parità è essenziale già per
tagli ciclici minimi da due archi.

## 1. L'albero degli atomi

La distanza fra due supporti è la minima distanza in $G$ fra un
estremo di un arco del primo e un estremo di un arco del secondo.
In particolare i supporti sono disgiunti. Per ogni taglio orientiamo
la sua sponda dalla parte opposta a un vertice fissato. Le sponde
sono lamellari se sono a due a due disgiunte o contenute l'una
nell'altra. Sulla sfera questa proprietà vale per tagli esibiti
da curve di Jordan disgiunte.

L'albero $T$ ha un nodo per ogni sponda orientata, oltre alla radice
$V(G)$. Il padre è il più piccolo insieme che contiene strettamente
la sponda. L'atomo del nodo è ciò che resta dell'insieme togliendo
quelli dei figli. Togliere un lato di $T$ separa i vertici come il
taglio di $G$ corrispondente. Se un arco di $G$ connette due atomi
distinti, attraversa tutti i tagli sul cammino fra i due nodi in
$T$. Per disgiunzione dei supporti, può attraversarne al più uno.
Quindi congiunge atomi adiacenti e porta l'indice del loro taglio.

Ogni sponda di un taglio ciclico minimo è connessa. Altrimenti una
sua componente con un ciclo ha meno di $k$ archi uscenti, perché
almeno un altro arco uscente serve un'altra componente. La sponda
opposta contiene ancora il suo ciclo. Questo darebbe un taglio
ciclico più corto.

## 2. La regione fra due tagli è connessa

Orientiamo due tagli come $\delta(A)$ e $\delta(B)$ con $A\subset B$.
La regione fra loro è $M=B\setminus A$ e il lato oltre il secondo
è $U=V(G)\setminus B$. I lati $A$ e $U$ contengono cicli. La
disgiunzione dei supporti esclude archi diretti fra $A$ e $U$.
Ciascuna componente $C$ di $G[M]$ tocca entrambi i lati, perché
$G[B]$ e $G[V(G)\setminus A]$ sono connessi.

Siano $x$ gli archi fra $C$ e $A$, $y$ quelli fra $C$ e $U$.
Il taglio di $A\cup C$ ha $k-x+y$ archi, quello di $B\setminus C$
ne ha $k+x-y$. Entrambi separano i cicli di $A$ e $U$. Devono
quindi avere almeno $k$ archi ciascuno, da cui $x=y$.

Se $M$ avesse più componenti, almeno una avrebbe $x<k/2$,
perché la somma degli $x$ è il numero dispari $k$. Il suo taglio
ha $2x<k$ archi e il complementare contiene un ciclo. La componente
è quindi un albero. In un cubico un albero su $v$ vertici ha $v+2$
archi uscenti, perciò qui $v=2x-2\le k-3$. Un cammino dentro
questa componente raggiunge un estremo di ciascuno dei due tagli
in meno di $k$ passi, in contraddizione con la distanza ipotizzata.
Questo prova la connessione di $M$.

Vale anche quando le due sponde originarie sono disgiunte.
Basta chiamare $A$ la prima e $U$ la seconda.

Per $k$ pari, il ragionamento permette una sola forma di regione
sconnessa con supporti separati. Ogni componente ha almeno $k/2$
raccordi verso ciascun lato, altrimenti sarebbe ancora un albero
troppo piccolo. Le componenti devono quindi essere due, ciascuna
con $k/2$ raccordi verso $A$ e $k/2$ verso $U$. Entrambe contengono
un ciclo, perché anche un albero con $k$ archi uscenti avrebbe
soltanto $k-2$ vertici.

## 3. Molte sponde disgiunte

Supponiamo di avere $s\ge2$ sponde cicliche disgiunte $A_i$, ciascuna
di un taglio minimo della famiglia. Fra $A_i$ e $A_j$ non ci sono
archi diretti. Consideriamo il grafo bipartito delle incidenze fra
i nodi bianchi $A_i$ e i nodi neri $C_j$, dove i $C_j$ sono le
componenti connesse rimaste togliendo tutte le sponde $A_i$.
L'arco $ij$ ha peso $w_{ij}>0$ pari al numero di collegamenti fra
i due insiemi. Il grado pesato di una sponda bianca è $k$. Siano
$b$ il numero dei nodi neri e $d_j=\sum_i w_{ij}$ i loro gradi pesati.

Ogni nodo nero tocca almeno due bianchi. Se toccasse solo $A_i$,
togliendo $A_i$ rimarrebbe isolato dal resto del suo complementare,
che contiene un'altra delle sponde. Inoltre $d_j\ge k$. Se fosse
minore, $C_j$ non potrebbe contenere un ciclo e sarebbe un albero
su $d_j-2$ vertici. Tocca due supporti diversi, che distano più di
$k$ archi. Un albero così piccolo non li può raggiungere entrambi.

Nessuna incidenza ha peso oltre metà del grado nero. Infatti
$A_i\cup C_j$ contiene un ciclo e nel complementare c'è quello
di un altro $A_{i'}$. Pertanto

$$
k+d_j-2w_{ij}=|\delta(A_i\cup C_j)|\ge k,
\qquad w_{ij}\le d_j/2.
$$

Vogliamo tenere alcuni bianchi insieme ai neri in modo che formino
un residuo connesso. Per collegare $b$ neri bastano in ogni caso
$b-1$ bianchi. Si prende un albero ricoprente del bipartito e si
eliminano le sue foglie bianche. Se nell'albero residuo restano
$w$ bianchi, ciascuno ha grado almeno due. Il numero di archi è
$b+w-1$, la somma dei gradi sul lato bianco, e dunque $w\le b-1$.
Si possono staccare tutti i bianchi scartati e il residuo in $G$
rimane connesso.

Poniamo $\Delta=s-b=\sum_j(d_j-k)/k\ge0$. Quando
$\Delta\ge s/(8k)$, il conteggio precedente basta. Altrimenti
cerchiamo bianchi che colleghino almeno tre neri alla volta.

- Un bianco con uno o due vicini ha un'incidenza di peso almeno
  $(k+1)/2$, perché $k$ è dispari. Il nero che la riceve ha
  $d_j\ge k+1$. Per tale nero il numero di queste incidenze è
  al più $2d_j/(k+1)\le2(d_j-k)$. Ci sono quindi al più
  $2k\Delta$ bianchi con uno o due vicini.
- I neri con $d_j>2k$ hanno in totale al più
  $2\sum_j(d_j-k)=2k\Delta$ incidenze pesate. Al più altrettanti
  bianchi toccano uno di questi neri.

Restano almeno $s/2$ bianchi con almeno tre vicini, tutti di
grado pesato al più $2k$. Ne scegliamo avidamente $q$ con vicinati
disgiunti. Una scelta incontra al più $k$ vicini, ciascuno dei quali
ha al più $2k$ bianchi incidenti. Quindi $q\ge s/(4k^2)$.

Si tengono questi $q$ bianchi nel residuo. Ognuno connette almeno
tre neri e dopo aver contratto queste connessioni rimangono al
più $b-2q$ gruppi neri. L'albero ricoprente collega i gruppi con
al più $b-2q-1$ altri bianchi. Sono stati usati al più $b-q-1$
bianchi in totale, quindi si possono staccare almeno $q$ sponde.
Nei due casi abbiamo selezionato almeno $s/(4k^2)$ tagli, con
ciascuna sponda staccata e il residuo tutti connessi.

## 4. Dal caso disgiunto alla famiglia lamellare

Sia $L$ il numero di foglie di $T$ non radicato. Con un solo
taglio la tesi è immediata. Altrimenti le sponde verso le foglie
sono distinte e disgiunte. Se $L\ge r/8$ si applica il §3 a queste
sponde e si selezionano almeno $r/(32k^2)$ tagli.

Supponiamo $L<r/8$. Separiamo $T$ in cammini massimali con vertici
interni di grado due. Dopo aver soppresso tali vertici ci sono
al più $2L-3$ lati, perché l'albero ha al più $L-2$ vertici di
grado almeno tre. Ci sono dunque al più $2L-3$ cammini massimali.
In ciascuno si selezionano tutti i tagli tranne il primo e l'ultimo.
I cammini con meno di tre tagli non contribuiscono. Si scelgono
almeno $r-4L>r/2$ tagli.

Un atomo fra due tagli consecutivi selezionati su uno stesso
cammino è connesso per il §2. Gli altri atomi comprendono uno
o più nodi di ramo o foglia. Consideriamo la parte centrale di
uno di questi atomi prima dei tratti di cammino fra il primo
taglio ignorato e il primo selezionato su ciascuna diramazione.
Oltre questi tagli ignorati ci sono rami esterni disgiunti e
ciascuno è una sponda connessa. Il tratto fra il taglio ignorato
e quello selezionato è anch'esso connesso per il §2. Contiene
tutti gli attacchi del taglio ignorato dal lato esterno, perché
nessun arco attraversa entrambi i tagli.

In un cammino di $G$ fra due vertici della parte centrale,
ogni escursione in un ramo esterno può quindi essere sostituita
con un cammino nel relativo tratto connesso. La parte centrale
assieme a questi tratti è l'intero atomo selezionato. Ciascun tratto
tocca la parte centrale attraverso il taglio ignorato. L'intero
atomo è quindi connesso.

## 5. Costruzione e limite per tagli pari

Se si danno gli archi dei tagli, si può costruire $T$ mentre si
visita $G$. Si marca ciascun arco di taglio con l'identificatore del
suo taglio. Un arco non marcato mantiene l'identificatore di atomo.
Quando si attraversa per la prima volta un taglio si crea il nodo
adiacente nell'albero e si memorizzano i due estremi del suo lato.
Ogni altro attraversamento dello stesso taglio va dall'uno all'altro.
La regola è valida perché la visita proietta in $T$ e prima del
primo attraversamento non può essere già arrivata sull'altro lato.
Essa assegna ogni vertice di $G$ al proprio atomo anche se alcuni
degli atomi iniziali sono sconnessi.

La scomposizione in cammini è lineare in $r$. Nel caso delle
foglie si trovano le componenti del residuo con una sola visita di
$G$ e il grafo bipartito ha al più $ks$ incidenze. L'impacchettamento
e l'albero ricoprente sono lineari per $k$ fissato. Il tempo totale
è $O(|V(G)|+kr)$, a partire dai supporti promessi lamellari e
separati. Il lemma riguarda tagli tutti della taglia ciclica minima.
Per il lotto di testimoni da cinque della doppia corona vale quindi
quando i tagli ciclici più corti sono già esclusi.
[Testimoni della doppia corona](primal_double_hexagon-v1.md#3-densità-e-tagli-come-alternativa)

Per $k=2$ si dispongono in anello dodecaedri privati di un arco,
con un raccordo fra ciascuna coppia consecutiva di pezzi. Il grafo
è cubico, piano, senza ponti e di girth almeno cinque. Un intervallo
non vuoto di pezzi ha due raccordi uscenti e c'è un ciclo su ogni
lato se resta almeno un pezzo anche fuori. Si prendono intervalli
strettamente annidati che crescono da entrambi gli estremi. Si può
lasciare una distanza arbitrariamente grande fra i supporti usando
abbastanza pezzi a ogni passo. Fra due intervalli qualsiasi resta
un pezzo d'anello a sinistra e uno a destra, disconnessi dopo il
taglio delle due frontiere. Qualunque sottolotto con almeno due
tagli ha quindi un atomo sconnesso.
[Dodecaedri a due gambe](quadratic_kempe_traces-v1.md#1-costruzione-e-riduzione)
