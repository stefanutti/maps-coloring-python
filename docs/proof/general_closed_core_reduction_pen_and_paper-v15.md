# Quattro scambi per il ridotto comune di un triangolo isolato

I collegamenti della [v14](general_closed_core_reduction_pen_and_paper-v14.md)
possono essere tutti presenti nei rami che partono dalla
stessa colorazione. Il controesempio qui sotto è un nucleo
internamente 6-connesso senza diamanti. Per un suo triangolo
isolato di pentagoni, il minimo è **quattro scambi** a partire
dalla colorazione specificata del ridotto comune. In altre
parti del nucleo ci sono cinque adiacenze tra pentagoni fuori
da ogni triangolo di pentagoni. Il ramo in cui tutte le
adiacenze fra pentagoni stanno in triangoli isolati rimane
una questione distinta.

## 1. Nucleo, disco e colorazione

Il triangolato $T$ ha 77 vertici numerati da $0$ a $76$ e
225 spigoli. Ogni riga della lista di adiacenza indica un
vertice seguito dai suoi vicini in ordine crescente. Per
esempio, il vertice $0$ è collegato a $1,2,3,6,7$. Ogni
spigolo compare nella riga di entrambi gli estremi.

~~~plaintext
 0: 1 2 3 6 7
 1: 0 2 7 8 9
 2: 0 1 3 9 11
 3: 0 2 4 6 11 14
 4: 3 5 6 14 73
 5: 4 6 15 16 48 50 73
 6: 0 3 4 5 7 16
 7: 0 1 6 8 16 17 40
 8: 1 7 9 18 19 40
 9: 1 2 8 10 11 12 19
10: 9 12 19 20 21
11: 2 3 9 12 13 14 23 42
12: 9 10 11 21 22 23
13: 11 23 24 31 42 43 53
14: 3 4 11 42 73
15: 5 16 25 41 50 51 59
16: 5 6 7 15 17 25 26
17: 7 16 26 39 40
18: 8 19 27 28 39 40
19: 8 9 10 18 20 28
20: 10 19 21 28 29 30
21: 10 12 20 22 30
22: 12 21 23 30 31
23: 11 12 13 22 31
24: 13 30 31 32 44 53
25: 15 16 26 33 34 41
26: 16 17 25 27 34 35 39
27: 18 26 28 35 36 39
28: 18 19 20 27 29 36
29: 20 28 30 36 37
30: 20 21 22 24 29 31 32 33 37
31: 13 22 23 24 30
32: 24 30 33 44 52
33: 25 30 32 34 37 38 41 52 72
34: 25 26 33 35 38
35: 26 27 34 36 38
36: 27 28 29 35 37 38
37: 29 30 33 36 38
38: 33 34 35 36 37
39: 17 18 26 27 40
40: 7 8 17 18 39
41: 15 25 33 59 72
42: 11 13 14 43 47 48 73
43: 13 42 45 46 47 53
44: 24 32 52 53 61 67
45: 43 46 53 54 55
46: 43 45 47 55 56
47: 42 43 46 48 49 56
48: 5 42 47 49 50 73
49: 47 48 50 56 63 76
50: 5 15 48 49 51 76
51: 15 50 58 59 74 76
52: 32 33 44 60 67 72
53: 13 24 43 44 45 54 61
54: 45 53 55 61 62 75
55: 45 46 54 56 75
56: 46 47 49 55 63 69 75
57: 63 64 68 70 74 76
58: 51 59 66 70 71 74
59: 15 41 51 58 71 72
60: 52 66 67 71 72
61: 44 53 54 62 67 68
62: 54 61 65 68 75
63: 49 56 57 64 69 76
64: 57 63 65 68 69
65: 62 64 68 69 75
66: 58 60 67 70 71
67: 44 52 60 61 66 68 70
68: 57 61 62 64 65 67 70
69: 56 63 64 65 75
70: 57 58 66 67 68 74
71: 58 59 60 66 72
72: 33 41 52 59 60 71
73: 4 5 14 42 48
74: 51 57 58 70 76
75: 54 55 56 62 65 69
76: 49 50 51 57 63 74
~~~

