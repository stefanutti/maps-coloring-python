# Sciogliere l’identificazione fra due pentagoni

Per due pentagoni adiacenti si può colorare una volta il quoziente della
v1, sciogliere l’identificazione e fare gli scambi sul grafo esterno.
L’ordine del bordo garantisce due scambi iniziali anche quando entrambi
i cammini bloccanti persistono. Un esempio di 17 vertici richiede
esattamente tre scambi nell’esterno e ha una colorazione del quoziente
che è fissa a meno di permutazioni dei colori. Resta da provare che
una scelta di riduzione funzioni in ogni nucleo chiuso.
[Quoziente della v1](general_closed_core_reduction_pen_and_paper-v1.md#2-due-pentagoni-adiacenti) ·
[Caso dei pentagoni isolati](general_closed_core_reduction_pen_and_paper-v2.md)

## 1. I due scambi sempre disponibili

Indichiamo con $u,v$ gli adiacenti di grado cinque. Tolti $u,v$,
il bordo di $E=T-\{u,v\}$ è $(x,p,q,y,r,s)$. Si identifica $x$ con $y$
lungo il buco, si colora il ridotto $K$ con tre vertici in meno e
si copiano i colori in $E$. Se le coppie di colori su $pq$ e $rs$
differiscono, si reinseriscono $u,v$ dando a ciascuno il colore libero.

Altrimenti indichiamo con $a$ il colore di $x,y$, con $b,c$ quelli
di $p,q$ e con $d$ il quarto. Se i due terminali di colore $b$ sono
in componenti $bd$ distinte, si scambia su una delle due e si
reinseriscono $u,v$. Lo stesso vale per $c$ e la coppia $cd$.

Supponiamo che esistano entrambi i cammini bloccanti. Ciascun
cammino collega un vertice dell’arco $x p q y$ a uno dell’arco
$y r s x$. Il cammino $cd$ separa $x$ da $y$ nella coppia
complementare $ab$, per l’alternanza degli estremi nel disco.
Il cammino $bd$ li separa nella coppia $ac$. Si può quindi
scambiare sulla componente di $x$ in una qualsiasi delle due
coppie. I quattro esiti si leggono direttamente dagli archi
del bordo.

| Bordo iniziale | Scambio $ab$ in $x$ | Scambio $ac$ in $x$ |
|---|---|---|
| $a b c a b c$ | $b a c a b c$ | $c b c a b a$ |
| $a b c a c b$ | $b a c a c a$ | $c b c a c b$ |

In tutti gli esiti $x,y$ hanno colori diversi e il colore $d$ è
ancora disponibile per reinserire ciascuno dei due pentagoni
preso singolarmente. Si può proseguire sull’esterno a sei
posizioni oppure reinserire uno dei due e usare la stessa
rotazione di Kempe prevista per il singolo pentagono. Lo
scambio iniziale è garantito. La terminazione del reinserimento
richiede un argomento ulteriore.

## 2. Quando gli scambi sul quoziente sono solo rinomine

Nel nucleo internamente 6-connesso, due vertici non adiacenti
hanno al più due vicini comuni. Ogni coppia di vicini comuni
deve essere adiacente, altrimenti compare un quadrilatero
senza corde. Tre vicini comuni darebbero quindi un $K_4$ con
un triangolo separatore. I soli vicini comuni di $x,y$ sono
perciò $u,v$. Dopo la loro rimozione l’identificazione conserva
il numero di archi. Il quoziente $K$ è piano, semplice e ha
$3|V(K)|-6$ archi, quindi è una triangolazione.

In una colorazione di $K$, se tutti e sei i sottografi indotti
da due colori sono foreste, ciascuno è un albero. Infatti la
somma dei numeri di componenti è $3|V(K)|-|E(K)|=6$ e ogni
sottografo è non vuoto. Scambiare su un albero intero rinomina
globalmente i suoi due colori. Viceversa, se tutte le coppie
sono connesse, la stessa somma implica che siano acicliche.
Questa condizione è verificabile sulla sola colorazione ottenuta
per induzione. Una colorazione aciclica con i due colori
mancanti uguali va quindi trattata nell’esterno dopo avere
sciolto l’identificazione. [Colorazioni acicliche di triangolazioni](https://doi.org/10.1016/j.ipl.2015.12.005)

## 3. Un esempio che richiede tre scambi

Il nucleo seguente è in formato graph6.

~~~text
P|fIJCpCGo``@`?o_MG?r?Bs
~~~

Il nucleo ha 17 vertici. Si tolgono $11,12$, si fondono $5,16$
e si assegna al quoziente la parola `01231203010123` in ordine
crescente di vertice, conservando l’etichetta $5$. I sei
sottografi bicolori sono alberi. Il bordo nell’esterno è
$(5,4,10,16,13,6)$ e la sua parola iniziale è `210210`.
Gli scambi seguenti usano sempre le etichette originali dei
colori.

| Coppia | Componente scambiata nell’esterno | Nuova parola sul bordo |
|---|---|---|
| $0,2$ | $\{0,2,5,6,8,14\}$ | `010212` |
| $2,3$ | $\{0,3,6,7,8\}$ | `010213` |
| $0,2$ | $\{2,3,7,10,14,16\}$ | `012013` |

Ora $11$ prende il colore $3$ e $12$ il colore $2$.
L’ultimo scambio rende di nuovo uguali anche i colori di
$5,16$. Il percorso nell’esterno rientra così nel quoziente
con una colorazione estendibile.
La distanza minima è tre. A distanza zero, uno e due si
trovano rispettivamente uno, tre e dieci stati a meno di
rinomina, tutti bloccati. Fra i 21 stati nuovi a distanza
tre, due si estendono.

## 4. Quanto regge la stessa regola

Su 2.500 nuclei di 26 vertici si è scelta per ogni coppia
una colorazione del quoziente con un ordine fissato, usando
solo il ridotto. Tutte le 50.118 partenze sono arrivate a
un’estensione dopo avere sciolto l’identificazione, con
al più tre scambi nell’esterno. Tenendo fusa la coppia
sono risultate bloccate 308 partenze anche dopo l’esplorazione
completa delle rispettive orbite.

Si è anche fissato $x$ come il minore dei due vertici fusi.
Nei 4.365 casi con entrambi i cammini bloccanti è bastato
provare come prima mossa uno dei due scambi in $x$ del §1.
Da lì l’estensione ha richiesto un altro scambio in 4.231
casi e due in 134 casi.

L’enumerazione di **tutte** le colorazioni dei quozienti
su 62 nuclei di 20 vertici e 70 nuclei di 26 vertici ha
dato 366.351 partenze, tutte entro tre scambi. Sulla mappa
di 180 vertici che evita le corone già certificate, tutte
le 62 coppie hanno dato un’estensione in al più due scambi
partendo dalla prima colorazione del rispettivo ridotto.
[Mappa di 180 vertici](primal_catalogue_obstruction-v1.md)

Per chiudere il caso dei pentagoni adiacenti con questa
regola basta provare che in ogni nucleo ci sia una coppia
per cui qualunque colorazione restituita dall’induzione
ammetta un’estensione nella propria orbita dopo lo
scioglimento. Il limite di tre scambi è una domanda più
forte. La discesa richiede una cancellazione di due vertici,
un’identificazione e un’unica chiamata induttiva.
