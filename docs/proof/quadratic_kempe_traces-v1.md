# Una risalita quadratica per la regola dei diamanti

Esistono mappe cubiche sferiche senza cappi né ponti per cui la riduzione
per diamanti termina a $\Theta$ e la risalita visita $\Theta(n^2)$
semiarchi. Il limite vale per la visita integrale dei cammini con
qualunque chiusura ammissibile nella sequenza che segue. Vale anche per
la visita a più fronti se si conserva la coppia di colori del certificato.
Una scelta diversa delle coppie dà una risalita lineare su questa famiglia.
[Generatore e verifica](../../ct/experiments/kempe_quadratic_necklace.py)

## 1. Costruzione e riduzione

Si usano $k$ diamanti $D_1,\ldots,D_k$. Le sei porte del template,
numerate da $0$ a $5$, si dividono nelle coppie $01,25,34$. La coppia
$25$ guarda a sinistra, $01$ a destra e $34$ di lato. Si collegano
con due archi la destra di $D_i$ e la sinistra di $D_{i+1}$. A ciascun
lato libero si attacca un dodecaedro privato di un arco, con le due
estremità dell'arco tagliato come porte. I $k+2$ dodecaedri danno
in totale $n=12k+20(k+2)=32k+40$ vertici.

Le coppie non si alternano sul bordo del diamante, quindi i raccordi
si disegnano nel suo esterno. Gli archi interni di ciascun pezzo stanno
sui suoi cicli. Ogni raccordo a due archi appartiene a un ciclo che usa
un cammino in ciascun pezzo. Ogni ciclo che entra e poi esce da un
dodecaedro attraversa almeno quattro archi al suo interno, perché un
cammino più corto fra le sue porte avrebbe creato un ciclo di lunghezza
minore di cinque con l'arco tagliato. Un ciclo che attraversa un
raccordo fra due diamanti usa entrambi gli archi del raccordo. Per
avere lunghezza quattro dovrebbe trovare un lato fra le due porte a
ciascuna estremità, mentre quelle della coppia $25$ non sono adiacenti.

Si eliminano $D_1,\ldots,D_k$ in quest'ordine. Al passo $i$ l'esterno
ha tre componenti da due porte ciascuna. A sinistra c'è una serie di
$i$ dodecaedri, composta dal primo pezzo terminale e dai $i-1$ pezzi
laterali già separati. A destra c'è la parte ancora intatta della
catena. La terza componente è il dodecaedro laterale di $D_i$. Una
chiusura connessa deve unire le componenti in un ciclo a tre. Esistono
due accoppiamenti planari di questo tipo, $03,12,45$ e $05,14,23$.
Entrambi mantengono le proprietà strutturali. Il dodecaedro laterale
si aggiunge alla serie per il prossimo passo, a prescindere da quale
dei due accoppiamenti si usa. La pulizia non interviene durante questi
$k$ passi, per gli stessi vincoli sulle lunghezze dei cicli.

Alla fine resta un anello dei $k+2$ dodecaedri. Nella numerazione del
generatore si taglia l'arco $4$–$5$ di ogni dodecaedro e si toglie il
diamante centrato su $0$–$1$, disgiunto da $4$ e $5$. La prima chiusura
accoppia le porte $01,23,45$. Nel pezzo residuo con la porta chiusa
dall'arco $4$–$5$ gli archi sono quelli dei tre cicli
$(4,5,15,16,17)$, $(12,13,14,15,16)$ e $(12,16,17)$, più le copie
parallele di $4$–$5$ e $13$–$14$. In un dodecaedro che ha ancora
vicini, si puliscono il digono $13$–$14$, il triangolo $(12,16,17)$,
il nuovo digono fra il vertice del triangolo e $15$, e il digono
fra $4$ e $5$. I cicli che entrano negli altri dodecaedri sono ancora
troppo lunghi perché intervenga la pulizia. Nell'ultimo dodecaedro
la pulizia lascia $\Theta$. Il generatore ordina le facce iniziando
da un pentagono per diamante, con il semiarchio centrale all'inizio
del pentagono. La scansione del programma seleziona così i diamanti
nell'ordine indicato, prima nella catena e poi nei dodecaedri.

## 2. Costo dei cammini

