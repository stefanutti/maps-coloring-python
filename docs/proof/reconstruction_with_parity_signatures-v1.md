# Parità dei raccordi e ricerca di un’uscita al pentagono

La [riduzione a Θ](wave_to_theta_from_colored_cycles-v2.md) conserva
le incidenze della mappa. Qui si aggiunge alla traccia un invariante
di parità che permette di ricostruire una colorazione di Tait in
tempo lineare quando la traccia è compatibile. Le tabelle si calcolano
durante la riduzione, da archi ancora senza colori. Si dà inoltre un
test lineare per trovare una preparazione al reinserimento di un
pentagono a partire da un esterno già colorato. Entrambi gli argomenti
lavorano nel primale e partono dalle condizioni ai vertici cubici.

## 1. Tre stati per un arco compresso

Si distingue un matching perfetto $M$ dal suo 2-fattore complementare
$F$. Una volta ottenuto $M$ con tutti i cicli di $F$ pari, si può
colorare $M$ con un colore e alternare gli altri due sui cicli.
Durante la riduzione, per ogni arco corrente si conserva un insieme
di tre stati possibili delle sue espansioni.

| Stato | Incidenze ai due estremi | Informazione conservata |
| --- | --- | --- |
| $M$ | Entrambe nel matching | Le eventuali componenti chiuse di $F$ nell’espansione sono pari |
| $F_0$ | Entrambe nel fattore | Il cammino di $F$ fra gli estremi si espande in un numero pari di archi |
| $F_1$ | Entrambe nel fattore | Il cammino di $F$ fra gli estremi si espande in un numero dispari di archi |

Anche per $F_0$ e $F_1$ si richiede che gli eventuali cicli di
$F$ già chiusi nell’espansione siano pari. Gli estremi descrivono
le incidenze che l’arco corrente rappresenta. Frammenti diversi
possono incontrarsi nei vertici ripristinati. Le regole qui sotto
assegnano esattamente un’incidenza $M$ e due $F$ a ciascuno di quei
vertici. Un arco originale ha gli stati $M$ e $F_1$.

### Regole di composizione

**Fusione con due raccordi distinti.** Si accetta lo stato $M$
per l’arco cancellato e si registra un suo testimone. I due
segmenti raccordati a ciascun estremo devono essere entrambi
$F$, con parità $p,q$. Il raccordo ammette lo stato $F_{p+q}$,
con somma modulo due. Se un insieme di stati è vuoto, quella
mossa è incompatibile con questa scelta di regole.

**Digono.** Si considerano i due archi esterni e i due archi
paralleli fra i vertici soppressi.

- Se entrambi gli archi esterni sono $M$, i due paralleli sono $F$.
  Formano un ciclo che deve avere parità zero. I loro stati devono
  quindi avere la stessa parità. L’arco sostitutivo è $M$.
- Se entrambi gli archi esterni sono $F$, un parallelo è $M$ e
  l’altro è $F$. L’arco sostitutivo è $F$ con la somma delle
  parità dei tre pezzi del cammino.

Le due possibilità esauriscono le assegnazioni di matching ai
due vertici di un digono. Per ogni stato di uscita basta conservare
una combinazione testimone degli stati dei pezzi.

### Invariante al ritorno

A $\Theta$ si sceglie un arco con stato $M$ e due con stati $F$
di uguale parità. Si invertono le mosse leggendo i testimoni.
Ad ogni stadio **ogni ciclo del fattore ha somma zero delle
parità registrate sui suoi archi**. Il ciclo iniziale ha somma
zero. Una fusione invertita scompone ciascuna parità nella somma
delle parità dei suoi segmenti. Un digono invertito fa lo stesso
oppure crea un nuovo ciclo la cui somma è zero. Ai vertici
ripristinati le incidenze hanno sempre una $M$ e due $F$.

La lunghezza di un ciclo intermedio può essere dispari. L’invariante
riguarda la lunghezza **dopo l’espansione**. Quando tutte le
incidenze sono tornate quelle iniziali, ogni arco di $F$ ha
parità uno. I cicli sono dunque tutti pari. Si alternano i due
colori una volta sola a questo punto. La prova dà una colorazione
finale anche quando lo stato intermedio è soltanto simbolico.

Nel prisma triangolare sui cicli $(0,1,2)$ e $(3,4,5)$ si
cancella prima la traversa $0$–$3$. Nei due digoni prodotti,
il raccordo ha stato $F_0$ e il lato originale ha stati
$M,F_1$. Si sopprime il digono superiore. Il suo stato $M$
è escluso, perché richiederebbe di chiudere insieme un
$F_0$ e un $F_1$. Lo stato $F_0$ rimane disponibile usando
nel matching il lato originale $1$–$2$. A $\Theta$ si sceglie
come $M$ il lato originale $4$–$5$. I due altri archi hanno
stato $F_0$. Il matching ottenuto contiene $0$–$3$, $1$–$2$
e $4$–$5$, e il suo complemento è un ciclo di sei archi.

