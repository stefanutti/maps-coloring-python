# Visite adattive su un albero di diamanti

Esiste una traccia scelta senza colori che arriva a $\Theta$ e per cui
la risalita per diamanti con scelta adattiva della coppia visita
$\Theta(n\log n)$ semiarchi. Il limite riguarda la visita esplicita sul
grafo corrente e l'ordine in postordine dell'albero. Anche una riparazione
che segue altre regole deve cambiare $\Omega(n\log n)$ colori di
semiarchi se materializza una colorazione a ogni passo di questa traccia.

## 1. Costruzione della traccia

Si usa un albero binario perfetto con $h$ livelli interni. Ogni nodo
interno è un diamante di Birkhoff. Le sei porte, nell'ordine del
template, formano le coppie $01$ verso il padre, $25$ verso il primo
figlio e $34$ verso il secondo. Ogni foglia e il braccio sopra la
radice sono dodecaedri privati dell'arco $4$–$5$. Le due estremità
di quell'arco sono le gambe del pezzo. Su ciascun collegamento doppio
fra due diamanti si sostituisce uno dei due archi con un altro di
questi dodecaedri a due gambe. Con $2^h-1$ diamanti e $2^{h+1}-1$
dodecaedri, la mappa ha $n=52\cdot 2^h-32$ vertici.

Le coppie $01,25,34$ non si alternano sul bordo. Si può quindi
disegnare ciascun braccio in un disco esterno collegato alle due porte.
I pezzi dodecaedrici aggiunti lungo un arco si disegnano in un suo
intorno. Ogni arco interno di un diamante appartiene a un suo
pentagono. Nel dodecaedro le due facce incidenti all'arco tolto
hanno solo quell'arco in comune, perciò ogni arco rimasto appartiene
ancora a un pentagono interno. Ogni raccordo appartiene a un ciclo
che usa entrambi i collegamenti attraverso un lato dell'albero,
eventualmente attraversando il dodecaedro interposto.

Si eliminano i diamanti in postordine. Appena prima di chiudere
l'esterno di un diamante si hanno tre componenti da due gambe. Le
componenti dei due figli sono serie di dodecaedri, perché i loro
diamanti sono già stati eliminati. La terza componente è il braccio
del padre. Una chiusura connessa deve unire le tre componenti in
ciclo. Entrambi gli accoppiamenti planari che lo fanno, $03,12,45$
e $05,14,23$, sono ammissibili. Se un ponte interno separa una
componente, ci deve essere una gamba su ciascun lato, altrimenti
sarebbe stato un ponte anche prima di togliere il diamante. La
chiusura in ciclo aggira questi ponti e rende ciascun nuovo arco
parte di un ciclo. Verso il padre, a ciascun passo i due bracci dei
figli diventano una sola serie da due gambe.

Durante il postordine ogni ciclo che entra in un dodecaedro e ne
esce usa almeno quattro archi interni, oltre ai due raccordi.
Infatti un cammino interno più corto fra le gambe darebbe un ciclo
di taglia minore di cinque nel dodecaedro. I cicli che evitano i
dodecaedri sono interni a un singolo diamante, perché gli archi con
entrambe le estremità su diamanti diversi formano un albero dopo
aver contratto i diamanti. Ogni arco aggiunto da una chiusura tocca
almeno uno dei due bracci dei figli, quindi la proprietà si conserva.
La pulizia di facce da due a quattro lati interviene solo dopo aver
rimosso tutti i diamanti dell'albero.

