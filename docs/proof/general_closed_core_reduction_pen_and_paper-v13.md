# Anche la nuova mossa della v12 può bloccarsi in tutte e sei le partenze

Esiste una colorazione del ridotto comune in cui tutte e sei
le partenze hanno entrambe le riconnessioni della v11 e in
tutte e sei fallisce anche la mossa del §3 della v12. Il
controesempio ha 82 vertici, è internamente 6-connesso e ogni
componente del sottografo dei pentagoni è un triangolo o un
singoletto. La stessa colorazione si estende in esattamente
tre scambi con una sequenza diversa.
[Mossa della v12](general_closed_core_reduction_pen_and_paper-v12.md#3-un-altro-secondo-scambio)

## 1. Costruzione del nucleo

Si usano le due triangolazioni seguenti, numerate da zero
separatamente. La prima, $A$, ha 47 vertici.

~~~text
n|CKeD@WG?fB?BA@@_GG@@?CE?GE?GA?C?_??M?G?O?_@O@??_@?@o?_?K?G?@_@??E?C??E????E?G??@?C???w@???A?G???[?_???[@????K@????F?_????oG????E@?????[C?????^G?????Bw??B?E??@_@_??@??B?B?O?{?G?????
~~~

La seconda, $B$, ne ha 45.

~~~text
lNeKad@W??cBG@M?_?WWB@?EE?GE?GB?D?w??A?G???_@oB??_B??g?_?C?G?@o@??A?C??K?G??E????A?C?_@o@???E?G???S?_???[@????G@????M?_???@OG????E@?????WC?????}G?????Fw????[@???E?E?@
~~~

Si tolgono $16,28$ da $A$ e $0,6$ da $B$. Si incollano i
due dischi sul ciclo di sei vertici, identificando per
posizione le due righe. I lati del ciclo si contano una volta.

| Disco | Vertici sul ciclo di incollaggio |
| --- | --- |
| $A-\{16,28\}$ | $15,5,17,45,37,27$ |
| $B-\{0,6\}$ | $3,4,5,17,18,7$ |

Si rinumerano da zero prima i vertici superstiti di $A$ in
ordine crescente, poi quelli di $B$ fuori dal ciclo di
incollaggio, sempre in ordine crescente. Ne risulta il nucleo
$T$ con $82$ vertici e $240$ lati. L’incollaggio dei due
dischi dà un’immersione sulla sfera. In $T$ ci sono $160$
triangoli, tutti facciali, nessun quadrilatero senza corde e
$31$ cicli senza corde di lunghezza cinque. Questi ultimi
sono esattamente i link dei vertici di grado cinque. Ne
segue la 6-connettività interna, per il criterio dei
separatori minimali della v12. Le componenti dei pentagoni
in $T$ sono otto triangoli e sette singoletti.
[Criterio sui separatori](general_closed_core_reduction_pen_and_paper-v12.md#5-certificato-dellimmersione)

## 2. La colorazione e i diciotto cammini

Si toglie il triangolo $(18,41,42)$, lasciando il disco $D$
con bordo $(8,7,17,28,29,19)$. La parola seguente dà i colori
sui vertici di $D$ in ordine crescente.

~~~text
0323132101302320101201010331032321202103001320121230203210202131121031302302103
~~~

La colorazione è propria. I tre condivisi $7,28,19$ hanno
colore $1$, quindi identificandoli si ha una colorazione
del ridotto comune. I privati $8,17,29$ hanno colore $0$
e sono tutti collegati sia in $02$ sia in $03$.

| Colori | Da $8$ a $17$ | Da $8$ a $29$ |
| --- | --- | --- |
| $02$ | $8,20,21,31,39,33,23,12,11,2,0,6,17$ | $8,20,21,31,39,35,36,37,29$ |
| $03$ | $8,1,0,3,11,10,21,32,39,40,36,27,17$ | $8,1,0,3,11,10,21,30,29$ |

Per ciascuna partenza si indica il colore mancante $c$ e il
condiviso $P$ scelto per lo scambio $1c$. Sia $d$ l’altro
colore mancante. Il primo cammino collega gli altri due
condivisi in $1d$ dopo il primo scambio. Il secondo collega
$P$ al privato opposto in $1c$ dopo lo scambio $0c$ su quel
privato. È la seconda riconnessione della v11. Il terzo
cammino collega in $01$ i due privati adiacenti a $P$ dopo
lo scambio $1d$ sui due condivisi rimasti. È il blocco della
mossa del §3 della v12. Il secondo e il terzo cammino si
leggono dopo due scambi alternativi, a partire dalla stessa
colorazione dopo il primo scambio.

| $c$ | $P$ | Prima riconnessione | Seconda riconnessione della v11 | Collegamento che blocca la v12 |
| ---: | ---: | --- | --- | --- |
| 2 | 7 | $28,27,35,40,38,30,19$ | $7,6,16,55,64,63,72,78,69,68,67,35,36,28,29$ | $8,9,11,4,44,6,17$ |
| 2 | 28 | $7,1,9,10,22,32,31,30,19$ | $28,37,38,31,21,22,12,24,33,34,35,67,68,69,78,72,63,64,55,16,6,7,8$ | $17,16,44,4,11,10,21,30,29$ |
| 2 | 19 | $7,1,2,3,4,5,16,27,28$ | $19,20,9,2,0,7,17$ | $29,38,39,34,25,13,11,3,0,1,8$ |
| 3 | 7 | $28,37,38,31,32,33,24,12,10,20,19$ | $7,1,9,10,21,32,23,24,13,4,5,16,27,28,29$ | $8,1,0,6,17$ |
| 3 | 28 | $7,6,3,2,9,20,19$ | $28,27,16,5,4,3,0,7,8$ | $17,6,0,2,11,13,25,34,39,38,29$ |
| 3 | 19 | $7,6,16,55,64,63,72,78,69,68,67,35,40,37,28$ | $19,30,38,40,36,28,17$ | $29,37,36,35,39,33,23,12,11,9,8$ |

Le componenti effettivamente scambiate si possono controllare
direttamente sulla parola iniziale e sugli spigoli di $D$.
$S$ è la componente del primo scambio $1c$. Dopo aver scambiato
$S$, $H$ è la componente del privato opposto in $0c$ e $J$
quella degli altri due condivisi in $1d$.

| $c$ | $P$ | $S$ | $H$ | $J$ |
| ---: | ---: | --- | --- | --- |
| 2 | 7 | $6,7,12,16,22,24,33,34,35,45,47,49,50,51,52,55,58,59,61,63,64,66,67,68,69,72,75,78,79$ | $29,36,37$ | $19,26,27,28,30,35,38,40,47,57,58,81$ |
| 2 | 28 | $28,31,37,38$ | $8,20,21$ | $1,7,9,10,19,22,30,31,32$ |
| 2 | 19 | $2,9,19,20$ | $0,6,17,44$ | $1,2,3,4,5,7,13,16,24,27,28$ |
| 3 | 7 | $1,7,9,10,22,32$ | $21,22,23,29,30$ | $6,10,12,16,19,20,24,28,31,32,33,34,35,37,38,45,47,49,50,51,52,55,58,59,61,63,64,66,67,68,69,72,75,78,79$ |
| 3 | 28 | $3,4,5,13,16,24,27,28$ | $0,1,8$ | $2,3,6,7,9,19,20$ |
| 3 | 19 | $19,30,38,40$ | $17,27,36,43,65,73,74,80,81$ | $6,7,12,16,22,24,28,33,34,35,37,40,45,47,49,50,51,52,55,58,59,61,63,64,66,67,68,69,72,75,78,79$ |

## 3. Cambiare due volte lo stesso condiviso

Nel caso con bordo alternato, siano $a,b$ i colori dei
condivisi e dei privati e siano $c,d$ i due mancanti. Dopo
uno scambio $ac$ in $P$, si può scambiare $cd$ in $P$.
Sul bordo solo $P$ usa uno fra $c,d$, quindi passa da $c$
a $d$ e il resto del bordo resta invariato. Si controlla
adesso se gli altri due condivisi sono separati in $ac$.
Se lo sono, uno scambio $ac$ in uno dei due produce tre
condivisi di colori distinti $a,c,d$. I tre privati sono
ancora $b$. Ciascun vertice interno può prendere il colore
del condiviso a cui non è adiacente.

Nel nostro nucleo la sequenza è la seguente.

| Colori | Componente di Kempe | Bordo risultante |
| --- | --- | --- |
| $12$ | $\{2,9,19,20\}$ | `010102` |
| $23$ | $\{19,30,31,32,33\}$ | `010103` |
| $12$ | $\{2,9,20,28,30,37,38\}$ | `010203` |

Si reinseriscono $18,41,42$ con i colori $3,1,2$.

Per verificare che tre scambi sono necessari in questo
esempio, si distinguono i primi scambi che lasciano il bordo
alternato da quelli che cambiano un solo condiviso. Dopo
$01$, $02$ o $03$, gli stessi quattro cammini del §2
collegano i privati nelle coppie rispettivamente $12,13$,
$20,23$ e $32,30$. Nel primo gruppo di partenze il bordo
resta dunque nel caso che richiede più di un ulteriore
scambio. Nel secondo gruppo tutti i primi cammini della
tabella sono presenti, quindi vale il controllo del §4
della v12 per il secondo scambio. L’enumerazione indipendente
di tutte le componenti sul bordo fino a tre scambi dà lo
stesso minimo.
[Analisi del secondo scambio](general_closed_core_reduction_pen_and_paper-v12.md#4-perché-due-scambi-non-bastano-qui)

La mossa del §3 chiude questo esempio. Resta aperto se per
ogni colorazione del ridotto esista una sequenza entro tre
scambi.