La tabella di ogni mossa ha dimensione costante e ogni frammento
viene letto una volta al ritorno. Il costo è $O(n)$ in tempo e
spazio, data la traccia di $O(n)$ mosse. In particolare si possono
evitare i mezzi scambi espliciti, anche se sono noti e corretti.

### Perché anche mezzi scambi già noti possono costare troppo

Si dispongano lungo un ciclo quattro blocchi $U,P,V,Q$, ciascuno
di $k$ vertici, con $k$ multiplo di quattro. Si disegnino all’interno
le $k$ corde annidate che accoppiano $U$ con $V$ in ordine inverso.
In $P$ e $Q$ si prendano gruppi consecutivi di quattro vertici.
In ogni gruppo si colleghino il primo al terzo all’interno del
ciclo e il secondo al quarto all’esterno. Le corde formano un
matching e danno un cubico piano semplice con un ciclo hamiltoniano.

Si cancellino prima le $k$ corde fra $U$ e $V$, sopprimendo gli
estremi. Tutte le mosse sono sicure, perché il ciclo accorciato
resta hamiltoniano. Al ritorno, ciascuna delle $k$ corde esige un
mezzo scambio su uno dei due tratti fra i suoi estremi se si
scrivono i colori dopo ogni passo con la coppia fissata. Entrambi
i tratti contengono ancora un blocco di $k$ vertici, $P$ oppure
$Q$. Si ottengono $\Omega(k^2)$ scritture su una mappa di $4k$
vertici. L’invariante di parità evita quelle scritture.

## 2. Scelta della traccia per il fattore

Le regole sono esatte per una traccia data che usa un solo matching
nel modo descritto. Se una soluzione compatibile esiste, la sua
proiezione fornisce uno stato a ogni frammento. Se la tabella
terminale accetta, il ritorno costruisce una soluzione. Questo
permette di scartare mosse durante una riduzione senza attribuire
in anticipo nomi ai colori.

**Esistenza condizionata.** Dato un 2-fattore pari, esiste sempre
una traccia accettata di sole fusioni singole. Per vederlo,
si contraggono i cicli del fattore in un quoziente $H$.
Gli archi di $H$ provengono dal matching. I ponti fra cicli
coincidono con i ponti del quoziente. Una corda del matching
diventa un cappio di $H$ e si può cancellare finché si lascia
almeno un arco a $\Theta$. Un vertice di grado due rappresenta
un digono, che si può sopprimere. I raccordi del fattore
conservano la discendenza di ciascun ciclo, anche quando una
singola cancellazione ne cambia la parità corrente.

Se $H$ ha più di un vertice, è privo di cappi e ha grado minimo
tre, esiste un arco fuori da tutti i tagli di ampiezza due.
Quando tali tagli esistono, si scelga una loro sponda $S$ di
cardinalità minima. Il grado minimo tre implica che $S$ ha un
arco interno. Se un arco interno attraversasse un altro taglio
di ampiezza due con sponda $U$, si scelga il lato $U$ che esclude
un vertice fissato fuori da $S$. I tagli di $S\cap U$ e $S\cup U$
sono entrambi non banali e hanno ampiezza complessiva al più
quattro per submodularità. Ciascuno ha ampiezza almeno due,
perché $H$ è senza ponti. Allora $S\cap U$ è una sponda più
piccola, una contraddizione. Si cancella quindi un arco interno
a $S$. Nel caso senza tagli di ampiezza due va bene qualsiasi
arco. Il quoziente resta connesso e senza ponti dopo la
cancellazione. I suoi due estremi mantengono grado almeno due,
quindi entrambi i cicli raccordati sopravvivono.

Nel primale si ottiene ogni volta una riduzione di due vertici.
Il matching e il fattore originali forniscono gli stati della
traccia, comprese le parità che rendono pari le espansioni dei
digoni. L’ipotesi di partenza di questo argomento è precisamente
il fattore pari. Il problema costruttivo è scegliere una traccia
compatibile dalla sola mappa, oppure ammettere mosse che cambiano
il matching conservando un invariante altrettanto calcolabile.

### Un conflitto terminale dopo mosse tutte ammesse localmente

