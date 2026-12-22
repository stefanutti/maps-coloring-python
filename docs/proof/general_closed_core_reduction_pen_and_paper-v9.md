# Cambiare l’identificazione prima di colorare il ridotto

La mossa della [v8](general_closed_core_reduction_pen_and_paper-v8.md)
identifica i due vertici opposti $x,y$ del bordo lasciato da due
pentagoni adiacenti. Una mossa alternativa identifica tre vertici
alterni dello stesso bordo. Ogni orientamento dà un ridotto
triangolato con quattro o cinque vertici in meno. Nel caso della
coppia obbligata ne toglie sempre quattro. La scelta cambia sia le parole
che occorre reinserire sia i gradi su cui proseguire la riduzione.

## 1. I due nuovi ridotti

Togliamo i pentagoni $u,v$ e scriviamo $E=T-\{u,v\}$, con bordo
$(x,p,q,y,r,s)$. Chiamiamo $K_{pys}$ il ridotto che identifica
$p,y,s$ e $K_{xqr}$ quello che identifica $x,q,r$. Per ottenere
$K_{pys}$ si disegnano $py,ys$ dentro il buco, si contraggono
entrambi e si sopprimono i paralleli. I vertici identificati sono
indipendenti, perché il bordo è senza corde. La mossa è piana e
non introduce cappi. La seconda costruzione è la stessa letta
partendo da $y$ e procedendo nello stesso verso.

