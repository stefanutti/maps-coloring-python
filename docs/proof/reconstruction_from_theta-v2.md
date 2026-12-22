# Scelta dell’onda e ricostruzione con cicli di Kempe da Theta

*Studio · 4 dicembre 2026*

L'idea del perimetro bicolore è utile come certificato di un fatto più
flessibile. Per il reinserimento basta che i vertici soppressi cadano a
coppie sui cicli di un 2-fattore pari. Nei prismi pari questo invariante
permette di scegliere e invertire l'intera traccia fino a Theta, anche
quando l'onda è necessariamente tricolore. Per le mosse che sfuggono al
criterio, una ricolorazione che combina tre cammini ripara il caso fra
esagoni della v1. Una famiglia di fusioni ammesse mostra però che, fissata
la traccia, sia il numero di raccordi di una correzione diretta sia il
numero dei difetti temporanei di una sequenza possono dover crescere.
[Riduzione v8](wave_to_theta-v8.md) · [Ricostruzione v1](reconstruction_from_theta-v1.md)

## 1. Un ciclo da trasportare lungo l’onda

In un grafo cubico un 2-fattore pari è una copertura di tutti i vertici
con cicli disgiunti di lunghezza pari. Alternare rosso e verde sui cicli e
colorare di blu il matching perfetto complementare dà una colorazione di
Tait. Un ciclo pari prescritto $C$ può essere un intero ciclo di Kempe
esattamente quando il sottografo indotto da $V(G)\setminus V(C)$ ammette
un 2-fattore pari. Infatti le altre componenti del 2-fattore devono
coprire esattamente quei vertici. Lo stesso vale per una famiglia di
cicli pari disgiunti.

