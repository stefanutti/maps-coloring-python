# Esclusione del nucleo minimo con cinque facce grandi

Una mappa cubica sferica connessa, senza cappi né ponti, che sia
un controesempio di ordine minimo alla colorabilità di Tait deve
avere almeno sei facce di taglia superiore a sei. Nel caso di cinque
facce grandi, Eulero e le riduzioni precedenti forzano una corona
attorno a un eptagono o a un ottagono. La sostituzione con un ciclo
più piccolo si sceglie dalla rotazione. Il reinserimento è certificato
per tutte le parole di bordo ammesse dalla parità.

## 1. La corona forzata

Sia $G$ un ipotetico controesempio con il minimo numero di vertici
fra tutte le mappe della classe. Usiamo le riduzioni già dimostrate per
le facce da due a quattro lati, i tagli ciclici di meno di cinque archi
e quelli non banali da cinque. Con $r$ facce grandi, $p$ pentagoni
e $b$ incidenze lungo lati comuni fra facce grandi, contate da
entrambe le parti, il conteggio precedente dà

$$p=12+\sum_{H\,\mathrm{grande}} (|H|-6),\qquad p\le 6r-12-b.$$

In $G$ ogni pentagono tocca una faccia grande. Per $r=5$ si ha
$17\le p\le18-b$. Poiché $b$ è pari, $b=0$. Quindi le
facce grandi sono a due a due non adiacenti e le loro taglie sono
$(7,7,7,7,7)$ o $(7,7,7,7,8)$.
[Conteggio e ipotesi del nucleo minimo](primal_isolated_wheels_and_minimal_core-v1.md#4-conteggio-nel-possibile-controesempio-minimo)

Le incidenze fra pentagoni e facce grandi sono almeno $p\ge17$.
Nel primo profilo qualche eptagono ha almeno quattro pentagoni
vicini, perché cinque eptagoni con al più tre ciascuno darebbero al
più 15 incidenze. Nel secondo profilo scegliamo ancora un eptagono
con almeno quattro pentagoni vicini, se esiste. Altrimenti i quattro
eptagoni forniscono al più 12 incidenze e l'ottagono ne fornisce
almeno $18-12=6$. Tutti gli altri vicini del centro scelto
sono esagoni. Le facce della corona sono distinte, poiché due
lati fra le stesse facce darebbero un taglio di due archi.

## 2. Riduzione con un ciclo sulle porte

Sia $d\in\{7,8\}$ la taglia del centro e siano $s_i\in\{5,6\}$
le taglie dei settori in ordine. La corona contiene un ciclo centrale
di $d$ vertici, un ciclo esterno il cui tratto $i$ ha
$\ell_i=s_i-3$ lati, e un raggio a ciascun estremo dei tratti.
La geometria segue dalle curve che attraversano tre o quattro archi
e vale per entrambe le taglie del centro. La corona riempie un disco
e nessuna corda congiunge due sue porte passando per l'esterno.
[Geometria della corona nel primale](primal_fullerene_coverage-v1.md#1-scelta-e-geometria-della-corona)

Posto $L=\sum_i\ell_i$, i vertici della corona sono $d+L$.
Le porte, cioè i vertici del contorno con un arco verso l'esterno,
sono $k=L-d$. Togliamo i vertici della corona e aggiungiamo un
ciclo di $k$ vertici nel disco. Ogni suo vertice riceve, in
ordine ciclico, esattamente una delle gambe rimaste. La nuova mappa
è sferica, cubica e ha $2d$ vertici in meno.

Ogni componente esterna ha almeno due gambe, perché $G$ è senza
ponti. Il ciclo aggiunto collega tutte le componenti. Se un arco
era un ponte interno di una di esse, da entrambi i lati si trova
una gamba, sempre per l'assenza di ponti in $G$. Il nuovo ciclo
offre un percorso alternativo fra quei lati. Una gamba stessa sta
su un ciclo, usando una seconda gamba della stessa componente.
Anche gli archi del nuovo contorno stanno su un ciclo. Non si
creano cappi perché i vertici aggiunti sono distinti e $k\ge7$.
La minimalità di $G$ dà una Tait-colorazione del ridotto.

## 3. Certificato del reinserimento

Togliamo il ciclo aggiunto mantenendo i colori delle gambe sul
lato esterno. Il conteggio delle incidenze di ogni colore dà
molteplicità congruenti a $k$ modulo due. Per una coppia di colori,
i cammini fra le gambe in quei colori sono disgiunti nel disco
esterno alla corona. Le loro estremità si accoppiano senza
incroci. Questo vale anche con più componenti esterne.

Normalizziamo una parola di bordo rinominando i colori in ordine
di prima comparsa. Chiamiamo $D_0$ l'insieme delle parole che si
estendono oltre le gambe usando i soli archi della corona. Per
costruire $D_{t+1}$ aggiungiamo a $D_t$ una parola $w$ se
esiste una coppia di colori per cui ogni accoppiamento non
incrociato ammette un sottoinsieme di cammini da scambiare con
esito normalizzato in $D_t$. Il rango è il primo indice $t$
per cui $w\in D_t$. In risalita l'accoppiamento reale è uno
di quelli verificati e gli scambi su cammini disgiunti abbassano
il rango. Si sceglie una coppia e poi un sottoinsieme in ordine
fissato. Al rango zero si colorano gli archi della corona.

### Controllo del rango zero per liste

Rappresentiamo i colori con i tre elementi non nulli di
$\mathbb F_2^2$. Sia $x_i$ il colore del lato $i$ del
centro. Il raggio che precede il settore $i$ ha colore
$x_{i-1}\oplus x_i$. Se $w_0,\ldots,w_{k-1}$ è la
parola delle gambe, poniamo $S_j=\bigoplus_{h<j} w_h$, con
$S_0=S_k=0$. Numeriamo le porte a partire dal primo settore
e poniamo $a_i=\sum_{h<i}(\ell_h-1)$.

Per un parametro $\lambda\in\mathbb F_2^2$, i colori dei lati di
bordo del settore $i$, in ordine, sono

$$x_i\oplus\lambda\oplus S_j,
  \qquad j=a_i,a_i+1,\ldots,a_i+\ell_i-1.$$

Infatti, a ogni porta il colore del lato successivo è quello
precedente sommato al colore della gamba. Attraversare un raggio
cambia $x_{i-1}$ in $x_i$ e lascia lo stesso valore di $S_j$.
Il primo lato del bordo determina $\lambda$ dato $x_0$, quindi la
formula rappresenta ogni possibile estensione.

Per ciascuno dei quattro valori di $\lambda$ si prova a colorare
il ciclo centrale con $x_i\ne x_{i-1}$. La lista del settore
$i$ si ottiene escludendo dai tre colori i valori
$\lambda\oplus S_j$ per gli indici della formula. Fissato
il primo colore, basta propagare quali colori della lista
successiva differiscono da almeno un colore raggiungibile e
controllare l'ultimo contro il primo. Quando la prova riesce,
nessun arco ha colore zero. Le tre incidenze a ogni vertice
sommano a zero, dunque sono tutte distinte.

### Esito del controllo di tutte le parole

La tabella contiene i 15 casi sufficienti al §1, a meno di
rotazioni e riflessioni dei settori. Il test esamina tutte le
parole normalizzate di parità ammessa. Ogni riga raggiunge
tutte le parole al rango massimo riportato.

| Centro | Settori in ordine | Porte | Parole | Rango zero | Rango massimo |
|---:|:---|---:|---:|---:|---:|
| 7 | `5555555` | 7 | 91 | 84 | 1 |
| 7 | `5555556` | 8 | 274 | 160 | 2 |
| 7 | `5555566` | 9 | 820 | 348 | 3 |
| 7 | `5555656` | 9 | 820 | 347 | 3 |
| 7 | `5555666` | 10 | 2.461 | 717 | 4 |
| 7 | `5556556` | 9 | 820 | 355 | 3 |
| 7 | `5556566` | 10 | 2.461 | 749 | 4 |
| 7 | `5565566` | 10 | 2.461 | 747 | 4 |
| 7 | `5565656` | 10 | 2.461 | 774 | 4 |
| 8 | `55555555` | 8 | 274 | 141 | 3 |
| 8 | `55555556` | 9 | 820 | 387 | 3 |
| 8 | `55555566` | 10 | 2.461 | 836 | 4 |
| 8 | `55555656` | 10 | 2.461 | 903 | 4 |
| 8 | `55556556` | 10 | 2.461 | 865 | 4 |
| 8 | `55565556` | 10 | 2.461 | 860 | 3 |

Per ripetere il controllo da `ct/` si esegue il comando qui sotto.
Il verificatore confronta il metodo delle liste con due enumerazioni
indipendenti, una sugli archi interni e l'altra che parte dal ciclo
centrale. Verifica anche le 13 corone aggiuntive per l'ottagono con
quattro o cinque pentagoni vicini. Fra tutte le 28 corone verificate,
il rango massimo è sette.
[Verificatore delle corone](../../ct/experiments/primal_fullerene_wheels.py)

```bash
../.venv/bin/python experiments/primal_fullerene_wheels.py --large
```

Il reinserimento dà una Tait-colorazione di $G$, contraddicendo
la sua scelta. Con il limite $r\ge5$ già ottenuto, segue
$r\ge6$ in un eventuale controesempio minimo. La dimostrazione
usa la minimalità sulla classe intera. Il ridotto può avere un
numero diverso di facce grandi.

Il passo successivo esclude anche $r=6$, usando le corone
intere e quelle con un settore omesso.
[Esclusione delle sei facce grandi](primal_six_large_faces-v1.md)

### Risalite sui due profili

Il riproduttore costruisce le due mappe da 48 vertici scindendo
facce di barili nel primale. Controlla la girth, le cinque facce
grandi disgiunte e l'assenza di tagli ciclici di meno di cinque
archi o non banali da cinque. Per ciascuna mappa prepara il
ridotto, lo colora da $\Theta$ e verifica la Tait-colorazione
dopo il reinserimento.
[Riproduttore delle due risalite](../../ct/experiments/primal_five_large_replay.py)

| Profilo | Corona scelta | Vertici del ridotto | Giri per reinserire la corona |
|:---|:---|---:|---:|
| $(7,7,7,7,7)$ | Eptagono con quattro pentagoni vicini | 34 | 3 |
| $(7,7,7,7,8)$ | Ottagono con sette pentagoni vicini | 32 | 0 |

```bash
../.venv/bin/python experiments/primal_five_large_replay.py
```

Sulle prime tre mappe di `maps_3000_maps_of_8000_faces.colored.planar`
il riconoscitore sceglie dalla rotazione 134 corone, 80 con centro
eptagonale e 54 con centro ottagonale. Dai colori oracolo conserva
quelli dell'esterno e costruisce quattro ulteriori stati di bordo
con scambi sui cammini esterni. Le 670 risalite verificano tutti
gli archi e le incidenze della colorazione finale. In 280 stati
il rango iniziale è positivo e la risalita usa da uno a cinque
giri.

```bash
../.venv/bin/python experiments/primal_five_large_replay.py --oracle maps_3000_maps_of_8000_faces.colored.planar --limit 3
```

## 4. Costo della risalita

Per la corona forzata dal §1 servono al più quattro giri. In ogni
giro basta scambiare al più due cammini, scegliendo il più piccolo
fra il sottoinsieme certificato e il suo complemento. Si hanno
infatti al più cinque cammini e i due esiti differiscono solo
per lo scambio dei due nomi nella parola di bordo. I cammini
possono attraversare gran parte della mappa corrente. La stima
controlla una singola mossa e lascia aperto il limite lineare
per una traccia generale.

### Un eptagono con sette pentagoni vicini

Se tutti i settori sono pentagoni, il ciclo di chiusura ha sette
vertici. Ogni sua colorazione di Tait si estende direttamente.
Per vedere perché, numeriamo i settori da zero e chiamiamo $p_i$
la porta fra i due raggi consecutivi. I lati del ciclo di chiusura
si leggono da quello fra le prime due porte. Il colore di una
gamba è lo XOR dei due colori adiacenti del ciclo di chiusura.

Su un ciclo di sette lati ogni colore occupa al più tre lati e
si usano tutti e tre i colori. Se le molteplicità sono $3,3,1$,
i sei lati al di fuori del colore unico devono alternare. Se
sono $3,2,2$, gli intervalli fra le tre occorrenze del primo
colore hanno lunghezze $2,1,1$ contando i lati intermedi. Nei
due intervalli singoli i colori devono comparire una volta
ciascuno. A meno di rotazione e rinomina bastano i tre casi
seguenti. I raggi si leggono da quello precedente a $p_0$
sul contorno, i lati del bordo da quello che entra in $p_0$.

| Ciclo di chiusura | Gambe | Ciclo centrale | Raggi | Bordo |
|:---|:---|:---|:---|:---|
| `3121212` | `1233333` | `1321212` | `3213333` | `23132121212121` |
| `1231213` | `2312332` | `1213123` | `2332231` | `31212313121231` |
| `1231312` | `3312223` | `1213132` | `3332221` | `21212313131321` |

Ogni riga si verifica con le tre incidenze in ciascun vertice.
La differenza rispetto alle parole di parità arbitrarie è che
qui le gambe provengono dal ciclo di chiusura. Si può quindi
dare precedenza a questa corona durante la riduzione senza
conoscere i colori. Il reinserimento costa tempo costante e
lascia intatti tutti gli archi esterni.

### Una traccia lineare ramificata

Una scelta strutturale con limite lineare è disponibile per gli
alberi di dodecaedri innestati su pentagoni. La traccia si legge
dalla rotazione e porta la mappa a $\Theta$. Ogni calotta reinserita
conserva tutti i colori già fissati sul suo bordo.
[Traccia ramificata a cinque porte](primal_branched_pentagonal_caps-v1.md)