Resta un anello dei dodecaedri. Lo si riduce a $\Theta$ come nella
costruzione a catena, usando in ogni dodecaedro il diamante centrato
sull'arco $0$–$1$ e la pulizia locale delle facce piccole.
[Riduzione dell'anello](quadratic_kempe_traces-v1.md#1-costruzione-e-riduzione)

## 2. Un cambio su uno dei due figli è necessario

Siano $a,b,c$ i colori dei tre bracci nelle coppie $01,25,34$.
All'inizio del ripristino sono uguali. La parità impone lo stesso
colore sulle due gambe di ciascun braccio e la chiusura del ridotto
li collega in ciclo. Lo stesso vincolo di uguaglianza sulle due
gambe continua a valere su ciascun braccio dopo ogni giro di Kempe.

Una parola con questi accoppiamenti si estende al diamante se e solo
se $b$ è diverso da $a$ e $c$. Per vederlo numeriamo i vertici del
bordo da $0$ a $9$, come nel template. Le coppie di porte $01,25,34$
corrispondono rispettivamente ai vertici $1,2$, $4,9$, $6,7$. Usiamo
i colori non nulli di $\mathbb F_2^2$. Gli archi $0$–$1$ e $2$–$3$
hanno lo stesso colore $p\ne a$, perché i vertici $1$ e $2$ hanno
entrambi gamba di colore $a$. Analogamente $5$–$6$ e $7$–$8$ hanno
lo stesso colore $q\ne c$.

Al vertice interno $x$, i colori degli archi verso $0$ e $3$ sono
$p\oplus\operatorname{col}(9,0)$ e $p\oplus\operatorname{col}(3,4)$.
Devono essere distinti e non nulli, quindi $\operatorname{col}(9,0)$
e $\operatorname{col}(3,4)$ sono i due colori diversi da $p$. Il terzo
arco, $xy$, ha allora colore $p$. Lo stesso ragionamento all'altro
vertice interno $y$ dà $\operatorname{col}(xy)=q$. Posti
$r=\operatorname{col}(3,4)$ e $t=\operatorname{col}(8,9)$, le gambe
di colore $b$ impongono $r,t\ne b$ e $\operatorname{col}(9,0)=b\oplus t$.
Si ottiene $p=b\oplus r\oplus t\ne 0$, dunque $r=t$ e $p=q=b$.
Viceversa con $p=q=b$, $b\ne a,c$ e un qualunque $r=t\ne b$, i colori
determinati da queste formule completano un'estensione.

Il certificato del diamante assegna rango uno alla parola tutta
uguale. Entrambe le coppie che includono il colore comune ammettono
la discesa, per simmetria dei due colori assenti. Sul nostro esterno,
per ciascuna delle due coppie, le uniche scelte che danno un'estensione
sono scambiare $25$ da solo oppure scambiare entrambi $01$ e $34$.
Qualunque estensione separa i colori dei figli, anche se si usano
più giri o si sceglie un'altra colorazione valida dell'esterno.
[Certificato del diamante](../../ct/experiments/birkhoff_primal_patch.py)

## 3. Costo sul grafo corrente

In risalita si ripristinano prima tutti i dodecaedri. Quando torna
un diamante a profondità $d$, i suoi discendenti sono ancora ridotti
e ciascun braccio dei figli contiene i $2^{h-d-1}$ dodecaedri delle
foglie di quel sottoalbero. La prima volta che uno dei due bracci
cambia colore alle gambe, uno scambio di Kempe deve percorrere il
cammino da una gamba all'altra. Attraversa ogni dodecaedro in serie
e visita in ciascuno almeno dieci semiarchi, due per ciascuno degli
almeno cinque vertici del cammino interno. Questo vale per qualunque
coppia scelta. Più in generale, se si assegna direttamente una
nuova colorazione esplicita, la parità impone che tutti i raccordi
della serie abbiano il nuovo colore delle due gambe. Anche questa
procedura cambia almeno un numero di semiarchi proporzionale alla
lunghezza di uno dei due bracci.

Con $2^d$ diamanti al livello $d$, il costo minimo totale ai
diamanti è proporzionale a

$$
\sum_{d=0}^{h-1} 2^d\cdot 2^{h-d-1}=h\cdot 2^{h-1}=\Theta(n\log n).
$$

La visita simultanea trova entrambi i cammini dei figli dopo
$O(2^{h-d-1})$ visite, oppure si arresta prima se trova il cammino
$25$. Quando conosce i due cammini dei figli, l'accoppiamento del
padre è già determinato e una maschera ammissibile evita quel
cammino. Il raddoppio dei budget e la prova di due coppie moltiplicano
il costo per una costante. Nei ripristini dell'anello c'è al più un
cammino per giro che esce dal dodecaedro corrente, perché deve
attraversarne entrambi i raccordi. La stessa visita simultanea
evita il cammino più lungo. Si ottiene così anche il limite
superiore $O(n\log n)$ per questa risalita.

Sul quoziente ogni braccio già ridotto è un solo raccordo. I
raccordi si costruiscono componendo le serie nella stessa gerarchia
del postordine. Lo scambio su $25$ si registra allora con una sola
permutazione su quel braccio, da comporre quando si materializzano i
colori finali. La famiglia ammette quindi una risalita compressa
lineare lungo la stessa traccia.
[Permutazioni sulle sponde](primal_coverage_and_kempe_cost-v1.md#3-cammini-visitati-e-permutazioni-sulle-sponde)

## 4. Riproduzione

Da `ct/` si esegue il riproduttore seguente. Il contatore delle
scritture registra i cambi a semiarchi già colorati. La verifica
controlla gli accoppiamenti originali dei semiarchi e i tre colori
distinti in ogni vertice.
[Generatore e verifica](../../ct/experiments/kempe_diamond_tree.py)

```bash
uv run --python ../.venv/bin/python python experiments/kempe_diamond_tree.py 1 2 3 4 5 6 7 8
```

| Livelli di diamanti | Vertici | Visite adattive ai diamanti dell'albero | Cambi ai loro semiarchi esterni |
|---:|---:|---:|---:|
| 2 | 176 | 4.062 | 200 |
| 4 | 800 | 39.070 | 1.960 |
| 6 | 3.296 | 251.294 | 12.840 |
| 8 | 13.280 | 1.388.958 | 71.720 |