Si uniscano due copie di $K_4$ su $(0,1,2,3)$ e $(4,5,6,7)$
togliendo $0$–$1$ e $4$–$5$ e aggiungendo $0$–$4$ e $1$–$5$.
Si cancelli $6$–$7$. I due raccordi sono paralleli $4$–$5$,
entrambi con il solo stato $F_0$. Si cancelli $1$–$3$.
Si ottengono un raccordo $2$–$5$ e uno $0$–$2$, anch’essi
$F_0$. Rimane il digono fra $0$ e $2$. Nella sua riduzione
lo stato $M$ dell’arco sostitutivo è escluso dal raccordo
esterno $2$–$5$, che deve essere $F$. Si può invece usare
il lato originale $0$–$2$ come $M$, ottenendo un terzo arco
$4$–$5$ con stato $F_1$. Tutte le tabelle locali erano
non vuote. A $\Theta$ gli stati sono $F_0,F_0,F_1$ e
manca un arco con stato $M$. Il filtro locale va dunque
accompagnato da una regola di scelta che preservi una
possibilità di chiusura.

### Verifiche sulla traccia

| Input e scelta della traccia | Esito |
| --- | --- |
| 156 tracce a orecchie su sette mappe piccole, un arco orientato iniziale per traccia | 76 colorazioni. Negli altri 80 casi la tabella rileva l’incompatibilità |
| 151 mappe oracolo, usando solo le coppie di estremi per la traccia a orecchie | 151 conflitti sullo stato $M$ dell’arco cancellato, alla mossa 2–83, mediana 8 |
| Tre mappe della famiglia hamiltoniana sopra, con il ciclo hamiltoniano protetto | Colorazione verificata a 1.600, 16.000 e 64.000 vertici |

Sulle sette mappe piccole ho confrontato ogni esito con
l’enumerazione indipendente dei matching con complemento pari
e la loro proiezione sulla traccia. Sulle tre mappe hamiltoniane
il ciclo protetto viene dalla costruzione e le tabelle ricevono
solo estremi. Il prototipo verifica i tre colori a ogni vertice.

Da `ct/`, per ripetere il controllo sulle 151 tracce

```bash
../.venv/bin/python experiments/parity_factor_trace.py \
  maps_3000_maps_of_8000_faces.colored.planar
```

## 3. Pentagono, un test lineare per una preparazione interna

Per un altro tipo di mossa si può adottare un invariante dinamico
sull’esterno del pezzo. Riprendiamo il problema a cinque terminali
della [v4](reconstruction_from_even_waves-v4.md). Il pezzo esterno
arriva già colorato propriamente. Numeriamo i terminali in ordine
circolare e sommiamo i loro colori in $\mathbb F_2^2$. La somma
è zero, perciò le molteplicità sono $3,1,1$. La firma registra
le posizioni dei due singoli.

Per chiudere il pentagono basta scegliere un colore iniziale
per il ciclo che eviti i valori delle somme parziali dei terminali.
Con i singoli adiacenti, una parola canonica è $BCAAA$ e le somme
parziali occupano tre valori. Con i singoli a distanza due, la
parola $BACAA$ usa tutti e quattro i valori nelle somme parziali.
La condizione esatta per chiudere è dunque l’adiacenza.

Da una diagonale, uno scambio sul cammino fra un singolo e un
terminale del colore ripetuto muove quel singolo e lascia fisso
l’altro. Si possono provare entrambi i cammini. Quando entrambi
portano a un’altra diagonale, serve informazione che guardi
all’interno del pezzo. I colori e gli appaiamenti al bordo
sono ancora sufficienti per descrivere l’uscita desiderata.
Per scoprire che cosa cambia con una preparazione si registra
anche l’ordine in cui i cammini e i cicli incontrano gli archi
del ciclo da scambiare.

**Lemma.** Dall’esterno attualmente colorato si può decidere
in tempo e spazio lineari se esiste **un singolo ciclo interno
di Kempe** il cui scambio permetta subito un cammino che porti
la firma da diagonale ad adiacente. In caso positivo si
ricostruiscono lo scambio, il cammino e i colori del pentagono.

*Dimostrazione.* Fissiamo la coppia dello scambio interno
$\{X,Y\}$ e una coppia da controllare $\{X,Z\}$, diversa
dalla prima. Uno scambio su un ciclo interno $\Gamma$ di
$\{X,Y\}$ toglie al sottografo $\{X,Z\}$ gli archi $X$
di $\Gamma$ e gli aggiunge gli archi che erano $Y$ di
$\Gamma$. Gli archi $Z$ sono invariati. Ogni vertice di
$\Gamma$ compare una volta fra gli estremi degli archi tolti
e una volta fra quelli aggiunti.

