# Coppie di ottagoni lungo il lato della grande isolata

Il profilo $055055555560$ può essere evitato nella scelta della prossima
mossa. Il suo ottagono di carica positiva cede la carica alla propria grande
isolata. Il nuovo criterio lascia fra gli ottagoni con tre grandi soltanto
coppie che si incontrano lungo i rispettivi lati isolati. Sono riducibili
tutte le 40 forme con al massimo un esagono fra i settori piccoli delle due
facce, e 93 forme su 120 con due esagoni.

Per mantenere il limite sulle taglie anche dopo questo trasferimento, si
certificano prima gli ottagoni con tre grandi consecutive di carica sette o
otto. Lavoriamo nel primale di una mappa cubica sferica priva di ponti, dopo
le riduzioni per le facce di taglia minore di cinque, i diamanti, i tagli
ciclici fino a quattro archi e quelli non banali da cinque. Indichiamo con
$P,E,H$ le facce di taglia cinque, sei e almeno sette. La carica di
partenza di una grande $F$ è $240-\sigma''(F)$.
[Scarica di partenza](primal_octagon_charge_transfer-v1.md) ·
[Geometria e ranghi dei dischi](primal_hexagon_residual_profiles-v1.md)

## 1. Riduzioni per gli ottagoni di carica sette e otto