Al ritorno, le tre componenti all'esterno di $D_i$ hanno ciascuna
due legami con lo stesso colore, per la parità del taglio. I tre
raccordi della chiusura hanno quindi tutti lo stesso colore $a$.
La parola canonica $111111$ ha rango uno. Il certificato usa la
coppia $\{a,b\}$, dove $b$ è il minimo colore diverso da $a$. Il
cammino di sinistra attraversa tutti gli $i$ dodecaedri in serie.
Visita almeno dieci semiarchi in ogni dodecaedro, perché usa almeno
cinque vertici con due semiarchi a testa. La visita integrale costa
quindi almeno $10\sum_{i=1}^k i$, per entrambi i cap a ogni passo.

Per la partizione $01,25,34$ le sole maschere di un giro che portano
a rango zero sono lo scambio di $25$ e quello di $01$ insieme a $34$.
La regola predefinita sceglie la prima maschera e scrive i colori
anche sul cammino lungo. In entrambi i casi la parola finale,
normalizzata, è $112112$. Nell'estensione registrata il matching
interno della coppia $\{1,2\}$ è $05,14,23$. Un cammino bicolore
fra le due porte di sinistra attraversa quindi sia il pezzo di
destra sia quello laterale.

Questo dà un limite anche con la visita a più fronti. Durante una
sequenza di lift che usa la stessa coppia certificata, il cammino
di destra attraversa tutti i diamanti già reinseriti nella sequenza
e ciascuno dei loro dodecaedri laterali. L'eventuale scambio di
questo cammino permuta la coppia sulle sei porte di ciascuno di
quei diamanti e lascia invariato il loro matching interno.
Ci sono al più due sequenze a coppia costante. La coppia può
essere $\{1,3\}$ mentre il colore comune è $3$. Se uno scambio lo
porta a $1$, da quel momento il colore comune resta in $\{1,2\}$.
La sequenza più lunga ha lunghezza $m\ge k/2$. Fra il primo
quarto e la metà dei suoi passi ci sono già $\Omega(k)$ diamanti
reinseriti nella sequenza, e ce ne sono ancora $\Omega(k)$ da
reinserire. I cammini di destra e sinistra, rispettivamente, sono
entrambi lunghi $\Omega(k)$ in ciascuno di questi $\Omega(k)$ passi.
Ogni maschera ammissibile con la coppia certificata scambia almeno
uno di questi cammini. Anche questa variante ha costo totale
$\Omega(k^2)$ se visita i semiarchi che modifica.

## 3. Scelta adattiva della coppia sulla stessa traccia

Si può mantenere il colore $a$ dei dodecaedri a sinistra. Si
scambiano sempre il lato e la destra, che al primo reinserimento
sono dodecaedri singoli. Nei passi successivi si legge il colore
$b'$ sulle porte corte del diamante appena reinserito a destra
e si sceglie il terzo colore $b$ per la coppia $\{a,b\}$. Nel
diamante a destra solo le porte di sinistra appartengono a questa
coppia, quindi il cammino fra esse si chiude dentro quel diamante.
Entrambi i cammini da scambiare hanno lunghezza limitata da una
costante. La maschera porta ancora a $112112$. Per questa scelta
della coppia e dei soli cammini da seguire, la famiglia ammette
una risalita di costo $O(n)$.

Da `ct/` si riproducono la riduzione a $\Theta$, le visite e le
scritture, con controllo finale delle colorazioni. La modalità
adattiva prova le coppie che fanno scendere il rango con budget
crescenti. Su questa famiglia una di esse ha sempre la riparazione
locale descritta sopra.

```bash
uv run --python ../.venv/bin/python python experiments/kempe_quadratic_necklace.py 1 5 20 40 80
```

| $k$ | Vertici | Visite integrali | Scritture esterne nei $k$ diamanti | Visite a più fronti | Visite adattive |
|---:|---:|---:|---:|---:|---:|
| 5 | 200 | 1.640 | 600 | 1.920 | 4.048 |
| 20 | 680 | 22.160 | 8.400 | 22.464 | 16.379 |
| 40 | 1.320 | 85.920 | 32.800 | 84.350 | 32.949 |
| 80 | 2.600 | 338.240 | 129.600 | 326.142 | 66.089 |
