# Estensione dei simboli fissati sulle facce non pentagonali

In un nucleo cubico sferico senza facce di meno di cinque lati,
senza tagli ciclici di meno di cinque archi e senza diamanti di
Birkhoff, fissiamo una quantità di $\mathbb F_2^2$ per ogni
faccia non pentagonale. Per decidere se queste quantità si
estendono a una Tait-colorazione basta un problema di fattore
con intervalli di gradi su una rete di taglia lineare. La
rete e il sollevamento da un fattore si costruiscono in
tempo lineare. Questo estende il criterio per due offset
a qualsiasi numero di offset, anche quando i contatti fra
facce non pentagonali hanno cicli dispari.
[Geometria e criterio per due offset](primal_pentagon_triples-v1.md)

## 1. Le liste sui pentagoni

Scriviamo $H$ per una faccia non pentagonale e $P$ per
un pentagono. Usiamo gli offset come coefficienti dei
contorni delle facce nella somma che produce il flusso.
Gli offset delle due $H$ ai lati di uno stesso arco
devono essere diversi. Controlliamo questo vincolo
all'inizio. Sul pentagono $P$ rimane la lista

$$
L(P)=\mathbb F_2^2\setminus
  \{u_H\mid P\text{ e }H\text{ condividono un lato}\}.
$$

Una lista vuota blocca l'assegnazione. Occorre scegliere
simboli diversi fra due pentagoni con un lato comune.
Allora su ogni arco lo XOR delle quantità sui due lati
è non nullo e a ogni vertice i tre XOR sommano a zero.
Questo dà una colorazione di Tait. Vale anche il
viceversa per una colorazione di Tait compatibile
con gli offset fissati. In effetti si può integrare
una Tait-colorazione lungo curve che attraversano
gli archi ed evitano i vertici. La somma lungo una
curva semplice chiusa è zero, perché è la somma
delle leggi di flusso ai vertici sulla sua sponda.
Scomponendo una curva chiusa in curve semplici si
ottiene l'indipendenza dal cammino. Resta la libertà
di aggiungere una stessa quantità a tutte le facce.

L'assenza del diamante implica almeno due contatti
$H$ per pentagono. Ogni $P$ con tre vicini $P$ è
in una terna e ha due $H$ sui lati disgiunti.
Un pentagono fuori dalle terne ha al più due
vicini $P$, quindi almeno tre contatti $H$ con
almeno una coppia consecutiva. Le due $H$ su
quella coppia hanno offset diversi. La lista di
un pentagono fuori dalle terne ha dunque al
più due elementi.

Al vertice di una terna, ciascuno dei tre lati
$P$–$P$ arriva a una $H$. Le tre $H$ sono distinte.
Ciascuna posizione della terna è su una faccia $P$
che tocca due di quelle $H$ e ha eventualmente
un terzo contatto $H$. Se il terzo esiste, la
posizione ha solo i due lati interni alla terna.
Altrimenti ha un lato esterno che raccorda i
due contorni $H$.

## 2. Le terne con offset diversi

Se le tre $H$ raggiunte da una terna hanno valori
$\alpha,\alpha,\beta$, chiamiamo $u,v$ gli altri
due valori. Le posizioni verso $\alpha,\beta$
hanno liste contenute in $\{u,v\}$ e devono usare
valori distinti. La posizione verso $\alpha,\alpha$
deve quindi usare $\beta$. Si controlla che sia
nella sua lista e si fissa quel simbolo. Basta
poi imporre la differenza fra le altre due
posizioni.

Se i tre valori sono distinti, sia $\delta$ il
quarto. La lista di ciascuna posizione è
contenuta in $\{\delta,r\}$, dove $r$ è il valore
della terza $H$, diversa dalle due raggiunte
da quella posizione. I tre valori $r$ sono
distinti. Il vincolo interno alla terna è
che al più una posizione scelga $\delta$.
Le liste di un solo simbolo si trattano come
scelte già fissate.

## 3. Gruppi di terne con un offset comune