Con tre grandi consecutive, la base di $\sigma''$ è
$2\cdot40+2\cdot34+4\cdot20=228$. Scriviamo in ordine i cinque settori piccoli
dopo i tre grandi. Un centro di carica almeno sette ha un extra al più cinque
sulla base. Gli extra fino a tre sono già trattati. Restano quattro e cinque.
[Riduzioni fino all'extra tre](primal_octagon_charge_transfer-v1.md#3-gli-ultimi-versanti-di-carica-nove)

Numeriamo i vertici del centro da 0 a 7. Il settore $i$ tocca il lato
$i(i+1)$, con indici modulo otto. Il raggio da $i$ separa i settori
$i-1,i$ e $R_i$ è la terza faccia al suo capo esterno.

Servono tre osservazioni sui versamenti di $\sigma''$.

- Un $HPPEEE$ con un pentagono all'estremo esterno della sua coppia $PP$ si
  indichi con $A$. Se il pentagono che lo affianca lungo la grande è seguito
  da un altro pentagono, compare un diamante. Infatti quel pentagono ha come
  vicini consecutivi il secondo pentagono della striscia, il pentagono
  all'estremo esterno e l'altro membro della coppia $PP$ di $A$.
- Un esagono $HHEPPE$ che versa nell'angolo $EH$ all'estremo della striscia si
  indichi con $L$. Il lato di $L$ verso l'altro esagono della striscia termina
  su un pentagono. L'altro esagono, se ha fianchi $P,E$ lungo il centro, non
  può avere profilo $HPPEEE$. Quel profilo richiede un esagono all'altro
  estremo del lato comune. Se invece l'altro esagono ha fianchi $E,E$ lungo il
  centro, non può avere profilo $HEPPEE$. Il lato verso $L$ sarebbe quello che
  termina su un pentagono, e si otterrebbe la corona $HPEEP$ del pentagono
  comune.
- In un esagono isolato fra due pentagoni non può esserci un versamento
  diretto da 6 a un angolo $PE$ del centro. Quello esterno da 6 richiede un
  altro pentagono dopo il pentagono incidente. Se l'altro fianco è una grande,
  anche quello da 4 è escluso. Il peso di quell'angolo è allora almeno
  $22{,}5$. Lo stesso limite vale se l'altro fianco è un esagono che non può
  essere $HPPHPP$.
[Trasferimenti sugli angoli](primal_hexagon_residual_profiles-v1.md#6-tutta-la-carica-positiva-si-può-attribuire-a-facce-grandi) ·
[Corona $HPEEP$](primal_eleven_face_candidates-v1.md#1-due-esagoni-che-versano-allo-stesso-angolo)

### Due estremi pentagonali

I due estremi pentagonali costano due unità. Con un esagono solo, $PPEPP$ è
già certificato. In $PPPEP$ e nel riflesso l'esagono ha a un fianco il
pentagono estremo della striscia. In quell'angolo $PE$ sono esclusi i
versamenti esterni da 6 e da 4 e quello diretto da 6. Se l'esagono versa $7/2$
come $HPPHPP$, versa lo stesso importo anche all'altro angolo $PE$, per un
extra totale di cinque sulle due coppie. Altrimenti, il primo angolo costa
almeno quattro unità oltre la base. In entrambi i casi si superano le cinque
unità del margine. In $PEPEP$ si perdono almeno $2{,}5$ unità per ciascun
esagono verso un pentagono estremo. Tre esagoni consecutivi in $PEEEP$ danno
due angoli $EE$ di peso almeno 22.

Restano $PEEPP$ e la sua riflessione. Per avere extra al più cinque, uno dei
due esagoni deve versare 2 al loro angolo $EE$. L'esagono verso i due
pentagoni non può essere un $A$, per la prima osservazione. L'altro è quindi
un $A$. Con il centro orientato come $00056655$, questo impone $R_4=P$ per
l'altro membro della sua coppia e $R_3=P$ per il suo estremo.

### Un estremo pentagonale e uno esagonale

Orientiamo la striscia dal pentagono all'esagono. Il pentagono consuma una
unità. Un tratto estremo di esagoni di lunghezza uno costa due unità al suo
$EH$. Se è di lunghezza due costa almeno due unità, e almeno quattro se manca
$L$. Se è di lunghezza tre costa almeno quattro unità, perché con $L$ il
successivo esagono non può versare come $HEPPEE$. Un tratto lungo quattro
costa almeno sei unità per lo stesso motivo e per gli ulteriori angoli $EE$
interni.

| Striscia | Vincolo per un extra al più cinque |
|:---:|:---|
| $PPPPE$ | I due dischi della nota precedente trattano il peso 20 nell'angolo $PE$. |
| $PPPEE$ | Se c'è $L$, si usa $R_7=P$. Altrimenti anche l'altro esagono è fuori da $A$ per i tre pentagoni che lo precedono, quindi l'angolo $EE$ costa quattro unità. |
| $PPEPE$ | L'esagono interno perde almeno $2{,}5$ unità verso l'ultimo pentagono. L'esagono estremo non può essere $HPPHPP$, perché ha fianchi $P,H$. Si aggiungono le tre unità dei due estremi. |
| $PPEEE$ | Se c'è $L$, accanto a esso manca il versamento di $HEPPEE$ e all'altro capo del tratto manca quello di $A$ per la coppia $PP$. Se manca $L$, si superano già le cinque unità. |
| $PEPPE$ | L'esagono interno perde almeno $2{,}5$ unità verso il pentagono estremo, oltre alle tre unità dei due estremi. |
| $PEPEE$ | Lo stesso esagono interno perde almeno $2{,}5$ unità, oltre alle due del tratto esagonale finale e all'unità dell'estremo pentagonale. |
| $PEEPE$ | Devono pesare 20 tutti gli angoli $PE$. Il caso è trattato qui sotto. |
| $PEEEE$ | Il tratto da quattro esagoni supera il margine. |

Nella prima riga, quando mancano le due chiusure precedenti, l'angolo $PE$
pesa 26. L'esagono ha due grandi consecutive e un fianco pentagonale lungo il
centro. Il suo solo versamento diretto possibile in quell'angolo sarebbe
quello da 6 di $HHPPEE$, che imporrebbe $R_7=P$. Un versamento esterno da 6
imporrebbe $R_6=P,R_7=E$. Quello esterno da 4 richiederebbe un esagono oltre
il pentagono lungo il centro, mentre c'è un pentagono. La somma è quindi
esattamente 237.

Per $PEEPE$ l'esagono all'estremo deve versare come $HHPPEE$. Infatti il suo
angolo con la grande è isolato e il solo modo di portare a 20 il suo angolo
$PE$ è il versamento diretto. Il pentagono fra gli ultimi due esagoni è
singolo, quindi il versamento esterno non può essere da 6. Si ha $R_7=P$.
L'esagono dall'altro lato dell'ultimo pentagono deve versare direttamente come
$HPPEEE$, quindi $R_6=P$ e il suo estremo è $R_7=P$. È pertanto un $A$. Il
primo esagono della striscia deve versare 6 nell'angolo $PE$ verso il
pentagono iniziale. Il versamento esterno da 6 richiederebbe un pentagono
oltre quello iniziale. Occorre il versamento diretto da $HPPEEE$. Il suo altro
pentagono è $R_4=P$, ma l'estremo $R_3$ deve essere un esagono, perché due $A$
consecutivi hanno già una riduzione.

### Due estremi esagonali

Un tratto estremo da tre esagoni costa almeno quattro unità e l'altro estremo
ne costa almeno due. Con tutti esagoni, i due angoli $EE$ interni costano
almeno due ciascuno. Se manca un $L$ a un estremo, si perdono altre due unità
sul relativo $EH$. Altrimenti si perdono almeno altre due unità in ciascun
$EE$ verso un $L$, perché l'esagono interno non può versare come $HEPPEE$. In
$EPEPE$ l'esagono interno perde almeno $2{,}5$ unità a un angolo $PE$. L'altro
esagono oltre quel pentagono ha fianchi $P,H$ e quindi non può versare come
$HPPHPP$. In $EEPEE$ entrambi i tratti estremi dovrebbero avere $L$, ma i due
esagoni interni allora non sono $HPPEEE$ e non ricevono 6 nei loro angoli $PE$
attorno al pentagono singolo.

Restano $EPPPE$ e $EEPPE$ a meno di riflessione. In $EPPPE$ entrambi i $PE$
devono pesare 20. Se entrambi ricevessero da fuori, si avrebbe $R_5=R_6=P$,
dando tre pentagoni consecutivi attorno al pentagono mediano. Se entrambi
ricevono direttamente, $R_4=R_7=P$. Se riceve direttamente solo il lato
sinistro, $R_4=P$ e $R_6=P,R_7=E$ dall'altro lato. Il caso con il versamento
diretto sul lato destro è il riflesso.

In $EEPPE$, il tratto da due esagoni deve avere $L$ all'estremo, altrimenti
costa almeno quattro unità e l'altro estremo ne costa altre due. Segue
$R_4=P$. L'esagono accanto a $L$ riceve 6 dall'esterno al suo angolo $PE$,
quindi $R_5=E$ e $R_6=P$. Se l'altro esagono ricevesse 6 direttamente, $R_7=P$
e l'ultimo pentagono avrebbe tre pentagoni consecutivi. Quindi anche il suo
versamento è esterno, con $R_7=E$.

### I cinque dischi

Si conserva tutto il profilo piccolo e si incollano le facce indicate al capo
dei raggi. Due $R_i$ consecutive si incontrano sul lato che esce dal punto
mediano del settore comune se quel settore è pentagonale. Se è esagonale, un
contatto darebbe un taglio di tre, perché i loro due lati con quel settore
sono disgiunti.

Due $R_i$ non consecutive che si toccano danno un taglio di cinque passando
per il centro, un settore di ciascuna e le due facce. Si scelgono sui due lati
del centro due intervalli con almeno tre vertici ciascuno. Si può farlo usando
gli estremi lontani delle due coppie di settori, sull'ottagono. Ogni sponda
contiene almeno tre vertici centrali e almeno un vertice esterno, quindi
almeno cinque per parità. Un pentagono facciale condividerebbe due lati con
l'ottagono. Il taglio è quindi non banale.

Si ottiene il disco previsto oppure il taglio. La tabella usa la chiusura a
ciclo. I ranghi coprono tutte le 7.381 parole su undici porte o le 22.144 su
dodici.

| Profilo | Facce aggiunte | Porte | Vertici tolti | Nuove parole ai ranghi da zero in poi |
|:---:|:---|---:|---:|:---|
| 00056655 | $R_3=P,\ R_4=P$ | 11 | 14 | $1426,806,707,640,781,887,995,746,270,116,7$ |
| 00065556 | $R_4=P,\ R_7=P$ | 11 | 14 | $1579,941,1149,1010,1217,962,365,133,25$ |
| 00065556 | $R_4=P,\ R_6=P,\ R_7=E$ | 11 | 16 | $1721,1326,1348,1341,1128,430,87$ |
| 00066556 | $R_4=P,\ R_5=E,\ R_6=P,\ R_7=E$ | 12 | 18 | $4320,4391,4251,4859,3552,736,35$ |
| 00056656 | $R_3=E,\ R_4=P,\ R_6=P,\ R_7=P$ | 12 | 18 | $4224,2924,3682,3313,3050,2585,1759,607$ |

Per enumerare le parole dirette, si passa dal centro ai settori, poi si
aggiungono le facce in ordine di indice, col lato forzato in comune quando due
aggiunte sono consecutive. Si numerano le porte lungo il bordo e si provano i
tre colori su ogni arco interno, accettando soltanto colori distinti a ogni
vertice. Il colore di una porta è il terzo colore rispetto ai suoi due archi
interni. Si normalizzano le parole per prima occorrenza dei colori. Al rango
successivo entrano le parole per cui esiste una coppia di colori tale che, per
ogni accoppiamento non incrociato delle sue porte, lo scambio su un
sottoinsieme delle coppie raggiunga una parola di rango già assegnato. Per
enumerare gli accoppiamenti si associa la prima porta a ciascuna porta
che lascia due intervalli di lunghezza pari. Si ripete sui due intervalli
fino alla parola vuota. In assenza di queste mosse e delle precedenti, un
ottagono con tre grandi consecutive ha carica al più sei.

Durante il reinserimento si sceglie in ordine fissato la prima coppia di
colori certificata. I cammini bicolori esterni si accoppiano senza
incroci nel complemento del disco. Si sceglie il primo sottoinsieme che
fa diminuire il rango, numerando i cammini per la loro prima porta.
Al rango zero si prende la prima estensione diretta nell'ordine dei
colori e degli archi fissato per la ricorsione.

## 2. Due ottagoni reciprocamente isolati

Consideriamo gli ottagoni con tre vicini grandi in due tratti. Ciascuno ha una
sola grande isolata dagli altri due lungo il proprio bordo. Il lato verso di
essa ha una faccia piccola a ciascun estremo. La vicinanza è quindi isolata
anche per l'altra grande. Se entrambe le facce sono ottagoni di questa classe,
ciascuna è l'unica grande isolata dell'altra. Queste coppie sono disgiunte.

Se i piccoli sono tutti pentagoni, le due facce ai capi del lato comune sono
pentagoni distinti. Ognuno incontra il doppio centro in due lati consecutivi.
Per ciascun centro restano cinque settori esclusivi, con due grandi
consecutive e tre pentagoni.

Con i centri e i tratti numerati come nella nota precedente, il profilo ha
forma $(5,B,5,A)$. Ognuno dei gruppi $A,B$ contiene un blocco $00$ in una
delle quattro posizioni, e 5 altrove. Fra le 16 disposizioni orientate, lo
scambio dei centri ne fissa quattro e la riflessione sui due settori comuni ne
fissa quattro. La loro composizione non ne fissa alcuna. Restano sei forme per
il lemma di Burnside. Conserviamo i due centri e tutti gli otto settori
piccoli. La geometria della doppia corona dà il disco o un taglio corto. Ogni
riga chiude con un ciclo di dodici porte e toglie diciotto vertici.
[Numerazione della doppia corona](primal_octagon_charge_transfer-v1.md#8-una-coppia-di-ottagoni-legata-dal-versamento)

| Settori conservati | Nuove parole ai ranghi da zero in poi |
|:---:|:---|
| 500555500555 | $4599,4290,4081,4499,3175,1204,296$ |
| 500555550055 | $4543,3954,3612,4286,3833,1755,161$ |
| 500555555005 | $4487,3899,3559,4282,3700,1774,436,7$ |
| 500555555500 | $4536,4171,3968,4671,3660,1115,23$ |
| 550055550055 | $4457,3574,2798,3720,4445,2787,357,6$ |
| 550055555005 | $4486,3358,2976,3998,4361,2342,475,112,36$ |

Con un solo esagono fra gli otto settori piccoli, ci sono $16\cdot8$
disposizioni orientate. Solo la riflessione che fissa i due settori comuni può
fissare l'esagono. Fissa otto disposizioni, quindi le forme sono 34. La stessa
corona a ciclo certifica 32 forme su tredici porte. Restano le righe
$500565555005$ e $550055565005$ per la chiusura a ciclo. Per entrambe basta
invece cancellare il lato $2,3$ nella numerazione della doppia corona e
sopprimere i suoi due estremi. Il lato appartiene al primo ottagono e al
pentagono comune del settimo settore.

Ogni altro arco del disco resta su un ciclo. Gli archi delle due facce che si
fondono stanno sul nuovo bordo comune, gli altri mantengono almeno un contorno
facciale. La soppressione dei due vertici di grado due conserva questi cicli e
le tredici porte. La chiusura è connessa, senza cappi per la girth almeno
cinque, e preserva i cammini alternativi fra le porte per gli archi esterni.
La mappa ridotta ha quindi due vertici in meno ed è priva di ponti.

Enumeriamo le parole ammesse dalla chiusura con la stessa ricorsione dei
colori sugli archi. Il loro rango si legge nel disco originale, prima di
cancellare il lato. Le parole che restano senza rango sul disco originale sono
tutte escluse dalla chiusura.

| Settori conservati | Parole senza rango sul disco | Parole ammesse dalla chiusura, ai ranghi da zero in poi |
|:---:|---:|:---|
| 500565555005 | 7290 | $3798,1685,714,845,604,262,83,9,2$ |
| 550055565005 | 8316 | $3712,1293,523,915,897,297,102,24,6$ |

Sono rispettivamente 8002 e 7769 parole ammesse. Dopo aver colorato la mappa
ridotta, si toglie l'interno della chiusura e si conserva la parola sulle
tredici porte. Per quella parola si applicano gli scambi del rango e si
reinserisce il disco originale a rango zero.

### Due settori esagonali

Si scelgono le due posizioni fra gli otto settori piccoli. Il semigiro e
la riflessione sui due settori comuni fissano ciascuno quattro disposizioni
dei blocchi di grandi. In ogni disposizione fissata dal semigiro si possono
marcare le due posizioni di una delle quattro coppie scambiate. Per la
riflessione si possono marcare i due settori comuni oppure una delle tre
coppie scambiate. La composizione dei due movimenti rimane senza punti
fissi. Il numero di forme è quindi

$$
\frac{16\binom{8}{2}+16+16}{4}=120.
$$

Si conserva tutto il disco e si calcolano i ranghi delle 199.291 parole
normalizzate sulle quattordici porte. Quando tutti sono assegnati, si
chiude con un ciclo, togliendo diciotto vertici. Questo accade in 42
forme. Per le altre si provano i lati comuni a due facce conservate,
uno alla volta. Si cancella il lato e si sopprimono i suoi estremi.
Le due facce si fondono lungo il loro unico lato comune. Come sopra,
gli archi interni restano su cicli e la chiusura conserva connessione
e porte. Si accetta il primo lato, nell'ordine fissato, per cui tutte
le parole della chiusura hanno un rango nel disco originale. Si
ottiene così un certificato che toglie due vertici per altre 51 forme.

| Profilo di esempio | Chiusura | Parole ammesse ai ranghi da zero in poi |
|:---:|:---|:---|
| 500556560055 | Ciclo | $21064,14380,13739,12697,15699,18364,21571,25380,22523,19179,11092,3557,46$ |
| 555005600565 | Soppressione del lato $0,1$ | $8198,3070,862,1220,1154,918,670,343,94,33,4$ |

Con queste due chiusure rimangono i seguenti 27 profili.

```text
500555500665  500555550066  500555556006
500555556600  500555560065  500555566005
500655550065  500655556005  500655655005
500665550055  500665555005  550055550066
550055556006  550055560065  550055566005
550055600655  550055650065  550055655006
550055656005  550055660055  550056550056
550065550065  550065555006  550065556005
550065560055  555006600555  555500600655
```

Il seguito chiude nove di queste 27 forme e trova chiusure condizionate
per le altre diciotto. [Chiusure ad albero e testimoni di taglio](primal_octagon_two_esagons_cut_caps-v1.md)

## 3. Inoltro lungo il lato isolato

Ripetiamo il primo trasferimento della nota precedente per gli ottagoni con
tre grandi consecutive. Poiché la loro carica è al più sei, la somma
trasferita da ciascuno è al più sette e ciascuna metà è al più quattro. Questa
versione si può calcolare in una scansione usando l'ordine degli angoli per
l'unità rimasta. Gli angoli $H,H,H$ pesano almeno 32.

Dopo il primo trasferimento un ottagono con tre grandi in due tratti ha carica
$q$ al più otto, poiché la carica di partenza è al più zero e ha un solo
angolo $H,H,H$. Se ha un esagono fra i piccoli, la carica di partenza è al più
$-1$. Se tutti sono pentagoni, ha carica di partenza zero.

Se il suo vicino isolato è fuori dalla classe, inoltra a quel vicino $q+1$
unità quando $q\ge0$. I versamenti si dividono fra i due estremi del lato, con
differenza al più uno. Se il vicino appartiene anch'esso alla classe, i due
sono una coppia come nel §2. Con due centri con soli vicini piccoli
pentagonali si applica una delle sei chiusure. Con un solo centro di quel
tipo, questo inoltra al suo compagno. Con due centri misti si tiene la coppia.

L'inoltro non richiede catene. La ricevente o è fuori dalla classe o è il
compagno misto della coppia. Nessun ottagono con tre grandi consecutive può
ricevere così. Il versante occuperebbe un lato isolato anche sul suo contorno.

Pertanto, dopo l'inoltro, un ottagono con tre grandi è candidato solo come
membro di una coppia reciprocamente isolata. I piccoli intorno all'ottagono
candidato comprendono almeno un esagono. Questo vale anche per la ricevente
pura del profilo $055055555560$, che viene assorbita dalla regola o da uno dei
dischi del §2. Dopo questi dischi, ogni coppia rimasta ha almeno due settori
esagonali.

## 4. Il limite sulle taglie si conserva

L'inoltro può ridurre un peso $P,H,H$ o $E,H,H$ di al più cinque unità. Un
angolo riceve al più un inoltro, perché ha una sola altra grande. I pesi
restano almeno 20.

Un lato isolato di una grande ricevente contribuisce almeno 21 unità oltre
alla base di 20 per ciascun angolo, cioè almeno 61 sui due angoli insieme.

- Con due fianchi $P$, i pesi ai capi sommano 70 e l'inoltro è al più nove.
- Con un fianco $E$, i pesi sommano almeno 69. La carica di partenza è
  negativa per chi inoltra, quindi l'inoltro è al più otto.
- Con due fianchi $E$, i pesi sommano almeno 68. Le due strisce piccole di chi
  inoltra cominciano entrambe con $E$ dal lato della grande isolata. Se hanno
  lunghezze $(1,4)$, la prima costa quattro unità e la seconda almeno due
  oltre alla base 236. Se hanno lunghezze $(2,3)$, ciascuna costa almeno tre
  unità con quell'estremo esagonale. Pertanto $\sigma''\ge242$ per chi
  inoltra, e l'inoltro è al più sette.

Sugli altri tratti di grandi, rimangono i limiti sulle incidenze del primo
trasferimento. Un tratto lungo $\ell$ costa almeno $20\ell+8$ sulla
base $20d$. Si sottraggono al più quattro unità per incidenza, con due
incidenze per $\ell=2,3$ e $2(\ell-3)$ per $\ell\ge4$.
[Limiti sulle incidenze del primo trasferimento](primal_octagon_charge_transfer-v1.md#5-quanto-può-ricevere-un-tratto-di-grandi)

| Lunghezza del tratto di grandi | Extra minimo sulla base $20d$ |
|---:|---:|
| 1 | 21 |
| 2 | 40 |
| 3 | 60 |
| $\ell\ge4$ | $12\ell+32$ |

Se tutte le facce vicine sono grandi, si ha almeno $32d$.

Quindi un endecagono rimane candidato solo se è isolato dalle altre grandi. Un
decagono con almeno due grandi potrebbe raggiungere la soglia 240 soltanto con
un tratto da due, e un enneagono con almeno tre soltanto con un tratto da tre.
In entrambi i casi gli estremi della striscia piccola impongono almeno due
unità aggiuntive. Nell'ottagono con almeno quattro grandi restano al limite
solo un tratto da quattro oppure due da due. Anche lì le strisce piccole fanno
superare 240.
[Limiti sugli estremi delle strisce](primal_octagon_charge_transfer-v1.md#2-un-margine-di-due-su-una-striscia-di-facce-piccole)

La nuova somma dei pesi lascia le taglie candidate fra sette e undici dopo le
mosse per i dodecagoni isolati. I trasferimenti conservano la somma delle
cariche, che è almeno 480 sulle grandi. Le cariche sono intere. Poiché ogni
peso rimane almeno 20, ciascuna delle $A$ facce non negative contribuisce
al più 100. Ciascuna delle altre $r-A$ grandi contribuisce al più $-1$.
Segue $101A\ge r+480$. I due trasferimenti usano scansioni lineari della
rotazione. Resta da certificare la copertura per i 27 profili residui a due
esagoni, per le coppie con almeno tre esagoni e per gli altri candidati
scoperti.

## 5. Aggiornamento deterministico della scelta dei dischi

Per una famiglia fissata di dischi certificati di taglia limitata, con
chiusure connesse e di taglia limitata, il riconoscimento può avere costo
cumulativo $O(n)$ lungo una sequenza di sole mosse di questo tipo. Le regole
di riconoscimento devono leggere una distanza limitata nella rotazione e
taglie di faccia troncate a una costante. Queste condizioni valgono per i
dischi e le scariche locali qui usate. Per il punteggio basta valutare le
facce fino alla taglia dodici, leggendo le incidenze con le facce più grandi
ai lati dei settori interessati.

Il bordo di un disco di sostituzione è diviso dalle porte in intervalli. Due
intervalli distinti non possono appartenere alla stessa componente del
complemento all'interno del disco. Si scelgono due porte che li separano lungo
il bordo. Un cammino semplice nella chiusura connessa fra quelle porte
attraversa il disco e separa i due intervalli. Lo stesso vale prima della
sostituzione, perché anche il disco originale contiene un grafo connesso. Le
facce che arrivano da fuori conservano quindi i loro identificativi. Per
ciascuna si aggiornano soltanto i tratti interni al disco nella lista
circolare del contorno, e si aggiorna la taglia memorizzata. I tratti nuovi e
quelli rimossi hanno lunghezza totale limitata, perché sono nel disco.

Si inizializza una lista dei dischi riconosciuti con una scansione in ordine
dei semiarchi. A ogni mossa si riesaminano le partenze entro il raggio di
lettura dai semiarchi modificati, prima e dopo la sostituzione. Se una faccia
cambia taglia troncata, si riesaminano anche le partenze vicino al suo
contorno. In tal caso la taglia era limitata prima e dopo la mossa, perché
varia solo di una quantità limitata. In un cubico, un intorno di raggio
fissato ha taglia limitata. Quindi ciascuna mossa modifica un numero limitato
di voci della lista. Si sceglie sempre la prima voce, aggiungendo quelle nuove
in ordine d'identificativo locale. Ogni mossa toglie almeno due vertici,
dunque la scansione e tutti gli aggiornamenti costano $O(n)$.

La stima riguarda la scelta e la sostituzione dei dischi. Per una mappa
arbitraria restano da coprire i nuclei residui e da controllare il costo
complessivo dei tagli e degli scambi di Kempe durante la risalita.

## 6. Verifica sulle mappe oracolo

Nelle 151 mappe del file compaiono 6 coppie a soli pentagoni, 24 coppie a un
esagono coperte dai cicli del §2 e 2 coppie con il profilo $500565555005$.
Fra le 46 occorrenze con due esagoni, 14 hanno una chiusura a ciclo,
20 sono coperte dalla soppressione di un lato e 12 appartengono
ai profili residui. Le altre 136 occorrenze hanno almeno tre esagoni.

Per ogni riga del §1 e per un esempio di ciascun tipo di chiusura del §2
si è ridotta una mappa a $\Theta$ ignorando i colori del file. La risalita
con i tre colori di $\Theta$ ha dato una colorazione di Tait verificata su
tutti i vertici e archi della mappa originaria.

| Disco | Riga del file | Vertici originali | Vertici con la chiusura | Rango iniziale |
|:---:|---:|---:|---:|---:|
| §1, prima riga | 4 | 16072 | 16058 | 5 |
| §1, seconda riga | 14 | 16072 | 16058 | 6 |
| §1, terza riga | 139 | 16086 | 16070 | 2 |
| §1, quarta riga | 91 | 16064 | 16046 | 1 |
| §1, quinta riga | 44 | 16042 | 16024 | 4 |
| §2, coppia a soli pentagoni | 6 | 16062 | 16044 | 4 |
| §2, coppia con un esagono, ciclo | 2 | 16098 | 16080 | 5 |
| §2, coppia con un esagono, soppressione | 112 | 16040 | 16038 | 1 |
| §2, coppia con due esagoni, ciclo | 11 | 16064 | 16046 | 1 |
| §2, coppia con due esagoni, soppressione | 1 | 16064 | 16062 | 0 |

Per $550055565005$, assente dal file, la stessa risalita è stata verificata
su una mappa artificiale di 44 vertici, ottenuta raccordando con un ciclo
esterno le tredici porte del disco. La soppressione porta a 42 vertici.

[File oracolo](../../ct/maps_3000_maps_of_8000_faces.colored.planar)
