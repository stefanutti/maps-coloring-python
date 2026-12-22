# Un ridotto alternativo per il triangolo isolato

La [v15](general_closed_core_reduction_pen_and_paper-v15.md)
mostra che il ridotto con la tripla identificazione può
richiedere quattro scambi sul bordo. Esiste un altro ridotto,
scelto prima della colorazione, che identifica due condivisi
e aggiunge uno spigolo fra due privati. Anche questo ridotto
è una triangolazione semplice più piccola. La sua unica
parola di bordo difficile usa quattro colori e il blocco
al primo scambio equivale a tre collegamenti fra gli stessi
due vertici. Nella classe più ampia dei nuclei internamente
6-connessi, anche questo ridotto può richiedere quattro
scambi.

## 1. La riduzione

Siano $X_0,X_1,X_2$ i vertici del triangolo isolato. Nel
disco $D=T-\{X_0,X_1,X_2\}$ usiamo l’ordine ciclico
$(B_0,P_0,B_1,P_1,B_2,P_2)$. Il vertice $X_i$ è adiacente
al proprio privato $B_i$ e ai condivisi ai suoi lati.
Dentro il buco si disegnano gli spigoli $B_0 B_1$ e
$P_1 P_2$, che non si incrociano. Si conserva il primo e
si contrae il secondo. Qualunque dei tre condivisi può
avere il ruolo di $P_0$.

I vertici $P_1,P_2$ sono indipendenti in $T$ e hanno già
due vicini comuni, $B_2$ e $X_2$. In una triangolazione
internamente 6-connessa due vertici non adiacenti hanno
al più due vicini comuni. Ogni coppia di vicini comuni
deve essere adiacente, altrimenti si avrebbe un
quadrilatero indotto. Tre vicini comuni formerebbero
quindi un triangolo che separa i due vertici. Nel disco
$D$ l’unica duplicazione della contrazione è verso $B_2$.

Se $T$ ha $n$ vertici, $D$ ha $n-3$ vertici e $3n-18$
spigoli. Le due aggiunte, lo spigolo contratto e la
soppressione del duplicato lasciano $3n-18$ spigoli su
$n-4$ vertici. Il grafo è piano e semplice. L’uguaglianza
$3n-18=3(n-4)-6$ dà la triangolazione richiesta.

## 2. L’unica parola difficile

Si scioglie l’identificazione e poi si usa il disco $D$
per tutti gli scambi. Il colore comune di $P_1,P_2$ è $a$
e quello di $P_0$ è $c$. I privati $B_0,B_1$ hanno colori
distinti, perché erano gli estremi dello spigolo aggiunto.

Se $a=c$, tutti i condivisi hanno lo stesso colore. Le
tre liste per $X_0,X_1,X_2$ hanno due elementi su tre
colori possibili e almeno due liste sono diverse. Si
scelgono quindi tre colori distinti.

Se $a\ne c$, i colori di $B_0,B_1$ sono gli altri due,
$b,d$. I vertici $X_0,X_1$ sono forzati rispettivamente
a $d,b$. Il terzo vertice può prendere $c$ quando $B_2$
ha un colore diverso da $c$. L’unica parola difficile è
dunque $(b,c,d,a,c,a)$, che scriviamo `023121` ponendo
$(b,a,c,d)=(0,1,2,3)$.

## 3. I tre collegamenti da spezzare

Nella parola `023121`, le sole coppie che possono dare
un reinserimento in uno scambio sono le tre che
contengono $2$. Nella tabella, le cifre della seconda
colonna sono posizioni sul bordo, numerate da zero.
I due gruppi devono trovarsi in componenti distinte.

| Colori | Gruppi da separare | Vertici di colore $2$ da separare |
| --- | --- | --- |
| $02$ | `01` e `4` | $P_0,B_2$ |
| $12$ | `1` e `345` | $P_0,B_2$ |
| $23$ | `12` e `4` | $P_0,B_2$ |

In $02$ o $23$ si può cambiare soltanto $B_2$ sul bordo,
così $X_2$ prende $2$. In $12$ si può cambiare soltanto
$P_0$, dunque i tre condivisi diventano uguali. Scambiare
sull’altro gruppo ha lo stesso effetto sul reinserimento
a meno di rinomina. Se invece i gruppi sono connessi,
si ottiene soltanto una rinomina sul bordo.

In $03$ un eventuale scambio su un solo privato rende
uguali $B_0$ e $B_1$, forzando lo stesso colore su $X_0$
e $X_1$. In $01$ gli unici gruppi possibili sono `05` e
`3`. Dopo lo scambio su `3` la parola `023021` forza
il colore $3$ sia su $X_0$ sia su $X_2$. Lo scambio su
`05` equivale a questo sul bordo dopo una rinomina. Il
caso $13$ si ottiene riflettendo il bordo e scambiando i
nomi $0,3$. Questo esaurisce le sei coppie.

