# Una partenza forzata con pentagoni isolati

Sia $T$ un nucleo chiuso internamente 6-connesso. Indichiamo con $n_d$
il numero dei vertici di grado $d$. **Se i vertici di grado cinque
sono indipendenti e $7n_7+4n_8<60$, esiste sempre una sostituzione
estendibile che diminuisce il numero di vertici.** In particolare,
bastano tre configurazioni quando i gradi sette e otto sono assenti.
La parte di inevitabilità si dimostra con un conteggio a mano. Il
nuovo reinserimento usa un certificato finito sul contorno di dieci
vertici.

Il risultato riguarda una singola discesa induttiva. La colorazione
del grafo più piccolo è l’ipotesi induttiva e può essere qualunque.
Le mosse sui separatori e il criterio sui due pentagoni sono nelle
versioni precedenti.
[Separatori corti](general_closed_core_reduction-v1.md) · [Due pentagoni adiacenti](general_closed_core_reduction_pen_and_paper-v1.md#2-due-pentagoni-adiacenti)

## 1. Le tre configurazioni

Chiamiamo alti i vertici di grado almeno sette. Le prime due
configurazioni hanno per centro un esagono.

1. Il centro ha un vicino di grado cinque e nessun vicino alto.
   Si toglie la ruota intera.
   [Ruota di grado sei](degree_six_reduction-v1.md#3-le-due-ruote-da-reinserire)
2. Il centro ha un solo vicino alto e tre vicini di grado cinque.
   I tre pentagoni sono alterni. Si tolgono il centro e i cinque
   vicini bassi.
   [Ruota con un vicino alto](general_closed_core_reduction-v1.md#6-una-garanzia-senza-limite-al-grado-massimo)
3. Attorno a un vertice alto $w$ ci sono quattro esagoni consecutivi
   $L,a,b,R$. I vertici $a,b$ hanno ciascuno due vicini di grado cinque
   e $w$ è il loro unico vicino alto. Si tolgono sette vertici e si
   eseguono tre identificazioni sul bordo, come nel §3.

## 2. Perché una delle tre compare

Si assegna a ogni vertice la carica $10(6-d)$, la cui somma è 120
per Eulero. Ogni pentagono passa due unità a ciascuno dei suoi
cinque vicini. Ogni esagono con $p$ pentagoni adiacenti passa le
$2p$ unità ricevute, in parti uguali, ai suoi $h$ vicini alti.
In assenza della prima configurazione $h\ge1$ ogni volta che $p>0$.
Al termine pentagoni ed esagoni hanno carica zero.

Attorno a un esagono ci sono al massimo tre pentagoni perché sono
indipendenti. La seconda configurazione esclude $p=3,h=1$. Un
vertice alto riceve quindi da ogni vicino al più quattro unità.
Un esagono gliene passa quattro esattamente quando $p=2,h=1$.
Per $d\ge10$ il vertice alto riceve al più $4d\le10(d-6)$.

Fissiamo ora un vertice alto $w$ di grado $d\in\{7,8,9\}$.
Un esagono con entrambi i vicini sulla corona di $w$ diversi da
cinque ha al più due pentagoni adiacenti. Infatti, gli altri tre
vicini a parte $w$ sono consecutivi nella sua corona e i pentagoni
sono indipendenti. Questo esagono passa a $w$ al più due unità,
oppure esattamente quattro. Due esagoni consecutivi di questo
tipo che passano quattro darebbero la terza configurazione.
I due esagoni hanno infatti $w$ come unico vicino alto e i loro
vicini immediatamente prima e dopo sono quindi esagoni.

Sia $t$ il numero dei pentagoni nella corona di $w$. Se $t=0$,
le posizioni che passano quattro unità sono indipendenti sulla
corona. La carica ricevuta è al più $2d+2\lfloor d/2\rfloor$.
Se $t>0$, i pentagoni dividono la corona in intervalli di lunghezze
$\ell_1,\ldots,\ell_t\ge1$ con somma $d-t$. Ciascun pentagono
passa due unità. Un intervallo di lunghezza uno passa al più
quattro. Per $\ell\ge2$ i due estremi passano al più otto in
tutto. Sulle $\ell-2$ posizioni interne si contano al più due
unità per posizione e altre due su posizioni non consecutive.
Il limite è

$$
8+2(\ell-2)+2\left\lceil\frac{\ell-2}{2}\right\rceil
=3\ell+2+(\ell\bmod 2).
$$

A grado nove, per $t=1$ il limite totale è $2+26=28$ e per
$t=2$ è al più $4+3\cdot7+4+1=30$. Per $t\ge3$ basta il
limite $4d-2t\le30$. Con $t=0$ il limite è 26. In tutti
questi casi la carica finale a grado nove è al più zero.

A grado sette e otto basta sommare gli stessi limiti sugli
intervalli. La tabella conta la carica ricevuta, prima di
sottrarre il debito $10(d-6)$.

| Grado di $w$ | $t=0$ | $t=1$ | $t=2$ | $t=3$ | $t=4$ |
|---|---:|---:|---:|---:|---:|
| 7 | 20 | 22 | 24 | 22 | — |
| 8 | 24 | 26 | 28 | 26 | 24 |

La carica finale è dunque al più 14 a grado sette e al più 8
a grado otto. Se mancano tutte e tre le configurazioni, la
conservazione della carica dà $120\le14n_7+8n_8$. Questo
contraddice l’ipotesi.

## 3. Sostituzione dei sette vertici

Nella terza configurazione si chiamino $\ell,t,r$ i terzi vertici
delle facce su $La,ab,bR$ dal lato opposto a $w$. Attorno ad $a$
i tre vicini esterni consecutivi sono $\ell,z,t$, attorno a $b$
sono $t,z',r$. I due pentagoni adiacenti ad $a$ devono occupare
gli estremi $\ell,t$, e quelli di $b$ gli estremi $t,r$. Quindi
$\ell,t,r$ hanno grado cinque, mentre $z,z'$ hanno grado sei.

Nel buco che si ottiene togliendo $a,b,\ell,t,r,z,z'$ il bordo è

$$
(w,L,\lambda_1,\lambda_2,x,s,x',\rho_2,\rho_1,R).
$$

Qui $s$ è il quinto vicino di $t$. I due vicini aggiuntivi di
$\ell$ sulla sua corona sono $\lambda_1,\lambda_2$, in ordine da
$L$ a $z$ lungo il lato opposto ad $a$. Il sesto vicino di $z$ è
$x$, tra $\lambda_2$ e $s$. A destra si usano le definizioni
simmetriche. Numerando il bordo da 0 a 9, le incidenze sono

| Vertice tolto | Vicini tolti | Indici dei vicini sul bordo |
|---|---|---|
| $a$ | $b,\ell,t,z$ | $0,1$ |
| $b$ | $a,t,r,z'$ | $0,9$ |
| $\ell$ | $a,z$ | $1,2,3$ |
| $t$ | $a,b,z,z'$ | $5$ |
| $r$ | $b,z'$ | $7,8,9$ |
| $z$ | $a,\ell,t$ | $3,4,5$ |
| $z'$ | $b,t,r$ | $5,6,7$ |

**Il bordo è semplice.** Tutti i triangoli di $T$ sono facciali
e ogni quadrilatero senza corde separerebbe almeno due vertici per
lato. Perciò un vertice a distanza due da $w$ può toccare
al più due vertici della sua corona, e se ne tocca due sono
consecutivi. Questo distingue $\ell,t,r,z,z'$ e fissa le loro
adiacenze a quella corona. Il vertice $s$ sta fuori dalla corona
di $w$ e dai sette vertici tolti. Nella corona di $\ell$ i vertici
$L,a,z,\lambda_2,\lambda_1$ sono distinti. Nella corona di $z$,
le facce già determinate danno il tratto
$(\lambda_2,\ell,a,t,s)$, e $x$ lo chiude. Una coincidenza di
$\lambda_2$ con $s$ chiuderebbe il tratto prima di raggiungere
grado sei. Se $\lambda_1=s$ oppure $\lambda_1=x$, l’arco $\ell z$
avrebbe un terzo triangolo oltre ai due facciali. I vertici
$\lambda_1,\lambda_2$ non possono essere $t$ o $r$ per
l’indipendenza dei pentagoni. Se uno dei due fosse $z'$, si
avrebbe il quadrilatero senza corde $\ell a b z'$. Analogamente
$x=r$ darebbe il quadrilatero senza corde $z a b r$, e $x=z'$
darebbe un terzo triangolo sull’arco $zt$. Le esclusioni
simmetriche valgono a destra.

Restano eventuali coincidenze fra $\{\lambda_1,\lambda_2,x\}$
e $\{x',\rho_2,\rho_1\}$. Un vertice comune $X$ formerebbe
un ciclo di lunghezza cinque $X u a b v X$, con
$u\in\{\ell,z\}$ e $v\in\{r,z'\}$. L’arco $ab$ ha $w$
e $t$ su lati opposti del ciclo. Con $w$ sta anche $L$,
e con $t$ sta anche $s$, perché gli archi $wL$ e $ts$
evitano il ciclo. Sarebbe un separatore vietato. Questo
prova che le dieci posizioni del bordo sono distinte.

**Il ridotto.** Si uniscono le posizioni $0,3,5$ in un
solo vertice e si uniscono $6,8$. Le tre diagonali
$03,35,68$ si possono tracciare nel buco senza incroci.
Nessuna delle quattro coppie che si identificano era
adiacente. Un arco $03$, $05$ o $68$ avrebbe chiuso un
quadrilatero senza corde con, rispettivamente, i cammini
$w a\ell\lambda_2$, $w a t s$ e $x'z'r\rho_1$.
Un arco $35$ avrebbe dato un triangolo non facciale
con $z$, nella cui corona gli estremi sono separati da $x$.
Il ridotto è piano e ha dieci vertici in meno. Al ritorno
si copiano i colori sulle posizioni identificate e poi
si eseguono gli scambi nell’esterno.

### Il certificato del reinserimento

Si normalizzano i nomi dei colori rispetto alla prima
apparizione sul bordo. Ci sono 2.461 schemi propri del ciclo.
Un controllo finito assegna il rango zero agli schemi che
ammettono una colorazione dei sette vertici con le incidenze
della tabella. Agli altri si assegna il primo rango $k>0$
per cui esiste una divisione dei colori in due coppie
complementari tale che, per ogni partizione non incrociata
di tratti del bordo in componenti, qualche scambio scenda
a un rango minore di $k$. I tratti consecutivi della stessa
coppia appartengono alla stessa componente. La prova del
criterio dei ranghi è la stessa della ruota di grado sei.
[Verificatore della ruota](../../ct/experiments/degree_six_wheel_certificate.py)

Per ripetere il controllo si può usare questa enumerazione.

1. Si generano parole proprie di lunghezza dieci, iniziando
   con 0 e introducendo ciascun nuovo colore in ordine.
   Per il rango zero si provano i colori dei sette vertici
   con la tabella delle incidenze.
2. Per ciascuna delle tre divisioni in coppie si raggruppano
   i tratti ciclici della stessa coppia in tutti i modi non
   incrociati. Per ogni raggruppamento si provano gli scambi
   su tutti i sottoinsiemi dei gruppi. Si ripete fino a quando
   i ranghi si stabilizzano.
3. Si conserva uno schema iniziale se $c_0=c_3=c_5$ e
   $c_6=c_8$. Le posizioni $0,1,2$ fissano la rinomina.
   Restano tre possibilità per ciascuna di $4,6,7$ e due
   per $9$, per un totale di $54$ schemi ammessi.

| Rango | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Schemi ammessi | 8 | 14 | 12 | 14 | 6 |

Due enumerazioni indipendenti coincidono su tutti i 2.461
schemi. In una triangolazione internamente 6-connessa di
52 vertici si è colorato il ridotto di 42. Al ritorno si
è passati dal rango due al rango zero e si è verificata la
colorazione su tutti gli archi originali.

## 4. Il passo generale

Appel, Haken e Mayer hanno già trattato l’intero caso dei
pentagoni indipendenti con 14 configurazioni riducibili.
La dimostrazione qui sopra usa tre configurazioni nel campo
indicato dal conteggio e rende esplicito il ridotto per la
terza. Usando il loro risultato come lemma esterno, al passo
generale resta da trovare una scelta estendibile nei nuclei
in cui ci sono pentagoni adiacenti. Il criterio del quoziente
della v1 dà una condizione esatta per una coppia fissata.
Garantire la condizione per almeno una coppia rimane aperto
in questa linea di ricerca.
[Appel, Haken e Mayer, 1979](https://doi.org/10.1016/0095-8956(79)90075-3) · [Criterio della v1](general_closed_core_reduction_pen_and_paper-v1.md#2-due-pentagoni-adiacenti)

### Cosa si ottiene dal solo buco dei due pentagoni

Si numeri il bordo $(x,p,q,y,r,s)$ da 0 a 5, come nella v1.
Il controllo dei ranghi del §3, con i due pentagoni al posto
dei sette vertici, lascia 16 dei 31 schemi senza rango. Ogni
rimpiazzo colorabile disegnato nel solo buco che mantiene
gli spigoli di bordo e riduce il numero di vertici ammette
localmente almeno uno di quei 16 schemi.

- Senza identificazioni il rimpiazzo ha al più un nuovo
  vertice. Le 14 triangolazioni del buco e le 84 con un
  vertice interno ammettono ciascuna almeno due schemi
  senza rango.
- Identificando una coppia opposta si ottengono due triangoli
  che condividono un solo vertice. Il rimpiazzo ammette lo
  schema $012012$, senza rango, perché si possono permutare
  i colori nei due triangoli separatamente tenendo fisso
  il colore del vertice comune.
- Identificando le posizioni $i,i+2$ si ottengono un digono
  e un quadrilatero. Sul quadrilatero, letto dalla posizione
  fusa, l’unico schema con tutti i sollevamenti di rango noto
  è $0101$ per $i=0,1,3,4$ e $0102$ per $i=2,5$.
  Nel primo caso, le coppie complementari $02$ e $13$
  permettono di spezzare almeno una delle due uguaglianze
  per planarità, producendo tre colori. Nel secondo,
  o si spezza l’uguaglianza con la coppia $03$, ottenendo
  $0123$, oppure si uniscono i due colori singoli con la
  coppia complementare $12$, ottenendo $0101$. Il digono
  ammette qualunque coppia di colori distinti.
- Con due identificazioni si ottengono tre digoni. Per tutte
  le nove scelte non incrociate compatibili con gli spigoli
  del bordo rimane almeno uno schema senza rango. Non ci sono
  ulteriori contrazioni indipendenti, perché ciascuna regione
  del buco dopo le contrazioni richiede almeno due dei sei
  lati originari.

Questo calcolo localizza il limite del criterio. Per il caso
adiacente bisogna sfruttare anche la geometria fuori dal
contorno esagonale, oppure un blocco più ampio.

Su 31.051 nuclei da 23 a 26 vertici, la ricerca esatta
ha trovato per tutte le 621.179 coppie adiacenti di grado
cinque almeno una colorazione di $T$ in cui $c(x)=c(y)$.
Il campione di ordine 26 è una parte dell’enumerazione.
Si è controllata l’esistenza della colorazione, anche quando
il criterio locale dei ranghi lascia schemi scoperti.
