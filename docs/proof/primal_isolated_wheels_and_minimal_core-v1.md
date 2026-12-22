# Ruote di esagoni e vincoli sul nucleo minimo nel primale

La corona di un pentagono circondato da cinque esagoni si può
sostituire con cinque raccordi. Per una corona tutta esagonale
si hanno sei raccordi e il reinserimento è diretto. Queste mosse,
insieme alle corone con un settore grande omesso, escludono un
ipotetico controesempio minimo con meno di cinque facce grandi.
Le prove usano le rotazioni e i tagli della mappa cubica.

## 1. I raccordi all'interno dei settori

Il centro è un ciclo di $d$ lati, con $d=5$ o $6$, e ogni settore
esterno è un esagono. Il contorno è un ciclo di $3d$ lati.
Fra due raggi consecutivi ci sono due porte, distanti un lato.
Le porte di settori consecutivi distano due lati. La chiusura
cancella tutta la corona e collega le due estremità esterne
di ogni settore con un arco. La chiusura elimina $4d$ vertici.

Per il centro pentagonale, l'esterno è connesso e i cinque nuovi
archi coprono tutti i ponti esterni in un nucleo senza tagli
ciclici da due a quattro archi. Il punto geometrico è che un
intervallo di quattro porte allineato a due coppie, insieme al
suo pezzo esterno, darebbe altrimenti una sponda ciclica separata
da quattro archi. [Prova completa della chiusura](isolated_pentagon_cap_geometry-v1.md)

Per il centro esagonale si escludono anche i tagli ciclici non
banali da cinque archi, cioè quelli in cui nessuna sponda è un
pentagono. Se l'esterno fosse disconnesso, una sua componente
avrebbe un intervallo contiguo di al più sei porte. Infatti la
partizione non incrociata in almeno due componenti ha almeno due
blocchi contigui, come nella prova pentagonale. Una componente
così esposta non può essere un albero. Un albero con due gambe
sarebbe vuoto, uno con tre sarebbe un vertice, e con quattro o
più avrebbe almeno due foglie. In questi ultimi casi due gambe
consecutive su una foglia chiuderebbero un ciclo di al più
quattro lati. Al più una foglia può usare la coppia ai due
estremi dell'intervallo, che è la sola coppia consecutiva
nella componente ma separata dalle altre porte.

Aggiungendo alla componente il tratto di bordo fra le sue porte
si ottiene allora una sponda ciclica. Con al più cinque porte
il taglio attraversa due archi del bordo e al più due raggi.
Con sei porte ne attraversa al più cinque in tutto. Nel caso
da cinque archi la sponda contiene più di cinque vertici e
l'altra contiene il ciclo centrale di sei vertici. Sono tutti
tagli esclusi. L'esterno è perciò connesso.

Se un ponte esterno restasse dopo la chiusura, una sua sponda
occuperebbe un intervallo di quattro o sei porte interamente
appaiate. La sponda è ciclica, perché l'esterno connesso è senza
foglie. Aggiungendo il tratto di bordo, il taglio attraversa
il ponte, due archi del bordo e rispettivamente uno o due raggi.
Ne risulta un taglio ciclico da quattro o un taglio ciclico non
banale da cinque. Infine un arco nuovo sta su un ciclo grazie
alla connessione dell'esterno. Le porte appaiate hanno estremi
esterni distinti, altrimenti ci sarebbe un triangolo. La
chiusura è quindi cubica, sferica e senza ponti o cappi.

## 2. Il reinserimento dei due tipi di ruota

Sia $x_i$ il colore comune alle due gambe del settore $i$ nel
ridotto. Cerchiamo colori $t_i$ con $t_i\ne t_{i-1}$ e
$t_i\ne x_i$. Mettiamo $t_i$ sul lato $i$ del ciclo centrale e
sui due lati estremi del percorso esterno del settore. Il lato
in mezzo riceve $t_i\oplus x_i$. Il raggio fra i settori $i-1$
e $i$ riceve $t_{i-1}\oplus t_i$. Tre colori distinti incidono
in ciascun vertice.

Se gli $x_i$ variano, le liste dei due colori ammessi per i $t_i$
variano. Iniziamo in una posizione la cui lista differisce da
quella precedente. Scegliamo il colore che manca in quella
precedente e procediamo sul ciclo evitando il colore appena
usato. L'ultima posizione è quella la cui lista esclude il primo
colore scelto, quindi la chiusura è propria. Se gli $x_i$ sono
uguali, basta alternare i due colori rimasti quando $d=6$.
La ruota esagonale si reinserisce sempre con lavoro costante
e zero visite di Kempe esterne.