Una terna che vede lo stesso valore $\alpha$
lungo tutti e tre i raggi usa la tavolozza
$C=\mathbb F_2^2\setminus\{\alpha\}$.
Raggruppiamo queste terne se due loro posizioni
sono adiacenti lungo un lato esterno. Le due
posizioni vedono le stesse $H$ agli estremi
del lato, quindi ogni gruppo ha una sola
tavolozza $C$. Ciascuna posizione tocca al
più una posizione esterna alla propria
terna. Resta libero un posto per ciascun
pentagono privo di collegamento a un'altra
terna del gruppo.

Supponiamo temporaneamente fissati i simboli
fuori dal gruppo. Un posto libero ha lista
$C$ o $C$ privata di un valore. Se il pentagono
ha solo i due lati interni alla terna, il
terzo contatto $H$ può escludere un valore.
Se ha un lato verso un pentagono fuori
dal gruppo, quella posizione esclude al
più il valore di quel pentagono. Nei due
casi il posto non ha altre esclusioni.

**Gruppo con un ciclo.** Si sceglie un ciclo
dei collegamenti fra terne, anche di due
archi paralleli. Esso induce un ciclo pari
senza corde fra pentagoni, perché alterna un
lato interno alla terna e un collegamento.
Ogni posizione di questo ciclo ha un solo
collegamento esterno e lo usa nel ciclo.
Si assegnano prima tutte le altre posizioni,
in ordine decrescente di distanza dal ciclo.
Ciascuna ha almeno un vicino ancora libero
e una lista lunga almeno quanto il suo grado
nel gruppo. Sul ciclo ogni lista residua
ha almeno due valori. Se le liste sono
uguali, si alternano due valori. Se sono
diverse, si parte da un estremo di un lato
con un valore che manca nella lista
dell'altro estremo. Si procede lungo l'altro
cammino attorno al ciclo. All'ultima
posizione resta un valore, perché il
primo valore è escluso già dalla sua lista.
Il gruppo con ciclo si estende per
qualsiasi scelta dei simboli esterni.

**Gruppo ad albero.** Può fallire solo
se tutte le posizioni libere escludono
un medesimo valore $d$ di $C$. Per
dimostrarlo radichiamo l'albero delle terne.
Procedendo dalle foglie, per la posizione
verso il padre conserviamo l'insieme dei
valori possibili. È sempre $C$ oppure il
singolo valore $d$ quando tutti i posti
liberi nel sottoalbero escludono $d$.
Infatti un figlio con un unico valore
toglie quel valore alla posizione del
padre sul collegamento. Un figlio con
tutti e tre i valori non toglie nulla.
Per la posizione verso il padre,
ognuna delle due posizioni rimanenti
ha così una lista di almeno due valori.
Fissato un valore $t$ verso il padre,
le due liste possono diventare lo stesso
singolo valore solo se entrambe erano
$C\setminus\{d\}$ con $d\ne t$. Se
succede, $d$ è l'unico valore possibile
verso il padre. Alla radice tre liste
di almeno due valori ammettono una
scelta distinta salvo quando sono
tutte lo stesso insieme di due. Questo
prova il criterio e dà il reinserimento
delle scelte con una visita inversa.

## 4. La rete di fattore

Dopo aver tolto i gruppi, ogni pentagono
rimasto ha una scelta a due valori o un
valore fissato. I vincoli hanno la forma

$$
l\ \le\ \sum_{P\in I} [\,u_P=d_P\,]\ \le\ u .
$$

Si contano solo le scelte a due valori.
Le scelte fissate si sottraggono dai
limiti se contribuiscono alla somma.
I limiti incompatibili segnalano un
fallimento. Le incidenze della rete
si costruiscono come segue.

- Fra due pentagoni con la stessa lista
  di due valori si richiede che esattamente
  uno scelga un valore della lista. Fra
  liste diverse si esclude che entrambi
  scelgano il solo valore comune, se
  esiste. Con un simbolo fissato resta
  un vincolo su una sola scelta.
- In una terna con tre offset distinti
  si conta quante posizioni scelgono
  $\delta$, con limite superiore uno.
  Questo conto sostituisce le tre
  disuguaglianze interne.
