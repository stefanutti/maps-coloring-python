# Scarica per gli ottagoni con tre grandi consecutive

Per l'ottagono con tre grandi consecutive e
quattro pentagoni seguiti da un esagono, un
pentagono al capo del raggio fra l'ultimo
pentagono e l'esagono dà un disco con
reinserimento certificato. Per coprire
anche gli altri casi, si può cambiare
la scarica. Con la nuova scarica, un
ottagono con almeno tre grandi può avere
carica positiva solo se le tre grandi
occupano due tratti e l'ottagono riceve
carica da almeno un ottagono con tre
grandi consecutive. La nuova regola usa soltanto
taglie e incidenze della mappa cubica
sferica.
[Scarica di partenza](primal_hexagon_residual_profiles-v1.md#6-tutta-la-carica-positiva-si-può-attribuire-a-facce-grandi) ·
[Profili ottagonali](primal_octagon_candidates-v1.md)

## 1. Il pentagono al capo del raggio

Numeriamo da 0 a 7 il centro e da
$i$ il settore sul lato $i(i+1)$.
Il raggio da $i$ è il lato comune
dei settori $i-1,i$. La faccia
$R_i$ al suo capo esterno incontra
solo quei due settori. Se incontrasse
un terzo settore, scegliendo fra i
due il settore non consecutivo al
terzo si otterrebbe un taglio di
quattro archi. Ciascuna sponda
conterrebbe due vertici centrali e
un estremo esterno di un arco
attraversato. Il taglio sarebbe
ciclico.
[Geometria dei raggi](primal_hexagon_residual_profiles-v1.md#1-geometria-delle-facce-al-capo-dei-raggi)

Nei due casi seguenti conserviamo
tutti i settori piccoli, più il
pentagono $R_7$ se è presente.
Quest'ultimo si incolla lungo due
lati, uno su ciascuno dei settori
6 e 7. Il risultato è un disco.
La chiusura a ciclo toglie dodici
vertici in ciascun caso.

| Settori conservati | Aggiunta | Porte | Nuove parole ai ranghi da zero in poi |
|:---:|:---:|---:|:---|
| 00055556 | $R_7=P$ | 10 | $618,347,333,314,372,308,146,23$ |
| 00055566 | $R_7=P$ | 11 | $1314,620,493,378,437,649,915,1166,914,385,110$ |

Le righe esauriscono le 2461 e 7381
parole di parità. Si ripetono i conteggi
con i contorni della corona e la
regola sui cammini non incrociati.
[Regola del reinserimento](primal_hexagon_residual_profiles-v1.md#3-chiusure-con-un-ciclo-per-tutti-e-sette-i-profili)

Per $00055556$ si può anche conservare
insieme $R_6=P$ e $R_7=E$. Si incolla
prima il pentagono sui due lati dei
settori 5 e 6, poi l'esagono lungo
tre lati, sui settori 6 e 7 e sul
nuovo pentagono. I due nuovi settori
hanno esattamente il lato comune
uscente dal punto mediano del
tratto esterno del settore 6,
che è un pentagono. Non ci sono
altri contatti, per l'unicità del
lato comune e per la regola sui
settori incontrati da $R_i$.
Il disco ha 24 vertici e dieci
porte. La chiusura a ciclo toglie
14 vertici. I ranghi
$671,480,404,395,315,178,18$
esauriscono le 2461 parole.

Per il primo profilo, le chiusure
provate sulla sola corona iniziale
non danno lo stesso certificato.
La saturazione dei ranghi lascia
1375 parole senza rango su dieci
porte. Nemmeno la rimozione e
soppressione di uno, due o tre
archi interni a due a due disgiunti,
sulla stessa corona, ha dato una
chiusura la cui lingua fosse tutta
certificata dai ranghi. Il pentagono
aggiunto cambia il disco disponibile.

## 2. Un margine di due su una striscia di facce piccole

Consideriamo una striscia di almeno
quattro facce piccole fra due settori
grandi. Contiamo 34 per ciascuno dei
due angoli agli estremi e 20 per
ciascun angolo interno alla striscia.
Questi sono limiti inferiori per i
pesi di $\sigma''$. Se la somma
effettiva supera questa base di al
più due unità, allora valgono le
condizioni seguenti.

- Entrambi gli estremi sono pentagoni.
- Gli esagoni sono singoli e ciascuno
  è preceduto e seguito da almeno
  due pentagoni nella striscia.

Per un estremo pentagonale, il suo
angolo esterno costa 35, un'unità
più della base. Consideriamo invece
un estremo esagonale.

- Se l'esagono è singolo, l'angolo
  all'estremo pesa 36.
- Se comincia un tratto di due esagoni,
  per dare peso 34 all'angolo all'estremo
  esso deve versare come $HHEPPE$. Il
  secondo esagono, con fianchi $E,P$,
  può versare all'angolo $EE$ solo
  come $HPPEEE$. I due esagoni non
  possono versare insieme, perché il
  loro lato comune dovrebbe terminare
  sia su $P$ sia su $E$. Dunque
  almeno due unità si perdono
  all'angolo esterno o a quello $EE$.
- Se il tratto iniziale ha almeno tre
  esagoni e non occupa l'intera striscia,
  il secondo e il terzo esagono hanno
  l'altro fianco piccolo. Sul loro
  angolo $EE$ il peso è almeno 22.

Due tratti esagonali alle estremità
perdono almeno quattro unità se sono
distinti. Se occupano tutta la striscia,
si perdono almeno quattro unità sugli
angoli interni, tranne quando la
striscia è $EEEE$. In quel caso
l'angolo centrale ha peso almeno 22.
Per non perdere altre unità, entrambi
gli esagoni agli estremi dovrebbero
versare come $HHEPPE$ ed entrambi gli
interni come $HEPPEE$. I due esagoni
interni adiacenti darebbero uno dei
dischi già certificati.
[Dischi di due esagoni versanti](primal_eleven_face_candidates-v1.md#1-due-esagoni-che-versano-allo-stesso-angolo)

Ne segue che anche un solo estremo
esagonale costa almeno tre unità
assieme all'estremo opposto.
Con entrambi gli estremi pentagonali
si consumano tutte e due le unità,
quindi ogni angolo interno pesa 20.
Un angolo $EE$ interno con fianchi
piccoli pesa almeno 22.
Un esagono singolo, con fianchi $P,P$,
può ottenere peso 20 ai due angoli
$PE$ solo grazie al versamento
esterno da 6. Tale versamento richiede
un pentagono dopo il pentagono
incidente, lungo il medesimo
contorno. Questo impone le due
separazioni richieste.

## 3. Gli ultimi versanti di carica nove

Per un ottagono con tre grandi consecutive la base
di $\sigma''$ è 228. Le due coppie $HH$ pesano 40
ciascuna, gli altri due angoli con una grande pesano
almeno 34 ciascuno e i quattro angoli interni alla
striscia piccola pesano almeno 20 ciascuno.
Se la somma è al più 230, il §2 applicato alla
striscia di lunghezza cinque lascia $PPPPP$ e
$PPEPP$. Entrambi sono già certificati.
[Chiusure precedenti](primal_octagon_candidates-v1.md#3-due-corone-con-tre-grandi-consecutive)

Se $\sigma''=231$, un estremo della striscia è
esagonale e l'altro pentagonale. Infatti, con due
estremi pentagonali si consumano due unità, e un
angolo interno diverso da 20 aggiunge almeno altre
due unità. Con due estremi esagonali l'extra è almeno
quattro per il §2. Ne segue che il tratto di
esagoni all'estremo esagonale deve costare
esattamente due unità oltre la base e che
gli altri angoli interni devono pesare 20.

1. Se l'esagono estremo è singolo, l'angolo
   esterno pesa 36 e gli altri angoli interni
   valgono 20. Un secondo esagono dovrebbe
   allora avere due pentagoni da ciascun lato.
   Nella striscia da cinque, con l'esagono in
   posizione estrema, ciò è impossibile. Il
   profilo è dunque $00055556$.

   Il suo ultimo angolo interno $PE$ pesa 20,
   quindi riceve 6. Se versa l'esagono
   incidente, è un $HHPPEE$. Il lato verso
   il pentagono che lo fiancheggia sulla
   striscia termina sull'altro pentagono
   della coppia, che è $R_7$. Se il
   versamento arriva attraverso il lato
   $P$–$E$ dall'esterno, $R_7$ è invece
   un esagono $HPPEEE$ o $HEPPEE$ con
   $Y=P$. Sul settore pentagonale 6 si
   leggono in ordine il centro, il settore
   5, $R_6$, $R_7$ e il settore 7. Il
   pentagono della coppia di $R_7$ accanto
   al settore 6 è quindi $R_6$. I due
   casi danno i due dischi del §1.

2. Se il tratto estremo ha due esagoni,
   quello all'estremo deve versare come
   $HHEPPE$. Altrimenti si perdono due
   unità all'angolo esterno e altre
   due fra gli esagoni. Non c'è spazio
   per un ulteriore esagono singolo
   con due pentagoni da ciascun lato.
   Il profilo è $00055566$. Il lato
   dall'esagono estremo al penultimo
   termina su un pentagono, per il
   profilo $HHEPPE$. Quindi $R_7=P$
   e si applica il §1.

3. Con tre esagoni estremi, per perdere
   solo due unità l'estremo dovrebbe
   versare come $HHEPPE$ e il successivo
   come $HEPPEE$. Il primo impone che
   il loro lato comune termini su un
   pentagono. Il secondo userebbe
   allora verso il primo il proprio
   lato che termina su un pentagono.
   Entrambi hanno un ulteriore pentagono
   dopo quello comune. Questo dà la
   corona $HPEEP$ del pentagono comune,
   già certificata. Con quattro
   esagoni estremi ci sono almeno due
   angoli $EE$ con entrambi i fianchi
   piccoli, che costano almeno quattro
   unità oltre la base.

Dopo quei dischi ogni ottagono con
tre grandi consecutive ha
$\sigma''\ge232$, quindi carica
al più 8.

## 4. Trasferimenti equilibrati fra le grandi

Chiamiamo versanti gli ottagoni con esattamente tre
grandi consecutive. Ciascuno ha due angoli $H,H,H$.
In ognuno sceglie una delle altre facce come
ricevente. Sceglie la faccia al fianco del tratto
di tre grandi se questa è fuori dalla classe dei
versanti. Altrimenti sceglie quella intermedia.

La regola è definita. Quando due versanti condividono
il lato che sta fra i due angoli $H,H,H$ del primo,
quel lato sta fra i due angoli $H,H,H$ anche del
secondo. Ciascuno è la grande intermedia per l'altro.
In un loro angolo comune la terza grande non
può essere versante. Vedrebbe i due ottagoni
consecutivi e uno dei due sarebbe la sua grande
intermedia. Dovrebbe essere ricambiata, in
contraddizione con l'accoppiamento già stabilito
fra i due.

Un versante di carica $q=240-\sigma''\ge0$ cede
$q+1$ unità, al più nove. Un versante di carica
negativa conserva la propria carica. Si mandano
$\lfloor(q+1)/2\rfloor$ unità lungo ciascuna
delle due incidenze scelte. Quando rimane un'unità,
si registra un arco fra le due riceventi, per
scegliere dove attribuirla. Questo grafo registra
solo le scelte di versamento. Ammette archi
paralleli e un arco con entrambi gli estremi
nella stessa ricevente.

Si orientano questi archi in modo che in ogni
ricevente i gradi entrante e uscente differiscano
di al più uno. In ciascuna componente si
accoppiano provvisoriamente i vertici di grado
dispari e si orienta un percorso euleriano
nel grafo così completato. Si tolgono poi
gli archi aggiunti. Ogni arco originale
manda l'unità rimanente verso il suo estremo
di arrivo. Si può scegliere tutto nell'ordine
di numerazione dei vertici, in tempo lineare.

I versanti hanno ora carica negativa. Una
ricevente con $m$ incidenze di versamento
riceve al più

$$
4m+\lceil m/2\rceil.
$$

Ogni angolo $H,H,H$ riceve al più due
singoli versamenti da cinque e il suo
peso è ancora almeno 30. Chiamiamo
$\sigma^\star$ la nuova somma dei pesi di
una grande. Gli altri angoli conservano
i pesi di $\sigma''$.

## 5. Quanto può ricevere un tratto di grandi

Sul contorno di una ricevente, un settore grande è
interno al suo tratto se ha due fianchi grandi.
Per un versante, la ricevente è la grande
intermedia precisamente quando il versante è un
settore interno del contorno della ricevente.
Se il settore è all'estremo di un tratto di
lunghezza almeno due, la ricevente è invece un suo
fianco. Un settore grande singolo non è versante
attraverso quel lato, perché non condivide lì un
angolo $H,H,H$.

Due settori consecutivi, uno estremo e uno interno,
non possono essere entrambi versanti. Infatti
l'estremo avrebbe l'interno come grande intermedia.
Per reciprocità anche l'interno avrebbe come
intermedia l'estremo, mentre ha come intermedia
la ricevente. Quindi un angolo fra estremo e
interno conta al più una incidenza. Fra due
interni le incidenze sono due solo se entrambi
versano, perché ciascuno deve preferire il proprio
fianco se quello non è versante. Un tratto da
due grandi conta al più due incidenze e le
conta entrambe soltanto se i suoi due settori
sono reciprocamente intermedi.

In un tratto lungo $\ell\ge4$, se versano tutti
gli interni si ottengono $2(\ell-3)$ incidenze.
Scegliere anche un estremo esclude l'interno
adiacente e quindi perde due incidenze per
guadagnarne una. Se $\ell=4$, scegliere i
due estremi può escludere la stessa coppia
interna. Anche allora il massimo resta
$2(\ell-3)$.

Un tratto lungo $\ell$, in un contorno che ha
anche settori piccoli, contribuisce almeno
$20\ell+8$ oltre alla base $20d$ di $\sigma''$.
Si contano due angoli estremi da almeno 34
e $\ell-1$ angoli interni da 40.
Sommando i limiti delle incidenze si ottiene
un limite pari $M$ su $m$. Il versamento
totale è al più $9M/2$, quindi si può
sottrarre nove mezzi per ciascuna
incidenza del limite. Ne segue la tabella.

| Lunghezza del tratto | Limite sulle incidenze | Extra minimo in $\sigma^\star$ |
|---:|---:|---:|
| 1 | 0 | 28 |
| 2 | 2 | 39 |
| 3 | 2 | 59 |
| $\ell\ge4$ | $2(\ell-3)$ | $11\ell+35$ |

Se tutti i vicini sono grandi, ci sono al
più $2d$ incidenze e la base di
$\sigma''$ è $40d$. Si ottiene
$\sigma^\star\ge31d$.

## 6. Quali candidati rimangono

- Per un decagono con almeno due grandi, il solo
  tratto ancora ammesso dal limite è un tratto
  da due, con base $200+39=239$. Per un enneagono
  con almeno tre grandi, l'unico è un tratto
  da tre, con base $180+59=239$. In entrambi
  i casi il §2 impone due estremi pentagonali,
  che aggiungono almeno due unità. Quindi
  anche quei casi sono esclusi.
- Per un ottagono con quattro grandi, un
  tratto da quattro avrebbe base $160+79=239$,
  e si esclude nello stesso modo. Con due
  tratti, il solo caso con margine è quello
  dei due tratti da due, con base
  $160+39+39=238$. I due tratti piccoli
  hanno in tutto quattro settori, nelle
  lunghezze $(1,3)$ oppure $(2,2)$. Ciascuno
  costa almeno due unità oltre la base,
  per il conteggio degli angoli dei tratti
  corti. Si supera quindi 240.
- Da cinque a sette grandi la tabella supera
  240 per un ottagono. Con otto grandi si ha
  almeno $31\cdot8=248$.

Ne segue che un ottagono candidato
ha al più due vicini grandi oppure
ne ha tre in due tratti. Nel secondo
caso deve aver ricevuto carica al
suo unico angolo $H,H,H$ da un
ottagono con tre grandi consecutive.
Infatti, prima del versamento, i
soli due profili a due tratti con
$\sigma''\le240$ erano di carica
zero. Se arrivano due versamenti,
essi provengono da una coppia in
cui ciascun donatore è intermedio
per l'altro.
[Conteggio dei tre vicini grandi in due tratti](primal_octagon_candidates-v1.md#tre-grandi-in-due-tratti)

Alla taglia undici, ogni vicinanza
fra grandi fa superare 240. I
dodecagoni con vicini grandi
superano il limite. Quelli isolati
conservano la scarica precedente
e le corone già certificate.
Tutti i pesi restano almeno 20.
Per il numero $A^\star$ delle grandi
con $\sigma^\star\le240$ vale
ancora

$$
101 A^\star\ge r+480 .
$$

Si ottengono così, in tempo lineare,
i candidati e le incidenze dei
versanti. Per chiudere la copertura
occorre ancora una riduzione o un
taglio quando il candidato residuo
appartiene a uno dei profili
scoperti.

## 7. Un pentagono fra un ricevente e un versante

Se un pentagono ha profilo $HHPEP$,
si conservano i tre settori piccoli e
si chiude con un ciclo. Il disco ha
sette porte, toglie sei vertici e
ha ranghi $39,7,6,9,12,11,7$. Le 91
parole di parità sono tutte ammesse.
La geometria è quella della corona
con due settori omessi consecutivi.

Supponiamo che l'ottagono ricevente
e l'ottagono versante abbiano un
lato comune con $H$ a un estremo
e un pentagono $P$ all'altro.
Supponiamo anche che, dopo $P$,
ciascuno dei due ottagoni incontri
un altro pentagono, rispettivamente
$Q$ e $Q'$. Allora attorno a $P$
si incontrano i due ottagoni,
$Q$, una faccia $X$ e $Q'$.
Se $X$ è esagonale, il profilo
è $HHPEP$. Se è pentagonale, ci
sono tre pentagoni consecutivi.
Quindi in assenza delle due mosse
$X$ è un'ulteriore grande, distinta
dai vicini dei due ottagoni.

## 8. Una coppia di ottagoni legata dal versamento

Consideriamo una ricevente di taglia otto con
tre grandi in due tratti e tutti gli altri
vicini pentagonali. Supponiamo che uno dei
versanti abbia profilo $00055556$. Il lato
comune ha una grande a un estremo e un
pentagono all'altro. L'esagono del
versante è perciò al capo opposto della
sua striscia di settori piccoli.

Numeriamo il versante
$(0,1,2,3,4,5,6,7)$ e la ricevente
$(2,1,8,9,10,11,12,13)$. L'ordine
dei settori sulla coppia di centri
segue questi tratti di perimetro.

$$
(0,1,8),\ (8,9),\ (9,10),\ (10,11),\ (11,12),\ (12,13),\
(13,2,3),\ (3,4),\ (4,5),\ (5,6),\ (6,7),\ (7,0).
$$

Il primo settore è la grande comune,
il settimo il pentagono comune.
La geometria è quella della doppia
corona. Due vicini esclusivi opposti
che si toccano darebbero un taglio da
quattro comprendente tre lati
disgiunti, il lato comune ai due
centri e i due lati verso i vicini
esclusivi. I due settori comuni
sono gli unici per i tagli da tre.
[Geometria della doppia corona](primal_double_hexagon-v1.md#1-geometria-della-doppia-corona)

Dei quattro profili orientati
compatibili con queste incidenze,
tre danno un disco con tutti i
settori piccoli. I ranghi seguenti
coprono tutte le 199.291 parole
su quattordici porte. La chiusura
a ciclo toglie venti vertici.

| Settori conservati | Nuove parole ai ranghi da zero in poi |
|:---:|:---|
| 050555555560 | $23731,24190,27113,27766,31039,30739,21662,10789,2262$ |
| 055505555560 | $23694,21459,19621,20005,26309,27927,27923,20663,8231,3349,110$ |
| 055550555560 | $24085,24598,24589,19782,19851,19365,19377,19493,14754,10452,2837,108$ |

Per la ricevente $00505555$ sono
coperte entrambe le posizioni
del versante. Per la ricevente
$00550555$ è coperta una delle
due posizioni. Il profilo
$055055555560$ richiede
un altro certificato.

## 9. Verifica sulle mappe oracolo

Nelle 151 mappe oracolo si contano
132 occorrenze di $00055556$ con $R_7=P$,
100 di $00055566$ con $R_7=P$ e
39 di $00055556$ con $R_6=P,R_7=E$.
Si è verificata una ricostruzione da
$\Theta$ per ciascuna chiusura del §1.
Nel terzo caso, sulla faccia 4164
della prima mappa, si passa da
16.064 a 16.050 vertici e si
reinserisce direttamente la
parola ottenuta. Sul disco
$00055566$ della decima mappa,
la parola di rango 6 richiede
tre giri di scambi.
[File oracolo](../../ct/maps_3000_maps_of_8000_faces.colored.planar)
