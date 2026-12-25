# I sette profili residui di esagono nel primale

Per il profilo $HPPHPP$, quando entrambe le coppie di pentagoni
terminano su un terzo pentagono, si può togliere un blocco di venti
vertici e inserire due alberi con quattro vertici in totale. Il
reinserimento ha cinque righe di scambi e al più tre discese di
rango. Negli altri profili si ottengono riduzioni in presenza di
specifici pentagoni della seconda corona. La scarica restringe
ulteriormente i casi da coprire. Con un trasferimento
attraverso il capo esterno di un raggio, tutta la carica
positiva passa a facce di taglia fra sette e undici.
Si certificano anche tutti i candidati da dodici lati
con carica zero.
Tutte le mosse usano gli archi e le rotazioni della mappa
cubica sferica.

## 1. Geometria delle facce al capo dei raggi

Usiamo $P,E,H$ per un pentagono, un esagono e una faccia di
almeno sette lati. Lavoriamo nel nucleo con facce di taglia
almeno cinque, senza tagli ciclici di meno di cinque archi e
senza tagli ciclici non banali di cinque archi. Un taglio da
cinque è banale se una sponda consiste di un pentagono facciale.
Si suppongono già disponibili le mosse preliminari della scarica.
[Tagli da cinque](primal_five_edge_cut-v1.md) ·
[Profili della scarica](primal_mixed_face_discharge-v1.md)

Numeriamo i vertici di un esagono centrale $C$ da 0 a 5 in
ordine ciclico. $F_i$ è la faccia sull'altro lato di $i(i+1)$
e $R_i$ la terza faccia all'estremo esterno del raggio uscente
da $i$. I due settori di $R_i$ sono $F_{i-1},F_i$. Gli
indici dei settori sono modulo 6.

Una successione chiusa di facce distinte, passando per un solo
lato comune a ogni passo, dà una curva di Jordan che attraversa
quegli archi. Nel cubico un lato aciclico di un taglio di $k$
archi con $v$ vertici e $c$ componenti soddisfa $k=v+2c$.
In particolare ogni taglio di al più cinque archi ha le sponde
connesse. Infatti ciascuna componente di una sponda ha
almeno tre archi uscenti, perché i ponti sono esclusi e un
taglio di due archi sarebbe ciclico. Due facce condividono al
più un lato per lo stesso motivo. Se si incontrano a un
vertice condividono un lato, per il grado tre.

- Due settori non consecutivi sono disgiunti. La curva attraverso
  $C$ e i due settori attraverserebbe tre archi, fra cui due lati
  disgiunti di $C$. Ogni sponda avrebbe almeno due vertici.
- $R_i$ è distinta da tutti i settori. Se coincidesse con uno di
  essi, sarebbe un settore adiacente ai due settori consecutivi
  $F_{i-1},F_i$, quindi adiacente a un settore non consecutivo.
  Inoltre $R_i$ incontra solo i suoi due settori. Se toccasse
  un terzo $F_j$, uno dei due settori di $R_i$ sarebbe non
  consecutivo a $F_j$. La curva $C,F_u,R_i,F_j,C$ con quel
  settore $F_u$ dà quattro attraversamenti. Su ciascuna
  sponda ci sono due vertici di $C$ e un estremo di
  $F_uR_i$ esterno a $C$.
- Per $j=i+3$, le facce $R_i,R_j$ sono distinte e disgiunte.
  L'uguaglianza violerebbe il punto precedente. Se si toccano,
  la curva $C,F_{i-1},R_i,R_j,F_{j-1},C$ dà un taglio di cinque
  archi. Ciascuna sponda contiene un cammino di due lati di $C$
  e almeno un vertice esterno a $C$. Ha quindi almeno cinque
  vertici, per parità. Una sponda che sia un pentagono facciale
  condividerebbe due lati con $C$. La curva esibisce dunque un
  taglio ciclico non banale da cinque.

Il centro e i settori piccoli conservati nei casi seguenti
formano un disco. Ogni $R_i$ aggiunta incontra il disco lungo
un cammino di due lati, uno su ciascuno dei suoi settori. Se
si aggiungono entrambe le facce di una coppia opposta si
ottiene ancora un disco, oppure il taglio appena descritto.
Le gambe del disco possono includere un arco esterno fra due
porte. In tal caso si conserva il segmento esterno con i due
estremi distinti.

## 2. Due terne opposte di pentagoni

Per il profilo $HPPHPP$ mettiamo le due $H$ sui lati 0 e 3.
Supponiamo $R_2,R_5$ pentagonali. Il disco ha i sette contorni
seguenti. I numeri in ciascuna riga sono i vertici in ordine
ciclico.

| Faccia | Contorno |
|:---:|:---|
| $C$ | $0,1,2,3,4,5$ |
| $F_1$ | $2,1,7,12,8$ |
| $F_2$ | $3,2,8,13,9$ |
| $F_4$ | $5,4,10,14,11$ |
| $F_5$ | $0,5,11,15,6$ |
| $R_2$ | $12,16,17,13,8$ |
| $R_5$ | $14,18,19,15,11$ |

Le otto porte nell'ordine $0,\ldots,7$ stanno ai vertici
$7,16,17,9,10,18,19,6$. Eliminiamo i lati $01$ e $34$
di $C$, senza sopprimere gli estremi. Nel disco restano
due terne connesse di pentagoni, $T,T'$, ciascuna con
quattro gambe. Sostituiamo la prima con un albero di due
vertici, accoppiando le porte $0,1$ a un estremo e $2,3$
all'altro. Per la seconda usiamo $4,5$ e $6,7$.
La scelta è fissa sulla mappa non colorata.

### Il ridotto è ammissibile

Il grafo $G'$ ottenuto con le due eliminazioni è connesso
perché $G$ non ha tagli di due archi. Un ponte di $G'$
darebbe un taglio di tre archi di $G$ contenente $01$ e
$34$. Tali lati sono disgiunti, quindi il taglio non isola
un vertice e sarebbe ciclico.

Non ci sono archi esterni fra due porte della stessa terna.
Nella prima terna tutte le coppie di porte hanno un cammino
interno di al più tre archi, salvo i due estremi $7,9$.
Fra questi esiste il cammino $7,12,8,13,9$. L'arco $79$
chiuderebbe un ciclo di cinque archi con due lati di $F_1$.
Ogni ciclo di cinque del nucleo è facciale. Infatti
$\lvert V(G)\rvert\ge20$ per Eulero e per le taglie
facciali. Un ciclo minimo di meno di cinque lati
sarebbe senza corde e il suo complementare
conterrebbe un ciclo, per il conto degli alberi del §1.
Darebbe così un taglio ciclico proibito. Un ciclo di
cinque lati ha quindi cinque gambe e il complementare
connesso ha più di cinque vertici e contiene un ciclo.
Per banalità del taglio, la sponda di cinque vertici è
un pentagono facciale. La seconda terna ha la stessa
geometria.

