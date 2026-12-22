# Il caso della coppia obbligata

La [v7](general_closed_core_reduction_pen_and_paper-v7.md) copre i nuclei
in cui un pentagono ne tocca almeno altri quattro. Il primo caso da
trattare fra i rimanenti è un nucleo con una sola coppia di pentagoni
adiacenti. La coppia è obbligata, quindi qui la proprietà dei tre
scambi deve valere per ogni colorazione del suo ridotto. Questo
passo restringe il caso parallelo a due riconnessioni precise.

## 1. La coppia come divisione di un esagono

Siano $u,v$ gli adiacenti di grado cinque. Contraendo $uv$ in $T$
si ottiene una triangolazione piana semplice. I soli vicini comuni
sono $x,y$, quindi si sopprimono due doppioni e il vertice ottenuto
ha sei vicini distinti nell’ordine $(x,p,q,y,r,s)$. Togliere questo
vertice equivale a togliere $u,v$ senza contrarli. Si ottiene in
entrambi i modi l’esterno $E$. Il ridotto da colorare resta quello
che identifica $x,y$ in $E$.

Se $uv$ è l’unica coppia adiacente, tutti e sei i vertici del bordo
hanno grado almeno sei in $T$. Un pentagono fra loro darebbe infatti
un’altra coppia con $u$ o $v$. Questa è la geometria da usare al
posto dei tre gradi cinque consecutivi della v7.

## 2. Due ordini di scambio da confrontare

Dopo lo scioglimento supponiamo che il bordo sia `012012` e che
esistano i due cammini bloccanti $13$ da $p$ a $r$ e $23$ da $q$ a
$s$. Altrimenti la partenza parallela si estende con uno scambio.
Il cammino $13$ separa $x$ da $y$ nella coppia $02$. Scambiando
$02$ in $x$ cambiano solo $x,s$ sul bordo e si ottiene `212010`.

- Se $y,s$ sono collegati in $03$, quel cammino separa $x$ da $r$
  in $12$. Lo scambio $12$ in $x$ dà `121010` e si chiude.
- Se $x,q$ sono collegati in $23$, quel cammino separa $p$ da
  $y,r,s$ in $01$. Lo scambio $01$ in $p$ dà `202010` e si chiude.

Nel caso rimasto $y,s$ sono separati in $03$ e $x,q$ sono separati
in $23$. Chiamiamo $A$ la componente $03$ di $y$ e $B$ la
componente $23$ di $x$ nello stato `212010`.

| Secondo scambio | Bordo | Condizione che basta per il terzo | Terzo scambio e bordo finale |
| --- | --- | --- | --- |
| $03$ in $y$ | `212310` | $x,q$ ancora separati in $23$ | $23$ in $x$, `312310` |
| $23$ in $x$ | `312010` | $y,s$ ancora separati in $03$ | $03$ in $x$, `012013` |

Per il primo ordine, $q,y$ sono adiacenti e hanno colori $2,3$ dopo
il secondo scambio. Se $x$ evita quella componente, cambia solo
$x$ sul bordo. Per il secondo ordine, $x,s$ sono adiacenti e
hanno colori $3,0$. Se $y$ ne è separato, cambiano solo $x,s$.
Le due parole finali si estendono rispettivamente con i colori
$(0,2)$ e $(3,2)$ su $u,v$. Si può provare la stessa regola
partendo dagli altri scambi ammessi $02$ in $y$, $01$ in $x$
e $01$ in $y$, per simmetria.

**Condizione necessaria per una riconnessione.** Se uno dei due
ordini ricongiunge i terminali indicati in tabella, nello stato
`212010` c’è uno spigolo fra un vertice di colore $0$ di $A$ e
un vertice di colore $2$ di $B$. Per esempio, dopo lo scambio
su $A$, seguiamo un cammino $23$ da $x$ a $q$ fino al primo lato
che esce dalla vecchia componente $B$. L’estremo dentro $B$
ha colore $2$ e quello fuori è un vecchio $0$ di $A$ passato
a $3$. Se fosse stato già di colore $3$, sarebbe stato dentro
$B$ prima dello scambio. L’altro ordine dà la stessa condizione
seguendo un cammino $03$ da $y$ a $s$ dopo lo scambio su $B$.

## 3. Dove spingere la prova

Su 7.701 nuclei costruiti con una sola coppia, sono state verificate
19.239.046 partenze parallele, fino a 2.500 per nucleo. Fra le
2.714.811 con entrambi i cammini bloccanti, 283 sfuggono alla sola
regola del §2 in tutti e quattro gli orientamenti. Ciascuna ammette
comunque una sequenza di tre scambi sul bordo. Una di queste
partenze richiede un primo scambio diverso dai quattro usati nel
§2, anche se dopo uno di questi si ammette qualunque sequenza di
due scambi sul bordo.

## 4. Una partenza che obbliga a cambiare primo scambio

Il nucleo seguente è in formato graph6.

~~~text
q|fIID`GH_a@E@A?`_GK@?oC@?GB?G@_C?O@?E?G?W?_?_@?@_@??o?_?K?G?@_@??E?C??K?G??K?G??F?C???_@???M?G???W?_???_@???@_@????o?_???K?G???@o@????B?C????E?G????F?G????@?K?????{@?????@?W?????M?_?????N@??????AF??????BS_
~~~

Il nucleo ha 50 vertici e la sola coppia $(48,49)$. Il bordo è
$(40,47,46,45,43,41)$ e i suoi gradi in $T$ sono $(7,6,6,6,6,6)$.
Sui vertici di $E$ in ordine crescente, la parola iniziale è
`210310232310203102010232131021323101302302012021`. Il bordo
è `012012`. Come verifica computazionale, da ciascuno stato dopo
il primo scambio indicato si ottengono i seguenti numeri di stati
nuovi a meno di rinomina. Nessuno è estendibile.

| Primo scambio | Distanza 0 dallo stato ottenuto | Distanza 1 | Distanza 2 |
| --- | ---: | ---: | ---: |
| $01$ in $x$ oppure in $y$, separatamente | 1 | 5 | 21 |
| $02$ in $x$ oppure in $y$, separatamente | 1 | 5 | 23 |

Funziona invece la sequenza seguente. Ogni insieme indicato è
un’intera componente che tocca il bordo.

| Scambio | Componente | Nuovo bordo |
| --- | --- | --- |
| $03$ in $x$ | $\{5,13,14,25,27,36,37,39,40\}$ | `312012` |
| $03$ in $y$ | $\{45\}$ | `312312` |
| $01$ in $p$ | $\{1,2,4,10,11,14,15,16,18,19,20,24,25,26,29,33,34,35,36,39,47\}$ | `302312` |

Si danno $1$ a $u$ e $0$ a $v$. I primi due scambi danno ai
vertici identificati lo stesso colore nuovo, il $3$. La loro
composizione ha un’interpretazione generale. Nella parola iniziale
`012012` i soli terminali nei colori $0,3$ sono $x,y$. Se le loro
componenti $03$ sono distinte, scambiarle entrambe equivale, a
meno di rinomina globale, a scambiare **tutte** le componenti
$03$ interne. Due scambi sul bordo possono quindi produrre lo stesso
effetto di una correzione nell’interno e lasciare un solo scambio
per il reinserimento. Il passo aperto è capire quando la geometria
della coppia obbligata garantisca questa o un’altra uscita. Anche
il bordo annidato `012021` resta da trattare in generale.