- Per un gruppo ad albero si intersecano
  gli insiemi dei possibili valori vietati
  ai suoi posti liberi. Se un posto ha
  lista $C$ indipendentemente da tutte
  le scelte, l'intersezione è vuota.
  Se l'intersezione è vuota il gruppo
  non impone vincoli. Se contiene solo
  $d$, serve almeno un posto che non
  vieti $d$. Si impone che il conteggio
  dei divieti di $d$ sia al più il numero
  di posti meno uno. Se l'intersezione
  ha due elementi $d,e$, non ci sono
  divieti fissati e tutti i posti liberi
  possono vietare precisamente $d$ o $e$.
  Si impone che il conteggio di $d$ sia
  almeno uno e al più il numero di posti
  meno uno.

L'ultima intersezione ha taglia al
più due. Infatti un vicino esterno al
gruppo ha una scelta binaria o fissata.
Un posto libero senza vicino esterno
ha un divieto fissato oppure nessuno.
Un pentagono esterno non può figurare
in due posti liberi dello stesso
gruppo o di gruppi diversi. Se ha
un solo lato utilizzabile è immediato.
Il solo altro caso è un pentagono
fuori dalle terne con due lati verso
pentagoni, disgiunti sul suo contorno.
I settori sono $H_1,H_2,P,H_3,P$.
I raccordi collegano rispettivamente
$H_1,H_3$ e $H_2,H_3$. Non possono
avere entrambi offset uguali agli
estremi, dato che $H_1,H_2$ hanno un
lato comune. Un lato verso un gruppo
richiede appunto due offset uguali.

Ogni scelta binaria partecipa quindi
ad al più due vincoli. In una terna
può contribuire una volta al vincolo
interno e una a quello esterno. Fuori
dalle terne ci sono al più due lati
da cui può venire un vincolo. Si crea
un nodo, con l'intervallo $[l,u]$, per
ogni vincolo. Se una scelta partecipa
a due nodi e contribuisce ai due
conteggi con lo stesso valore scelto,
si mette un arco fra i nodi. Se
contribuisce con valori opposti, si
mettono due archi intermediati da un
nodo di grado richiesto uno. Nel primo
caso l'arco è selezionato su entrambi
i capi oppure su nessuno. Nel secondo
caso se ne seleziona esattamente uno.
Con un solo vincolo si aggiunge una
foglia con intervallo $[0,1]$.

Una selezione di archi rispetta gli
intervalli esattamente quando le
scelte corrispondenti rispettano i
conteggi. Da lì si completano i
gruppi del §3 e si scrivono i colori
dei veri archi. Il numero di incidenze
e il lavoro fino a questo punto, a
fattore dato, sono lineari.

### Decisione tramite accoppiamento di taglia lineare

Per un nodo di grado $d$ si mette un punto
obbligatorio per ciascuna delle sue incidenze.
I due punti d'incidenza di un arco si possono
accoppiare direttamente, per indicare che
l'arco è scelto. Se si scelgono $k$ archi al
nodo, restano $d-k$ punti da accoppiare a
punti ausiliari nello stesso nodo.

- Per un nodo di grado al più tre si
  aggiungono $d-l$ ausiliari, ciascuno
  collegato a tutte le incidenze. Di
  questi ausiliari $d-u$ sono obbligatori.
  La possibilità di coprirli equivale a
  $d-u\le d-k\le d-l$.
- L'intervallo $[0,d-1]$ richiede
  almeno un'incidenza non selezionata.
  Un ausiliario obbligatorio ha accesso
  a tutte le incidenze e ciascuna ha
  anche il proprio ausiliario facoltativo.