Il complementare di $T$ in $G'$ è connesso. Se si
sconnettesse avrebbe due componenti con due gambe ciascuna,
perché $G'$ è senza ponti. Una componente evita $T'$.
Per essa il taglio è identico in $G$, perché gli archi
eliminati collegavano $T$ e $T'$. Questo darebbe un
taglio da due. Lo stesso vale scambiando le terne. Ciascun
nuovo arco interno d'albero è quindi aggirabile attraverso
l'esterno, anche dopo aver sostituito l'altra terna con un
albero connesso. Gli archi esterni mantengono i loro
cammini alternativi, sostituendo i tratti nelle terne con
tratti nei due alberi. Il ridotto è piano, cubico, connesso,
senza cappi né ponti. Ha sedici vertici in meno.

### Certificato del reinserimento

Riapriamo entrambi gli alberi e leggiamo i colori $w_0,\ldots,w_7$
sulle loro gambe. Usiamo $1,2,3$ come elementi non nulli di
$\mathbb F_2^2$. Rinominiamo i colori in ordine di prima
apparizione e prendiamo il minimo lessicografico anche
sotto $i\mapsto i+4$ e $i\mapsto 3-i$ modulo 8, simmetrie
dei contorni. La stessa trasformazione si usa per numerare
gli estremi dei cammini del certificato.

Per ogni gruppo di quattro porte, lo XOR delle prime due
è non nullo e coincide con lo XOR delle altre due. Infatti
è il colore dell'arco interno dell'albero. Per ottenere
tutte le parole iniziali, si sceglie quel colore e, su
ciascuna delle due coppie, si dispongono in entrambi gli
ordini gli altri due colori. Applicata ai due alberi, la
regola dà dodici rappresentanti. Nove sono le parole
indicate con «sì» nella tabella di estensione diretta. Le
altre tre sono `12212112`, `12212332` e `12213223`.

Per una parola nella tabella seguente prendiamo la coppia
indicata. I cammini bicolori nel disco complementare
accoppiano senza incroci le porte dei due colori. Un
gruppo `4756`, per esempio, prescrive lo scambio dei
cammini $47$ e $56$. Si prende il primo gruppo di cui
tutte le coppie compaiono nell'accoppiamento effettivo.

| Parola | Rango | Colori | Gruppi, in ordine |
|:---:|---:|:---:|:---|
| `11121323` | 1 | $2,3$ | `67`, `56` |
| `12212112` | 1 | $1,2$ | `67`, `4756`, `27`, `1234`, `36`, `1423`, `07`, `34` |
| `12212332` | 1 | $1,2$ | `23`, `01`, `47`, `34` |
| `11123123` | 2 | $1,3$ | `24`, `45`, `57` |
| `12213223` | 3 | $1,2$ | `23`, `01`, `56`, `35` |

Il controllo della tabella si fa accoppiando la prima
porta dei due colori con ciascuna delle altre in posizione
dispari e ripetendo nei due intervalli. Le cinque righe
hanno rispettivamente $2,14,5,5,5$ accoppiamenti. Gli esiti,
rinominati e trasformati come sopra, sono questi.

| Parola | Esiti possibili |
|:---:|:---|
| `11121323` | `11121332`, `11121233` |
| `12212112` | `12121221`, `12211221`, `11121121`, `11121112`, `11121222` |
| `12212332` | `12121331`, `12211331`, `11121332` |
| `11123123` | `11231132`, `11121323`, `11123321` |
| `12213223` | `12123113`, `12212332`, `11123123` |

Per verificare le estensioni dirette chiamiamo $a,c$ i
colori dei lati ripristinati $01,34$. Il bordo della
prima terna ha i vertici $1,7,12,16,17,13,9,3,2$ e
tre raggi al vertice 8 da $12,13,2$. Le coppie di
gambe fra i raggi sono $(a,w_0),(w_1,w_2),(w_3,c)$.
Nella seconda terna il bordo è $4,10,14,18,19,15,6,0,5$
con i tre raggi al vertice 11. Le coppie sono
$(c,w_4),(w_5,w_6),(w_7,a)$.

Per una coppia $(L,R)$ di gambe, dato il colore $t$
in entrata, i due archi successivi prendono $t\oplus L$
e $t\oplus L\oplus R$. Il raggio prende lo XOR di
quest'ultimo con il colore in entrata della coppia
successiva, includendo il ritorno alla prima coppia.
Le tre entrate sono scritte sotto $T,T'$.
Si controlla che nessuno dei colori calcolati sia zero
e che i colori dei tre raggi siano distinti.

| Parola | $ac$ | $T$ | $T'$ | Iniziale |
|:---:|:---:|:---:|:---:|:---:|
| `11121112` | `12` | `231` | `131` | |
| `11121121` | `21` | `131` | `322` | |
| `11121222` | `12` | `231` | `131` | |
| `11121233` | `12` | `231` | `131` | |
| `11121332` | `21` | `131` | `213` | |
| `11123321` | `21` | `131` | `322` | |
| `11231132` | `32` | `122` | `133` | |
| `12121212` | `11` | `311` | `311` | sì |
| `12121221` | `11` | `311` | `213` | sì |
| `12121313` | `11` | `311` | `211` | sì |
| `12121331` | `11` | `311` | `213` | sì |
| `12122121` | `11` | `311` | `223` | sì |
| `12122323` | `11` | `311` | `221` | sì |
| `12123113` | `33` | `113` | `132` | sì |
| `12211221` | `11` | `213` | `213` | sì |
| `12211331` | `11` | `213` | `213` | sì |

Ogni riga di scambio scende a un rango inferiore o a
un'estensione diretta. Questo prova il reinserimento per
ogni colorazione del ridotto, inclusi i casi in cui un
cammino esterno è un segmento fra due porte.

## 3. Chiusure con un ciclo per tutti e sette i profili

Si conserva $C$ con tutti i suoi settori $P,E$ e si
aggiungono le facce indicate nella seconda colonna. Gli
indici sono quelli del §1. Si provano anche le rotazioni
e le riflessioni del profilo.

| Profilo | Pentagoni aggiunti | Porte | Vertici tolti | Nuove parole ai ranghi da zero in poi |
|:---:|:---:|---:|---:|:---|
| `HPPEEE` | $R_3$ | 10 | 12 | $637,463,267,208,249,273,251,113$ |
| `HPPEEE` | $R_4$ | 10 | 12 | $645,416,331,376,301,225,164,3$ |
| `HPPEEE` | $R_5$ | 10 | 12 | $636,401,278,385,424,286,51$ |
| `HEPPEE` | $R_2$ | 10 | 12 | $633,470,297,195,245,343,238,40$ |
| `HEPPEE` | $R_4$ | 10 | 12 | $632,483,286,196,216,323,259,66$ |
| `HEPPEE` | $R_5$ | 10 | 12 | $641,418,347,396,347,172,132,8$ |
| `HHPPEE` | $R_4$ | 9 | 10 | $252,131,86,61,86,98,82,24$ |
| `HHPPEE` | $R_5$ | 9 | 10 | $254,115,109,126,103,73,40$ |
| `HHEPPE` | $R_3$ o $R_5$ | 9 | 10 | $251,137,89,60,86,118,70,9$ |
| `HPHPPE` | $R_5$ | 9 | 10 | $242,96,95,85,94,108,66,34$ |
| `HPPHPE` | $R_2,R_5$ | 9 | 12 | $266,123,92,40,30,46,68,89,59,7$ |
| `HPPHPP` | $R_2,R_5$ | 8 | 12 | $111,37,38,19,11,22,26,10$ |