### La sola parola da riparare per il pentagono

Con cinque coppie, a meno di permutazioni, si hanno 41 parole
imposte dal cap. Quaranta si estendono col procedimento appena
descritto. La parola uniforme richiede una riparazione. Per
verificarla bastano otto rappresentanti, usando rotazioni di
due porte e riflessioni che conservano le coppie del cap.

| Rango | Parola | Coppia da scambiare |
|---:|:---|:---:|
| 1 | `1111233332` | $2,3$ |
| 1 | `1112211313` | $1,2$ |
| 1 | `1122112332` | $2,3$ |
| 1 | `1111122212` | $1,2$ |
| 2 | `1112233313` | $2,3$ |
| 3 | `1112222331` | $1,2$ |
| 4 | `1111122221` | $1,3$ |
| 5 | `1111111111` | $1,3$ |

Per ogni riga si enumerano gli accoppiamenti non incrociati dei
terminali nella coppia scelta. Su almeno un sottoinsieme dei
cammini, lo scambio porta o a un'estensione diretta o a una
simmetria di un rango minore della tabella. L'estensione diretta
si può controllare provando i colori sui cinque lati centrali.
Questi fissano i raggi. Sul bordo esterno basta provare un
colore iniziale e applicare lo XOR in sequenza con le gambe e
i raggi. Il verificatore calcola il rango zero anche con una
seconda enumerazione direttamente sugli archi.

Il controllo esaustivo più ampio assegna un rango a 1.241 delle
2.461 parole di parità. Fra i 42 accoppiamenti planari delle dieci
porte quello settoriale è l'unico per cui tutte le parole del
ridotto hanno rango. Sul caso uniforme con accoppiamento iniziale
sfavorevole la risalita di prova usa tre giri. La prova principale
usa il limite di cinque giri della tabella, per qualunque esterno.
[Certificato e riproduttore](../../ct/experiments/primal_isolated_pentagon.py)

Da `ct/` si ripetono il certificato e le risalite. Per il centro
pentagonale sono verificati ridotti da 60 a 40, da 180 a 160,
da 540 a 520 e da 1.620 a 1.600 vertici. Per quello esagonale
sono verificati ridotti da 180 a 156, da 540 a 516 e da 1.620
a 1.596 vertici. Ogni ridotto è colorato da Θ con le regole già
certificate. Si controllano poi tutti gli archi della mappa
iniziale.

```bash
../.venv/bin/python experiments/primal_isolated_pentagon.py
```

## 3. Raccordo dei tagli da cinque archi

Per un taglio ciclico non banale da cinque archi, ciascuna sponda
connessa ha almeno sette vertici. In assenza di tagli ciclici
più corti ha attacchi distinti e nessun ponte interno. Si chiude
la prima sponda con un pentagono. Da una colorazione di questo
ridotto si parte da una coppia adiacente di posizioni con colori
rari. Al più quattro visite di cammini producono tutta la tabella
di una chiusura planare per la seconda sponda. La chiusura è un
pentagono, un vertice con un raccordo, oppure un albero di tre
vertici. Qualunque Tait-colorazione della seconda chiusura
fornisce perciò una parola già disponibile sulla prima sponda.
Si usano **due sole colorazioni di grafi più piccoli**, senza
tentare più volte la colorazione della stessa sponda. Il costo
del raccordo è lineare localmente. La somma su un albero di
tagli richiede ancora un argomento di ammortamento.
[Raccordo e prova senza duale](primal_five_edge_cut-v1.md)

## 4. Conteggio nel possibile controesempio minimo