- Per $[1,d-1]$ servono da una a
  $d-1$ incidenze non selezionate.
  Numeriamo le incidenze da 1 a $d$.
  Un ausiliario obbligatorio ha
  accesso a tutte. Ci sono inoltre
  $d-2$ ausiliari facoltativi per le
  coppie consecutive nell'ordine da
  2 a $d$. Se l'incidenza 1 è libera,
  la diamo all'ausiliario obbligatorio.
  Altrimenti gliene diamo un'altra
  libera. Resta un sottoinsieme
  proprio di incidenze da 2 a $d$.
  Fissiamo un'incidenza mancante.
  A sinistra di essa accoppiamo
  ciascuna incidenza al successivo
  ausiliario e a destra al precedente.
  Per coprire tutte le $d$ incidenze
  gli ausiliari sarebbero troppo pochi.

I nodi di grado oltre tre hanno uno
dei due intervalli dell'albero
appena trattati. I vincoli locali
hanno infatti al più tre posizioni.
Nel caso con un solo divieto comune
$d$ di un gruppo, ciascuna posizione
fissata vieta proprio quel valore,
quindi togliere queste posizioni
lascia il limite superiore pari
al nuovo grado meno uno.

Per ottenere un problema di accoppiamento
perfetto si prendono due copie di questa
rete e si uniscono i due rappresentanti
di ogni punto facoltativo. Un
accoppiamento che copre gli obbligatori
si ripete nelle due copie, poi si usano
i collegamenti fra copie per coprire
i facoltativi rimasti. Viceversa da
un accoppiamento perfetto si leggono
gli archi interni a una copia, che
coprono tutti i suoi punti obbligatori.
Ogni costruzione usa un numero di punti
e archi lineare nelle incidenze. Nel
modello RAM si può dunque decidere
l'estensione in tempo deterministico
$O(n^{3/2})$ con l'accoppiamento di
Micali e Vazirani.
[Limite di tempo per l'accoppiamento](https://arxiv.org/abs/2012.03582)

Se i vincoli dei gruppi ad albero
coinvolgono al più due scelte binarie
ciascuno, c'è un test lineare tramite
2-CNF. Si proibiscono una a una le
assegnazioni delle due scelte che
violano il conteggio. Il solo vincolo
locale su tre posizioni è «al più
una sceglie $\delta$» e si esprime
con tre clausole da due letterali.

Il teorema di Tutte dà anche un
certificato di mancata estensione
quando le liste e i limiti locali
sono consistenti. Nella rete finale
$M$ basta esibire un insieme $U$ per
cui $M-U$ abbia più di $|U|$
componenti di ordine dispari. Il
certificato si controlla con una
visita della rete insieme alle
incidenze che l'hanno generata.
[Teorema del fattore di Tutte](https://doi.org/10.1112/jlms/s1-22.2.107)

## 5. Che cosa occorre scegliere sulla mappa

Questo criterio verifica esattamente
un'assegnazione alle sole $H$. Le
liste e gli intervalli si formano
senza conoscere la colorazione della
mappa e senza leggere cammini di
Kempe. L'assegnazione delle $H$ può
ancora lasciare un intervallo
impossibile, o una rete senza fattore.
Resta da costruire un'assegnazione
ammissibile per ogni nucleo oppure
da ricavare una riduzione certificata
dall'ostacolo. Il limite lineare per
la decisione del fattore su tutte le
reti ottenute resta aperto.

La correttezza degli offset lungo i lati
$H$–$H$ da sola lascia aperta l'estensione.
Nel testimone da 180 vertici, numerando le
facce da zero nell'ordine del file, diamo
alle 35 facce $H$ questi offset nell'ordine
dei loro indici.

```text
21030013012102001121100011021020301
```

Le liste pentagonali sono tutte non vuote.
Il pentagono 71 ha lista $\{1,3\}$ e ha un
lato comune con i pentagoni 7 e 67. Il
pentagono 7 tocca $H$ di offset $0,2,3$,
quindi deve usare 1. Il pentagono 67 tocca
$H$ di offset $0,1,2$, quindi deve usare 3.
I due vincoli esauriscono la lista del
pentagono 71. La mappa mostra anche perché
occorre ammettere più di due offset. Le
facce 0, 37 e 87 sono tre $H$ a due a due
adiacenti.
[Contorni del testimone](../../ct/experiments/data/primal_catalogue_obstruction_1801.json)