### Una condizione sufficiente per due scambi

Supponiamo che tutti e tre i collegamenti siano presenti.
Un cammino $12$ da $P_0$ a $B_2$ separa $B_0$ da $B_1$
in $03$, perché i quattro estremi si alternano sul bordo.
Sia $M_1$ la componente $03$ di $B_1$. Se esiste un
cammino $02$ da $P_0$ a $B_2$ che evita $M_1$, si scambia
$03$ in $B_1$. Il cammino $02$ sopravvive e separa
$P_1$ da $P_2$ in $13$. Scambiando $13$ in uno dei due
si ottengono tre colori distinti per la ricostruzione.
Per riflessione vale la stessa prova se un cammino $23$
evita la componente $03$ di $B_0$.

Quindi in una partenza che richieda più di due scambi
ogni cammino $02$ deve incontrare la componente $03$
del privato di colore $3$, e ogni cammino $23$ quella
del privato di colore $0$. I due collegamenti devono
entrare nelle regioni opposte delimitate dal cammino
$12$.

### Lunghezza minima dei tre cammini

$P_0,B_2$ non possono avere un vicino comune nel disco
$D$. Un tale vicino $w$ starebbe fuori dal bordo del
buco e darebbe il ciclo indotto
$(P_0,w,B_2,X_2,X_0)$. Dall’ordine ciclico dei cinque
vicini di $X_0$, $X_1$ sta da una parte, e $B_0,P_2$
stanno dall’altra. Anche $P_1$ sta dalla parte di
$X_1$, perché vi è adiacente. Il ciclo di lunghezza
cinque separerebbe almeno due vertici per parte,
violando la 6-connettività interna. Poiché i due estremi
hanno lo stesso colore, ciascuno dei tre cammini del
blocco ha almeno quattro spigoli.

## 4. Un nucleo in cui servono tre scambi

Segue la lista di adiacenza del nucleo d’esempio, con
80 vertici e 234 spigoli. I pentagoni formano otto
triangoli e sei singoletti. Il nucleo è piano. I 156
triangoli sono facciali, i quadrilateri indotti sono
assenti e i 30 cicli indotti di lunghezza cinque sono
i link dei pentagoni. Questo certifica la 6-connettività
interna come nella v15.

<details>
<summary>Lista di adiacenza completa</summary>

~~~plaintext
 0: 5 6 8 9 10 42
 1: 2 4 5 10 44 53 64
 2: 1 3 10 12 54 64 65
 3: 2 12 13 14 45 54 79
 4: 1 5 15 16 42 44 48
 5: 0 1 4 10 42
 6: 0 7 8 17 42
 7: 6 8 17 18 20
 8: 0 6 7 9 20
 9: 0 8 10 11 20 21 22
10: 0 1 2 5 9 11 12
11: 9 10 12 22 23 24
12: 2 3 10 11 13 24
13: 3 12 14 24 25 26
14: 3 13 15 26 41 45 46
15: 4 14 16 27 41 46 48
16: 4 15 17 27 28 29 42
17: 6 7 16 18 29 42
18: 7 17 19 20 29 30
19: 18 20 21 30 31
20: 7 8 9 18 19 21
21: 9 19 20 22 31 32
22: 9 11 21 23 32
23: 11 22 24 32 33 34
24: 11 12 13 23 25 34
25: 13 24 26 34 35 40
26: 13 14 25 40 41
27: 15 16 28 35 36 40 41
28: 16 27 29 36 37
29: 16 17 18 28 30 37 38
30: 18 19 29 31 38
31: 19 21 30 32 38
32: 21 22 23 31 33 38
33: 23 32 34 38 39
34: 23 24 25 33 35 39
35: 25 27 34 36 39 40
36: 27 28 35 37 39
37: 28 29 36 38 39
38: 29 30 31 32 33 37 39
39: 33 34 35 36 37 38
40: 25 26 27 35 41
41: 14 15 26 27 40
42: 0 4 5 6 16 17
43: 44 48 49 50 52
44: 1 4 43 48 52 53
45: 3 14 46 55 56 79
46: 14 15 45 47 48 56
47: 46 48 49 56 57 58
48: 4 15 43 44 46 47 49
49: 43 47 48 50 58 59 60
50: 43 49 51 52 60
51: 50 52 53 60 62 63
52: 43 44 50 51 53
53: 1 44 51 52 63 64
54: 2 3 65 78 79
55: 45 56 66 67 78 79
56: 45 46 47 55 57 67
57: 47 56 58 67 68 69
58: 47 49 57 59 69
59: 49 58 60 61 69 70
60: 49 50 51 59 61 62
61: 59 60 62 70 71
62: 51 60 61 63 71 72
63: 51 53 62 64 72
64: 1 2 53 63 65 72 73
65: 2 54 64 66 73 74 78
66: 55 65 67 74 75 78
67: 55 56 57 66 68 75
68: 57 67 69 75 76
69: 57 58 59 68 70 76
70: 59 61 69 71 76
71: 61 62 70 72 76
72: 62 63 64 71 73 76 77
73: 64 65 72 74 77
74: 65 66 73 75 77
75: 66 67 68 74 76 77
76: 68 69 70 71 72 75 77
77: 72 73 74 75 76
78: 54 55 65 66 79
79: 3 45 54 55 78
~~~

