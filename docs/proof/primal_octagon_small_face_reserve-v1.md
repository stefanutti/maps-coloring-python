# Riserva delle facce piccole nella selezione delle coppie di ottagoni

L'ultimo dei 27 profili residui a due esagoni esce dalla selezione. Il suo
esagono comune assorbe la carica positiva della coppia in ciascuno dei
sottocasi dei raggi. Lo stesso criterio esclude anche tutte le coppie
reciprocamente isolate con sette o otto esagoni fra i settori piccoli.
La riserva si calcola leggendo le rotazioni della mappa cubica sferica.
[Scarica di partenza e ultimo profilo](primal_octagon_donor_cap_and_offsets-v1.md#6-tre-nuovi-dischi-imposti-da-carica-positiva)

## 1. Quote sulle incidenze della mappa cubica

Usiamo il nucleo con contorni semplici, girth almeno cinque, senza ponti,
senza tagli ciclici di meno di cinque archi e senza tagli non banali di
cinque. Le taglie dei pentagoni, degli esagoni e delle grandi si denotano
con $P,E,H$. Eseguiamo la scarica precedente, inclusi lo spostamento di
un'unità attraverso il raggio dei versanti e i versamenti fra grandi.
Chiamiamo $q(S)$ la carica finale di una piccola $S$. Per ogni piccola
vale $q(S)\le0$. Ogni grande appartiene a un solo blocco, costituito da
una faccia singola oppure da due ottagoni reciprocamente isolati.
[Cariche delle piccole](primal_hexagon_residual_profiles-v1.md#6-tutta-la-carica-positiva-si-può-attribuire-a-facce-grandi)

Indichiamo con $h(S)$ il numero dei lati di $S$ condivisi con una grande.
Per $h(S)>0$ possiamo riservare su ciascuno di questi lati la quota intera

$$
r(S)=\left\lfloor\frac{-q(S)}{h(S)}\right\rfloor.
$$

Basta anche una maggiorazione di $q(S)$ al posto della carica esatta.
Si possono riservare quote diverse sui lati di $S$ se la somma
resta al più $-q(S)$.
La quota di un blocco $K$ è $C(K)=\sum r(S)$, sommata sui lati che
separano un membro di $K$ da una piccola. Anche se due membri toccano la
stessa piccola, i loro lati sono distinti e ognuno ha la propria quota.
Per un blocco di carica $q(K)\ge0$ con $C(K)\ge q(K)+1$, si versano
$q(K)+1$ unità alle piccole seguendo un ordine fissato dei semiarchi.
Da ogni lato si versa al più la sua quota. Il blocco finisce a $-1$.
Su ogni piccola il totale ricevuto è al più $h(S)r(S)\le-q(S)$, per
qualunque ordine e anche con più blocchi confinanti.

Per le coppie con almeno un esagono possiamo anche arrestarci a zero,
versando $q(K)$ unità quando $C(K)=q(K)$. Ciascuna coppia di questo tipo
ha un deficit $t>0$ dopo i versamenti dai raggi e prima di quelli dai
$H,H,H$. Quindi ogni coppia che finisce a zero ha ricevuto da almeno un
versante. Ogni versante finisce negativo e partecipa al versamento
verso al più due coppie, come nella scarica precedente.

La somma su tutte le facce resta 480 e le piccole restano non positive.
Il limite superiore 100 sulla carica di un blocco grande si conserva.
Se si scartano $z$ coppie nulle, ci sono almeno $z/2$ blocchi negativi.
Con $a$ candidati conservati, $m$ blocchi negativi e $b=a+z+m$ blocchi
grandi si ha $b\le a+3m$ e $480\le100a-m$. Quindi vale ancora
$301a\ge b+1440$.
[Conteggio dei blocchi](primal_octagon_donor_cap_and_offsets-v1.md#densità-con-le-sole-coppie-a-carica-positiva)

## 2. Quote che si leggono senza rifare i conti

Su un esagono $S$, siano $a(S)$ il numero dei vicini pentagonali,
$s(S)$ il numero delle coppie consecutive $PP$ e $b(S)$ il numero degli
angoli che incidono su almeno una grande oltre a $S$. Per $s(S)=0$ la
carica è esattamente $8(a(S)-b(S))$. I trasferimenti precedenti che
riguardano un esagono richiedono un angolo $PP$, sia per il suo versamento
sia per ricevere dai pentagoni. Se $0<h(S)<6$, ogni tratto di $H$ contribuisce
con un angolo in più del numero dei suoi lati, dunque $b(S)\ge h(S)+1$.
Se $h(S)=6$, si ha $a(S)=0$, $b(S)=6$.

- Un esagono con al più un vicino pentagonale dà una quota di almeno
  otto per lato verso una grande. Si ha $s(S)=0$ e $b(S)-a(S)\ge h(S)$.
- Se un esagono ha almeno due vicini grandi e $s(S)=0$, la quota è di
  almeno quattro. Per $h(S)=2$ con grandi consecutive, i quattro posti
  rimanenti possono contenere al più due pentagoni senza coppie
  consecutive. Con grandi disgiunte $b(S)=4$ e ci sono al più tre
  pentagoni. In entrambi i casi $b(S)-a(S)\ge1$. Per $h(S)=3$,
  tre grandi consecutive lasciano un tratto con al più due pentagoni,
  mentre altrimenti $b(S)\ge5$ e $a(S)\le3$. Quindi
  $b(S)-a(S)\ge2$. Per $4\le h(S)<6$ si ha $a(S)\le6-h(S)$ e
  $b(S)-a(S)\ge2h(S)-5\ge h(S)/2$. Il caso $h(S)=6$ ha quota otto.
- Un pentagono fuori dalle terne $PPP$ dà almeno due per lato verso
  una grande. La sua carica prima dei versamenti agli esagoni è
  $-2(5-m_{EE})$, con $m_{EE}$ pari al numero dei suoi angoli fra due
  esagoni. Si ha $m_{EE}\le 5-h(S)$. I versamenti successivi possono
  soltanto diminuire questa carica.
- Per un esagono con profilo $HHHEPP$ si riservano due unità alla sola
  grande che fiancheggia l'unico vicino esagonale. La carica del
  profilo prima dei versamenti è $8(2-4)+12=-4$. Il solo angolo $PP$
  prende al più due unità dai pentagoni, perché ha un solo fianco
  esagonale. Questa quota concentrata usa quindi una riserva
  garantita di due unità. Per tale profilo si usa la quota concentrata
  al posto delle quote uniformi.

Queste quote si possono applicare con taglie delle facce troncate a sette.
Per i tre criteri bastano il contorno della piccola e le taglie dei suoi
vicini.
[Formula della carica sugli esagoni](primal_mixed_face_discharge-v1.md#3-carica-finale-delle-facce-piccole) ·
[Riserva dei pentagoni fuori dalle terne](primal_hexagon_residual_profiles-v1.md#4-la-carica-residua-si-concentra-sui-lati-fra-pentagoni)

## 3. Chiusura del profilo `555006600555`

In ordine attorno all'esagono comune $Z$, il profilo dei vicini è

$$
A,\ B,\ W,\ R_{13},\ R_3,\ C.
$$

Qui $A,B$ sono i due ottagoni, $W$ è l'altro esagono del profilo e
$C$ è la grande che segue $Z$ lungo $A$. In particolare $Z$ tocca
tre grandi distinte. Nel caso rimasto dopo le riduzioni precedenti,
$R_{13}$ è esagonale o grande. L'unico possibile vicino pentagonale di
$Z$ è $R_3$. Non serve sapere la taglia di $R_3$.

I due lati $ZA,ZB$ forniscono in tutto almeno sedici unità di riserva.
Il deficit della coppia prima dei versamenti fra grandi è otto.
Anche con tutti e quattro i versanti riceve al più dieci unità, quindi
la sua carica è al più due. Se è non negativa, basta versarne al più
tre su uno dei due lati verso $Z$ per lasciarla a $-1$. Anche un esagono
confinante con più blocchi conserva carica non positiva per il conto
del §1. La scelta dipende soltanto da facce, archi e rotazioni.

Dei 27 profili, nove hanno una chiusura nella doppia corona, tre
sono coperti dai dischi aggiuntivi della nota precedente e quindici
escono dalla scelta per carica quando mancano le aggiunte certificate.
Per il ventisettesimo valgono insieme i tre casi
$(R_3,R_{13})=(E,E),(P,H),(E,H)$. Si tratta di copertura nel nucleo e
della scelta di una mossa da una famiglia di configurazioni. Una
singola occorrenza scartata dalla carica non fornisce di per sé un
disco da sostituire.
[Le nove chiusure e la lista dei diciotto profili](primal_octagon_two_esagons_cut_caps-v1.md)

## 4. Coppie con sette o otto esagoni

Per una coppia di ottagoni, ciascun centro ha due strisce piccole fra
la grande isolata e il tratto $HH$. Le lunghezze sono $(1,4)$ oppure
$(2,3)$. Il primo settore di ogni striscia, contato dalla grande
isolata, è comune ai due centri. Scriviamo $x_A,x_B$ per gli extra
sulla base 236 dopo gli spostamenti di un'unità attraverso i raggi.
Il deficit della coppia è $t=x_A+x_B-8$.

Negli extra ogni $PH$ aggiunge una unità, ogni $EE$ ne aggiunge
almeno due e ogni $EH$ ne aggiunge due salvo il caso di un esagono
$L=HHEPPE$. Un tratto $EE$ di lunghezza due, fra due grandi, aggiunge
almeno quattro unità. Se manca $L$ a entrambi i capi ne aggiunge
otto, quattro nell'$EE$ e due in ciascun $EH$. Infatti soltanto un
$L$ agli estremi può versare in quell'$EE$, e lo spostamento dai
raggi a un $EE$ richiede un terzo esagono consecutivo. Due $L$
consecutivi sono già coperti dalla corona $HPEEP$.
[Stime sugli angoli](primal_octagon_donor_cap_and_offsets-v1.md#1-i-versanti-di-carica-sei) ·
[Spostamento attraverso il raggio](primal_octagon_donor_cap_and_offsets-v1.md#il-trasferimento-alla-faccia-al-capo-del-raggio)

**Riserva al capo di un tratto di due esagoni.** Sia $F$ uno dei
centri e $Z,U$ un tratto $EE$ di lunghezza due con $Z$ di tipo $L$.
L'esagono $U$ ha una grande $J$ sul fianco opposto a $Z$. I suoi
vicini si leggono nell'ordine $F,Z,P,M,R,J$. Il pentagono dopo $Z$
è imposto dal profilo $L$. Se $M\ne P$, $U$ non ha coppie $PP$.
Fornisce almeno quattro unità lungo $UF$. Se $M=P$, il caso $R=P$
dà tre pentagoni consecutivi intorno a un esagono. Il caso $R=E$
rende anche $U$ di tipo $L$, già trattato. Con $R=H$, $U$ è un
$HHHEPP$ e riserva due unità precisamente a $F$, la grande che
fiancheggia $Z$. In ogni caso residuo il blocco dispone di almeno
due unità su $UF$.

**Otto esagoni.** Un centro con strisce $(1,4)$ aggiunge almeno
dieci unità, quattro nella striscia singola e sei nei tre $EE$
dell'altra. Con $(2,3)$ ne aggiunge almeno otto, quattro per
striscia. Se $t\le9$, entrambi i centri hanno quindi $(2,3)$ e
$t\ge8$. L'esagono comune $Z$ nella striscia di due di uno dei
centri ha fianchi esagonali su entrambi i centri. Se almeno uno
dei suoi due raggi termina su una faccia diversa da $P$, $Z$ ha
al più un vicino pentagonale, con quota almeno otto su ciascun
lato verso i centri. Se entrambi terminano su $P$, il profilo di
$Z$ è $L$. Il conto al capo del tratto fornisce almeno due unità
all'altro esagono. In entrambi i casi $t+C(K)\ge10$.

**Sette esagoni e pentagono comune.** In ciascun centro il solo $P$
è all'inizio di una striscia. Se le lunghezze sono $(1,4)$, gli
extra sono almeno $2+6$ per $P$ con $EEEE$ e $4+5$ per $E$ con
$PEEE$. Con $(2,3)$ sono almeno $3+4$, sia per $PE$ con $EEE$
sia per $EE$ con $PEE$. Quindi $t\ge6$. Il pentagono comune
ha i due centri e due facce $E$ o $H$ fra i suoi cinque vicini.
Può avere al più un vicino $P$, quindi è fuori dalle terne e
riserva almeno due unità a ciascun centro. Si ha $t+C(K)\ge10$.

**Sette esagoni e pentagono esclusivo.** Sia $A$ il centro che
tocca $P$ e $B$ quello con tutti i settori piccoli esagonali.
Si ha $x_A\ge7$. Per $(1,4)$ il settore singolo è $E$ e costa
quattro. Nella striscia di quattro, $PEEE$ o il riflesso costa
almeno cinque, mentre $EPEE$ o il riflesso costa almeno quattro
fra l'$EH$ dell'esagono isolato e l'$EE$. Per $(2,3)$, la stima
sette segue dai casi $EP$ con $EEE$, $EE$ con $EEP$ oppure $EE$
con $EPE$, scrivendo le strisce dal lato della grande isolata.
Nell'ultimo caso la stima sale a otto. Dunque $x_A=7$ richiede
$EP$ con $EEE$ oppure $EE$ con $EEP$. In particolare $t\ge7$.

- Se $B$ ha $(1,4)$ e $t\le9$, allora $x_A=7$ e $t=9$.
  Sia $Z$ l'esagono singolo di $B$. Se ha fianco $P$ su $A$,
  questo è il caso $EP$ su $A$. Per avere extra tre in quel
  tratto, l'angolo $EP$ deve costare 20. Il versamento da sei
  dall'esterno è escluso dalla grande dopo $P$, e quello diretto
  richiede un $HHPPEE$. Ma $Z$ tocca già tre grandi, perché è
  singolo su $B$. Se il fianco su $A$ è $E$, basta la riserva
  uniforme quando almeno uno dei due raggi di $Z$ non termina
  su $P$. Con due raggi su $P$, $Z$ ha profilo $HHHEPP$ e
  riserva due unità ad $A$.
- Sia ora $B$ di tipo $(2,3)$. Indichiamo con $Z$ il suo
  esagono comune nella striscia di due e con $U$ l'altro.
  Se $Z$ ha fianco $P$ su $A$, allora $Z$ non è $L$. Deve
  esserlo $U$, altrimenti $x_B\ge8+4$ e $t>9$. Il raggio
  fra $Z$ e $U$ termina quindi su $P$. L'altro raggio di
  $Z$ non può terminare su $P$, che darebbe tre pentagoni
  consecutivi insieme al fianco pentagonale di $Z$ su $A$.
  I due pentagoni di $Z$ sono dunque disgiunti nella sua
  rotazione. La riserva uniforme è almeno quattro per ciascun
  centro. Se $Z$ ha fianco $H$ su $A$, la riserva è di almeno
  otto per centro con al più un raggio su $P$, e di due per
  $B$ con entrambi i raggi su $P$, grazie al profilo $HHHEPP$.
  Qui $A$ ha un esagono singolo e $t\ge8$.
- Rimane $B$ di tipo $(2,3)$ con $Z$ a fianco di $E$ anche su
  $A$. Si legge la riserva uniforme se almeno un raggio di $Z$
  termina su una faccia diversa da $P$. Altrimenti $Z$ è $L$
  e $U$ riserva almeno due unità. Basta escludere $t=7$, che
  richiede $x_A=7$ e $x_B=8$. Se $A$ ha $EP$ con $EEE$,
  l'altro esagono comune tocca $P$ su $A$. Quindi non è $L$ e
  la striscia di tre di $B$ costa almeno sei, contro $x_B=8$.
  Se $A$ ha $EE$ con $EEP$, entrambi gli esagoni comuni hanno
  fianchi esagonali. O uno dà la riserva uniforme oppure sono
  entrambi $L$. Nel tratto $EEP$ di $A$ il primo $E$ è allora
  $L$. Il $PE$ non può pesare 20. Il pentagono ha una grande
  dopo di sé, e il versamento diretto da sei richiederebbe
  che il lato fra i due $E$ terminasse dall'altra parte su
  $E$, mentre $L$ lo fa terminare su $P$. Il tratto $EEP$
  costa più di tre, contro $x_A=7$.

In tutti i casi con sette o otto esagoni si trova una riduzione già
trattata oppure $t+C(K)\ge10$.

Con sei esagoni e due pentagoni comuni, entrambi i centri hanno
strisce $P,PEEE$ oppure $PE,PEE$. I rispettivi extra sono almeno
sette e sei, quindi $t\ge4$. Ciascun pentagono comune ha soltanto
fianchi $E$ o $H$ sui centri. È fuori dalle terne e riserva almeno
due unità per centro. I due pentagoni danno $C(K)\ge8$.
La coppia esce dalla scelta.

Con sei esagoni, un solo pentagono comune fuori dalle terne basta
ancora. Sia $A$ il centro che tocca anche il pentagono esclusivo,
e $B$ l'altro. Si ha $x_B\ge7$ come nel caso del pentagono comune
unico. Con strisce $(1,4)$, $A$ ha $P$ con $EPEE$, $EEPE$ o $EEEP$,
oppure $E$ con $PPEE$, $PEPE$ o $PEEP$. Gli extra sono almeno sei.
Con strisce $(2,3)$, le possibilità sono $PP$ con $EEE$, $PE$ con
$EPE$ o $EEP$, $EP$ con $PEE$ e $EE$ con $PPE$ o $PEP$. Le stime
per gli estremi e gli angoli $EE$ danno ancora almeno sei. Dunque
$t\ge5$, mentre il pentagono comune dà almeno quattro unità.

Se $t=5$, occorre $x_A=6$ e $x_B=7$. Il pentagono comune
non è un settore singolo su $B$, altrimenti $x_B\ge8$. Se
fosse singolo su $A$, per avere $x_A=6$ l'altro tratto sarebbe
$EPEE$ o $EEPE$. L'estremo del tratto $EE$ dovrebbe essere $L$
per lasciare due sole unità al tratto. L'$E$ accanto a questo $L$
non può dare sei al proprio $PE$, poiché il loro lato termina
sull'altro capo su $P$. Al $PE$ è escluso anche il versamento
esterno da sei, perché il pentagono ha un esagono per parte
lungo $A$. Si avrebbe quindi $x_A>6$. Con il pentagono comune
in due strisce di lunghezza almeno due, entrambi i suoi fianchi
sui centri sono piccoli. Ha due grandi se la quinta faccia è
piccola, e allora $m_{EE}\le2$. Ha tre grandi se la quinta è
grande, e allora $m_{EE}=0$. In entrambi i casi la maggiorazione
della carica del §2 garantisce almeno tre per centro. Anche per $t=5$
si ottiene $t+C(K)\ge10$.

## 5. Ripartizione con le riserve

Consideriamo una coppia con almeno un esagono fra i settori piccoli, con
deficit $t$ dopo gli spostamenti di un'unità attraverso i raggi ma prima
dei versamenti dagli angoli $H,H,H$. I conti precedenti danno $t\ge1$
e un afflusso di al più dieci. Perciò è sufficiente

$$
t+C(K)\ge10
$$

per scartare la coppia dopo avere scartato gli zeri. Per qualunque numero
di settori esagonali, un solo esagono comune con al più un vicino
pentagonale fa già uscire la coppia dalla selezione. Le quote degli
altri esagoni e dei pentagoni si sommano nello stesso test.

Si può usare la riserva prima di fissare la ripartizione. Si tengono
fissi i versamenti singoli precedenti, di totale $p_i$ per la coppia
$i$. Un lato intermedio di due versanti attivi offre $s_e$ unità da
dividere tra due riceventi, con al più $U_e$ per estremità. Per
tenere non positiva una coppia $i$, la sua capacità per questi
versamenti è $t_i+C_i-p_i$. La disponibilità delle quote è garantita
simultaneamente su tutte le piccole perché le quote sono riservate
per lato.

La scansione dei cammini e dei cicli della nota precedente si applica
con questa capacità. In dettaglio, sul lato intermedio si assegnano
prima $\ell_e=\max(0,s_e-U_e)$ unità a ciascuna estremità. Un
ostacolo è un intervallo $I$ del cammino, o un intervallo o l'intero
giro di un ciclo, con

$$
\sum_{e\text{ interno a }I}s_e+
\sum_{e\in\partial I}\ell_e
>
\sum_{i\in I}(t_i+C_i-p_i).
$$

Il primo termine deve restare dentro $I$. Il secondo è la quota
obbligatoria dei lati con una sola estremità in $I$. Sottraendo
le quote obbligatorie da entrambi i membri si ottiene esattamente
l'ostacolo della scansione. Se la scansione riesce, si fissano le
quote sui lati intermedi, poi ciascun blocco versa alle piccole
l'eventuale eccesso. Se fallisce, restituisce l'intervallo in cui le
riserve delle piccole non bastano nemmeno con la scelta migliore dei
versamenti. Una coppia con $t_i+C_i\ge10$ può essere lasciata fuori
dal cammino da ripartire, perché il suo afflusso totale è comunque
al più dieci.
[Ripartizione su cammini e cicli](primal_octagon_donor_cap_and_offsets-v1.md#4-ripartizione-estendibile-e-intervalli-in-difetto)

## 6. Costo

Il nuovo calcolo è una scansione lineare delle incidenze e delle
cariche dei blocchi. Per una famiglia fissata di chiusure connesse
di taglia limitata, il riconoscimento delle quote sulle piccole è
locale. Per le grandi che possono essere candidate basta visitare
contorni di taglia al più undici, oltre ai contorni dei partner
quando il candidato è un blocco di due ottagoni. Fra le coppie restano
da trattare quelle con tre, quattro, cinque o sei esagoni che superano
il filtro. Restano anche i candidati singoli scoperti. Per la
ricostruzione manca un limite cumulativo sui cammini di Kempe oppure
una prova di copertura che garantisca l'ammortamento dei lotti.
[Condizioni per il lavoro lineare sui lotti](primal_batched_kempe-v1.md#3-quando-il-lavoro-sui-lotti-è-lineare)

## 7. Riscontro sulle mappe oracolo

Nelle 151 mappe del file ci sono 136 occorrenze della coppia con
almeno tre esagoni. Si leggono le incidenze della mappa originale
ignorando i colori. Si usano le quote uniformi con la parte intera
dei limiti del §2 e la quota concentrata per $HHHEPP$. Il solo
test $C(K)\ge9$ basta in 129 occorrenze, prendendo $t\ge1$ come
nel nucleo residuo.

| Esagoni | Occorrenze | Con $C(K)\ge9$ |
|---:|---:|---:|
| 3 | 57 | 52 |
| 4 | 42 | 42 |
| 5 | 25 | 23 |
| 6 | 10 | 10 |
| 7 | 2 | 2 |

Per le altre sette occorrenze, basta una maggiorazione dei versamenti
agli angoli. Si conta 22 per $EE$, 36 per $EH$ salvo il profilo $L$
e 20 per $PE$ se il capo esterno del raggio è esagonale. Sugli altri
$PE$ si sottrae al più il versamento diretto previsto dal tipo
dell'esagono. Gli angoli $PP,PH,HH$ valgono rispettivamente 20, 35
e 40. Si ottiene il seguente riscontro numerico.

| Riga del file | Esagoni | Quota $C(K)$ | Limite inferiore per $t$ |
|---:|---:|---:|---:|
| 7 | 3 | 0 | 12 |
| 56 | 5 | 4 | 30 |
| 64 | 3 | 8 | 30 |
| 76 | 3 | 4 | 18 |
| 85 | 5 | 6 | 31 |
| 98 | 3 | 5 | 12 |
| 150 | 3 | 6 | 23 |

Questi conti applicano il filtro locale alle occorrenze geometriche
del campione. La dimostrazione per le coppie dei §§3–4 usa soltanto
le ipotesi dichiarate sul nucleo e i limiti delle cariche.
[Mappe oracolo](../../ct/maps_3000_maps_of_8000_faces.colored.planar)
