# Le sei partenze della v11 possono bloccarsi tutte

Esiste una colorazione del ridotto comune della
[v11](general_closed_core_reduction_pen_and_paper-v11.md) in cui
le due riconnessioni avvengono per tutte e sei le partenze.
Il nucleo ha 45 vertici, è internamente 6-connesso e i suoi
pentagoni formano sei triangoli isolati e un singoletto. Per
questa colorazione il minimo è di tre scambi sul bordo.

## 1. Il nucleo e la colorazione del ridotto

Il nucleo duale $T$ è dato dal graph6 seguente. I vertici sono
numerati da $0$ a $44$.

~~~text
l|CK}D@WG?eB?BE?@?GW@@?CE?GE?GA?C?_??M?G?O?_@O@??_@C@o?_?K???@_@??E?C??M?G??E?G??@?C???w@???A?G???[?_?G?[@????M@????B?_????oG????E@?????[C?????^G?????Bw??B?E??@_@_??@
~~~

Le componenti del sottografo dei vertici di grado cinque sono
$\{0,1,2\}$, $\{5,16,17\}$, $\{12,23,24\}$, $\{14,26,27\}$,
$\{19,43,44\}$, $\{38,39,42\}$ e $\{33\}$. Il certificato
dell’immersione e dei cicli corti è nel §5.

Si tolgono $19,43,44$. Il disco $D$ ha bordo
$(8,7,18,30,31,20)$. Il ridotto identifica i vertici
$7,30,20$, tutti di colore $1$ nella parola seguente sui
vertici di $D$ in ordine crescente.

~~~text
032310210130202321012010110131032323202103
~~~

Gli spigoli di $D$ hanno estremi di colori diversi. La parola
definisce quindi una colorazione propria del ridotto. Il bordo
è `010101` e siamo nel caso difficile della v11. I tre vertici
privati sono tutti collegati in $02$ e in $03$, come mostrano
questi cammini.

| Colori | Da $8$ a $18$ | Da $8$ a $31$ |
| --- | --- | --- |
| $02$ | $8,21,22,33,41,35,24,12,11,2,0,6,18$ | $8,21,22,33,41,37,38,39,31$ |
| $03$ | $8,1,0,3,11,10,22,34,41,42,38,29,18$ | $8,1,0,3,11,10,22,32,31$ |

## 2. Le dodici riconnessioni

Nella tabella, $c$ è il colore che si scambia con $1$ nella
componente $S$ del vertice $P$. Il vertice privato opposto è
$B$. La colonna del primo cammino mostra la riconnessione fra
gli altri due vertici condivisi dopo il primo scambio. I suoi
colori sono $1$ e il colore mancante diverso da $c$. La colonna
$H$ dà la componente $0c$ di $B$ dopo il primo scambio.
Dopo aver scambiato $H$, l’ultimo cammino collega $P$ a $B$
in $1c$. Poiché $B$ è ormai adiacente ai due condivisi rimasti
nella stessa componente $1c$, anche la seconda riconnessione
è presente in tutte le righe.

| $c$ | $P$ | $B$ | $S$ | Primo cammino | $H$ | Secondo cammino |
| ---: | ---: | ---: | --- | --- | --- | --- |
| 2 | 7 | 31 | $4,6,7,12,14,16,17,23,25,26,28,35,37$ | $30,29,37,42,40,32,20$ | $31,38,39$ | $7,6,17,16,28,37,38,30,31$ |
| 2 | 30 | 8 | $30,33,39,40$ | $7,1,9,10,23,34,33,32,20$ | $8,21,22$ | $30,39,40,33,22,23,12,25,35,26,14,4,6,7,8$ |
| 2 | 20 | 18 | $2,9,20,21$ | $7,1,2,3,4,15,28,29,30$ | $0,5,6,16,18$ | $20,21,9,2,0,7,18$ |
| 3 | 7 | 31 | $1,7,9,10,23,34$ | $30,39,40,33,34,35,25,12,10,21,20$ | $22,23,24,31,32$ | $7,1,9,10,22,34,24,25,3,4,15,28,29,30,31$ |
| 3 | 30 | 8 | $3,4,15,17,25,26,28,29,30,36$ | $7,6,3,2,9,21,20$ | $0,1,8$ | $30,29,28,15,4,3,0,7,8$ |
| 3 | 20 | 18 | $20,32,40,42$ | $7,6,17,16,28,37,42,39,30$ | $18,29,38$ | $20,32,40,42,38,30,18$ |

## 3. Un altro secondo scambio

Sia $P$ il condiviso che passa da $a$ a $c$ nel primo
scambio, e siano $P',P''$ gli altri due. Supponiamo che siano
collegati in $ad$, con $d$ il quarto colore. Scambiamo
quella componente $ad$, portando sia $P'$ sia $P''$ al colore
$d$. I tre privati restano al colore $b$.

Siano $B',B''$ i due privati immediatamente adiacenti a
$P$ sul bordo. Se sono separati in $ab$, possiamo scambiare
in uno dei due, dando ad esso colore $a$ e lasciando l’altro
di colore $b$. I due vertici interni adiacenti a $P$ vedono
entrambi $c,d$ e uno fra $a,b$. Sono quindi forzati ai due
colori distinti $b,a$. Il terzo vertice interno vede due
condivisi di colore $d$ e il proprio privato di colore $a$
o $b$. Può prendere $c$. Il triangolo si reinserisce in tre
scambi.

Nel controesempio si sceglie $P=20$, con $a=1$, $b=0$,
$c=2$, $d=3$. Dopo il secondo scambio, i due privati $8,31$
sono separati in $01$.

| Colori | Componente di Kempe | Bordo risultante |
| --- | --- | --- |
| $12$ | $\{2,9,20,21\}$ | `010102` |
| $13$ | $\{1,2,3,4,7,15,17,25,26,28,29,30,36\}$ | `030302` |
| $01$ | $\{0,1,3,8,11,13,21,22,23,24\}$ | `130302` |

Si reinseriscono $19,43,44$ con i colori $2,1,0$.

## 4. Perché due scambi non bastano qui

Da `010101` un primo scambio $01$, $02$ o $03$ cambia
l’intero bordo con una rinomina dei colori. I quattro cammini
del §1 sopravvivono, con le coppie di colori rinominate
rispettivamente in $12,13$, $20,23$ e $32,30$. Infatti sulle
parti dei cammini che usano il colore comune ai due scambi
cambiano tutti i vertici di quel colore. Resta dunque il caso
difficile della v11, che richiede più di un ulteriore scambio.
Uno scambio $23$ non incontra il bordo.

Resta come prima mossa uno dei sei scambi $ac$ in $P$
del §2, dove $b$ è il colore dei privati e $d$ l’altro colore
mancante. Dopo la prima mossa, gli scambi $ab$ e $bd$
rinominano i colori sul bordo. In $ab$ il bordo interessato
è un cammino che evita $P$, mentre in $bd$ il collegamento
originario dei tre privati è invariato. Per le altre coppie
si controllano direttamente queste possibilità.

| Secondo scambio | Esito sul bordo |
| --- | --- |
| $ac$ | Si torna al bordo alternato, oppure ci sono due condivisi di colore $c$, uno di colore $a$ e tutti i privati di colore $b$. |
| $ad$ | La prima riconnessione obbliga a dare $d$ a entrambi i condivisi rimasti di colore $a$. |
| $cd$ | Cambia solo $P$, da $c$ a $d$. |
| $bc$ | Cambia il privato opposto a $P$, oppure cambia l’altro gruppo di terminali $bc$. I due esiti differiscono per una rinomina di $b,c$. |

Nei primi tre casi, quando il bordo usa tre colori, due
vertici interni vedono tutti e tre e sono forzati al quarto.
Nel caso $bc$, i due vertici interni adiacenti a $P$ vedono
entrambi $a,b,c$ dopo lo scambio del privato opposto. Anche
qui sono forzati allo stesso colore. Quindi in nessun caso
si reinserisce il triangolo con due scambi.

## 5. Certificato dell’immersione

Nella lista di facce orientate, le lettere dopo `9` proseguono
la numerazione nell’ordine `A`–`Z`, poi `a`–`i`. Ogni lato
compare due volte, nei due versi, e il link di ciascun
vertice è un ciclo. Si hanno $45$ vertici, $129$ lati e $86$
facce, quindi l’immersione è sulla sfera.

~~~text
017 021 032 063 076 129 187 198 23B 2B9 34D 364
3DP 3PB 45F 465 4ED 4FE 56H 5GF 5HG 67I 6IH 78i
7JI 7iJ 89L 8Ki 8LK 9AL 9BA ABC ACN AML ANM BPC
CON CPO DEQ DQZ DZP EFR ERQ FGS FSR GHT GTS HIT
IJU IUT JhU Jih KLW KVh KWV Khi LMW MNY MXW MYX
NOY OPZ OZY QRa QaZ RSa STb Sba TUc Tcb UVd Udc
UhV VWe Ved WXe XYf Xfe YZf Zaf abf bcg bgf cdg
deg efg
~~~

I triangoli sono tutti facce. Non ci sono quadrilateri senza
corde. I soli cicli senza corde di lunghezza cinque sono i 19
link dei vertici di grado cinque elencati nel §1. Ciascuno
isola il proprio centro. Questi controlli danno la
6-connettività interna per il motivo seguente.

Sia $S$ un separatore minimale per inclusione. Ogni suo
vertice tocca tutte le componenti di $T-S$. Nella rotazione
di ciascun vertice di $S$, i vicini in due componenti diverse
devono essere separati nei due sensi da due altri vertici di
$S$. Due vicini consecutivi, infatti, sono adiacenti. In
particolare $|S|\ge 3$. Contraendo le due componenti si
ottiene un $K_{2,|S|}$ piano. Un eventuale lato tra due
vertici di $S$ deve stare in una faccia di quel bipartito e
quindi unire due vertici consecutivi nell’ordine ciclico
di $S$. Poiché ogni vertice di $S$ ha almeno due vicini in
$S$, il sottografo indotto da $S$ è proprio il ciclo senza
corde in quell’ordine.

La garanzia generale di tre scambi rimane da dimostrare. Il
§3 aggiunge una scelta dopo il primo scambio e copre questo
controesempio alla regola delle sei partenze della v11.