Questo dà un test strutturale utile. Si obbliga il matching a contenere
il terzo arco di ogni vertice dei cicli prescritti. Se gli archi
obbligati formano un matching e il grafo sui vertici fuori dai cicli è
bipartito, si cerca un matching perfetto sui vertici ancora scoperti.
Se si trova, i cicli complementari fuori da quelli prescritti sono
automaticamente pari. Il test produce la colorazione e può usare un
ciclo che passa anche fuori dal bordo dell'onda. In generale il teorema
di Diwan fornisce un 2-fattore con due archi cofaciali sullo stesso ciclo.
La parità di **tutte** le sue componenti è il vincolo cromatico
aggiuntivo. [Diwan, *Chords of 2-factors in planar cubic bridgeless graphs*](https://arxiv.org/abs/2110.12584)

**Regola di trasporto.** Sia $F$ un 2-fattore pari noto. Se gli archi
cancellati da una fusione appartengono al matching complementare e ogni
ciclo di $F$ perde un numero pari di vertici, la soppressione trasporta
$F$ a un 2-fattore pari del grafo ridotto. Infatti ai vertici soppressi i
due archi rimasti sono entrambi nel fattore. Il ciclo si accorcia di un
arco per ogni vertice perso e la sicurezza della mossa esclude che una
componente si chiuda in un cappio o scompaia come componente separata.
Inversamente basta espandere il fattore, fare il mezzo scambio fra coppie
di marcatori e dare agli archi reinseriti il terzo colore. La mappa dei
cammini nel filo di Arianna indica quale fattore trasportare.

**Una traccia completa su tutti i prismi pari.** Nel prisma con $n\ge4$
pari, si numerino i vertici delle due basi $u_i,v_i$ modulo $n$. Il
ciclo hamiltoniano $C$ usa tutti i pioli $u_iv_i$, gli archi
$u_iu_{i+1}$ con $i$ dispari e gli archi $v_iv_{i+1}$ con $i$ pari.
Lo si percorre alternando base superiore e inferiore. Si avvia l'onda
fondendo la base superiore con la prima faccia laterale e si assorbono
poi le facce laterali di indice $2,4,\ldots,n-2$, sempre cancellando
l'arco superiore. Ogni faccia assorbita è ancora un quadrilatero e
condivide con l'onda solo l'arco scelto. Questi archi stanno tutti
fuori da $C$, che perde due vertici per mossa e resta hamiltoniano.

Dopo l'ultima fusione il grafo è il ciclo inferiore con un arco
raddoppiato ogni due. L'onda assorbe i digoni adiacenti fino a Theta.
Il ciclo trasportato usa uno dei paralleli di ciascun digono. Se nel
verso diretto si cancella proprio quel parallelo, l'altro dà lo stesso
attraversamento per la soppressione. Nel verso inverso si assegna
l'alternanza al parallelo registrato nel fattore e il terzo colore
all'altro. A Theta si colora il digono del fattore rosso–verde. La
risalita usa solo i mezzi scambi su $C$ e la regola del digono.

Dopo un numero non nullo e non totale di assorbimenti, una faccia
laterale dispari è adiacente a esattamente una delle laterali assorbite.
Perde un vertice e diventa un triangolo a contatto con l'onda. I tre
colori del triangolo forzano tre colori anche sul perimetro
dell'onda, come nel §6 della v1. Questa famiglia dà quindi una traccia
deterministica con onde tricolori di lunghezza arbitraria.

## 2. Come riconoscere una mossa compatibile nel verso diretto

Il test qui parte da una colorazione di Tait già data di $G$. Sia $X$
l'insieme degli archi cancellati in una fusione sicura. Quella
colorazione è riproducibile con un inverso a una sola coppia se e solo
se tutti gli archi di $X$ hanno lo stesso colore $d$ e ogni ciclo
della coppia complementare contiene un numero pari dei loro estremi.
Per proiettare la colorazione si cancella $X$ e si scambia la coppia
sui tratti fra marcatori consecutivi. I due segmenti a ogni marcatore
diventano uguali e si possono comprimere. L'inverso ripercorre lo
stesso scambio. La necessità è la regola di parità della v1, letta
sul fattore espanso. [Criterio di parità in v1](reconstruction_from_theta-v1.md#2-criterio-di-parit%C3%A0-per-il-reinserimento)

Il test ha una forma duale. Si integrino i colori degli archi in
$\mathbb F_2^2$ per colorare le facce. Supponiamo che tutti gli archi
di $X$ abbiano differenza $d$. Una proiezione della stessa coppia
equivale a traslare di $d$ i colori di un insieme di facce. Infatti
gli archi di differenza aggiunta $d$, comprendendo $X$, hanno grado
pari ai vertici e formano cicli. Traslare le facce da un lato di
ciascun ciclo realizza la differenza sugli archi. Sugli archi
di differenza $d$ la traslazione deve cambiare esattamente un lato
precisamente per gli archi di $X$, così che i due colori diventino
uguali solo lì. Sugli altri archi una traslazione da un lato
scambia i due colori complementari. Dunque $X^*$ deve essere
un taglio nel sottografo duale degli archi di differenza $d$, ossia
deve intersecare ogni suo ciclo in un numero pari di archi. Per una
fusione singola questo significa che l'arco duale è un ponte nel
grafo indotto dai suoi due colori.

Se $w$ rappresenta l'onda, si toglie $w$ da quel sottografo bicolore
e si raggruppano le sue incidenze per componente del vicino. Si possono
cancellare compatibilmente solo gruppi interi. Per una coppia fissata
le possibilità della v8 sono un gruppo singolo verso una faccia pari,
un gruppo di due verso due facce dispari distinte, oppure due gruppi
singoli verso due facce dispari distinte. Si applicano anche i controlli
di unicità delle incidenze e di sicurezza della v8. Due vicine dello
stesso colore duale sono già non adiacenti. Per verificarne la
compatibilità bastano visite di componenti. [Riduzione v8, Lemma 4 e Teorema 7](wave_to_theta-v8.md)

Un primo risultato globale vale nel caso in cui **tutte le facce sono
dispari**. Fissata una colorazione di Tait, nei sei sottografi duali
indotti da due colori la somma di $|V|-|E|$ è $3f-(3f-6)=6$, con $f$
vertici duali. Eliminare i vertici isolati toglie un'unità per ciascuna
faccia bicolore, perché sono esattamente le facce che vedono solo due
dei tre colori duali disponibili per le loro vicine. Qui il bordo
dispari usa tre colori e il contributo degli isolati è zero. Servono
quindi almeno sei componenti ad albero con archi, ognuna delle quali
fornisce un ponte bicolore distinto. Il relativo arco primale separa
due facce dispari che condividono solo quell'arco. Si ottengono almeno
sei avvii compatibili con la colorazione data. È un risultato su
colorazioni già date, utile per studiare la selezione delle tracce.

## 3. Che cosa garantisce un’onda bicolore già disponibile

Supponiamo che il duale sia semplice, che il bordo di $W$ abbia
lunghezza $2k\ge4$ e che sia già bicolore. Nel duale i vicini di $w$
alternano due colori $a,b$ nel loro ordine ciclico. Il centro $w$
può avere uno dei due colori residui $c,d$. Passare dall'uno all'altro
è proprio uno scambio di Kempe sul bordo dell'onda.

Nel disco $T-w$ si considerino due partizioni dei terminali in
componenti. La prima raggruppa i $k$ terminali $a$ per connessione nei
colori $\{a,c\}$, la seconda i $k$ terminali $b$ per connessione nei
colori $\{b,d\}$. Le due famiglie di componenti usano insiemi di
vertici disgiunti. I loro blocchi non si intrecciano nel disco. Si
possono quindi unire i terminali di ogni blocco con un albero di corde
senza incroci ponendo la frontiera su un cerchio. Se ci sono $m$
corde, queste dividono il disco in $m+1$ regioni. Ogni regione tocca
almeno un lato del bordo, poiché le corde formano una foresta, e ne
tocca un numero pari. Attraversare una corda conserva il tipo $a$ o
$b$, mentre ogni lato esterno cambia tipo. Ne segue
$2(m+1)\le2k$. Il numero totale di blocchi è almeno $k+1$.

Se $k$ è pari, una delle due partizioni ha almeno due gruppi singoli.
Altrimenti ciascuna avrebbe al più $k/2$ blocchi. Un gruppo singolo
verso una vicina pari dà la fusione singola. Se entrambi danno vicine
dispari, danno la fusione doppia. Nella seconda partizione si usa il
colore $d$ per il centro. Lo stesso argomento funziona se $k$ è dispari
e almeno $k+2$ vicine sono dispari. L'unico caso da aggiungere
è quando ciascuna partizione ha esattamente un gruppo singolo e tutti
gli altri gruppi sono di due. Se nessun singolo è pari e nessuna
coppia è dispari–dispari, le vicine dispari sono al più $k+1$.

**Un blocco per ogni lunghezza $2k$ con $k$ dispari.** Si può
costruire un'onda bicolore per cui nessuna colorazione che mantiene
il bordo bicolore consente un passo della v8 con una sola coppia.
Siano $k\ge3$ dispari, e siano i due cammini $L_0,\ldots,L_k$ e
$R_0,\ldots,R_k$ il bordo duale attorno al centro $w$. I due
cammini condividono solo gli estremi $L_0=R_0$ e $L_k=R_k$.
Nel disco opposto a $w$ si tracci il cammino $u_0,\ldots,u_{k-1}$
e si unisca $u_i$ a $L_i,R_i,L_{i+1},R_{i+1}$, contando gli
estremi comuni una volta. Si ottiene un disco triangolato con le
facce $u_iL_iL_{i+1}$ e $u_iR_iR_{i+1}$ ai lati e
$u_iu_{i+1}L_{i+1}$ e $u_iu_{i+1}R_{i+1}$ fra i livelli
consecutivi. Per ogni $i$ pari si inserisca un nuovo vertice
all'interno della faccia $u_iL_iL_{i+1}$ e lo si unisca ai suoi
tre vertici. Il duale è semplice.

Con il bordo bicolore, $L_i,R_i$ hanno lo stesso colore, $a$ ai
livelli pari e $b$ a quelli dispari. Gli $u_i$, che vedono
entrambi, alternano $c,d$. Il colore di ogni vertice aggiunto è
quello fra $c,d$ opposto al suo $u_i$. Queste assegnazioni danno
una colorazione propria con il centro di colore $c$ oppure $d$.
Per entrambi i colori del centro, il gruppo di ciascun livello
interno è $\{L_i,R_i\}$. I due terminali condividono i vicini
$u_{i-1},u_i$ di colori opposti. Livelli diversi dello stesso
colore di bordo restano in componenti diverse, poiché la coppia
scelta esclude uno dei due colori sul cammino interno. Un nuovo
vertice aggiunto tocca un solo terminale di ciascun colore di
bordo e non unisce gruppi. Gli estremi del bordo sono due gruppi
singoli di colori diversi.

I gradi duali degli estremi sono 5, quelli degli $L_i$ interni
sono 6 e quelli degli $R_i$ interni sono 5. Ogni gruppo di due
contiene quindi una faccia pari e una dispari, e ogni singolo è
dispari. Il test del §2 esclude tutte le continuazioni a una sola
coppia in ogni colorazione con quel bordo bicolore. Per uscire
dal blocco si può cambiare il bordo o ampliare il criterio di
reinserimento. Questa può essere un'onda effettiva della v8.
Si suddividono due lati opposti di $W$ e si aggiunge l'arco fra
i nuovi vertici all'interno di $W$. La fusione iniziale delle due
facce di lunghezza $k+2$ ricrea proprio $W$ come onda attiva.

## 4. Reinserire con tre cammini

Si espanda la colorazione $\phi$ del grafo ridotto e si assegni
temporaneamente $0$ agli archi da reinserire. Usiamo i tre elementi
non nulli di $\mathbb F_2^2$ come colori. Il campo $\phi$ ha somma
zero a ogni vertice, anche dove i due segmenti hanno colore uguale.
Se $\psi$ è la colorazione cercata, il campo delle differenze
$\delta=\phi+\psi$ ha anch'esso somma zero. Vale il reciproco.
Qualunque $\delta$ con somma zero e con $\phi(e)+\delta(e)\ne0$
su ogni arco dà una colorazione di Tait. In un vertice cubico
tre valori non nulli a somma zero sono necessariamente distinti.
Le due coordinate di $\delta$ sono sottografi pari, dunque
ciascuna è una famiglia di cicli. Le famiglie possono sovrapporsi.
Un arco comune riceve la somma dei due cambiamenti. La condizione
di evitare zero si applica al risultato simultaneo.
[Campo delle differenze nello studio v17, §8.3](../llm-vs-4ct/4ct-v17.md#83-difference-field-formulation)

Il supporto di $\delta$ è l'insieme degli archi che cambiano colore.
A un suo vertice di grado due il valore di $\delta$ prosegue uguale.
A un vertice di grado tre, che qui chiamo **raccordo**, i tre valori
non nulli sono distinti. Si può scartare qualsiasi componente che
non contiene un arco da reinserire e applicare il cambiamento sulle
altre. In una fusione singola, con al più due raccordi nel supporto,
restano esattamente due configurazioni possibili.

- Un ciclo con valore costante, che dà il mezzo scambio della v1.
- Tre cammini internamente disgiunti fra gli stessi due raccordi,
  ciascuno con un diverso valore costante. Infatti dopo la soppressione
  dei vertici di grado due restano due vertici di grado tre. Un cappio
  ai raccordi darebbe due valori uguali nello stesso vertice.

Il secondo caso ammette un test deterministico polinomiale. Si scelgono
i due raccordi e il valore $t$ dell'arco reinserito $e$. Per ogni
valore $s\ne0$, il cammino che aggiunge $s$ può usare i cicli espansi
della coppia complementare a $s$. Solo per $s=t$ può usare anche $e$
e deve effettivamente attraversarlo. Senza $e$ fra due determinati
estremi ci sono al più due tratti di ciclo. Con $e$ si provano i due
versi e al più due tratti per ciascun lato di $e$. Si verifica che
i tre cammini siano semplici e si incontrino solo ai raccordi.
L'aggiunta simultanea dei tre valori dà la colorazione. Il test
enumera scelte di raccordi e di tratti di ciclo, quindi evita di
enumerare tutte le colorazioni del grafo.

**Certificato per il caso fra due esagoni.** Siano $T'$ e $T$ le
triangolazioni della v1 prima e dopo l'aggiunta della diagonale
$xy=A_1A_4$. Come colori duali leggiamo $0,1,2,3$ in $\mathbb F_2^2$.
Con la prima colorazione qui sotto si parte da una colorazione ridotta
in cui il mezzo scambio è impossibile. La seconda è una colorazione
propria di $T$. Un cammino primale si indica con gli archi duali che
attraversa nell'ordine.

| Stato | $N$ | $S$ | $A_0,\ldots,A_4$ | $B_0,\ldots,B_4$ |
|---|---:|---:|---|---|
| $T'$ | 1 | 0 | $(1,0,2,3,0)$ | $(2,3,1,2,3)$ |
| $T$ | 3 | 0 | $(1,0,1,0,2)$ | $(2,3,2,1,3)$ |

| Valore da aggiungere | Archi duali attraversati |
|---:|---|
| $1$ | $NA_2,\ NA_3,\ A_3A_4,\ A_4B_3$ |
| $2$ | $NA_1,\ A_1A_4,\ A_0A_4,\ A_4B_4$ |
| $3$ | $A_1A_2,\ A_2B_1,\ B_1B_2,\ SB_2,\ SB_3,\ B_3B_4$ |

I raccordi sono i vertici primali corrispondenti alle facce
$NA_1A_2$ e $A_4B_3B_4$. Il secondo cammino attraversa l'arco
reinserito. Per ogni altro arco la differenza indicata è diversa
dal colore ereditato. Il certificato dà così un inverso diretto
proprio dove qualunque preparazione a un mezzo scambio fallisce.
Il test a due raccordi riesce per tutte e sei le colorazioni ridotte
a meno di permutazione, come confermato dall'enumerazione descritta
nel §6. [Costruzione della fusione in v1](reconstruction_from_theta-v1.md#7-una-fusione-fra-esagoni-senza-alcun-mezzo-scambio)

Gli scambi interi sul grafo ridotto esplorano solo la classe di
Kempe della colorazione corrente. Esistono cubici planari con più
classi. Nei cubici planari bipartiti il teorema di Fisk dà invece
un'unica classe. Per il caso fra esagoni il test a una coppia
fallisce in tutte le classi, quindi il ricorso a un supporto con
più valori risponde a un ostacolo diverso dalla scelta della
classe. [Goedgebeur e Östergård, tabella 4](https://arxiv.org/abs/2105.01363) · [Robert, dimostrazione del teorema di Fisk](https://arxiv.org/abs/1312.0361)

## 5. Spostare un difetto lungo i cicli

Un **difetto** è un arco di valore zero nel campo di somma zero.
Nel duale è un arco i cui estremi hanno lo stesso colore. Lo scambio
su un circuito aggiunge un valore fisso $d\ne0$ lungo il circuito.
Il circuito può correggere il difetto $e$ e crearne uno in un altro
punto. Precisamente il cambio azzera gli archi del circuito che
avevano valore $d$ e corregge quelli che avevano valore zero.
La somma ai vertici rimane zero durante tutto il percorso.

Con un solo difetto $xy$, si può calcolare **quanto costa il prossimo
spostamento**. Sia $a$ il colore comune di $x,y$ nel duale. Per ciascun
$d\ne0$ si prende il grafo indotto da $a,a+d$ e si calcola in esso il
taglio minimo che separa $x$ da $y$, dopo aver escluso l'arco $xy$.
Il minimo sui tre valori di $d$ è il numero minimo di nuovi difetti
in un singolo scambio di circuito che corregga $xy$.

Per dimostrarlo, un cambiamento di un solo valore sul circuito
trasla i colori di un lato del circuito di $d$. Deve separare $x,y$,
quindi ogni arco attraversato nel sottografo dei due colori diventa
difettoso. Viceversa si può traslare il lato di un taglio minimo
contenuto nella coppia $a,a+d$, con i nuovi difetti esattamente sul
taglio. Il bordo duale della traslazione è un sottografo pari del
primale, quindi unione di cicli disgiunti perché il primale è cubico.
Basta scambiare il ciclo contenente l'arco da correggere, che crea
al più i difetti già contati. Il limite inferiore dà l'uguaglianza.
Questo calcolo trova uno spostamento ottimo per il singolo passo.

**Un percorso esplicito fra gli esagoni.** Partendo dalla prima riga
della tabella del §4, assegnare in successione
$A_1\gets3,\ A_2\gets0,\ B_1\gets1,\ B_2\gets2,\ B_3\gets1$.
Ognuna è la traslazione di una faccia, quindi lo scambio lungo il
suo bordo nel primale. Il difetto passa da $xy$ ad $A_1B_1$,
resta lì durante il secondo scambio, passa a $B_1B_2$ e poi a
$B_2B_3$, e scompare al quinto scambio. Questa riparazione e quella
a due raccordi raggiungono entrambe una colorazione propria.

### Una famiglia che esclude un limite fisso al numero di difetti

Si usino $k$ copie del disco duale $T'$ fra gli stessi due vertici
$x,y$. Le copie hanno archi disgiunti. Per fissare l'immersione,
si traccino $2k$ cammini a due archi da $x$ a $y$, con vertici
intermedi nell'ordine ciclico $N_1,A_{0,1},\ldots,N_k,A_{0,k}$.
Si ponga il disco $i$ fra i cammini per $N_i$ e per $A_{0,i}$.
Si triangoli ogni quadrilatero fra due dischi consecutivi con
$A_{0,i}N_{i+1}$. Nell'ultimo quadrilatero si inserisca $xy$.
La triangolazione semplice risultante ha $20k$ facce. I gradi
di $x,y$ sono entrambi $5k+1$, pari se $k$ è dispari. Il duale
fornisce dunque una fusione iniziale pari–pari ammessa dalla v8.

In ogni copia integra con $x,y$ dello stesso colore $a$, per
ciascun $d\ne0$ esiste un cammino da $x$ a $y$ con colori $a,a+d$.
Se mancasse, traslare di $d$ la componente di $x$ darebbe una
colorazione propria della singola copia con la diagonale $xy$.
Nel primale sarebbe una correzione a un solo valore, vietata
dall'ostruzione della v1. Quindi un cambiamento binario di valore
$d$ che separa $x,y$ crea almeno un difetto in ogni copia integra.

Supponiamo che un percorso di tali scambi ammetta al più $q$ difetti
contemporanei. Subito prima del primo scambio che corregge $xy$,
al più $q-1$ copie contengono già un difetto, poiché sono disgiunte
per archi. Il primo scambio deve crearne almeno $k-q+1$. Ne segue
$q\ge\lceil(k+1)/2\rceil$. L'argomento vale anche se, per
ogni aggiornamento, si permette di aggiungere lo stesso valore su
più circuiti contemporaneamente. Vale per ogni colorazione ridotta
di partenza. La scelta di un altro arco da cancellare o di una
correzione simultanea con valori diversi resta possibile.

Per una fase iniziale esplicita il limite è raggiunto. In ogni
copia si usino $N=1,S=0$, $A=(2,0,2,3,0)$ e $B=(1,3,1,2,3)$.
Gli archi fra le copie uniscono sempre $A_0=2$ a $N=1$. Per $k$
dispari si preparino $(k-1)/2$ copie assegnando $A_2\gets0$
e poi $B_1\gets2$. Ognuna acquista il solo difetto $xA_2$.
Si assegni quindi $x\gets3$ una sola volta nel vertice comune.
Questo corregge $xy$ e i difetti preparati, e crea $xB_1$ nelle
altre copie. Si completino queste ultime una alla volta con
$A_2\gets0,\ B_1\gets2$. Il picco è esattamente $(k+1)/2$.

La stessa famiglia esclude anche un limite fisso ai raccordi di
una correzione **diretta**. In una singola copia, confrontare
qualunque fase ridotta con qualunque colorazione finale dà almeno
un raccordo fuori dalle due facce triangolari incidenti a $xy$.
Con zero raccordi ci sarebbe il mezzo scambio. Se i soli raccordi
fossero le due facce incidenti a $xy$, i tre cammini del §4 avrebbero
l'arco reinserito come un intero ramo. Ciascuno degli altri due
connetterebbe già i due marcatori in un fattore complementare
espanso, ancora un mezzo scambio possibile. Le 18 facce di ogni
copia fuori da $xy$ rimangono facce distinte nella costruzione
a strisce. Nel duale il raccordo è il triangolo su cui la
differenza dei colori dei vertici prende tre valori distinti.
Ne segue che una correzione diretta sulla famiglia ha almeno
$k$ raccordi.

## 6. Scegliere una traccia compatibile

**L'ostacolo singolo si può evitare sullo stesso input.** Nel
duale dell'icosaedro con la diagonale cambiata della v1, la
seguente traccia arriva a Theta e si inverte tutta con una coppia
per mossa. I vertici primali sono le facce triangolari numerate
partendo, per ogni $i=0,\ldots,4$, dalla lista ordinata
$(N,A_i,A_{i+1})$, $(S,B_i,B_{i+1})$, $(A_i,A_{i+1},B_i)$,
$(A_i,B_{i-1},B_i)$. Si eliminano dalla lista le due facce che
contengono $NA_0$ e si accodano $(N,A_1,A_4)$ e $(A_0,A_1,A_4)$.
La numerazione va da 0 a 19. La fusione bloccata è $18\,19$.

Nella tabella $u$–$v$ identifica l'arco fra $u$ e $v$. Le ultime
due colonne si leggono dal basso. Si assegna $R$ all'arco originale
$7$–$11$ di Theta e si assegnano $G,B$ rispettivamente ai due
sostitutivi dei cammini $11,18,3,7$ e $11,13,9,7$. A ogni passo si
espandono i cammini, si scambiano sui tratti indicati i due colori
complementari al colore da reinserire e si aggiungono gli archi
cancellati con quel colore.

| Vertici | Fusione | Archi cancellati | Colore reinserito | Archi scambiati dopo l'espansione |
|---|---|---|:---:|---|
| $20\to18$ | $6+4\to6$ | 1–19 | $G$ | 18–19, 1–6, 3–5, 3–18, 0–4, 4–10, 5–10, 0–6 |
| $18\to16$ | $6+4\to6$ | 2–6 | $B$ | 0–6, 2–15, 0–15 |
| $16\to14$ | $6+4\to6$ | 15–16 | $G$ | 12–15, 8–12, 8–14, 9–14, 16–17, 11–13, 13–17, 7–9, 7–11 |
| $14\to12$ | $6+4\to6$ | 0–12 | $R$ | 0–4, 8–12, 4–8 |
| $12\to10$ | $6+4\to6$ | 8–17 | $G$ | 8–14, 9–14, 11–13, 13–17, 7–9, 7–11 |
| $10\to8$ | $6+4\to6$ | 4–14 | $B$ | 4–10, 9–14, 9–10 |
| $8\to6$ | $6+2\to4$ | 5–10 sul bordo dell'onda | $G$ | 5–10 originale |
| $6\to2$ | $4+3+3\to2$ | 13–18 e 3–9 | $R$ | 3–18, 9–13 |

Il controllo ha riprodotto tutte le soppressioni distinguendo i
paralleli e verificato i tre colori a ogni vertice dopo ciascuno
scambio. Sul cammino di ritorno, fra gli stati con un'onda, il
bordo di Theta è bicolore. Tutti gli altri bordi dell'onda nella
colorazione riprodotta sono tricolori.

**Una fusione doppia può richiedere più di una coppia.** Nello stesso
grafo si prenda come onda l'esagono $A_1^*$ e si assorbano le due
facce dispari $B_0^*,A_2^*$. Hanno ciascuna un solo arco in comune
con l'onda e nessun arco fra loro. L'onda $A_1^*$ si può ottenere
con la divisione di due lati opposti e la fusione iniziale dei
pentagoni come nella v1. Per un eventuale inverso a una sola
coppia si dovrebbe ottenere una colorazione propria del duale
con $A_1=0$ e $B_0=A_2=1$. Si può porre $B_1=3$ per
permutazione. I colori di $S,B_2$ sono allora $0,2$ in
qualche ordine.

- Se $S=2,B_2=0$, i due colori $2,3$ di $A_3,N$ forzano $A_4=1$.
  Segue $B_3=3,B_4=0$. Il ciclo bicolore
  $A_1,A_4,B_4,B_0,A_1$ attraversa uno solo degli archi scelti.
- Se $S=0,B_2=2$, i due colori $2,3$ di $A_0,B_4$ forzano $A_4=1$.
  Segue $B_3=3,A_3=0$. Il ciclo bicolore
  $A_1,A_4,A_3,A_2,A_1$ attraversa solo l'altro.

In entrambi i casi si viola la condizione di taglio del §2. Due
reinserimenti singoli con coppie scelte separatamente riescono per
alcune colorazioni. Questa è una ragione concreta per provare
anche la fattorizzazione della mossa doppia ammessa dal Lemma 4
della v8.

**Controlli finiti.** Per il passo singolo bloccato si sono fissati
$x=y=0,N=1,A_2=2,A_3=3$ per rinomina dei colori.
Si sono enumerate le sei righe possibili per gli altri
vertici e verificate le coppie di raccordi con colorazioni finali
proprie. Nei prismi si è riprodotta la traccia del §1 per più ordini
fino a $n=64$, verificando il fattore e la colorazione a ogni mossa.
Nel dodecaedro ognuno dei 30 avvii fra pentagoni ha ammesso
l'inverso diretto nelle otto colorazioni ridotte a meno di
permutazione, pur essendo fuori dai casi sufficienti dei triangoli
e quadrilateri della v5.

Una ricerca congiunta di tracce e colori ha trovato una traccia
compatibile in tutti i 1.555 rappresentanti di triangolazioni
semplici con 4–11 vertici duali enumerati tramite flip e
isomorfismo, cioè fino a 18 vertici primali. Per ogni candidata
la ricerca usa il criterio del §2 e conserva entrambe le possibili
scelte dei tratti alternati su ciascun ciclo. Parte da tutte le
colorazioni di Tait del grafo di ingresso a meno di permutazione,
quindi è un test di esistenza di una traccia in un campione finito.
Il conteggio per ordine coincide con quello della tabella 4 di
Goedgebeur e Östergård. [Goedgebeur e Östergård, *Switching 3-Edge-Colorings of Cubic Graphs*](https://arxiv.org/abs/2105.01363)

## 7. La condizione di esistenza che manca

La via più promettente per il metodo delle onde è scegliere la
traccia insieme a un certificato dei cicli che serviranno durante
l'inversione. Il §1 dà una famiglia in cui quel certificato è
costruibile senza conoscere prima la colorazione. I gruppi del §2
servono a riconoscere scelte compatibili quando una colorazione
è già disponibile. Trasformare quell'osservazione in una regola
che scelga sempre una traccia senza un oracolo cromatico è il
passo da dimostrare.

Sul lato del reinserimento, l'ordine naturale dei test è un
fattore comune o con marcatori pari, le due fattorizzazioni quando
si ripristinano due archi, e una correzione con più cammini quando
una sola coppia fallisce. Quando un blocco ha un taglio a due o tre
archi, anche separare i pezzi può essere utile. In una colorazione
di Tait un taglio di due archi è monocromatico e uno di tre usa i
tre colori, per la parità di ogni matching perfetto sul taglio.
Si chiudono i due pezzi con un arco nel primo caso e con un
vertice cubico nel secondo. Date le loro colorazioni, una
permutazione globale dei colori su uno dei pezzi permette di
far combaciare gli archi del taglio. Nella costruzione a più
strisce del §5 l'arco duale $xy$ chiude ogni cammino $x,N_i,y$
o $x,A_{0,i},y$ in un triangolo. Salvo le due facce incidenti a
$xy$, questi triangoli sono separatori. I limiti dimostrati su
quella famiglia riguardano quindi grafi con tagli di tre archi.

Per formulare l'obiettivo, si può associare a ogni stato della v8
l'insieme delle colorazioni ottenibili risalendo **qualche** suo
suffisso fino a Theta. In Theta l'insieme si conosce. Per uno stato
più grande si prendono gli inversi certificati delle colorazioni
già ottenibili in ciascun successore e si fa l'unione. Questa
ricorrenza è esatta e deterministica, con un costo che può crescere
esponenzialmente. Un inverso possibile da una colorazione arbitraria
del grafo ridotto può ancora mancare in quell'unione se la colorazione
richiesta non è ottenibile lungo i suffissi.

La famiglia del §5 dà tracce ammesse che sfuggono a qualunque
limite fisso di raccordi o di difetti temporanei. Resta dimostrare
che per ogni input esiste almeno una traccia della v8 con certificati
compatibili lungo tutto il filo, oppure trovare una classe inevitabile
di blocchi con inversi certificati più ampi.
