# Doppia corona esagonale e densità dei blocchi

La doppia corona attorno a due esagoni adiacenti ha 32 vertici e
14 gambe. Se tutti i vicini sono ancora esagoni, la rotazione
impone questa geometria in assenza di tagli ciclici fino a quattro
archi e di tagli ciclici non banali da cinque. Con poche incidenze
di facce non esagonali si trovano abbastanza corone disgiunte da
ridurre un numero lineare di vertici in un solo passo.

La configurazione corrisponde a `D2834` del catalogo di Inoue e
altri. Qui si verifica la sua occorrenza attraverso gli archi e le
facce della mappa cubica. Il certificato sul bordo è espresso come
parole di Tait e accoppiamenti di cammini.
[Inoue e altri, §3](https://arxiv.org/html/2603.24880v3#S3) · [D2834](https://github.com/near-linear-4ct/reducible-configurations/blob/main/D/D2834.conf)

## 1. Geometria della doppia corona

Sia $G$ una mappa cubica sferica connessa, senza ponti e di girth
almeno cinque. Si suppongano assenti i tagli ciclici fino a quattro
archi e quelli ciclici da cinque con più di cinque vertici in
entrambe le sponde. Siano $A,B$ due esagoni adiacenti, tutti i cui
vicini sono esagoni. I contorni delle facce sono semplici. Infatti
un vertice di articolazione in un cubico avrebbe almeno un arco
ponte. Un lato aciclico di un taglio da $k$ archi con $v$ vertici
e $r$ componenti soddisfa $k=v+2r$. Per $k=2$ un lato non vuoto
non può essere aciclico. Per $k=3,4,5$ l'unico lato aciclico è
rispettivamente un vertice, un arco o un cammino di tre vertici.

Per mostrare un taglio si attraversano in sequenza facce distinte
congiungendo al loro interno i punti medi dei lati attraversati.
Una sequenza chiusa dà una curva di Jordan e quindi un taglio negli
archi. Due facce con due lati comuni darebbero un taglio ciclico di
due archi. Inoltre, se due facce si incontrano in un vertice di un
cubico, condividono un arco incidente. Quindi due facce adiacenti
si incontrano in un solo lato e nei suoi estremi.

Sia $uv$ il lato comune ad $A,B$. Le terze facce in $u$ e $v$
siano $X,Y$. Sono i soli vicini comuni. Un altro vicino $F$
fornirebbe la curva attraverso $A,B,F$, con un taglio di tre
archi che non può isolare $u$ né $v$. I restanti vicini in ordine
attorno al disco $A\cup B$ sono

$$
X,A_1,A_2,A_3,Y,B_3,B_2,B_1.
$$

Ogni faccia $A_i$ o $B_i$ incontra il disco centrale in un lato.
$X$ e $Y$ lo incontrano ciascuna in due lati consecutivi. I due
esagoni esterni consecutivi condividono l'arco uscente dal loro
vertice comune sul disco centrale. Chiamiamo questi otto archi
i raggi.

Due facce esterne non consecutive che toccano uno stesso centro
non si incontrano. Se lo facessero, la curva attraverso il centro
e quelle due facce taglierebbe tre archi. Due degli archi tagliati
sul centro sono disgiunti, perciò il taglio non isola un vertice.
Due vicini esclusivi opposti $A_i,B_j$ non possono incontrarsi.
La curva attraverso $A,A_i,B_j,B$ taglierebbe quattro archi,
fra cui $uv$ e i lati $AA_i,BB_j$. Questi ultimi tre archi sono
a due a due disgiunti, perciò ogni sponda deve contenere almeno
tre vertici. Un lato aciclico da quattro archi ne ha due.

Gli estremi esterni dei raggi sono distinti. Un punto comune
di due raggi apparterrebbe a due facce esterne non consecutive.
Le stesse intersezioni escludono contatti fra gli interni dei
tratti esterni di facce diverse. Aggiungendo le otto facce al
disco centrale si ottiene dunque un disco con bordo semplice.
I sei tratti di bordo delle facce $A_i,B_j$ hanno tre archi
ciascuno. Quelli di $X,Y$, dopo i due lati centrali e i due
raggi, ne hanno due ciascuno. Il bordo ha 22 vertici, di cui otto
estremi di raggi e 14 porte. Il disco centrale ne ha dieci.

### Le porte escono tutte dal disco

Un arco esterno fra due porte della stessa faccia esterna sarebbe
parallelo al loro lato comune. Se le porte appartengono a due
facce esterne distinte $F_i,F_j$, entrambe le facce incidenti
all'arco presunto sono esterne al disco e incontrano $F_i$ e
$F_j$ sui rispettivi tratti di bordo.

- Se $F_i,F_j$ sono consecutive, con ciascuna faccia esterna
  $Z$ si può usare la curva attraverso $F_i,F_j,Z$. Il taglio
  di tre archi dovrebbe isolare un estremo del loro raggio
  comune. L'estremo sul disco centrale ha tutte le facce nella
  corona. L'altro estremo ne ha una sola esterna, quindi almeno
  una delle due curve produce un taglio ciclico.
- Se le due facce hanno un centro comune $C$ e sono non
  consecutive, si usa la curva attraverso $C,F_i,Z,F_j$. Il
  lato aciclico da due vertici dovrebbe contenere un estremo di
  ciascuno dei due lati disgiunti tagliati su $C$. Entrambi i
  vertici sarebbero centrali. Gli altri due archi tagliati stanno
  sul bordo esterno e non hanno estremi centrali.
- Per due vicini esclusivi opposti $A_i,B_j$ si usa la curva
  attraverso $A,A_i,Z,B_j,B$. Taglia $uv$, i lati $AA_i,BB_j$
  e due archi del bordo esterno. Un lato aciclico avrebbe tre
  vertici. Dovrebbero essere estremi dei primi tre archi, tutti
  centrali, quindi mancherebbero gli estremi dei due archi del
  bordo esterno.

Nell'ultimo caso resta da escludere un pentagono su una delle
sponde. Se una sponda ciclica ha cinque vertici, per la girth
essi formano un pentagono e ciascuno porta un arco del taglio.
Sia $c$ l'estremo di $uv$ su quella sponda. Il cammino di $A$
da $c$ all'estremo di $AA_i$ nello stesso lato ha un solo arco.
Un vertice intermedio non inciderebbe su alcun arco del taglio.
Lo stesso vale per il cammino di $B$. I due vertici raggiunti
da $c$ sui cammini di $A$ e $B$ hanno ciascuno un raggio, che
non appartiene al taglio. I loro estremi esterni $w,w'$ sono
gli ultimi due vertici del presunto pentagono. Per chiuderlo
servirebbe il lato $ww'$. Sulla faccia $X$ o $Y$ che tocca $c$
c'è già un cammino di due archi fra $w$ e $w'$. Il lato
$ww'$ darebbe un triangolo. La curva da cinque archi sarebbe
quindi un taglio ciclico non banale.

## 2. Certificato e chiusura del blocco

Con 14 gambe le molteplicità dei colori di bordo sono tutte
pari. Ci sono $(3^{14}+3)/4$ parole con i colori distinti per
nome. Le tre monocrome formano un'orbita e tutte le altre
hanno orbita di taglia sei. Restano così 199.291 parole a meno
di rinominare i colori.
Le parole di rango zero ammettono una Tait-colorazione interna.
A ogni livello successivo si aggiungono le parole per cui
esiste una coppia di colori tale che, per ogni accoppiamento
non incrociato delle sue porte, un insieme di scambi raggiunga
un livello precedente. Il controllo finito del blocco dà questi
conteggi per i ranghi da zero a sette.

| Rango | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Parole | 20.261 | 53.432 | 28.033 | 34.191 | 36.337 | 22.218 | 4.809 | 10 |

Una chiusura planare semplice collega le 14 gambe in ordine
ai vertici di un nuovo ciclo $C_{14}$. Ogni chiusura toglie
18 vertici netti. Vale anche per più dischi disgiunti e non
toccanti. I cammini fra porte di un blocco si possono deviare
sul nuovo ciclo, mantenendo la connessione. Per un arco
superstite si prende un ciclo originale che lo contiene e
si deviano così i tratti che entravano nei blocchi. Si ottiene
una passeggiata chiusa che usa quell'arco una sola volta.
L'arco è quindi ancora fuori dai ponti. Ogni lato aggiunto
appartiene al proprio ciclo. L'ordine delle porte preserva
la rotazione fuori dai dischi.

Una colorazione del ridotto consente di ripristinare qualsiasi
blocco del lotto mantenendo chiusi gli altri. Si taglia il suo
$C_{14}$, si legge la parola di parità e si applica il certificato
ai cammini reali nel disco esterno. Tutto il lotto è così
ricostruibile. La visita esplicita, blocco per blocco, può
ripercorrere la stessa parte di mappa molte volte.

## 3. Densità e tagli come alternativa

Siano $h$ il numero di esagoni e $D=\sum_{|F|\ne6}|F|$ il numero
di incidenze dei lati non esagonali. Un esagono è puro se tutti
i suoi vicini sono esagoni. Siano $b$ il numero di esagoni non
puri e $d$ il numero di archi fra un esagono e una faccia di
altra taglia. Si ha $b\le d\le D$. Il numero degli archi fra
esagoni puri è almeno

$$
\frac{6(h-b)-(6b-d)}2
\;\ge\; 3h-\frac{11}2 D
\;=\;\frac32 n-6D .
$$

Infatti il totale delle incidenze di esagoni puri è $6(h-b)$.
Dagli esagoni non puri possono arrivare al più $6b-d$
incidenze verso di loro. L'ultima uguaglianza usa $6h+D=3n$.
Se $D\le(1/4-\varepsilon)n$, ci sono almeno $6\varepsilon n$
archi centrali candidati. Il conteggio vale prima di qualunque
test topologico.

Si scelgono avidamente archi centrali i cui insiemi di estremi
distano più di undici archi. Un vertice di una doppia corona
sta entro quattro passi da un estremo, con al più due passi
sul contorno di un esagono centrale, uno sul raggio e uno fino
a una porta. Anche prima di verificare le
intersezioni, ogni vertice dei dieci esagoni è entro cinque
passi da un estremo. In un cubico ciascuna scelta esclude un
numero costante di altri archi centrali. Si ottiene quindi un
numero lineare di candidati separati, trovabili in tempo
lineare leggendo le rotazioni e le lunghezze delle facce.

Se mancano i tagli corti del §1, tutti questi candidati sono
blocchi e si possono chiudere nello stesso lotto. Più in
generale, ogni anomalia del §1 dà una curva che testimonia
un taglio ciclico di al più quattro archi oppure un taglio
ciclico non banale di cinque. Le facce traversate sono fra i
dieci esagoni del candidato, salvo una faccia esterna $Z$ nei
test di una corda. In $Z$ si disegna il tratto della curva
vicino ai due lati del bordo incidenti alla corda e alla corda
stessa. I candidati separati danno perciò testimoni con archi
tagliati disgiunti e le curve si possono tenere disgiunte.
Almeno metà dei candidati appartiene a una delle due famiglie,
quella dei blocchi o quella dei testimoni di tagli.
Le curve dei tagli possono essere annidate. La loro scelta qui
non controlla le dimensioni delle sponde.

## 4. Quanto si conserva dopo un lotto

Fra le 14 porte della corona ci sono sei intervalli di un
arco e otto di due archi. Un $C_{14}$ sostituisce ogni
intervallo con un solo lato. Le facce esterne rimangono
le stesse con bordi accorciati, e al più otto di esse cambiano
taglia a causa di un blocco. Una faccia esagonale che cambia
taglia contribuisce al più cinque a $D$. Una faccia già non
esagonale può soltanto diminuire il suo contributo. Con il
nuovo $C_{14}$ di una singola chiusura si ha dunque

$$
\Delta n=-18,\qquad \Delta D\le14+8\cdot5=54 .
$$

Su un lotto di $s$ dischi il margine $n-4D$ scende di al
più $234s$. Limitando $s$ a una frazione sufficientemente
piccola del margine iniziale rimane una disuguaglianza di
densità con margine positivo. La chiusura può però creare
nuovi tagli corti e aggiungere facce non esagonali.
Resta da ottenere una regola che controlli la densità su
tutti i ridotti e da ammortizzare le visite bicolori sui lotti.

La soglia $D<n/4$ può già perdersi dopo due chiusure distanti.
Applicando tre volte `expand_face_cycles` al dodecaedro si ottiene
una mappa di 540 vertici con $D=60$. Il controllo delle 2.982
curve corte nella sua rotazione non trova tagli ciclici fino a
quattro archi né tagli non banali da cinque. Le doppie corone ai
semiarchi centrali 60 e 74 hanno distanza dodici fra gli estremi
centrali. Le otto facce accorciate da ciascuna sono esagoni e i due
gruppi sono disgiunti. Dopo le due chiusure si ha $n'=504$ e
$D'=168>n'/4$.
[Generatore dell'espansione facciale](../../ct/experiments/primal_fullerene_replay.py)