<details>
<summary>Codifica compatta graph6 per l’importazione</summary>

~~~text
~?@L|CK}D@WG?eA?F?@B?_G?@oC@?G@??@oC?G@?A_G?C?_?w@??O???E???@_G??C@???wC???_G??@sG?A?[C???AA????Og???B?_???E@????F@????@c_????Bw??K@_??W@_??C??O@?O??J??????A????C???A?_????????O??????A_??????X@??????`???????@__A?????W??_????@?????K?G??@?A??@o????????_G???????oC???????L@??????????????????_??A????_A@????????A????????G@_?????????OG???????A@_?????????CC??????????g?????????S???????@?OEC?????????Pl?????????GF??????????oF?????????@oO?????C@?A@_@B?G????__???????????AB?@?????????F@G_????????[CC?G
~~~

</details>

Si tolgono $17,39,40$. Erano pentagoni e formavano una
componente del sottografo dei pentagoni. Si ottiene il
disco $D$, con bordo $(8,7,16,26,27,18)$ nell’ordine
privato, condiviso, privato, condiviso, privato, condiviso.
Il ridotto identifica i tre condivisi $7,26,18$. Ha 72
vertici e 210 spigoli ed è una triangolazione semplice.

La parola seguente dà i colori sui vertici di $D$ in
ordine crescente. Gli spigoli hanno estremi di colori
diversi e i tre condivisi hanno tutti colore $1$. È quindi
la colorazione di una singola triangolazione ridotta, letta
dopo aver sciolto l’identificazione. Sul bordo si legge
`010101`.

~~~text
03231321013023210120101031032321202103012203021020121221333103221013010003
~~~

## 2. Certificato dei tre scambi insufficienti

La tabella esamina i nove primi scambi della v14. Indica
le posizioni del bordo, numerate da zero. Le tre colonne
finali contano i secondi scambi per forma risultante.
Per ciascun secondo scambio risultano presenti entrambi i
collegamenti che bloccano quella forma nel §3 della v14.
Nessuna parola di bordo dopo zero, uno o due scambi è già
estendibile.

| Colori del primo scambio | Posizioni sul bordo | `010101` | `010102` | `010212` |
| --- | --- | ---: | ---: | ---: |
| $01$ | `012345` | 3 | 6 | 0 |
| $02$ | `024` | 3 | 6 | 0 |
| $03$ | `024` | 3 | 6 | 0 |
| $12$ | `1` | 1 | 6 | 2 |
| $12$ | `3` | 1 | 6 | 2 |
| $12$ | `5` | 1 | 6 | 2 |
| $13$ | `1` | 1 | 6 | 2 |
| $13$ | `3` | 1 | 6 | 2 |
| $13$ | `5` | 1 | 6 | 2 |

Si può riprodurre la verifica senza normalizzare le parole.
Si registra come stato l’intera colorazione di $D$. Per
ogni coppia di colori si percorrono, a partire dai sei
terminali, le componenti indotte dai due colori. Si genera
uno stato per componente scambiata, una sola volta per
componente. Al passaggio successivo si scartano gli stati
già raggiunti. A ogni nuovo stato si prendono le tre liste
dei colori diversi da quelli delle rispettive terne di
vicini sul bordo. Lo stato si reinserisce se si possono
prendere tre colori distinti, uno per lista. La tabella
seguente dà la dimensione di ogni nuovo livello e il
numero di stati che superano questa verifica.

| Scambi | Nuove colorazioni del disco | Estendibili |
| ---: | ---: | ---: |
| 0 | 1 | 0 |
| 1 | 9 | 0 |
| 2 | 56 | 0 |
| 3 | 324 | 0 |
| 4 | 1.798 | 167 |

Le colorazioni si confrontano sulle 74 posizioni di $D$,
con le etichette originali dei colori. Due cammini con
la stessa parola sul bordo possono quindi portare a stati
distinti. La verifica percorre tutte le componenti che
toccano il bordo, secondo la definizione della v14.

## 3. Una sequenza di quattro scambi

Il primo scambio mantiene il bordo alternato e cambia il
colore dei privati da $0$ a $2$. I due successivi cambiano
lo stesso condiviso, $18$, da $1$ a $0$ e poi a $3$. Il
quarto cambia il condiviso $7$ da $1$ a $0$.

| Colori | Componente di Kempe | Bordo risultante |
| --- | --- | --- |
| $02$ | $0,2,6,8,11,12,14,16,19,20,22,24,27,29,31,33,34,35,37,41,43,44,45,47,48,50,51,52,54,56,57,63,65,68,73,74,75$ | `212121` |
| $01$ | $2,9,12,18,19,21,23,31$ | `212120` |
| $03$ | $1,9,10,18,21,25,28,29,30,33,35,38$ | `212123` |
| $01$ | $1,2,4,6,7,10,12,14,19,23,28,30,31,32,36,38,42,43,44,48,49,53,54,55,56,62,65,67,69$ | `202123` |

Sul bordo finale i tre condivisi usano $0,1,3$ e i privati
hanno tutti colore $2$. Si danno a $17,39,40$
rispettivamente i colori $3,0,1$.

## 4. Certificato del nucleo

Per leggere le facce orientate qui sotto, la posizione di
una lettera nella prima riga, a partire da zero, è l’indice
del vertice. Ciascuno dei 225 spigoli di $T$ compare nei
due versi. I link dei vertici sono cicli e le 150 facce
danno caratteristica di Eulero due.

~~~text
0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!#$%&()*+,-./:;

!%) !)z !:% !s: !zs #$* #*u #;v #n; #un #v$ $%* $)% $v) %:*
&(+ &+w &,y &w, &y( ()+ (iz (qi (yq (z) )v+ *:u +/w +v/ ,-y
,wx ,x- -Xq -fX -qy -xf .45 .5m .E4 .gE .mg /;p /pw /v; 017
021 032 063 076 129 187 198 23B 2B9 34E 364 3EB 465 56G 5Fo
5GF 5om 67G 78e 7HG 7eH 89J 8Ie 8JI 9AJ 9BC 9CA :st :tu ;no
;op ACL AKJ ALK BDN BEg BNC BgD CML CNM DOV DVN Dgh Dhr DrO
FGP FPf Ffx Fpo Fxp GHQ GQP HdQ Hed IJS IRd ISR Ide JKS KLU
KTS KUT LMU MNV MVU OUV OWU OiW Ori PQY PXf PYX QRZ QZY QdR
RSa RaZ STa TUb Tba UWX UXb Wiq WqX XYc Xcb YZc Zac abc glh
gml hjr hkj hlk irz jkt jsr jts klu kut lmn lnu mon pxw rsz
~~~

Ci sono 150 cicli di lunghezza tre, nessun ciclo indotto
di lunghezza quattro e 32 cicli indotti di lunghezza
cinque. Questi ultimi coincidono con i link dei 32
pentagoni. La caratterizzazione dei separatori minimali
della [v12](general_closed_core_reduction_pen_and_paper-v12.md#5-certificato-dellimmersione)
dà la 6-connettività interna. Nessuno spigolo fra pentagoni
ha due vicini pentagonali comuni, quindi il nucleo non ha
diamanti. Gli spigoli fra pentagoni fuori da ogni triangolo
di pentagoni sono $(10,21)$, $(21,22)$, $(29,37)$, $(37,38)$
e $(62,65)$.

## 5. Il ramo con soli triangoli isolati

Per provare a eliminare anche queste adiacenze sono state
generate 2.818 triangolazioni etichettate internamente
6-connesse, nelle quali i pentagoni formano soltanto
triangoli e singoletti. Si sono variate le colorazioni
compatibili con la tripla identificazione. Nei 11.373
tentativi che bloccavano entrambe le regole della v11 e
della v12 si è sempre trovata una sequenza entro tre
scambi. Il conteggio comprende le colorazioni ripetute
nelle diverse enumerazioni parziali.

Il caso con soli triangoli isolati e singoletti resta
aperto. Il controesempio del §1 esclude una prova che usi
soltanto la 6-connettività interna, l’assenza di diamanti
e l’isolamento del triangolo scelto.