**Se $d_T(x)\ge6$, $K_{pys}$ è una triangolazione semplice con
quattro vertici in meno.** Le coppie $p,y$ e $y,s$ hanno in $E$ come
unico vicino comune rispettivamente $q$ e $r$. In $T$ hanno già
due vicini comuni, $u,q$ e $v,r$. Un terzo, insieme ai primi due,
darebbe un quadrilatero senza diagonali oppure un $K_4$ con un
triangolo separatore. Lo stesso argomento geometrico si usa per
il quoziente della [v3](general_closed_core_reduction_pen_and_paper-v3.md#2-quando-gli-scambi-sul-quoziente-sono-solo-rinomine).

Un altro vicino comune di $p,s$ oltre a $x$, diciamo $w$, darebbe
il ciclo senza corde $(w,p,u,v,s)$ di lunghezza cinque. La
rotazione di $u$ attorno ai lati $up,uv$ mette $x$ da una parte
e $q,y$ dall’altra. Poiché il nucleo è internamente 6-connesso,
il primo lato dovrebbe contenere il solo $x$. Avrebbe quindi
grado cinque. Se $d_T(x)\ge6$, il vicino $w$ non esiste.

Partendo da $n$ vertici, $E$ ha $3n-15$ spigoli. Le sole tre
duplicazioni introdotte dall’identificazione sono dunque verso
$x,q,r$. Restano $n-4$ vertici e $3n-18=3(n-4)-6$ spigoli.
Per Eulero il ridotto piano semplice è triangolato.

**Se $d_T(x)=5$, si toglie anche $x$.** In $E$ i suoi vicini sono
$p,s,z$ e i triangoli attorno a $x$ danno i lati $pz,sz$. Ora
$p,s$ hanno esattamente due vicini comuni, $x,z$. Dopo la fusione
$x$ ha grado due e i suoi vicini, il vertice fuso e $z$, sono
adiacenti. La quarta duplicazione lascia $3n-19$ spigoli.
Togliendo $x$ ne restano $3n-21=3(n-5)-6$, dunque si ottiene una
triangolazione con cinque vertici in meno. Quando si risale si
ridà a $x$ un colore diverso da quelli dei suoi due vicini.
Per $K_{xqr}$ le due alternative sono le stesse scambiando i
ruoli di $x$ e $y$. $\square$

La scelta del ridotto dà informazioni anche sul passo seguente.
Nel quoziente $K_{pys}$, $x$ perde gli spigoli verso $u,v$ e uno
dei due spigoli verso il vertice fuso. $q,r$ perdono ciascuno
uno spigolo verso un pentagono rimosso e uno verso il vertice fuso.
I loro gradi diventano rispettivamente $d_T(x)-3$, $d_T(q)-2$,
$d_T(r)-2$. Quindi un esagono in posizione $x$ diventa subito un
vertice di grado tre. Un esagono in posizione $q$ o $r$ diventa
di grado quattro. Si può scegliere un orientamento che produca
queste mosse successive guardando soltanto i gradi. Questo criterio
non garantisce ancora, da solo, il reinserimento in tre scambi.

## 2. Un solo caso di bordo per ciascun orientamento

Per $K_{pys}$, dopo lo scioglimento il bordo ha la forma
$(b,a,c,a,d,a)$. Le liste di colori liberi per $u$ e $v$ sono
rispettivamente i complementi di $\{a,b,c\}$ e $\{a,b,d\}$.
Se $c\ne d$, oppure se $c=d=b$, si trovano due colori liberi
distinti. L’unico caso che non si reinserisce subito è
$c=d\ne b$, ossia `012121` a meno di rinomina. Per $K_{xqr}$
la parola corrispondente è `010201`.

Nel caso `012121`, se $q,r$ sono separati in $23$, si scambia
su uno dei due e si richiude. Se $x,q,r$ non sono tutti nella
stessa componente $02$, si scambia su una delle componenti che
incontrano il bordo. Così cambia una parte propria non vuota
di quei tre terminali e si può dare un colore distinto ai due
pentagoni. Per controllarlo basta osservare che, dopo lo scambio,
almeno uno fra $q,r$ ha lo stesso colore di $x$. Almeno una
delle due liste di colori liberi contiene allora due colori.

Restano insieme due condizioni, $q,r$ collegati in $23$ e
$x,q,r$ tutti collegati in $02$. Quest’ultima separa a due a
due $p,y,s$ in $13$, per alternanza sul bordo. Si può quindi
fare il doppio scambio $13$ in $y$ e in $p$, oppure in $y$ e in
$s$. Le parole diventano `032321` e `012323`. In entrambi i
casi, se $x$ e $y$ sono separati in $03$, un ultimo scambio $03$
in $y$ dà rispettivamente `032021` e `012023`, entrambe
estendibili. È un criterio sufficiente di tre scambi. In alcuni
esterni entrambe le versioni ricollegano $x,y$, quindi resta da
trovare una condizione di scelta che copra anche quel caso.

## 3. Confronto delle scelte sugli oracoli

Si sono derivati i colori delle facce dai colori di Tait già
presenti nelle prime cinque mappe di
`ct/maps_3000_maps_of_8000_faces.colored.planar`, fra 8.031 e
8.051 facce ciascuna. In ciascuna mappa sono state campionate
12 coppie distinte con bordo semplice e senza corde. Dopo aver
tolto i due pentagoni, si sono prodotte altre colorazioni proprie
dell’esterno con scambi di Kempe, includendo componenti interne
vicine al bordo. Per ogni parola non direttamente estendibile
si è cercato il numero minimo di scambi sul bordo, fino a tre.
I numeri si riferiscono a colorazioni campionate, non a nuclei
certificati né a tutte le colorazioni dei ridotti.

| Ridotto | Parola | Uno | Due | Tre |
| --- | --- | ---: | ---: | ---: |
| $x=y$ | `012012` | 472 | 110 | 0 |
| $x=y$ | `012021` | 410 | 174 | 5 |
| $p=y=s$ | `012121` | 507 | 60 | 0 |
| $x=q=r$ | `010201` | 594 | 102 | 0 |

Sullo stesso insieme di 7.701 nuclei con coppia obbligata della
v8 si sono controllate inoltre 30.746.549 partenze con le due
parole della tripla identificazione, fino a 2.000 per orientamento
e nucleo. 29.192.902 hanno richiesto uno scambio, 1.552.004 ne
hanno richiesti due e 1.643 ne hanno richiesti tre. Il doppio
scambio specifico del §2 non basta in parte delle partenze, anche
se una sequenza diversa entro tre è stata trovata in tutte quelle
esaminate. La verifica resta a campione sulle colorazioni.

## 4. Evitare il blocco della v6 con la stessa coppia

Nel [nucleo di 25 vertici](general_closed_core_reduction_pen_and_paper-v6.md),
teniamo la coppia $(23,24)$ che ha una colorazione a distanza
quattro nel ridotto $x=y$. Cambiamo la riduzione identificando
$p,y,s$, cioè $22,11,10$. Qui $x=21$ è un pentagono e si toglie
anch’esso dopo l’identificazione. Si arriva prima di colorare a
una triangolazione di 20 vertici.

Ci sono 84 colorazioni di questa triangolazione a meno di
rinomina. Ognuna offre due colori possibili per ripristinare
$x$. Provando entrambe le possibilità, si ottengono 168 partenze
per il reinserimento di $(23,24)$. Di queste, 119 si estendono
subito, 23 con uno scambio e 26 con due. Il limite di due vale
anche scegliendo arbitrariamente fra i due colori permessi per
$x$. Quindi si evita il blocco cambiando il percorso di riduzione
e mantenendo la coppia. Questo risultato sul nucleo specifico è
una verifica finita. La prova generale qui ottenuta riguarda la
geometria dei nuovi quozienti e i criteri sufficienti del §2.
Resta da provare che almeno una riduzione si possa certificare
per ogni nucleo prima di colorare il ridotto.