</details>

Si tolgono $26,40,41$ e si legge il bordo
$(13,25,35,27,15,14)$. Il ridotto è ottenuto aggiungendo
$13\,35$ e identificando $27,14$. La colorazione sui
vertici superstiti di $D$, in ordine crescente, è la
seguente.

~~~text
12021030203210120130123032132131313010222303201321033130302131210121323030101
~~~

Il bordo è `023121`. I tre cammini fra $25$ e $15$ sono
presenti nella colorazione iniziale.

| Colori | Cammino |
| --- | --- |
| $02$ | $25,13,3,2,1,5,42,16,15$ |
| $12$ | $25,34,39,37,29,17,42,4,15$ |
| $23$ | $25,24,11,10,1,44,43,50,51,63,72,71,61,59,69,57,47,46,15$ |

L’enumerazione delle componenti che toccano il bordo
dà 9 nuovi stati a distanza uno, 61 a distanza due e
352 a distanza tre. I primi due livelli non hanno
colorazioni estendibili. Nell’ultimo ce ne sono 32.
Una sequenza di lunghezza tre è la seguente.

| Colori | Componente di Kempe | Bordo ottenuto |
| --- | --- | --- |
| $01$ | $0,4,5,7,9,16,17,19,20,23,27,30,32,34,36,37,38,48,49,58,60,62$ | `023021` |
| $02$ | $0,1,2,3,4,8,13,15,17,20,21,25,27,29,30,32,34,37,39,42,45,51,53,61,62,65,69,72,74,76,78$ | `203201` |
| $03$ | $15,46$ | `203231` |

Si reinseriscono $26,40,41$ con colori $3,1,0$.

## 5. Un nucleo in cui servono quattro scambi

Un secondo nucleo internamente 6-connesso ha 80 vertici,
234 spigoli e 34 pentagoni. I soli spigoli fra pentagoni
fuori da un triangolo di pentagoni sono $(0,1)$, $(1,7)$
e $(10,23)$. Nessuno spigolo fra pentagoni ha due vicini
pentagonali comuni.

<details>
<summary>Lista di adiacenza completa</summary>

~~~plaintext
 0: 1 2 5 6 11
 1: 0 6 7 9 11
 2: 0 3 5 11 43 45 54
 3: 2 4 11 13 54 65 79
 4: 3 13 14 15 53 79
 5: 0 2 6 16 17 43 50 52
 6: 0 1 5 7 17 18
 7: 1 6 8 9 18
 8: 7 9 18 19 30
 9: 1 7 8 11 19 21
