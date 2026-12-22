# Un solo ridotto per un triangolo di pentagoni

La [v10](general_closed_core_reduction_pen_and_paper-v10.md) dà una
scelta prima della colorazione quando il nucleo contiene un diamante.
Fra i nuclei con pentagoni adiacenti e senza diamante si possono
studiare separatamente gli spigoli pentagonali fuori da ogni
triangolo di pentagoni e i triangoli isolati di pentagoni. Se
tutti gli spigoli fra pentagoni appartengono a triangoli, questi
sono disgiunti per vertici e sono componenti del sottografo
dei pentagoni.
[Geometria dei triangoli di pentagoni](general_closed_core_reduction_pen_and_paper-v5.md#1-una-scelta-puramente-geometrica)

## 1. La scelta comune prima della colorazione

Siano $U,V,X$ i vertici di un triangolo di grado cinque. Ogni lato
del triangolo ha un terzo vertice esterno al triangolo. Chiamiamo
questi tre vertici $P_0,P_1,P_2$. Ciascuno di $U,V,X$ ha anche un
vicino che appartiene solo alla sua corona, fra i due $P_i$ che
gli sono adiacenti. Chiamiamo questi altri tre vertici $B_0,B_1,B_2$
e disponiamo gli indici in modo che il bordo di
$D=T-\{U,V,X\}$ sia $(B_0,P_0,B_1,P_1,B_2,P_2)$.

Per vedere la stessa geometria nella notazione della v9, si scelga
il lato $UV$. Allora $x=X$, i tre $P_i$ sono $p,y,s$ e i tre $B_i$
sono $z,q,r$, dove $z$ è il vicino esterno di $X$ fra $s,p$.
La tripla identificazione $p=y=s$ e la cancellazione di $X$
producono la triangolazione $D/(P_0=P_1=P_2)$, con cinque vertici
in meno di $T$. Cambiare il lato del triangolo cambia soltanto
la numerazione dei sei vertici. Si ottiene sempre lo stesso
ridotto, quindi basta **una sola chiamata induttiva**.
[Validità della tripla identificazione](general_closed_core_reduction_pen_and_paper-v9.md#1-i-due-nuovi-ridotti)

In questa versione si reinseriscono $U,V,X$ insieme. Per scambio
sul bordo intendiamo uno scambio su un’intera componente che tocca
il bordo di $D$, che comprende anche $z$ nella notazione della v9.

## 2. Un solo caso da riaprire

Si scioglie l’identificazione e chiamiamo $a$ il colore comune
di $P_0,P_1,P_2$. Ciascuno dei tre vertici da reinserire ha due
colori liberi. Deve evitare $a$ e il colore del proprio $B_i$.
Per colorare il triangolo servono tre colori distinti, uno per
lista. Tre liste di due elementi su tre colori ammettono una
scelta distinta se e solo se la loro unione ha tre elementi.
Quindi il reinserimento è immediato ogni volta che i tre $B_i$
non hanno tutti lo stesso colore.

Resta il bordo alternato $b,a,b,a,b,a$. Indichiamo con $c,d$
i due colori assenti. Se i tre $B_i$ non stanno tutti in una
componente $bc$ o non stanno tutti in una componente $bd$, si
scambia su una delle componenti di quella coppia che incontrano
il bordo. I $P_i$ restano di colore $a$ e i $B_i$ usano ora due
colori. Si reinserisce il triangolo con uno scambio.

Se i $B_i$ sono collegati tutti e tre sia in $bc$ sia in $bd$,
l’alternanza degli estremi separa a due a due i $P_i$ in $ad$
e in $ac$. In questo caso uno scambio è insufficiente. In $ab$
si rinomina l’intero bordo. In $bc$ o $bd$ si cambia allo stesso
modo il colore di tutti i $B_i$. In $cd$ nessun vertice è sul
bordo. In $ac$ o $ad$ cambia un solo $P_i$ e i due vertici del
triangolo che gli sono adiacenti sono forzati allo stesso colore.

Si può scambiare $ac$ in un $P_i$ e provare $ad$
in uno dei due $P_j$ rimasti di colore $a$. Il secondo scambio
riesce se quei due sono ancora separati in $ad$. I tre $P_i$
hanno allora colori $a,c,d$ distinti e tutti i $B_i$ conservano
$b$. Ciascun vertice del triangolo prende il colore del $P_i$
che non gli è adiacente. I tre colori assegnati sono distinti.
Le stesse mosse valgono invertendo $c,d$.

## 3. Un cammino che garantisce due scambi

Fissiamo come primo scambio $ac$ nella componente di $P_i$.
Sia $B_j$ il vertice privato fra gli altri due $P$ lungo l’arco
di bordo che evita $P_i$. Se esiste già un cammino $bc$ che
collega $B_j$ a un altro $B$ ed evita la componente scambiata,
quel cammino sopravvive. Dal suo ordine sul bordo segue che i
due $P$ rimasti sono separati in $ad$. Lo scambio descritto
nel §2 chiude dunque il triangolo.

La stessa prova funziona se il cammino $bc$ compare dopo il
primo scambio. In questo caso il cammino può passare per un
vertice che aveva colore $a$ e ha ora colore $c$. È il caso in
cui occorre capire come il primo scambio ricompone le componenti.

## 4. Una seconda uscita dopo il primo scambio

Supponiamo che, dopo lo scambio $ac$ in $P_i$, i due $P$ rimasti
siano collegati in $ad$. Il loro cammino separa $B_j$ da tutti
gli altri terminali di colori $b,c$, compreso il $P_i$ che ora
ha colore $c$. Scambiare la componente $bc$ di $B_j$ cambia
quindi soltanto $B_j$ sul bordo, da $b$ a $c$.

I due $P$ rimasti e $B_j$ formano ora un cammino $ac$ di due
spigoli sul bordo. Se $P_i$ è in un’altra componente $ac$,
scambiamola. I tre $P$ tornano dello stesso colore $a$, mentre
un solo $B$ ha colore $c$. Il criterio delle tre liste del §2
completa il reinserimento. Questa sequenza usa tre scambi.

Ci sono sei partenze, una per ciascun $P_i$ e ciascun ordine
dei colori $c,d$. Affinché nessuna delle due regole dei §§2 e 4
riesca, in tutte e sei deve accadere quanto segue.

1. Dopo il primo scambio i due $P$ rimasti si collegano in $ad$.
2. Dopo lo scambio $bc$ in $B_j$, anche $P_i$ si collega agli
   altri due $P$ in $ac$.

Queste sono condizioni necessarie anche per una partenza che
richieda più di tre scambi, perché ciascuna delle due regole
fornisce una sequenza entro quel limite.

Le due riconnessioni devono usare vertici appena ricolorati.
Il primo cammino $ad$ deve attraversare un vertice passato da
$c$ ad $a$, perché prima della mossa i suoi estremi erano
separati. Il cammino $ac$ della seconda riconnessione deve
attraversare un vertice passato da $b$ a $c$ nel secondo scambio.
Il primo scambio infatti lascia invariato il sottografo $ac$,
in cui $P_i$ era separato dagli altri due $P$.

## 5. Controlli ed esempi

Nelle prime cinque mappe oracolo da circa 8.000 facce, si sono
campionati 40 triangoli isolati di pentagoni. Dalle colorazioni
perturbate degli esterni si sono ottenute 163 partenze con bordo
alternato. In 159 è bastato lo scambio su una componente dei
vertici privati. Nelle altre quattro è bastata la regola dei
due scambi sui vertici condivisi del §2.

Su 555 nuclei piccoli certificati si sono enumerate tutte le
colorazioni con bordo alternato per i 574 triangoli isolati.
Uno scambio basta in 10.462 partenze e due sono necessari e
sufficienti nelle altre 1.486. In quattro di queste nessun
cammino del §3 è già protetto prima della mossa. Un nucleo di
28 vertici è dato dal graph6 seguente.

~~~text
[|fIID`GH_a@E@B__OGE@?OC@oG?_W?_C?[@?@?W?K?_?[@??GB??K?_?BYG???v
~~~

Si tolgono $0,4,5$, il bordo di $D$ è $(6,1,2,3,12,13)$ e la
parola sui suoi vertici in ordine crescente è
`1010231230131302302120203`. Qui $b=0,a=1,c=2,d=3$. Scambiando
$12$ su $\{3,9,10,18\}$, il nuovo cammino $02$ è
$(6,7,17,9,2)$. Passa per $9$, che prima aveva colore $1$.
Questo cammino separa i vertici $1$ e $13$ nei colori $1,3$.
La componente $1,3$ del vertice $1$ è $\{1,8\}$. Dopo il
secondo scambio il bordo è `030201` e si danno ai vertici
$0,4,5$ rispettivamente i colori $1,3,2$.

Un secondo campione ha prodotto un triangolo isolato in
ciascuna di 10.675 triangolazioni, sostituendo un vertice di
grado sei con tre pentagoni. Si sono esaminate fino a 500
colorazioni con bordo alternato per triangolazione.

| Minimo numero di scambi | Colorazioni |
| ---: | ---: |
| 1 | 5.242.544 |
| 2 | 91.597 |
| 3 | 8 |

Per tutti e otto i casi da tre scambi si è verificata
separatamente la 6-connettività interna e si sono iterate
tutte le mosse sul bordo a distanza uno e due. In tutti e
otto funziona la regola del §4. Il campione contiene anche
18 partenze in cui due scambi bastano con una sequenza diversa
da quella del §2. Enumerando poi tutte le 50.648 colorazioni
con bordo alternato degli otto nuclei, il §2 copre le partenze
in uno o due scambi e il §4 copre le altre 16.

Per un esempio con tre scambi necessari, il graph6 seguente
ha 46 vertici.

~~~text
m|eMI@@WH_a@E@A?`_GG@?OC@?GB?G@_C?W@?B?G?G?_?w@??O@??W?_?E?G??o@??B?C??E?G??E?G??B_C???W@???A?G???[?_???W@????[@????E?_???@_G????K@?????{C?????Ow?????wG?????NKE?W????OoA????G
~~~

Si tolgono $6,44,45$. Il bordo di $D$ è $(7,1,0,5,15,16)$
e la colorazione di partenza, sui vertici di $D$ in ordine
crescente, è `0131210202030301313131212120202023031313012`.
Nel §4 si scelgono $a=1,b=0,c=3,d=2$, con $P_i=5$ e
$B_j=7$. Le componenti scambiate sono le seguenti.

| Colori | Componente | Bordo risultante |
| --- | --- | --- |
| $1,3$ | $\{5,14,26,36,37,38,39,40\}$ | `010301` |
| $0,3$ | $\{7,17,28,37\}$ | `310301` |
| $1,3$ | $\{5,14,26,36\}$ | `310101` |

Si reinseriscono $6,44,45$ con i colori $2,3,0$.

## 6. Passo rimasto

Occorre dimostrare che per almeno una delle sei partenze una
delle due riconnessioni del §4 è impossibile, oppure trovare
un’altra sequenza corta nel caso in cui accadano entrambe per
tutte le partenze. Una prova chiuderebbe i triangoli isolati
con il ridotto comune.
Fra i nuclei con pentagoni adiacenti rimarrebbe la scelta per
una coppia fuori da ogni triangolo di pentagoni, i cui due
vertici opposti sono entrambi di grado almeno sei.
