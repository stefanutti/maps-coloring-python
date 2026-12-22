# Una coppia garantita da quattro vicini pentagonali

Nel [nucleo di 25 vertici della v6](general_closed_core_reduction_pen_and_paper-v6.md)
si può scegliere la coppia $(3,9)$ **prima di colorare il ridotto**.
Qualunque sua colorazione permette di reinserire i due pentagoni
in al più tre scambi sul bordo. La stessa scelta vale, senza limiti
sulla dimensione del nucleo, quando un pentagono ne tocca almeno
altri quattro.

## 1. La scelta geometrica

Sia $T$ il duale triangolato di un nucleo internamente 6-connesso.
Scegliamo un vertice $u$ di grado cinque con quattro vicini
pentagonali consecutivi nella sua rotazione. Chiamiamoli $v,x,p,q$
e chiamiamo $y$ il quinto vicino. Se tutti e cinque sono pentagoni,
scegliamo quattro posizioni consecutive. La coppia da togliere è
$u,v$. Il bordo dell’esterno $E=T-\{u,v\}$ è $(x,p,q,y,r,s)$ e
il ridotto identifica $x$ con $y$. Uno scambio sul bordo agisce
su un’intera componente bicolore di $E$ che incontra almeno una
delle sei posizioni.
[Geometria dell’identificazione](general_closed_core_reduction_pen_and_paper-v3.md#2-quando-gli-scambi-sul-quoziente-sono-solo-rinomine)

Per fissare una scelta deterministica basta usare l’ordine dei
vertici e una direzione di lettura della rotazione. Dopo la
colorazione si controlla prima il cammino $13$, poi il $23$.

I gradi cinque di $x,p,q$ danno, in $E$, le liste di vicini
seguenti. Le liste seguono le rotazioni dal lato esterno rispetto
alla coppia tolta.

| Vertice | Vicini in $E$ |
| --- | --- |
| $x$ | $s,z,p$ |
| $p$ | $x,z,w,q$ |
| $q$ | $p,w,t,y$ |

I lati $sz,zw,wt,ty$ seguono dai triangoli fra vicini consecutivi.
Il bordo di $E$ è senza corde. Una corda fra due vicini di $u$ o
di $v$ darebbe un triangolo separatore. Una corda fra gli altri
due archi darebbe un quadrilatero senza diagonali usando $uv$.
Quindi $z,w,t$ sono fuori dal bordo originale. Le rotazioni
distinguono $w$ da $z,t$ e $z\ne t$ perché altrimenti $pq$
avrebbe tre vicini comuni, $u,w,z$. Togliendo temporaneamente
$x,p$ da $E$ rimane un disco con bordo $(z,w,q,y,r,s)$.

## 2. Il reinserimento in tre scambi

Sciolta l’identificazione, $x,y$ hanno lo stesso colore, che
chiamiamo $0$. Se gli insiemi di colori su $pq$ e $rs$ differiscono,
i due colori liberi per $u,v$ sono distinti. Altrimenti, chiamando
$1,2$ i colori di $p,q$, il bordo è `012012` oppure `012021`.
Se i due terminali di colore $1$ sono in componenti $13$ distinte,
uno scambio su una delle due basta. La stessa regola vale per i
terminali di colore $2$ e la coppia $23$. Consideriamo soltanto
le partenze in cui esistono entrambi i cammini bloccanti.

**Bordo `012012`.** I colori di $z,w$ sono forzati a $3,0$. Il
colore di $t$ è $1$ oppure $3$. Se fosse $1$, tutti i vicini di
$q$ userebbero $0,1$ e il cammino $23$ da $q$ a $s$ mancherebbe.
Quindi $t=3$.

Il cammino bloccante $13$ da $p$ a $r$ separa $x$ da $y$ nella
coppia $02$. Scambiamo $02$ in $x$. Sul bordo cambiano solo
$x,s$. Anche $w$ conserva il colore $0$, perché è nel gruppo di
$q,y$. Ora $y,t,w,z,s$ è un cammino $03$ che separa $x$ da $r$
nella coppia $12$. Scambiamo $12$ in $x$. Il bordo diventa
`121010`. Possiamo dare $3$ a $u$ e $2$ a $v$. Bastano due scambi.

**Bordo `012021`.** Il colore di $z$ è $2$ oppure $3$. Se $z=3$,
il cammino $13$ da $p$ a $s$ è protetto. Infatti si scambia
$01$ in $y$, che il cammino $23$ da $q$ a $r$ separa da $x$.
$p,s$ sono nella componente $01$ di $x$ e $z=3$ è fuori dalla
coppia, così il cammino $p,z,s$ resta intatto. Esso separa $x$
da $r$ nei colori $02$. Scambiando $02$ in $r$, il bordo dei
vicini di $v$ usa solo $0,1$ e si possono dare $3$ a $u$ e $2$ a $v$.

Se $z=2$, il colore di $w$ è $0$ oppure $3$. Se $w=0$, il cammino
$02$ lungo $x,z,w,q,y$ esclude il blocco $13$ da $p$ a $s$.
Resta $w=3$. Scambiamo $01$ in $x$, separato da $y$ dal cammino
$23$ fra $q,r$. Sul bordo cambiano $x,p,s$ e la parola diventa
`102020`. Se la componente $12$ di $x$ contiene al più uno fra
$q,r$, scambiamo su quella componente. La parola diventa una fra
`201020`, `202010`, `202020`, tutte estendibili.

Altrimenti, nel disco con bordo $(z,w,q,y,r,s)$, $z,q,r$ sono
connessi nella stessa componente $12$. Infatti $z$ è l’unico
vicino di $x$ in quei due colori e $p=0$. Per alternanza sul
bordo del disco, $w,y,s$ sono in tre componenti $03$ distinte.
Aggiungendo $p,x$ resta separata quella di $s$, perché l’unico
lato da $x,p$ a $s$ è $xs$ e $x=1$. Scambiamo $03$ in $s$.
Ora $q,w,z,s,r$ è un cammino $23$ che separa $x$ da $y$ in $01$.
Lo scambio $01$ in $x$ dà `012023`, che si estende dando $3$ a $u$
e $1$ a $v$. Anche in quest’ultimo ramo ci sono solo tre scambi,
ciascuno su una componente che tocca il bordo originale. $\square$

## 3. Il nucleo della v6

Nel nucleo di 25 vertici si prende $u=3$ e $v=9$. La rotazione
di $3$ è $(9,4,0,2,8)$, a meno di orientamento, e i primi
quattro vertici sono pentagonali. Si identificano $4,8$. Le
posizioni e i tre vicini del §1 sono

$$
(x,p,q,y,r,s)=(4,0,2,8,16,10),\qquad (z,w,t)=(5,1,7).
$$

La prova del §2 vale per tutte le colorazioni del ridotto di
questa coppia. Come controllo, in questo grafo le 244 colorazioni
a meno di rinomina si dividono in 160 estendibili subito, 68 con
uno scambio minimo e 16 con due. La stessa sequenza di casi del
§2 ha rispettato quel limite più stretto su tutte le 244 partenze.
La prova generale garantisce tre senza ricorrere all’enumerazione
delle colorazioni del ridotto.

Il criterio si legge sui gradi e sull’ordine ciclico attorno a
un vertice. Restano da coprire i nuclei con pentagoni adiacenti
in cui ogni pentagono ha al più tre vicini pentagonali.

## 4. Il limite di tre per la regola geometrica è esatto

Lo stesso nucleo offre anche una partenza che richiede tre scambi
per una coppia scelta con questa regola. Prendiamo $(u,v)=(0,4)$
e il bordo $(3,2,1,5,10,9)$. I colori in ordine crescente dei
vertici di $E$ sono `21001321232321301020121`. Anche qui le due
posizioni identificate hanno colore uguale.

Con la rinomina della v6, la tabella elenca la partenza e tutti
gli stati distinti che uno scambio sul bordo può produrre. Nelle
ultime due colonne le posizioni sono numerate da 1 a 6. Per ogni
orlo si confrontano i sottoinsiemi che permetterebbero di
estendere con quelli della componente effettiva.

| Colori di $E$ | Primo scambio | Bordo | Sottoinsiemi che servirebbero | Componenti effettive |
| --- | --- | --- | --- | --- |
| `21001321232321301020121` | Partenza | `012021` | $13$ su $2$ o $6$, $23$ su $3$ o $5$ | $26$, $35$ |
| `21010321232320310121020` | $01$ in $x$ o $y$ | `012121` | $02$ su una parte propria non vuota di $135$, $23$ su $3$ o $5$ | $135$, $35$ |
| `01021321030301321202101` | $02$ in $x$ o $q$ | `010201` | $12$ su una parte propria non vuota di $246$, $13$ su $2$ o $6$ | $246$, $26$ |
| `21031021202021031323121` | $03$ in $x$ | `012321` | Nessuno | |
| `21031321202321331020121` | $03$ in $y$ | `012321` | Nessuno | |

Gli altri scambi dalla partenza riportano alla stessa riga a meno
di rinomina. La verifica delle componenti usa le facce della v6.
Nessuna parola della tabella si estende subito e nessuna componente
effettiva corrisponde al sottoinsieme richiesto. Due scambi quindi
non bastano per questa partenza, mentre il §2 ne garantisce tre.