La chiusura unisce le porte con un nuovo ciclo nella
rotazione del disco. Conserva la classe delle mappe e
toglie due vertici netti per ogni faccia conservata
oltre al centro. La figura è specificata senza disegno
dal contorno centrale, dai raggi e dalle lunghezze dei
tratti di bordo dei settori, due per $P$ e tre per $E$.
Ogni pentagono aggiunto sostituisce il suo tratto di
due lati con uno di tre.

Queste righe sono certificati per enumerazione finita.
Per riprodurle si assegnano in ordine ai lati del disco
i tre valori non nulli, scartando un valore già usato
a un estremo. Alle porte si legge il valore mancante.
Si normalizzano le parole solo per rinomina dei colori
e le si mette al rango zero. Per il rango successivo una
parola entra se esiste una coppia di colori per cui
ogni accoppiamento non incrociato ammette un sottoinsieme
di scambi che porta a un rango già assegnato. La
ricorsione per gli accoppiamenti è la stessa del §2.
Le somme delle righe sono $274,820,2461$ per $8,9,10$
porte. Sono tutti i tipi di parola il cui XOR è zero.
La scelta durante il reinserimento può seguire l'ordine
fisso delle coppie, degli estremi e dei sottoinsiemi.
Questa variante è disponibile anche per i lotti di
dischi separati. [Chiusura a ciclo](primal_mixed_face_discharge-v1.md#5-corone-con-ciclo-di-chiusura) ·
[Reinserimento in lotti](primal_batched_kempe-v1.md)

## 4. La carica residua si concentra sui lati fra pentagoni

Si aggiunge alle riduzioni preliminari la corona di un
pentagono con un solo $H$ e due $P$ non consecutivi.
Le due possibilità, a meno di simmetria, sono `HPEEP` e
`HPEPE`. La chiusura a ciclo del centro e dei quattro
settori piccoli ha otto porte. Le nuove parole per rango
sono, rispettivamente, $100,34,28,18,34,35,21,4$ e
$99,26,26,22,38,37,26$, secondo la stessa enumerazione.
[Prima corona](primal_short_strips_and_five_ports-v1.md)

La prima corona esclude anche tre $HEPPEE$ consecutivi
lungo il bordo di una grande $H$. L'esagono intermedio
condivide con un esagono della terna un lato i cui estremi
sono su $H$ e su un pentagono $M$. Infatti i due esagoni
adiacenti al lato verso $H$, nel profilo $HEPPEE$, si
incontrano con l'esagono centrale rispettivamente su un
lato che termina in $P$ e su uno che termina in $E$.
Prendiamo il primo. Lungo ciascuno dei due esagoni
adiacenti il settore dopo $M$, allontanandosi dal lato
comune, è l'altro pentagono del profilo. Le due facce
incontrano $M$ sui lati ai fianchi dei due esagoni.
Quindi il profilo di $M$ è $XPEEP$, con $X=H$ perché
ogni pentagono residuo tocca una grande.

Usiamo le cariche in unità di $1/240$ della scarica
precedente, dopo il suo trasferimento dagli angoli
delle terne $PPP$ agli esagoni. Un esagono con
$a+2s\le b$ ha carica non positiva. Per ognuno degli
altri esagoni attribuiamo la carica a ciascuno dei
suoi $s$ angoli $PP$. L'importo per angolo prima
dei trasferimenti è

$$
\lambda=12+8(a-b)/s=
\begin{cases}
12 & \text{per } HPPEEE, HEPPEE, HPPHPP,\\
4 & \text{per } HHPPEE, HHEPPE, HPHPPE, HPPHPE.
\end{cases}
$$

A questo importo possono aggiungersi al più quattro
unità, solo se all'altro estremo del lato $P$–$P$
si incontra una terna $PPP$. Un pentagono in una
terna con un terzo vicino $P$ ha almeno due vicini
$H$ per le riduzioni preliminari, quindi non tocca
esagoni. Ne segue che un lato $P$–$P$ con un
esagono a un estremo e $H$ o $E$ all'altro usa
due pentagoni fuori dalle terne.

Un pentagono fuori dalle terne ha carica
$-2(5-m_{EE})$, dove $m_{EE}$ è il numero di coppie
consecutive di vicini esagonali. Se partecipa a un
angolo $PP$ in un esagono positivo, ha almeno un
vicino $P$ e uno $H$, dunque $m_{EE}\le 2$ e
dispone di sei unità. Se partecipa a due angoli di
questo tipo, stanno agli estremi dello stesso lato
$P$–$P$. Infatti, con due vicini $P$ non
consecutivi, per le corone appena escluse ha almeno
due $H$ e al più un $E$. Due angoli $PP$ in
quell'unico $E$ darebbero tre pentagoni consecutivi
attorno a $E$, già trattati. Nel caso di due angoli
sullo stesso lato $P$–$P$ il pentagono ha quindi
un solo vicino $P$. I due $E$ che fiancheggiano
quel lato e la presenza di almeno una $H$ implicano
$m_{EE}\le 1$. Dispone allora di otto unità.

Per un lato $P$–$P$ con $H$ da una parte e un
esagono positivo dall'altra le due riserve coprono
l'importo, almeno sei per $P$. Con due $E$ si
possono coprire fino a sedici unità complessive se
entrambi sono positivi, otto da ciascun $P$. Se
uno solo è positivo bastano sei da ciascuno.
Un lato $P$–$P$ fra due $E$ lascia un debito
solo se entrambi hanno $\lambda=12$.
In quel caso restano al più otto unità.

Sia $M$ il numero di angoli $PP$ degli esagoni
positivi con un $PPP$ all'altro estremo del lato.
Sia $R$ il numero di lati $P$–$P$ fra due
esagoni con $\lambda=12$. Indichiamo con $A$
le grandi con $\sigma\le 240$ e con $r$ il
numero totale di grandi. Ne segue

$$
480\le 16M+8R+\sum_H(240-\sigma(H)),
\qquad
16M+8R+101A\ge r+480.
$$

Per il termine $R$ bastano quattro combinazioni.
Sui due pentagoni del lato, gli esagoni sono
affiancati rispettivamente da $H,E$ per $HPPEEE$,
da $E,E$ per $HEPPEE$, da $H,H$ per $HPPHPP$.
Ogni $P$ deve avere una $H$ fra i due fianchi che
lo riguardano. Gli altri tre vicini sono già i due
esagoni e l'altro pentagono. Rimangono
$HPPEEE$–$HPPEEE$ con i fianchi $H$ opposti,
$HPPEEE$–$HPPHPP$, $HEPPEE$–$HPPHPP$
e $HPPHPP$–$HPPHPP$.

La disuguaglianza preserva i candidati grandi della
scarica precedente. In particolare $A$ comprende
centri residui di taglia al più dieci dopo le
riduzioni già certificate. Con $n=\lvert V(G)\rvert$ si ha
$r\ge (n+52)/26$ dalla stessa scarica. Quindi i
testimoni $M,R,A$ sono in numero lineare. Si possono
leggere tutti in una scansione e selezionare una
frazione a distanza fissata con una visita a raggio
costante attorno a ogni testimone accettato.
[Densità delle grandi](primal_mixed_face_discharge-v1.md#6-densità-e-parte-della-copertura-che-resta)

## 5. Una seconda scarica lascia due profili positivi di esagono

Partiamo di nuovo dalle cariche prima dei contributi
del §4 sui lati $P$–$P$, ma dopo i contributi delle
terne $PPP$. Un angolo $PP$ dell'esagono prende al
più due unità aggiuntive per ciascun suo fianco
$E$. Infatti il trasferimento della terna parte
da un angolo $P,E,E$ all'altro estremo del lato
del pentagono condiviso con l'esagono.
Su un fianco $H$ quell'angolo è $P,E,H$.

Possiamo scaricare interamente i quattro profili
di importo base quattro con questi trasferimenti
alle facce grandi. Le quantità sono specificate
per angolo dell'esagono.

| Profilo | Carica massima | Trasferimento alle grandi |
|:---:|---:|:---|
| $HHPPEE$ | 6 | 6 all'unica $H$ nell'angolo $P,E,H$ |
| $HHEPPE$ | 8 | 2 alla $H$ in ciascun $E,E,H$ e 2 a ciascuna $H$ nell'unico $E,H,H$ |
| $HPHPPE$ | 6 | 2 alla $H$ in ciascuno dei tre angoli $P,E,H$ |
| $HPPHPE$ | 4 | 2 alla $H$ nei due angoli $P,E,H$ che fiancheggiano la coppia $PP$ |

Per $HPPHPP$ un angolo $PP$ ha importo esattamente
12, perché entrambi i fianchi sono $H$. Se il lato
$P$–$P$ termina su $H$ o su un esagono di altro
profilo, ciascuno dei due pentagoni fornisce sei
unità, dai conti del §4. Se termina su un secondo
$HPPHPP$, ciascuno dei due pentagoni ha profilo
$E,P,E,H,H$ e dispone di dieci unità. Ne fornisce
cinque a ciascun esagono e rimangono due unità
all'angolo di ciascun esagono. Gli angoli che
terminano su $PPP$ conservano invece dodici unità.
Ce n'è al più uno per $HPPHPP$, per la riduzione
o il taglio dei §§1–2. Restano complessivamente
al più quattordici unità. L'esagono le cede
trasferendo $7/2$ a una $H$ in ciascuno dei suoi
quattro angoli $P,E,H$.

Per $HPPEEE$ e $HEPPEE$ si possono ancora usare
le riserve dei pentagoni. Se il lato $P$–$P$
termina su $H$ o su un esagono con $\lambda=4$,
bastano sei unità per pentagono. Se termina su
un altro esagono con $\lambda=12$, le riserve
coprono almeno sedici unità in totale, dodici
delle quali corrispondono al contributo già
assegnato all'eventuale $HPPHPP$. Restano al
più otto unità per lato. I lati fra due
$HPPHPP$ erano già stati assorbiti per intero.

Sia $\sigma'(F)$ la somma dei pesi di una grande
$F$ dopo aver sottratto i contributi che riceve
dagli esagoni. Sia $A'$ il numero delle grandi
con $\sigma'(F)\le240$. Definiamo $M'$ limitando
$M$ ai due profili $HPPEEE$ e $HEPPEE$ e $R'$
limitando $R$ ai tre accoppiamenti con almeno
uno di quei due profili. Vale

$$
480\le16M'+8R'+\sum_H(240-\sigma'(H)),
\qquad
16M'+8R'+101A'\ge r+480.
$$

La seconda disuguaglianza segue come al §4, perché
ogni peso aggiornato è ancora almeno 20. Infatti
un angolo $P,E,H$ perde al più 6 dal suo peso 26.
Un angolo $E,E,H$ perde al più 4 dal peso 24 e un
angolo $E,H,H$ al più 2 dal peso 36. Gli altri
pesi restano come nella tabella iniziale.

### Taglie dei nuovi centri grandi

Un centro con $\sigma'\le240$ ha al più dodici
lati. Se ne ha dodici deve avere tutti i vicini
pentagonali. Un vicino $H$ darebbe un angolo di
peso almeno 34. In assenza di vicini $H$, gli
angoli $PE$ pesano almeno $26-7/2$, perché il
contributo da 6 di $HHPPEE$ richiede anche un
vicino $H$ all'altro capo del lato $E$–$H$.
Anche gli angoli $EE$ mantengono il peso 24,
perché il contributo di $HHEPPE$ richiede un
vicino $H$ all'altro capo. Quindi un vicino $E$
darebbe anch'esso un peso strettamente maggiore
di 20. Il centro tutto $P$ è già certificato.

Per rendere esplicito il nuovo vincolo leggiamo
ciascun vicino $E$ di $F$ con i suoi due fianchi
sul bordo di $F$. Il contributo ricevuto da quel
lato è al più il valore in tabella, sommando i
due estremi. Per esempio $HPPHPP$ versa 7 lungo
un lato con due fianchi $P$, mentre $HHEPPE$
versa 4 lungo un lato con fianchi $E,H$.

| Fianchi del vicino $E$ | $PP$ | $PE$ | $PH$ | $EE$ | $EH$ | $HH$ |
|:---:|---:|---:|---:|---:|---:|---:|
| Contributo massimo | 7 | 2 | 6 | 0 | 4 | 0 |

Per una grande isolata dalle altre grandi sia
$z$ il numero di vicini $E$, $j$ il numero dei
loro tratti e $s$ il numero dei tratti costituiti
da un solo $E$. Nei casi misti $P,E$, i tratti
singoli contribuiscono al più 7 e gli altri al
più 4 per tratto. Pertanto

$$
\sigma'(F)\ge20d+4z+4j-3s .
$$

La formula vale anche con tutti i vicini uguali
ponendo $j=s=0$. Per $d=11$, la condizione
$\sigma'\le240$ esclude i vicini $H$, perché un
solo contatto $H$ dà almeno due angoli di peso
almeno 34. Inoltre $z\le4$. Con quattro $E$ ci
sono solo quattro tratti singoli oppure un
tratto unico, per il vincolo $4j-3s\le4$.

I profili di endecagono già ammessi dalla scarica
iniziale hanno le chiusure della nota precedente.
I diciotto profili aggiunti qui ammettono tutti la
chiusura a ciclo della corona intera. La tabella usa
5 e 6 per le taglie dei settori. Si ricavano le righe
enumerando i contorni a meno di rotazione e riflessione
con $4z+4j-3s\le20<4z+8j$. Ogni corona
toglie 22 vertici.
[Chiusure precedenti](primal_mixed_face_discharge-v1.md#5-corone-con-ciclo-di-chiusura)

| Vicini | Porte | Nuove parole ai ranghi da zero in poi |
|:---:|---:|:---|
| 55555555656 | 13 | $14393,16010,20599,14895,533$ |
| 55555556556 | 13 | $14068,16407,20035,15511,409$ |
| 55555565556 | 13 | $14142,16400,19952,15263,673$ |
| 55555655556 | 13 | $14241,16683,20409,14758,339$ |
| 55555556566 | 14 | $30628,34965,45650,55309,31971,768$ |
| 55555565566 | 14 | $29873,36544,44845,55609,31485,935$ |
| 55555565656 | 14 | $30833,31948,43005,57732,34291,1482$ |
| 55555655566 | 14 | $30378,35634,45391,55057,32262,569$ |
| 55555655656 | 14 | $30635,33654,44268,58099,32198,437$ |
| 55556555566 | 14 | $30270,37262,45597,56538,29076,548$ |
| 55556555656 | 14 | $30889,33776,43908,58916,31367,435$ |
| 55556556556 | 14 | $30048,34999,43416,57552,32957,319$ |
| 55565556556 | 14 | $30452,33761,43406,57703,33505,464$ |
| 55555556666 | 15 | $63748,86580,97512,113803,135328,90341,10559$ |
| 55556565656 | 15 | $65760,56707,65526,102097,138266,131488,37868,159$ |
| 55565565656 | 15 | $65935,59471,70410,104782,142707,127183,27379,4$ |
| 55565655656 | 15 | $65972,60374,73099,107179,141908,123663,25670,6$ |
| 55655655656 | 15 | $64888,66072,73110,111001,146563,120227,16010$ |

Le somme per 13, 14 e 15 porte sono
$66430,199291,597871$. Per contarle, il numero
$T_k$ di parole di XOR zero con i colori nominati
soddisfa $T_0=1$ e $T_{k+1}=3^k-T_k$. A meno di
rinomina, si divide per sei dopo aver tolto le tre
parole monocromatiche quando $k$ è pari. In quel
caso si aggiunge una sola classe monocromatica.

Per $d=10$ e due o più vicini $H$, due $H$
consecutive danno due angoli di peso almeno
34 e uno di peso 40. Due $H$ non consecutive
danno quattro angoli di peso almeno 34. In
entrambi i casi si ha $\sigma'>240$. Se c'è
una sola $H$, sia $\ell$ il numero di
estremi esagonali della striscia di nove
facce piccole e contiamo in $s$ i tratti
singoli interni alla striscia. Il contributo
ricevuto è al più $4j+3s+2\ell$. Si ottiene

$$
\sigma'(F)\ge230+4z+4j-3s-7\ell .
$$

Una striscia interamente esagonale supera 240
anche con questo sconto. Altrimenti ogni estremo
esagonale appartiene a un tratto distinto, così
$s\le j-\ell$ e $j\ge\ell$. Ne segue
$4z-3\ell\le10$. Quindi $z\le4$ e, se
$z=4$, ci sono precisamente due tratti,
uno a ciascun estremo. I decagoni isolati
restano soggetti a $4z+4j-3s\le40$.

## 6. Tutta la carica positiva si può attribuire a facce grandi

Si possono assorbire anche $M'$ e $R'$ del §5
sfruttando le facce al capo dei raggi. Indichiamo
con $C$ un esagono $HPPEEE$ o $HEPPEE$. Serve un
trasferimento aggiuntivo solo quando la sua coppia
$PP$ termina su un pentagono o su un esagono con
$\lambda=12$. Sia $Y$ la faccia a quell'estremo.

Su un fianco esagonale della coppia, chiamiamo $P$
il membro della coppia ed $E$ il fianco. I cinque
vicini di $P$, in ordine, sono $C$, l'altro pentagono della
coppia, $Y$, la faccia $D$ al capo del raggio fra
$P$ ed $E$, ed $E$. Dato che $P$ tocca una grande
e le altre quattro facce sono piccole, $D$ è
grande. All'estremo del raggio ci sono $P,E,D$.
All'altro estremo del lato comune a $P$ ed $E$
ci sono $P,E,C$. Questa è l'incidenza che
permette il nuovo trasferimento. Sul contorno di
$D$ si incontrano nell'ordine $E,P,Y$ o nell'ordine
inverso.

Quando $Y$ è un pentagono si usa la regola seguente.

- Un $HPPEEE$ cede 6 alla sua grande nell'angolo
  $P,E,H$ sul proprio contorno, 2 nell'angolo
  $E,E,H$ e 6 alla grande $D$ appena individuata
  sull'unico fianco esagonale della coppia.
  Sono 14 unità. L'importo del suo angolo $PP$
  è al più $12+2$, per l'unico fianco esagonale.
- Un $HEPPEE$ cede 2 in ciascuno dei due angoli
  $E,E,H$ sul proprio contorno e 6 a ciascuna
  delle due grandi $D$ forzate sui due fianchi
  esagonali. Sono 16 unità, a fronte di un
  importo al più $12+4$.

Quando $Y$ è un esagono con $\lambda=12$ ci
sono tre tipi di lato ancora da compensare.

- Fra due $HPPEEE$ ciascun pentagono versa 4
  a ciascun esagono, da una riserva di almeno 8.
  Rimangono quattro unità per esagono. Ciascuno
  ne cede 6 nel proprio angolo $P,E,H$.
- Fra $HPPEEE$ e $HPPHPP$ le riserve dei due
  pentagoni sono 10 e 8, perché su un pentagono
  entrambi i fianchi sono $H$ e sull'altro i
  fianchi sono $E,H$. Ciascuno versa 6 a
  $HPPHPP$ e dà il resto a $HPPEEE$. Restano al
  più sei unità, che $HPPEEE$ cede nel proprio
  angolo $P,E,H$.
- Fra $HEPPEE$ e $HPPHPP$ ciascun pentagono
  versa 6 a $HPPHPP$ e 2 a $HEPPEE$. Restano
  otto unità. $HEPPEE$ ne cede 4 a ciascuna
  delle due facce $D$.

La carica dell'esagono diventa non positiva.
Controlliamo gli importi ricevuti da ogni grande.

In un angolo $P,E,H$ il contributo da un
esagono esterno all'angolo è unico. Deve
provenire dalla terza faccia all'altro estremo
del lato $P$–$E$, che deve essere esagonale.
Per contro, quando l'esagono $E$ incidente
all'angolo versa in quello stesso angolo,
la terza faccia all'altro estremo del lato
$P$–$E$ è un pentagono o una grande. Si legge
dai profili. In $HHPPEE$, $HPPHPE$, $HPPHPP$
e $HPPEEE$ il lato verso $P$ termina sull'altro
pentagono della coppia. In $HPHPPE$ termina
sull'altro pentagono della coppia o su una
grande, nel caso del pentagono fra due grandi.
Perciò i due contributi sono mutuamente esclusivi
e il peso aggiornato resta almeno $26-6=20$.
In un angolo $E,E,H$ ciascuno dei due esagoni
versa al più 2, quindi il peso resta almeno 20.
In un angolo $E,H,H$ il peso resta almeno 34.
Gli altri angoli conservano i pesi iniziali.

Sia $\sigma''(F)$ la somma dei pesi dopo tutti
questi trasferimenti. Anche dopo i versamenti
da $7/2$ si tratta di un intero, perché ogni
grande li riceve a due a due, alle estremità
del suo lato verso un $HPPHPP$. Ora tutti i
pentagoni e gli esagoni hanno carica non positiva.
Si ha dunque

$$
480\le\sum_H(240-\sigma''(H)).
$$

Almeno una delle grandi ha carica strettamente
positiva. Deve avere da sette a undici lati,
perché $\sigma''(F)\ge20|F|$. Per una scelta
in lotti contiamo anche le grandi di carica zero.
Sia $A''$ il numero di grandi con $\sigma''\le240$.
Ogni peso è almeno 20 e una grande ha almeno
sette lati. Ognuna delle $A''$ facce contribuisce
al più 100, mentre ogni altra grande contribuisce
al più $-1$. Segue

$$
101 A''\ge r+480,
\qquad
7\le |F|\le12\quad\text{per }F\text{ contato in }A'' .
$$

Il punteggio $\sigma''$ si legge dalla rotazione
in tempo lineare. La si può usare come criterio
deterministico di selezione prima di assegnare i
colori. Dopo le mosse preliminari, i candidati
sono in numero lineare e hanno taglia limitata.
I vincoli più stretti del §5 si riferiscono a
$\sigma'$. Per completare la copertura con
$\sigma''$ occorrono riduzioni o tagli per i
nuovi contorni positivi. Per la scelta in lotti
interessano anche i contorni di taglia dodici
descritti qui sotto.

### Due $HEPPEE$ rivolti verso lo stesso esagono

Lungo una grande, un $HEPPEE$ ha due esagoni
adiacenti. Su uno di quei lati l'estremo
opposto alla grande tocca un pentagono.
Supponiamo che due $HEPPEE$ usino entrambi
quel lato verso uno stesso esagono $C$.
Il profilo di $C$ è $HEPXPE$. Infatti i due
pentagoni agli altri estremi sono i settori
2 e 4 di $C$. Inoltre $R_2,R_5$ sono
pentagoni, perché ciascuno è l'altro membro
della coppia $PP$ del rispettivo $HEPPEE$.
Con $X=P$ si hanno tre pentagoni consecutivi.
Con $X=E,H$ si usano le chiusure qui sotto.

| Profilo | Settori conservati a partire da 0 | Pentagoni aggiunti | Porte | Nuove parole ai ranghi da zero in poi |
|:---:|:---:|:---:|---:|:---|
| $HEPEPE$ | 005656 | $R_5$ | 9 | $251,101,120,146,144,54,4$ |
| $HEPHPE$ | 065056 | $R_2,R_5$ | 10 | $630,307,210,123,100,79,166,223,237,247,139$ |

La geometria è quella del §1. I due dischi
tolgono dieci e dodici vertici rispettivamente.
In particolare in un nucleo residuo ogni
esagono riceve al più una di queste incidenze
da $HEPPEE$ lungo una stessa grande.

Questo esclude un endecagono tutto circondato
da esagoni fra i candidati di $\sigma''$.
Ad ogni $HEPPEE$ che versa 2 ai due angoli
$E,E,H$ associamo il vicino al capo del
lato appena descritto. Quel vicino non può
essere un $HEPPEE$, per la corona $HPEEP$
del §4. L'associazione è iniettiva per
le due chiusure qui sopra. Vi sono quindi
al più cinque esagoni versanti. Nessun
$HPPEEE$ può incidere al contorno tutto $E$
dalla sua parte $H$, che è fiancheggiata da
$P,E$. Anche il versamento di $HHEPPE$
richiede un secondo vicino grande lungo
il contorno. Restano almeno sei esagoni
che lasciano due unità non sottratte a
ciascuno dei loro due angoli $E,E,H$.
Ne segue $\sigma''\ge20\cdot11+4\cdot6=244$.

### Dodici lati e carica zero

Per una faccia di dodici lati con $\sigma''\le240$,
tutti gli angoli hanno peso aggiornato 20.
Un vicino $H$ rende ciò impossibile. Su un
angolo $E,E,H$ di una grande isolata non ci sono
versamenti da $HHEPPE$, che richiedono un
secondo contatto con una grande. Ciascuno dei due
esagoni deve quindi versare 2 come $HPPEEE$ o
$HEPPEE$ con $Y=P$.

In un tratto di esagoni di lunghezza almeno
due, gli esagoni agli estremi sono perciò
$HPPEEE$ e quelli interni $HEPPEE$. Il lato di
un $HEPPEE$ verso $H$ è fiancheggiato da due
esagoni. Uno dei due condivide col $HEPPEE$
un lato con un estremo su $H$ e uno su un
pentagono. Quell'esagono non può essere un
$HPPEEE$ lungo $H$, perché il suo unico lato
verso un esagono lungo $H$ ha come altro estremo
un esagono. Se è un $HEPPEE$, si ottiene
la corona a otto porte del §4. In un nucleo
privo di quella mossa, nessun tratto può
quindi avere un esagono interno. La stessa
osservazione esclude il contorno tutto $E$.
Ogni tratto esagonale ha al più due facce.

Un esagono singolo del contorno ha due angoli
$P,E,H$. Perché ciascuno scenda da 26 a 20,
la grande deve ricevere il contributo
attraverso il lato $P$–$E$ da un esagono
esterno all'angolo. Infatti le mosse che
versano 6 direttamente richiedono un altro
fianco $E$ o $H$ sul lato dell'esagono verso
la grande. L'unico versamento esterno da 6
proviene da un esagono con $Y=P$.
L'ordine $E,P,Y$ attorno alla grande impone
allora due pentagoni da ogni lato
dell'esagono singolo.

Restano trenta profili di taglia dodici, a
meno di rotazione e riflessione, ammessi da
queste condizioni. Con
$0,1,2,3,4,5,6,8$ esagoni il numero dei profili
è, nell'ordine, $1,1,5,6,9,4,3,1$.
Per ripetere il conteggio si prendono le
parole cicliche su $\{P,E\}$, si escludono
tre $E$ consecutive e si richiedono almeno
due $P$ su entrambi i lati di ogni tratta
$E$ singola.

### Due $HPPEEE$ accoppiati lungo la grande

I tratti da due esagoni del candidato da dodici lati
danno una riduzione locale. Siano $A,B$ i due
$HPPEEE$. Condividono un lato con $H$ a un estremo
ed entrambe le coppie $PP$ terminano su un terzo
pentagono. All'estremo del lato $AB$ opposto a
$H$ c'è un esagono $X$. I due esagoni hanno
solo $H,X$ in comune come vicini, per il taglio
di tre archi attraverso $A,B$ e un eventuale
terzo vicino.

Il bordo di $A\cup B$ ha dieci archi. Numeriamo i
due esagoni $(0,1,2,3,4,5)$ e $(2,1,6,7,8,9)$.
I settori esterni si attaccano lungo questi
tratti, in ordine.

| Tratto | Faccia |
|:---|:---|
| $0,1,6$ | $H$ |
| $6,7$ e $7,8$ | Due $P$ |
| $8,9$ | $E$ |
| $9,2,3$ | $X$ |
| $3,4$ | $E$ |
| $4,5$ e $5,0$ | Due $P$ |

Conserviamo tutti i settori piccoli e chiamiamo
$U,V$ i pentagoni aggiunti al capo dei raggi da
5 e 7. La corona dei due esagoni è un disco.
Come nella geometria della doppia corona, due
settori non consecutivi di uno stesso centro
danno un taglio di tre se si toccano. Due
settori esclusivi di centri diversi darebbero un
taglio di quattro passando per il lato $AB$ e
per i due lati fra i centri e i settori. Quei
tre lati sono disgiunti, perciò ciascuna sponda
avrebbe almeno tre vertici.
[Geometria della doppia corona](primal_double_hexagon-v1.md#1-geometria-della-doppia-corona)

Per il §1, $U$ incontra solo i propri pentagoni
fra i settori di $A$. Se incontra un settore
esclusivo di $B$, usiamo la curva attraverso
$A$, il pentagono sul lato $45$, $U$, il settore
esclusivo, $B$ e di nuovo $A$. I lati $45$ e
$AB=12$ sono opposti su $A$. Ciascuna sponda
contiene un cammino di due lati di $A$ e un
estremo di un arco attraversato fuori da $A$.
Come al §1, la curva dà un taglio ciclico non
banale di cinque. Lo stesso vale per $V$
dall'altra parte.

Resta l'eventuale contatto fra $U,V$. Può
avvenire solo sul lato mediano dei tre lati
esterni di ciascun pentagono. Un contatto presso
un estremo del tratto d'incollaggio
implicherebbe anche un contatto con un settore
esclusivo dell'altro centro. Se si uniscono i
due lati mediani, il disco si chiude attorno a
una regione dal lato di $H$. Il suo bordo segue
$0,1,6$, i due archi successivi della corona
verso $V$, il vertice del contatto verso $H$
e i tre archi di ritorno verso $0$. Ha due
sole porte, agli estremi esterni dei raggi da
0 e 6. Se la regione ha altri vertici,
si ottiene un taglio di al più due archi.
Altrimenti le porte sono unite da un segmento,
che chiude $H$ con i quattro archi del
cammino attraverso $0,1,6$. Ne risulta un
pentagono, in contrasto con la taglia di $H$.

Quindi il disco ha 33 vertici e 11 porte. Il
ciclo di chiusura toglie 22 vertici. I ranghi
sono $2170,2191,1612,1021,371,16$ e coprono
tutte le 7.381 parole di parità. Si ottiene
la figura per l'enumerazione costruendo i
settori piccoli della tabella, poi incollando
$U,V$ lungo i rispettivi tratti di due lati.

### Corone pari con tratti pentagonali pari

Un centro pari con tutti i vicini pentagonali
o esagonali ammette una chiusura diretta se ogni
tratto di pentagoni ha lunghezza pari. Si
conserva la corona intera. La geometria del
disco segue dalle intersezioni del §1, che
valgono anche per il centro più lungo.
Un pentagono della
corona ha una porta e un esagono ne ha due.
Si appaiano le due porte di ogni esagono
e si appaiano i pentagoni a due a due dentro
ciascun tratto. Con tutti i settori pentagonali
si parte da un lato fissato. Le coppie occupano
porte consecutive. Si toglie la corona e si
mette un raccordo per coppia.

Per l'ammissibilità cominciamo con le porte
lasciate come vertici di grado due. Il grafo
dei raccordi e dell'esterno si può disegnare
interamente nel disco complementare, con i
raccordi lungo il bordo. Le componenti di
questo grafo, oppure le due componenti dopo
la rimozione di un suo ponte, inducono una
partizione non incrociata delle porte.
Ogni componente interessata ha almeno una
porta, altrimenti sarebbe già una componente
separata o una sponda di un ponte della mappa
originale. Se il grafo è sconnesso, una delle
componenti ha tutte le porte in un intervallo
del bordo. Infatti, dato un blocco della
partizione, l'intervallo interno fra due
sue porte consecutive contiene solo
blocchi interi. Scendendo in questi intervalli
si arriva a un blocco contiguo. Nel caso di
un ponte ci sono due blocchi e sono entrambi
contigui, perché quattro porte alternate
imporrebbero cammini incidenti.

Chiamiamo $I$ tale intervallo. Nella mappa
originale prendiamo la componente esterna
considerata, il tratto di bordo compreso
fra la prima e l'ultima porta di $I$,
e i vertici centrali dei raggi di quel
tratto. I raggi appartengono tutti alla
sponda così costruita. I vertici centrali
inclusi sono consecutivi per costruzione.
Il taglio ha al più due archi sul bordo e
due sul centro, oltre all'eventuale ponte
se è un arco esterno della mappa originale.

Se il grafo dei raccordi è sconnesso, ogni
componente contiene coppie complete. Una
sponda con due sole porte sarebbe o una
componente di vertici esterni con due archi
verso la corona o un segmento fra le due
porte. La prima possibilità dà un taglio
da due e la seconda un ciclo di al più tre
archi, dato che due porte appaiate distano
al più due archi sul bordo. Quindi ci sono
almeno quattro porte da ciascuna parte del
taglio costruito. Le due sponde sono cicliche
e il taglio ha al più quattro archi.

Se il ponte è un raccordo, divide la sua
coppia e lascia tutte le altre intere. La
sponda da una sola porta darebbe un ponte
della mappa originale. Ogni sponda ha quindi
almeno tre porte. Anche qui è un taglio
ciclico di al più quattro archi.

Se il ponte è un arco esterno, le coppie
sono intere. Una parte con due porte contiene
almeno un vertice esterno. Senza vertici
esterni non potrebbe avere un solo arco
esterno uscente, perché le due porte hanno
un attacco esterno ciascuna. I suoi vertici
esterni hanno al più tre archi uscenti e
dall'altra parte c'è il ciclo centrale.
Devono quindi consistere di un singolo
vertice che attacca entrambe le porte.
Questo darebbe un ciclo di al più quattro
archi. Ogni sponda ha dunque almeno quattro
porte. Poiché ogni settore ha al più due
porte, su ciascuna sponda ci sono anche
almeno un estremo di raggio e il relativo
vertice centrale. Il taglio da cinque così
costruito ha due sponde di almeno sei
vertici, quindi è ciclico non banale.

Rimane un grafo connesso e senza ponti.
Ha vertici cubici esterni alla corona.
Altrimenti le porte sarebbero accoppiate
fra loro da segmenti esterni disgiunti,
uno dei quali unirebbe due porte
consecutive e darebbe un ciclo di al più
tre archi. Si sopprimono i vertici di grado
due sulle porte. Un cappio sulla mappa
cubica connessa lascerebbe un solo arco
uscente dal suo vertice, un ponte.
Il ridotto è quindi ammissibile.

Per il reinserimento ciascuna coppia di
gambe ha un colore $x$ uguale. Si legge
dall'arco del ridotto, copiando lo stesso
colore su tutti i segmenti soppressi. Sul lato
centrale del suo settore occorre scegliere
un colore $t$ diverso da $x$. Ogni settore
ha così una lista di due colori. Il ciclo
centrale pari si colora dalle liste. Se
sono uguali si alternano i due colori.
Altrimenti si parte da un colore presente
nella prima lista e assente nell'ultima.
Si procede escludendo il colore appena usato.

Nel settore esagonale si mettono sul tratto
di bordo $t,t\oplus x,t$. Per i due pentagoni
appaiati, con colori centrali $t,u$, si
scrivono $t,t\oplus x$ e $u\oplus x,u$.
Al raggio intermedio i due XOR con $x$
si cancellano. Tutti i raggi prendono
lo XOR dei due colori centrali incidenti.
Questa estensione usa solo il disco e
le gambe, senza scambi esterni.

### Chiusura dei profili di taglia dodici

Un tratto $EE$ dà il disco dei due $HPPEEE$.
Se ci sono solo esagoni singoli, al più
quattro sono ammessi dai due pentagoni
fra ciascuna coppia di esagoni. Con zero o
un esagono ci sono almeno nove pentagoni
consecutivi e si usa la chiusura
precedente. Con quattro esagoni si ha
esattamente $(PPE)^4$, quindi la
chiusura diretta appena dimostrata.
Toglie tutti i quaranta vertici della
corona e aggiunge otto raccordi.

Con due o tre esagoni singoli restano
sette profili. La chiusura a ciclo della
corona intera è certificata in tutti i
casi e toglie 24 vertici.

| Vicini | Porte | Nuove parole ai ranghi da zero in poi |
|:---:|---:|:---|
| 555555556556 | 14 | $35209,45394,58328,53089,7271$ |
| 555555565556 | 14 | $35693,45359,59953,52605,5681$ |
| 555555655556 | 14 | $35376,46414,58320,53332,5849$ |
| 555556555556 | 14 | $35505,46287,59917,52652,4930$ |
| 555556556556 | 15 | $75498,95545,120620,170060,125636,10512$ |
| 555565556556 | 15 | $75956,96291,122637,172441,121822,8724$ |
| 555655565556 | 15 | $77113,93914,122947,178754,118839,6304$ |

Quindi anche la scelta in lotti può limitarsi
ai candidati da sette a undici lati dopo avere
trattato quelli da dodici con queste mosse.

## 7. Tagli minimi dispari distanti

Un lotto di tagli ciclici minimi di taglia dispari
$k$, con supporti a distanza maggiore di $k$
in $G$, è automaticamente lamellare. Per supporto
si intendono gli estremi degli archi del taglio.
Questo vale in particolare per i testimoni non
banali da cinque dei §§1–3 quando i tagli ciclici
più corti sono già stati esclusi.

Supponiamo che $\delta(S)$ e $\delta(T)$ abbiano
tutte e quattro le intersezioni delle loro sponde
non vuote. Nessun arco collega intersezioni opposte
perché apparterrebbe a entrambi i tagli. Ogni
componente di una delle quattro intersezioni tocca
entrambe quelle adiacenti. Infatti ognuna delle due
sponde che la contengono è connessa e include per
intero una delle intersezioni adiacenti.

Se un'intersezione avesse meno di $k$ archi uscenti,
una sua componente avrebbe anch'essa meno di $k$.
La componente tocca entrambi i supporti. Un albero
con così pochi archi uscenti avrebbe meno di $k-2$
vertici, incompatibile con la distanza dei due
supporti. La componente contiene dunque un ciclo
e il suo esterno contiene una delle sponde
cicliche intere. Avremmo un taglio ciclico più
corto. Ciascuna intersezione ha quindi almeno $k$
archi uscenti. La somma dei quattro numeri è $4k$,
perché ogni arco dei due tagli viene contato due
volte. Tutti e quattro i numeri valgono $k$.

Chiamiamo $a,b,c,d$ le molteplicità fra intersezioni
consecutive nell'ordine ciclico $00,01,11,10$.
Le somme delle coppie consecutive sono $k$, perciò
$a=c$ e $b=d$. I due tagli hanno allora taglia
$2a$ e $2b$, impossibile per $k$ dispari.
Orientando le sponde lontano da una stessa radice
si ottiene la famiglia lamellare. Il lemma sugli
atomi connessi sceglie in tempo lineare un sottolotto
di frazione costante. Anche il raccordo dei tagli
scelti costa tempo lineare, date le colorazioni
delle basi chiuse.
[Scelta del sottolotto](primal_laminar_odd_cuts-v1.md) ·
[Raccordo](primal_laminar_cut_assembly-v1.md)

## 8. Verifica sulle mappe oracolo

Nelle 151 mappe del file colorato compaiono 3.460
profili $HPPHPP$. In 487 casi, distribuiti su 147
mappe, entrambi i capi $R_2,R_5$ sono pentagoni.
Sulla prima mappa, attorno alla faccia di indice
750, il ridotto a due alberi ha 16.048 dei 16.064
vertici originali. È stato ridotto fino a $\Theta$
e ricostruito a partire dai tre colori di $\Theta$. Il bordo
ha dato la parola $12122121$, direttamente
estendibile. Una seconda esecuzione sullo stesso
disco, chiuso con il ciclo, ha tolto 12 vertici
e ha richiesto due discese di rango in risalita.
In entrambe le esecuzioni sono state verificate tutte
le incidenze della mappa originale dopo il reinserimento.
Sulla stessa mappa è stata verificata anche la chiusura
diretta della corona dell'ottagono di indice 833.
Il ridotto di 16.034 vertici è stato colorato da $\Theta$
e la risalita ha reinserito tutti i 30 vertici del disco
con la regola per i tratti pentagonali pari.
[File oracolo](../../ct/maps_3000_maps_of_8000_faces.colored.planar)
