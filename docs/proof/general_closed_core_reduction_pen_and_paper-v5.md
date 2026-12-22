# Scegliere prima la coppia di pentagoni

Sia $T$ il duale triangolato di un nucleo internamente 6-connesso. Per
uno spigolo $uv$ fra due vertici di grado cinque, scriviamo
$E=T-\{u,v\}$ e indichiamo il suo bordo con $(x,p,q,y,r,s)$. Nel ridotto
$K$ si identificano $x$ e $y$. Uno *scambio sul bordo* è uno scambio di
Kempe su un'intera componente di $E$ che incontra almeno uno dei sei
vertici del bordo.
[Riduzione e regola del cammino protetto](general_closed_core_reduction_pen_and_paper-v4.md)

La tesi da provare è che esista uno spigolo $uv$ per cui **ogni**
colorazione di $K$ ammette, dopo lo scioglimento, un reinserimento con
al più tre scambi sul bordo. La scelta dello spigolo precede l'unica
chiamata induttiva.

## 1. Una scelta puramente geometrica

Scriviamo $P$ per il sottografo indotto dai vertici di grado cinque.
Chiamiamo *diamante* due triangoli di $P$ che condividono uno spigolo.
Valgono le tre alternative seguenti, che si possono leggere su $T$
prima di colorare qualsiasi ridotto.
[Birkhoff, *The Reducibility of Maps*](https://doi.org/10.2307/2370276)

1. Se c'è un diamante, prendiamo uno dei suoi lati esterni. Per questa
   coppia il bordo di $E$ ha un pentagono in una delle quattro posizioni
   $p,q,r,s$.
2. Se manca il diamante e c'è uno spigolo di $P$ fuori dai triangoli di
   $P$, prendiamo quello spigolo. Nessuno dei due vertici identificati
   $x,y$ è un pentagono.
3. Altrimenti prendiamo un lato qualsiasi di un triangolo di $P$.
   L'unico pentagono fra $x,y$ ha, fuori dalla coppia tolta, soltanto
   vicini di grado almeno sei.

**Dimostrazione.** Nel primo caso, siano $k,l$ i due vertici sul lato
comune del diamante e $m,n$ i due altri. Prendiamo il lato $km$.
$l$ è uno dei due vertici identificati. Poiché $m,n$ non sono adiacenti,
$n$ è invece un vicino esterno di $k$ diverso dai due vertici identificati.
Quindi occupa una delle posizioni $p,q,r,s$. L'adiacenza $mn$ darebbe
un $K_4$ con un triangolo separatore. Nel secondo caso, un pentagono
fra $x,y$ formerebbe un triangolo di $P$ sullo spigolo scelto.

Per il terzo caso, nella rotazione di un vertice di grado cinque, ogni
triangolo di $P$ che lo contiene occupa due posizioni consecutive. Due
triangoli che condividono quel vertice o condividono già un lato, oppure
occupano quattro posizioni distinte. Quattro posizioni su cinque
contengono tre posizioni consecutive, che formano due triangoli con
un lato comune. I triangoli di $P$ sono dunque disgiunti per vertici
quando manca il diamante. Se ogni spigolo di $P$ appartiene a un
triangolo, $P$ è unione di triangoli disgiunti e vertici isolati.
Sul lato scelto, il terzo pentagono ha come soli vicini pentagonali
i due estremi del lato. $\square$

**Un lemma locale sufficiente, ancora da provare.** Se una partenza
richiede più di tre scambi sul bordo, allora

- le quattro posizioni $p,q,r,s$ hanno tutte grado almeno sei
- almeno uno fra $x,y$ è un pentagono e il suo unico vicino esterno
  fuori dal bordo è a sua volta un pentagono

La seconda condizione è incompatibile con le scelte 2 e 3. La prima
è incompatibile con la scelta 1. Dimostrare entrambe chiuderebbe
quindi la tesi con una selezione che usa soltanto gradi e adiacenze.

## 2. Il vincolo di planarità sui collegamenti

Dividiamo i quattro colori in due coppie complementari. In ogni
triangolo gli spigoli che passano da una coppia all'altra sono zero
oppure due. Tracciamo nel secondo caso un segmento che unisce i loro
punti medi. I segmenti danno curve disgiunte, chiuse oppure con due
estremi sul bordo. Le curve aperte accoppiano senza incroci gli spigoli
di transizione sul bordo.

Due vertici di bordo appartengono alla stessa componente di una coppia
se e solo se nessuna curva aperta li separa. Un cammino della coppia
evita le curve. Per il viceversa, nello stesso lato delle curve si può
seguire un cammino che attraversa triangoli e mai un segmento di
separazione. In ciascun triangolo, i vertici dal lato percorso
appartengono alla stessa coppia e sono collegati da uno spigolo quando
sono due. Sui lati fra triangoli consecutivi si può scegliere un
vertice della stessa coppia. Le curve chiuse interne non separano
due punti del bordo. Segue, in particolare, che quando le due coppie
occupano quattro archi alterni del bordo, **esattamente una** coppia
collega i suoi due archi.

Per la partenza parallela $abcabc$ con entrambi i cammini bloccanti,
le componenti $ab$ sul bordo sono $xp$ e $yr$, quelle $ac$ sono $xs$
e $qy$, il cammino $bd$ collega $p,r$ e il $cd$ collega $q,s$.
Resta una sola decisione iniziale. O $x,y$ sono collegati in $ad$,
oppure i due lati $pq,rs$ sono collegati in $bc$. Il primo caso ammette
la preparazione della v4. Il secondo è il solo schema iniziale
osservato fra le partenze che richiedono più di tre scambi sul bordo.

## 3. Una prova parziale per il lato del diamante

Scegliamo il lato esterno in modo che siano di grado cinque $x$ e $p$.
Siano $z$ il vicino di $x$ fra $s,p$ nell'esterno, e $w$ il vicino
di $p$ fra $z,q$. Se togliamo provvisoriamente anche $x,p$, otteniamo
un disco con bordo $(z,w,q,y,r,s)$. In $E$ reinseriamo i soli spigoli
da $x$ a $s,z,p$ e da $p$ a $x,z,w,q$. Il bordo originale è senza corde.
Una corda fra due vicini di $u$ o fra due vicini di $v$ darebbe un
triangolo separatore. Una corda fra due altri vertici del bordo darebbe
un quadrilatero senza diagonali usando $uv$. Ne segue anche che $z,w$
sono due nuovi vertici distinti rispetto al bordo originale. Questa
descrizione usa solo le rotazioni dei due pentagoni.

Numeriamo il bordo del disco rimasto da $1$ a $6$. Per ciascuna
divisione in coppie si scrivono i blocchi di vertici di bordo che
stanno nella stessa componente. Ad esempio $2\mid45\mid136$ significa
che $2$ è solo sul bordo, $4,5$ sono collegati e $1,3,6$ sono collegati.
Il lemma del §2 dà i blocchi accoppiando gli spigoli di transizione.
Un arco fra le posizioni $i,i+1$ e $j,j+1$ separa $i+1,\ldots,j$ dalle
altre posizioni. Le componenti di $E$ si leggono dai blocchi aggiungendo
i due vertici $x,p$ e i loro spigoli dello stesso paio di colori.

Si usano le cifre $0,1,2,3$ per $a,b,c,d$. La tabella riporta solo le
partenze con entrambi i cammini bloccanti. Le altre si estendono con
uno scambio come nella v4. Le tre colonne sono nell'ordine
$01/23$, $02/13$, $03/12$. La parola è letta sul bordo originale.

| Bordo | $zw$ | Blocchi $01/23$ | Blocchi $02/13$ | Blocchi $03/12$ |
| --- | --- | --- | --- | --- |
| `012012` | `30` | $2\mid45\mid136$ | $234\mid15\mid6$ | $3\mid124\mid56$ oppure $12\mid4\mid356$ |
| `012021` | `23` | $4\mid1235\mid6$ | $1\mid345\mid26$ | $2\mid4\mid1356$ oppure $3\mid24\mid156$ |
| `012021` | `30` | $2\mid4\mid135\mid6$ oppure $1\mid4\mid35\mid26$ | $2345\mid16$ | $3\mid124\mid56$ oppure $12\mid4\mid356$ |

Per controllare la tabella si usano i tre fatti seguenti. In
`012012`, $z=3$ e $w=0$ sono forzati dai lati incidenti. In `012021`,
$z$ può essere $2$ oppure $3$. Se $z=2,w=0$, il cammino $02$ da $x$
a $y$ passa per $z,w,q$ ed esclude il blocco $13$. Infine, i due
cammini bloccanti si possono leggere nel disco piccolo. Con `zw=30`
il cammino $13$ passa da $p$ a $z$ e richiede il collegamento da $z$
all'altro terminale di colore $1$. Nel caso annidato questo è $s$,
adiacente a $z$. Con `zw=23` il cammino passa da $p$ a $w$ e
richiede il collegamento da $w$ a $s$. In tutti i casi il cammino
$23$ fra i due terminali di colore $2$ passa interamente nel disco
piccolo. Accoppiando gli spigoli di transizione con questi vincoli
si ottengono le partizioni della tabella.

**Righe annidate.** Se $zw=30$, il cammino $13$ da $p$ a $s$ passa
per $z$ e si conserva scambiando $01$ in $y$, come nel lemma della v4.
Bastano quindi due scambi. Se $zw=23$, si scambia $01$ nella componente
di $x$ e si ottiene `10202023`, letto come $(x,p,q,y,r,s,z,w)$. Se la
componente $12$ di $x$ contiene al più uno fra $q,r$, si scambia su
quella componente. Il bordo diventa `201020`, `202010` oppure `202020`
e si estende subito.

Altrimenti, nel disco piccolo $z,q,r$ sono nella stessa componente
$12$. Dopo il primo scambio, infatti, $z$ è l'unico vicino di $x$
nei colori $1,2$. L'alternanza dei colori di coppia sul bordo del
disco piccolo implica che $w,y,s$ siano in tre componenti $03$
distinte. Aggiungere $p=0,x=1$ non unisce la componente $03$ di $s$
alle altre, perché l'unico loro spigolo verso $s$ è $xs$.
Scambiamo $03$ in $s$. Ora $q,w,z,s,r$ è un cammino $23$ che separa
$x$ da $y$ nella coppia $01$. Lo scambio $01$ in $x$ cambia $x,p$
sul bordo e dà `012023`.

**Riga parallela.** Nel primo sottocaso il blocco $124$ dà un cammino
$03$ fra $x,y$ attraverso $z$ e basta il §3 della v4. Nel secondo si
scambia $02$ in $x$, ottenendo `21201030`. Il disco piccolo conserva
la partizione $02/13$. Per le altre divisioni ci sono due scelte
ciascuna, determinate dal lemma del §2.

- Se $01/23$ dà $2\mid13\mid456$, si scambia $01$ in $p$.
  Sul bordo si ottiene `202010`.
- Se $01/23$ dà $1\mid3\mid2456$ e $03/12$ dà $3\mid5\mid1246$,
  si scambia $12$ in $x$. Sul bordo si ottiene `121010`.
- Resta $1\mid3\mid2456$ con $4\mid35\mid126$. Si scambia $23$
  in $x$. Si ottiene `31201020`. Ora le posizioni del disco piccolo
  alternano le coppie $03$ e $12$, quindi ci sono cinque
  accoppiamenti da controllare.

| Blocchi $03/12$ | Ultimi scambi | Bordo finale |
| --- | --- | --- |
| $2\mid4\mid135\mid6$ | $03$ in $x$ | `012013` |
| $2\mid13\mid5\mid46$ | $03$ in $x$, poi $13$ in $p$ | `032313` |
| $3\mid24\mid15\mid6$ | $03$ in $x$ | `012013` |
| $1\mid3\mid5\mid246$ | $13$ in $x$, poi $12$ in $x$ | `232010` |
| $1\mid4\mid35\mid26$ | $03$ in $x$ | `012013` |

Nella seconda riga, dopo $03$ in $x$, $p$ è isolato nella coppia $13$
perché i suoi quattro vicini usano soltanto $0,2$. Nella quarta riga
lo scambio $13$ tocca soltanto $x,p$, quindi il disco piccolo non cambia.
Lo scambio $12$ raggiunge $z$, che è solo nella sua componente sul
bordo del disco piccolo. Le cinque parole finali ammettono ciascuna
due colori distinti per i vertici da reinserire. Questo prova che
**sul lato del diamante bastano al più quattro scambi sul bordo**.

Per scendere a tre resta il ramo $1\mid3\mid2456$ con
$4\mid35\mid126$, dopo il primo scambio $02$ in $x$. Qui l'alternativa
osservata è fare $03$ in $y$, poi $23$ in $x$. Funziona se lo scambio
in $y$ lascia $x$ separato da $q,y$ nella coppia $23$. Questa
separazione ha tenuto in tutti gli 82 casi del ramo realizzati nei
62 nuclei di 20 vertici. Le partizioni prima dello scambio in $y$
ammettono astrattamente anche la riconnessione, quindi il controllo
di quei casi non dà ancora l'implicazione generale.

## 4. Controlli del lemma locale

Nei campioni fino a 28 vertici, 25 coppie in nuclei internamente
6-connessi hanno restituito una colorazione testimone per la quale
tre scambi sul bordo non bastano. Si è conservata una sola testimone
per coppia. Tutte le 25 hanno lo schema parallelo del §2 con $pq,rs$
collegati in $bc$ e soddisfano le due condizioni del §1.

Si sono poi costruiti e verificati 7.701 esempi con un'unica coppia di
pentagoni adiacenti, separando un esagono in due pentagoni nel duale
di un fullerene con pentagoni isolati. Ogni esempio è internamente
6-connesso. Una ricerca con limite di 2.500 partenze per ciascuna
delle due parole iniziali ha provato oltre 38 milioni di partenze.
Nessuna ha richiesto più di tre scambi sul bordo. Questo controllo
è a campione sulle colorazioni.

La scelta dei tre casi del §1 è dimostrata. La proprietà dei tre
scambi per una delle coppie selezionate resta da dimostrare.