Si percorre ciascun cammino o ciclo originario di $\{X,Z\}$.
Per ogni $\Gamma$ si raccolgono in ordine soltanto gli archi
$X$ che appartengono a $\Gamma$. Due tagli successivi
determinano un segmento superstite. Su un ciclo si include il
segmento fra l’ultimo taglio e il primo. Su un cammino si
includono i due segmenti fino ai terminali. Sostituendo
ciascun segmento con un collegamento fra i suoi estremi e
aggiungendo gli archi nuovi di $\Gamma$, si ottiene
esattamente il nuovo appaiamento dei terminali interessati.
I terminali di un cammino senza tagli conservano il loro
appaiamento.

Per una coppia fissata gli $\Gamma$ sono disgiunti. La
scansione attribuisce ogni arco tagliabile a una sola lista.
La somma delle dimensioni di tutti i grafi di raccordo è
$O(n)$. Le liste si possono costruire con vettori indicizzati
per ciclo e per occorrenza orientata. Le combinazioni delle
coppie sono in numero costante. Si sceglie il primo
testimone secondo l’ordine fisso dei colori e degli archi.
La verifica è equivalente a fare davvero ogni scambio e
ripercorrere ogni volta i cammini, evitando di visitare
più volte tutti i segmenti intatti. $\square$

Quando il test fallisce, il prototipo può muovere il primo
singolo della diagonale orientata $\{i,i+2\}$ lungo il suo
cammino. Se i due cammini diretti erano bloccati, la nuova
firma è $\{i+2,i+4\}$. Su quel nuovo stato si ricalcolano
gli appaiamenti effettivi. Questa è una rotazione di firma
realizzata con un cammino del primale.

### Verifiche sugli oracoli

Per preparare ogni caso ho scelto una finestra di quattro
lati consecutivi in una faccia dell’oracolo. Suddividendo
il primo e il quarto e unendo i due nuovi vertici si
ottiene un pentagono. Il suo esterno eredita una colorazione
propria dall’oracolo. Ho provato fino a 40 finestre per mappa
per scegliere la prima firma diagonale con entrambi i cammini
diretti bloccati.

| Esito sulla finestra selezionata | Mappe |
| --- | ---: |
| Cammino diretto già disponibile | 1 |
| Ciclo interno e poi cammino, senza rotazione | 130 |
| Una rotazione e poi cammino diretto | 15 |
| Una rotazione, ciclo interno e poi cammino | 5 |

Ogni esito positivo include il controllo esplicito dei colori
dei cinque lati reinseriti e delle incidenze nell’esterno.
Ho confrontato 11.112 appaiamenti previsti con quelli ottenuti
applicando materialmente lo scambio e ripercorrendo il cammino,
sulle righe 1–2 e 100–106. Nella mappa 1 la rotazione apre
un cammino di 30 archi. Nella mappa 2 uno scambio su un
ciclo interno di 464 archi apre invece un cammino di 3.122
archi. Quest’ultimo caso fa vedere perché contare gli
scambi e contare le visite agli archi sono due misure distinte.
Fra le prime 700 finestre valide della mappa 1 ho controllato
anche tutte le 95 diagonali con entrambi i cammini bloccati.
In 80 casi è bastato il ciclo interno prima del cammino.
Negli altri 15 è bastata una rotazione seguita dal cammino.

Da `ct/`, per ripetere questi due controlli

```bash
../.venv/bin/python experiments/pentagon_kempe_exit.py \
  maps_3000_maps_of_8000_faces.colored.planar --rotations 1
../.venv/bin/python experiments/pentagon_kempe_exit.py \
  maps_3000_maps_of_8000_faces.colored.planar --first 1 --last 2 --check-predictions
```

## 4. Condizioni per una prova generale in tempo lineare

Le tabelle a tre stati risolvono il ritorno per la traccia
compatibile, incluso il costo ammortizzato. Serve un lemma
che scelga mosse ammissibili per quello stato, oppure una
regola che possa cambiare matching quando un arco perde
lo stato $M$. Il filtro locale individua il conflitto prima
di qualsiasi attribuzione di colori.

Il test a cinque terminali risponde a una domanda esatta
sulla colorazione corrente. Per usarlo come passo generale
occorre dimostrare quale configurazione inevitabile assicura
l’uscita, con un limite sul numero di rotazioni o una misura
che diminuisca. Inoltre un test lineare per ciascun
pentagono dà tempo lineare per tutta la risalita solo
se si limita la somma degli esterni visitati, oppure si
mantengono aggiornati gli appaiamenti lungo la traccia con
costo ammortizzato costante. Le frequenze osservate
selezionano casi da studiare per quei lemmi.