10: 11 12 21 22 23
11: 0 1 2 3 9 10 12 13 21
12: 10 11 13 14 23 24 25
13: 3 4 11 12 14
14: 4 12 13 15 25 26 27
15: 4 14 16 27 42 52 53
16: 5 15 17 28 42 52
17: 5 6 16 18 28 29 30
18: 6 7 8 17 30
19: 8 9 20 21 30 31
20: 19 21 22 31 32
21: 9 10 11 19 20 22
22: 10 20 21 23 32 33
23: 10 12 22 24 33
24: 12 23 25 33 34 35
25: 12 14 24 26 35
26: 14 25 27 35 36 41
27: 14 15 26 41 42
28: 16 17 29 36 37 41 42
29: 17 28 30 37 38
30: 8 17 18 19 29 31 38 39
31: 19 20 30 32 39
32: 20 22 31 33 39
33: 22 23 24 32 34 39
34: 24 33 35 39 40
35: 24 25 26 34 36 40
36: 26 28 35 37 40 41
37: 28 29 36 38 40
38: 29 30 37 39 40
39: 30 31 32 33 34 38 40
40: 34 35 36 37 38 39
41: 26 27 28 36 42
42: 15 16 27 28 41
43: 2 5 44 45 46 50
44: 43 46 48 49 50
45: 2 43 46 47 54 55
46: 43 44 45 47 48
47: 45 46 48 55 56 58
48: 44 46 47 49 58
49: 44 48 50 51 58 59 60
50: 5 43 44 49 51 52
51: 49 50 52 53 60 61 62
52: 5 15 16 50 51 53
53: 4 15 51 52 62 64 79
54: 2 3 45 55 65 66 67
55: 45 47 54 56 67
56: 47 55 57 58 67 68
57: 56 58 59 68 69
58: 47 48 49 56 57 59
59: 49 57 58 60 69 70
60: 49 51 59 61 70
61: 51 60 62 70 71 72
62: 51 53 61 63 64 72
63: 62 64 72 73 78
64: 53 62 63 78 79
65: 3 54 66 73 74 78 79
66: 54 65 67 74 75
67: 54 55 56 66 68 75 76
68: 56 57 67 69 76
69: 57 59 68 70 76
70: 59 60 61 69 71 76
71: 61 70 72 76 77
72: 61 62 63 71 73 77
73: 63 65 72 74 77 78
74: 65 66 73 75 77
75: 66 67 74 76 77
76: 67 68 69 70 71 75 77
77: 71 72 73 74 75 76
78: 63 64 65 73 79
79: 3 4 53 64 65 78
~~~

</details>

Si tolgono $27,41,42$ e il bordo è
$(14,26,36,28,16,15)$. Il ridotto aggiunge $14\,36$ e
identifica $28,15$. La parola seguente sui vertici di $D$
in ordine crescente è una sua colorazione, con bordo
`023121`.

~~~text
01202123020321012013012303213213131301023201231023013120303132232312101010303
~~~

L’enumerazione dà 9, 60 e 342 nuove colorazioni dopo
rispettivamente uno, due e tre scambi. Nessuna è
estendibile. A distanza quattro ci sono 1.842 nuove
colorazioni, di cui 183 estendibili. Una sequenza è la
seguente.

| Colori | Componente di Kempe | Bordo ottenuto |
| --- | --- | --- |
| $01$ | $0,1,5,8,10,17,18,20,21,24,28,31,33,35,37,38,39,49,50,56,58,60$ | `023021` |
| $12$ | $0,2,4,6,8,9,10,12,13,15,16,17,20,22,24,30,37,39,40,54,65,67,73,75$ | `023012` |
| $13$ | $2,4,6,7,9,11,12,16,19,22,23,25,29,30,32,43,46,48,50,52,55,58,59,60,61,62,63,65,66,67,68,69,71,77,79$ | `023032` |
| $12$ | $0,10,11,13,23,24,25,26$ | `013032` |

Si reinseriscono $27,41,42$ con colori $3,2,1$.

## 6. Il caso con soli triangoli isolati

Nelle 1.231 triangolazioni con soli triangoli isolati e
singoletti della v14 si sono provate tutte e tre le
orientazioni del nuovo ridotto. Per ciascuna si sono
enumerate 3.500 colorazioni di partenza con la parola
`023121` per triangolazione. Su 12.925.500 partenze,
12.022.350 si reinseriscono in uno scambio, 903.054 in
due e 96 in tre. Le 96 partenze sono distribuite su 48
triangolazioni e la stessa disposizione locale dei
gradi. In tutte, $P_0$ ha grado sei e $P_1,P_2$ hanno
grado sette. Si può quindi scegliere prima di colorare di
lasciare distinto un condiviso di grado massimo. Nelle
4.308.500 partenze campionate per questa scelta sono
bastati al più due scambi. Manca una prova uniforme per
questa scelta, anche con il limite di tre scambi.

Per il ridotto comune della v15 si sono anche provate
79 sostituzioni di piccole regioni che conservano la
6-connettività interna e riducono a uno il numero di
spigoli pentagonali fuori da triangoli o al centro di
diamanti. In tutti i casi la colorazione risultante si
reinserisce entro due scambi. Le sostituzioni non hanno
trasferito il blocco della v15 alla classe con soli
triangoli isolati e singoletti.

Su 113 triangolazioni in cui è certificato un caso da
quattro scambi per la tripla identificazione, sono state
provate 40.000 colorazioni con bordo `023121` per ciascuna
delle tre orientazioni del nuovo ridotto. In questo campione
85 partenze hanno richiesto tre scambi e tutte le altre
uno o due. Il fatto che i due ridotti possano richiedere
quattro scambi in nuclei diversi lascia aperta una scelta
geometrica fra i ridotti prima della colorazione.
