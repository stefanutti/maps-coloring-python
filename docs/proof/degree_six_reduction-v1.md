# Riduzione e ricostruzione delle triangolazioni di grado massimo sei

Ogni triangolazione semplice della sfera con grado massimo sei ammette
la riduzione deterministica descritta qui. Si scelgono le mosse dalla
triangolazione non colorata. La colorazione con quattro colori si
costruisce risalendo i passi. L’unico controllo esteso di riducibilità
riguarda una ruota di sette vertici con un contorno di undici vertici.
I lemmi sulle ruote di basso grado hanno un antecedente nella prova di
Inoue et al., §8, Lemma 8.2 e Fig. 11. Qui si verifica una singola ruota
non banale e si usa la propagazione delle cancellazioni di grado quattro.
[Inoue et al.](https://arxiv.org/html/2603.24880v3)

## 1. Da due vertici adiacenti al grafo vuoto

Sia $G$ una triangolazione di grado massimo sei. Si cancelli un insieme
$X$ che contiene due vertici adiacenti. Da $G-X$ si possono cancellare
tutti i vertici in ordine di grado residuo al più quattro.

Infatti, se entrambi gli estremi di un lato di un triangolo originario
sono stati cancellati, anche il terzo vertice si può cancellare. Se è
ancora presente, ha perso due vicini e il suo grado residuo è al più
quattro. Da una faccia incidente al primo lato si propaga questa regola
alle facce adiacenti. Le facce della triangolazione sono connesse da
adiacenze lungo i lati. La propagazione raggiunge quindi ogni vertice.

In ordine inverso, un vertice con al massimo tre colori fra i vicini
può prendere un colore libero. Se i suoi quattro vicini usano tutti
e quattro i colori, si considerano le due coppie di vicini opposti
nell’ordine ciclico attorno al vertice. Le due componenti di Kempe che
collegherebbero entrambe le coppie avrebbero colori disgiunti e
dovrebbero incrociarsi. Almeno una coppia ha gli estremi in componenti
distinte. Scambiando su una di queste si rende uguale il colore dei
due estremi e si libera un colore per il vertice.

Resta così da reinserire $X$ in una mappa già colorata. Basta trovare
un blocco contenente un lato che si possa reinserire per qualunque
colorazione propria del suo esterno.

## 2. Il contorno di una ruota

Supponiamo che tutti i gradi siano cinque o sei e che la triangolazione
sia priva di cicli separatori di lunghezza tre o quattro. Sia $v$ un
vertice e siano $u_0,\ldots,u_{d-1}$ i suoi vicini in ordine ciclico.
Il blocco da cancellare è la ruota formata da $v$ e da tutti gli
$u_i$. Gli indici sul cerchio sono presi modulo $d$.

I vicini consecutivi $u_i,u_{i+1}$ sono adiacenti. Ogni corda tra
due vicini non consecutivi formerebbe con $v$ un triangolo separatore.
Per ogni lato $u_i u_{i+1}$ scriviamo $t_i$ per il terzo vertice
della faccia situata dal lato esterno alla ruota.

Un vertice esterno adiacente a due vicini non consecutivi $u_i,u_j$
darebbe il ciclo separatore $v u_i x u_j$. Se è adiacente a due
vicini consecutivi, il triangolo che forma con loro deve essere
facciale ed esso è il $t_i$ corrispondente. Ne segue che tutti i $t_i$
sono distinti. Nell’ordine esterno attorno a $u_i$ si incontrano
$t_{i-1}$, un ulteriore vertice se $d_G(u_i)=6$, e $t_i$.
Gli ulteriori vertici sono distinti fra loro e dai $t_j$.

La corona di triangoli attorno alla ruota è perciò un disco.
Il contorno della faccia lasciata dalla cancellazione contiene i
$t_i$ in ordine, con un vertice aggiuntivo fra $t_{i-1}$ e $t_i$
per ogni $u_i$ di grado sei. Il suo colore è l’unica informazione
che serve per controllare un’estensione all’interno. Gli scambi
che modificano il contorno si eseguono invece sulle intere componenti
di Kempe dell’esterno.

## 3. Le due ruote da reinserire

### Centro di grado cinque e tutti i vicini di grado cinque

In questo caso il contorno è $t_0,\ldots,t_4$. Ogni $u_i$ è
adiacente a $t_{i-1}$ e $t_i$. A meno di rotazione, riflessione e
nomi dei colori, le colorazioni proprie del contorno sono due.
Con tre colori, il colore che compare una sola volta lascia un
cammino con due colori alternati. Con quattro colori, la coppia
dello stesso colore è una delle diagonali del pentagono.

| Colori su $t_0,\ldots,t_4$ | Colori su $v,u_0,\ldots,u_4$ |
|---|---|
| $0,1,0,1,2$ | $0,1,2,3,2,3$ |
| $0,1,0,2,3$ | $0,2,3,2,3,1$ |

### Centro di grado sei e almeno un vicino di grado cinque

Si comincia a numerare da un vicino $u_0$ di grado cinque.
Si considera dapprima il caso in cui gli altri cinque vicini
hanno grado sei. Il contorno ha undici vertici. Se vi sono altri
vicini di grado cinque, si completa provvisoriamente il contorno.
Fra $t_{i-1}$ e $t_i$ si inserisce un vertice ausiliario adiacente
a entrambi, conservando il lato che li unisce. Il nuovo vertice
si disegna nella faccia vuota e prende un colore diverso da
entrambi i colori agli estremi. Il contorno da riempire ha ora la
forma del caso a undici vertici. Dopo il reinserimento si tolgono
i vertici ausiliari. Le loro eventuali ricolorazioni non impongono
alcun vincolo sulla mappa finale.

**Certificato per il contorno a undici vertici.** Numeriamo il contorno
da $0$ a $10$ nell’ordine dei $t_i$, inserendo il vertice aggiuntivo
prima di ciascun $t_i$ con $i\ne0$. Allora le liste di vicini esterni
degli $u_i$, nell’ordine, sono

$$
(10,0),\quad (0,1,2),\quad (2,3,4),\quad (4,5,6),\quad
(6,7,8),\quad (8,9,10).
$$

La verifica normalizza i nomi dei colori per ordine di prima
apparizione. Le 7.381 colorazioni proprie del ciclo così ottenute
comprendono 1.381 che si estendono direttamente, provando il colore
del centro e i colori in ordine sui sei vicini.

Per classificare una colorazione restante si prova una delle tre
divisioni dei quattro colori in due coppie complementari. I tratti
consecutivi del contorno che usano la stessa coppia stanno già nella
stessa componente. Componenti distinte sono disgiunte. Le loro
intersezioni con il contorno danno una partizione in blocchi senza
incroci. Due blocchi distinti non possono contenere rispettivamente
la prima e la terza, e la seconda e la quarta, di quattro posizioni
ciclicamente ordinate. La verifica considera tutte le partizioni
con questa proprietà che rispettano le coppie e i tratti forzati.

Per ciascuna partizione si provano gli scambi su sottoinsiemi dei
blocchi. Si assegna un nuovo livello alla colorazione quando, per una
divisione in coppie, **ogni** partizione compatibile permette uno
scambio verso un livello precedente. I nove livelli, incluso il
livello zero dell’estensione diretta, sono

| Livello | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Colorazioni | 1.381 | 1.241 | 657 | 758 | 1.093 | 1.233 | 721 | 295 | 2 |

Ogni partizione che si presenta nell’esterno è fra quelle verificate.
Durante il reinserimento si leggono le componenti reali, si sceglie
uno scambio che abbassa il livello e si ripete fino a zero. Il programma
ricostruisce il certificato senza caricare una colorazione della mappa
né assumere il Teorema dei Quattro Colori.
[Verificatore del certificato](../../ct/experiments/degree_six_wheel_certificate.py)

## 4. Gradi bassi e separatori corti

Per giustificare la riduzione per induzione, si considerano prima i
gradi bassi. Un vertice di grado tre si cancella, mentre il triangolo
dei vicini rimane. Un vertice di grado quattro si cancella e si
ritriangola il quadrilatero con una diagonale assente nel grafo già
disegnato. Almeno una è assente, perché le due diagonali insieme alla
ruota darebbero un $K_5$. Ogni vicino ha perso il collegamento al
vertice cancellato. L’aggiunta della diagonale mantiene dunque il
grado massimo sei. Per risalire si toglie la diagonale aggiunta e si
applica la regola del §1.

Un triangolo separatore dà due triangolazioni più piccole. Il grado
massimo non aumenta. I tre vertici comuni hanno tre colori distinti.
Si allineano attraverso una permutazione dei nomi dei colori.

Rimane il caso di un quadrilatero separatore $a b c d$. Se ha una
diagonale nel grafo, sul lato della diagonale almeno uno dei due
triangoli risultanti separa vertici. Si può trattare prima quel
triangolo. Supponiamo quindi il quadrilatero privo di diagonali.
Su ciascun lato, ciascun vertice del bordo ha almeno un vicino
interno. Infatti, il terzo vertice di un triangolo incidente a
un lato del bordo deve stare all’interno, dato che manca la diagonale.
Il grado di ogni vertice di bordo in ciascun pezzo è perciò al più
cinque. Se il grafo intero ha grado minimo cinque, in ciascun pezzo
ci sono almeno due vertici interni. Un unico vertice interno sarebbe
adiacente soltanto ai quattro vertici di bordo.

Si può ora chiudere ogni pezzo in due modi, aggiungendo un vertice
temporaneo adiacente ai quattro vertici di bordo oppure aggiungendo
una diagonale. In entrambi i casi si ha una triangolazione più
piccola dell’originale e con grado massimo sei.

1. Si colora ogni pezzo con il vertice temporaneo. Il bordo usa al
   massimo tre colori. Si toglie il vertice temporaneo.
2. Se il bordo usa solo due colori, si usano le coppie complementari
   formate da un colore del bordo e un colore assente. Le componenti
   di queste coppie non possono collegare entrambe le diagonali.
   Uno scambio su una componente separata dà un bordo con esattamente
   tre colori.
3. Ora ciascun lato ha esattamente una diagonale con estremi di
   uguale colore. Se la diagonale è la stessa, i due bordi coincidono
   a meno di permutazione dei colori. Se sono diverse, si ricolora
   ricorsivamente ciascun pezzo dopo aver aggiunto la diagonale
   i cui estremi avevano uguale colore in quel pezzo. Ogni nuova
   colorazione o usa quattro colori sul bordo o realizza lo schema
   a tre colori dell’altro pezzo. Se una delle due nuove colorazioni
   usa tre colori sul bordo, la si abbina con la vecchia colorazione
   dell’altro pezzo. Altrimenti si abbinano i due bordi a quattro
   colori.

Tolti i lati aggiunti, si uniscono le due colorazioni. Questa
versione del passo con separatore mantiene il vincolo di grado sei.
Per altre regole sui separatori si veda Inoue et al., §13.
[Separazione e ricostruzione](https://arxiv.org/html/2603.24880v3)

## 5. Scelta completa delle mosse

Le triangolazioni con al massimo quattro vertici si colorano
direttamente. Se resta un vertice di grado tre o quattro, oppure
un separatore di lunghezza tre o quattro, si procede col §4.
Negli altri casi tutti i gradi sono cinque o sei. Per Eulero
ci sono dodici vertici di grado cinque. Se il grafo è tutto di
grado cinque, si prende una ruota di centro arbitrario. Se ci sono
anche vertici di grado sei, per connessione esiste un lato fra un
grado cinque e un grado sei. Si prende la ruota centrata sul
vertice di grado sei di quel lato.

La ruota ha il contorno del §2 e si reinserisce col §3.
Dopo averla tolta, il §1 permette di registrare una sequenza
di cancellazioni fino al grafo vuoto. L’induzione termina
perché i pezzi triangolati del §4 hanno strettamente meno
vertici. Si può fissare l’ordine fra candidati e scambi con
qualunque ordinamento iniziale delle etichette.

Il risultato si estende alle triangolazioni con lati paralleli,
senza cappi e con facce formate da tre vertici distinti. Si taglia
lungo un digono formato da due archi paralleli. Entrambi i lati
contengono vertici, perché un disco con soltanto i due estremi
non si triangola con tre vertici distinti per faccia. Su ciascun
disco si incollano fra loro i due lati del digono, conservando
distinti i due estremi. Si ottiene una triangolazione sferica
più piccola e senza aumento di grado. Al ritorno si allineano
i due colori distinti sui vertici comuni. Ripetendo il taglio
si arriva ai casi semplici già trattati.

## 6. Due riduzioni alternative per grafi specifici

La triangolazione di 42 vertici si risolve anche annullando la
suddivisione dell’icosaedro. Nei grafi ottenuti mettendo un
punto medio su ogni lato e collegando i tre punti medi di
ogni faccia, i punti medi hanno tutti grado sei. Un vertice
con grado diverso da sei è dunque un vertice originario.
La distinzione si propaga tra triangoli adiacenti. Un lato
con un estremo originario ha due triangoli d’angolo. Un lato
fra due punti medi separa un triangolo d’angolo da uno centrale.
Il controllo finale ricostruisce i triangoli prima della
suddivisione e confronta le quattro facce previste per ciascuno.

Per risalire si rappresentano i quattro colori come $0,1,2,3$,
con somma binaria senza riporto. Si assegna $0$ a tutti i
vertici originari nella triangolazione grande. Un punto medio
del lato $uv$ prende $c(u)\mathbin{\oplus}c(v)$, dove $c$ è
una colorazione della triangolazione piccola. I tre punti
medi di ogni triangolo hanno colori distinti e diversi da
zero perché i tre vertici di partenza hanno colori distinti.
La regola vale anche se, in un triangolo grande, si gira una
delle diagonali fra punti medi in una diagonale fra un
vertice originario e un punto medio. Si è verificato questo
caso con una rotazione di diagonale sul grafo di 42 vertici.

Una condizione diversa si ottiene con un insieme che contiene
esattamente un vertice per ogni faccia triangolare. L’insieme
è indipendente. Attorno a ogni vertice che resta, i vicini
originari alternano un vertice scelto e uno non scelto.
Se il grado massimo era sei, il grafo residuo ha quindi
grado massimo tre. Si cerca l’insieme propagando la scelta
da una faccia adiacente all’altra. Se il residuo non ha una
componente $K_4$, si colora con tre colori per il teorema di
Brooks e si reinserisce l’insieme col quarto colore. Questa
riduzione è stata verificata sul grafo di 32 vertici duale
dell’icosaedro troncato, con un residuo cubico di 20 vertici.

## 7. Verifiche

Da `ct/` si può rigenerare la tabella della ruota con questo comando.

```bash
../.venv/bin/python experiments/degree_six_wheel_certificate.py
```

Nel caso da 42 vertici, la ruota centrata su un grado sei
toglie sette vertici al primo passo. I 35 rimanenti si
tolgono uno alla volta. Al ritorno si sono verificati due
scambi per reinserire vertici di grado quattro e un giro
di scambi per la ruota, con un vertice ausiliario temporaneo.
La stessa procedura è stata verificata su raffinamenti con
grado massimo sei fino a 2.562 vertici, e su esempi
distinti di separazione lungo un triangolo e un quadrilatero.

Il criterio del §1 usa il grado massimo sei per forzare la
propagazione. Per gradi maggiori si può comunque verificare
dalla struttura se, tolta una ruota certificata, le
cancellazioni di grado al più quattro esauriscono il grafo.

Sulle prime 151 mappe non colorate di circa 8.000 facce,
questa verifica ha trovato una ruota sufficiente in 149 casi.
In 140 casi bastava la prima ruota candidata. Nei due casi
rimanenti, le righe 25 e 121, la ruota migliore lascia
rispettivamente 37 e 27 vertici nel nucleo residuo. Si è
completata la riduzione di questi due nuclei con diamanti
di Birkhoff e cancellazioni di grado al più quattro. In
tutte le 151 prove si sono verificati i colori propri sulle
facce e la colorazione di Tait degli archi dopo il ritorno.