Le facce di due, tre o quattro lati sono riducibili. La
minimalità permette inoltre di escludere i tagli ciclici sotto
cinque archi e quelli non banali da cinque. Il nucleo ha così
girth almeno cinque. Ogni pentagono e ogni esagono deve avere
un vicino grande. Se non ne avesse, una corona con un pentagono
vicino avrebbe il certificato a ranghi delle corone. Altrimenti
avrebbe solo esagoni intorno e varrebbero i §1–2.
[Pulizia delle facce piccole](choosing_primal_reduction_restarts-v1.md#2-la-pulizia-ripetuta-come-riduzione-per-facce-intere)

Vale anche la seguente esclusione. Una faccia di taglia cinque
o sei con un solo vicino grande e almeno tre vicini pentagonali
fornisce una corona riducibile dopo aver omesso il settore
grande. Le incidenze della corona omessa sono il ciclo centrale
e un cammino con tratti da due o tre lati verso i settori
rimasti. I ranghi sono verificati da due enumeratori indipendenti
del rango zero. Ci sono tre casi per il centro pentagonale e
dieci per il centro esagonale, a meno di riflettere il cammino.
Il cap a ciclo sulle sue gambe ha meno vertici del blocco e
conserva l'assenza di ponti, perché collega tutte le gambe in
ordine attorno al disco.
[Certificatore delle corone parziali](../../ct/experiments/primal_five_pentagons.py)

Siano $r$ il numero di facce grandi, $p$ quello dei pentagoni
e $z$ quello degli esagoni. Sia $d$ il numero di incidenze fra
pentagoni e facce grandi oltre alla prima di ogni pentagono.
Sia $q$ il numero di lati delle facce grandi che incontrano una
faccia diversa da un pentagono e sia $b$ il numero di quelli
verso un'altra faccia grande, contati dalle due parti. Eulero dà

$$p=12+\sum_{H\text{ grande}}(|H|-6),\qquad d+q=6r-12.$$

Almeno $p-d$ pentagoni hanno un solo vicino grande. Ciascuno
incontra almeno due esagoni, per l'esclusione della corona con
tre pentagoni. Un esagono con un solo vicino grande tocca al più
due pentagoni per la stessa esclusione. Se ha $h\ge2$ vicini
grandi, tocca al più $6-h\le2h$ pentagoni. Contando i lati comuni
fra pentagoni ed esagoni si ottiene

$$2(p-d)\le 2(q-b),\qquad p\le6r-12-b.$$

Poiché $p\ge12+r$, segue **$r\ge5$**. Si ha inoltre $z\le q-b$,
perché ogni esagono tocca una faccia grande. Per $r=5$, $p$ vale
17 o 18, $b=0$ e la mappa ha al più 78 vertici. Le facce grandi
sono cinque eptagoni, oppure quattro eptagoni e un ottagono.

Infine, la relazione che unisce facce grandi a distanza al più
sei non può essere una foresta. Se lo fosse, il grafo dei
vertici esterni a tutte le facce grandi sarebbe connesso.
Ogni faccia piccola lo incontrerebbe. In un vertice esterno,
le tre facce incidenti sono piccole e ciascuna tocca una faccia
grande. Ogni coppia di facce grandi così raggiunte dista al più
quattro, dunque al più due facce grandi sono raggiunte in
quel vertice. Non può essere una sola, perché al più due
facce della corona di una stessa faccia grande si incontrano
in un vertice esterno alla faccia centrale.

Lungo un arco fra due vertici esterni, le due facce incidenti
all'arco toccano facce grandi. Se alle estremità cambiassero
le coppie di facce grandi, le due facce incidenti dovrebbero
entrambe essere vicine dell'unica faccia grande comune. Ma due
facce della sua corona si toccano solo lungo un raggio che
ha un estremo sulla faccia grande. Dunque la coppia resta la
stessa nel grafo connesso dei vertici esterni. Ogni faccia
grande ha almeno un vicino piccolo, perché due vicini grandi
consecutivi intorno a essa creerebbero un triangolo nella
relazione di vicinanza. Tutte le facce grandi dovrebbero quindi
appartenere alla stessa coppia, contro $r\ge5$.
[Connessione fuori dalle facce grandi nella foresta](primal_short_strips_and_five_ports-v1.md#1-propagazione-quando-le-facce-grandi-formano-una-foresta)

La corona attorno a un eptagono o a un ottagono esclude il caso
con cinque facce grandi. Il deficit agli estremi dei lati fra
facce grandi e le corone con un settore omesso escludono anche
il caso con sei. Per chiudere l'induzione restano i nuclei con
almeno sette facce grandi e una relazione di vicinanza che
contiene un ciclo.
[Cinque facce grandi](primal_five_large_faces-v1.md) · [Sei facce grandi](primal_six_large_faces-v1.md)

La riduzione a cinque porte dà tracce lineari nei nanotubi e
negli alberi di dodecaedri. Resta da stabilire un criterio di
scelta per tutti i nuclei.
[Scelta della traccia negli alberi di dodecaedri](primal_branched_pentagonal_caps-v1.md)
