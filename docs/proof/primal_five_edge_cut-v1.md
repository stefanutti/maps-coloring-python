# Raccordo primale su un taglio ciclico di cinque archi

Sia $G$ una mappa cubica sferica connessa, senza cappi né ponti e
senza tagli ciclici di meno di cinque archi. Sia $\delta(A)$ un
taglio di cinque archi con un ciclo e più di cinque vertici su
ciascuna sponda. Bastano due colorazioni di mappe cubiche sferiche
più piccole e al più quattro visite di cammini bicolori per
costruire una Tait-colorazione di $G$. La seconda chiusura si sceglie
dopo aver letto la prima colorazione.

## 1. Sponde e chiusure planari

Ogni sponda è connessa. Se avesse più componenti, una sua componente
ciclica avrebbe al più tre archi uscenti, perché ogni altra componente
ne ha almeno due per l'assenza di ponti. Il lato opposto a quella
componente contiene ancora l'altro ciclo, in contraddizione con
l'ipotesi sui tagli più corti.

Prendiamo un intorno regolare sottile della prima sponda. Il suo
interno è connesso e ogni componente del bordo delimita dalla parte
esterna un disco del complementare, per il teorema di Jordan.
La seconda sponda, connessa, occupa uno solo di questi dischi. I
cinque archi del taglio raggiungono tutti quel disco, dunque una
sola delle circonferenze del bordo li incontra, una volta ciascuno.
Numeriamo da $0$ a $4$ le gambe, cioè i semiarchi del taglio, in
questo ordine ciclico comune.

Gli attacchi sono distinti su ciascuna sponda. Un vertice con due
gambe sarebbe una foglia nella sponda e spostandolo si otterrebbe
un taglio ciclico di quattro archi. Tre gambe allo stesso vertice
lo isolerebbero nella sponda. Inoltre le sponde sono prive di ponti.
Un ponte interno lascerebbe da un lato al più due gambe. Se non ne
avesse alcuna sarebbe un ponte di $G$. Con una gamba quel lato ha
un taglio di due archi in $G$ e un numero pari di vertici, almeno
due. Con due gambe ha un taglio di tre archi e un numero dispari
di vertici, almeno tre perché gli attacchi sono distinti. In entrambi
i casi il lato ha almeno tanti archi interni quanti vertici e
contiene un ciclo. Anche l'altra parte contiene un ciclo, quello
dell'altra sponda del taglio originario.

In una Tait-colorazione aperta della sponda ogni colore compare
una volta a ogni vertice e su due incidenze per arco interno.
Le molteplicità dei colori sulle cinque gambe sono perciò tutte
dispari, quindi $3,1,1$. La **firma** è la coppia non ordinata delle
posizioni dei due colori singoli. Due colorazioni con la stessa
firma si raccordano dopo aver permutato i colori su una sponda.

Ci sono tre tipi di chiusure. Le parti aggiunte occupano il disco
esterno alla sponda e ciascun arco nuovo sta su un ciclo, usando
un percorso nella sponda connessa quando necessario. Il numero di
vertici aggiunti è al più cinque, quindi ogni chiusura è strettamente
più piccola di $G$.
[Le forme di chiusura in Inoue e altri, appendice E](https://arxiv.org/html/2405.16586v1#A5)

| Chiusura | Vertici aggiunti | Firme che ammette |
|---|---:|---|
| Pentagono $P$, con una gamba a ogni vertice nell'ordine originario | 5 | Le cinque coppie adiacenti |
| Stella più arco $H_i$, con arco sulle porte $i,i+1$ | 1 | Le tre coppie nella tripletta consecutiva complementare |
| Albero $T_i$, con la porta $i$ al vertice centrale e le coppie $i+1,i+2$ e $i+3,i+4$ ai vertici estremi | 3 | Una posizione da ciascuna delle due coppie |

Gli indici nella tabella sono modulo cinque. Nella chiusura $H_i$
l'arco unisce due porte consecutive, dunque si può disegnare vicino
al bordo e lasciare la stella sulle altre tre. Le porte di quell'arco
hanno il colore ripetuto e la stella richiede i tre colori distinti.
Nell'albero $T_i$ ciascun estremo ha due porte consecutive e le due
coppie sono disgiunte. Ciascuna coppia deve contenere esattamente un
colore singolo. Se ciò avviene, gli archi verso il centro ricevono i
due colori singoli in ordine invertito e la porta centrale riceve
il colore ripetuto.

Un pentagono si disegna collegando in ordine le cinque gambe a
un nuovo ciclo. Dei suoi cinque lati, due colori ne occupano due
ciascuno e il terzo ne occupa uno solo, perché ogni classe di colore
è un matching. I quattro lati restanti alternano i primi due colori.
Le gambe ai due estremi del lato di colore unico hanno i due colori
singoli. Le altre tre hanno il colore di quel lato. Viceversa si
realizza ogni coppia adiacente collocando lì il lato di colore unico.

## 2. Da una coppia adiacente alla scelta della seconda chiusura

Da una firma $ij$ si può fissare $i$ e spostare $j$ con uno scambio
di Kempe. Si prendono il colore singolo di $j$ e il colore ripetuto.
Le loro quattro gambe si accoppiano mediante due cammini disgiunti
nella sponda. Il cammino da $j$ deve terminare in uno dei due vicini
di $j$ nell'ordine ciclico senza $i$, poiché l'accoppiamento incrociato
è impossibile nel disco. Scambiare su quel cammino sposta il colore
singolo al suo altro estremo. Per simmetria si può anche fissare
$j$ e spostare $i$. Si conserva una colorazione testimone per
ogni firma ottenuta.

Si chiude la prima sponda con un pentagono e si colora il ridotto.
Si rinumerano ciclicamente le gambe così che la firma ottenuta sia
$01$. Fissare rispettivamente $0$ e $1$ dà una firma fra $02,04$
e una fra $12,14$.

- Se il nuovo indice è lo stesso nelle due firme, si ha tutto il
  triangolo di firme sugli indici consecutivi $0,1,2$ o $4,0,1$.
  È il linguaggio di una chiusura con stella più arco.
- Se si ottengono $02$ e $14$, si tiene fisso $2$ nella firma $02$.
  Si ottiene $12$ oppure $24$. Nel primo caso si completa il triangolo
  su $0,1,2$. Nel secondo sono disponibili $01,02,14,24$, l'intero
  linguaggio dell'albero con coppie $12$ e $40$ e porta centrale $3$.
- Se si ottengono $04$ e $12$, si tiene fisso $4$ nella firma $04$ e
  fisso $2$ nella firma $12$. Si ottengono rispettivamente $14$ o
  $34$, e $02$ o $23$. Se compare $14$ o $02$ si completa un
  triangolo consecutivo. Altrimenti sono disponibili anche $34$
  e $23$, quindi tutte le cinque firme del pentagono.

In ogni caso la prima sponda ha una colorazione per tutte le firme
di una delle chiusure in tabella. Si applica quella chiusura alla
seconda sponda e si colora il secondo ridotto. La sua firma indica
quale testimone scegliere sulla prima sponda. Se erano già date le
due colorazioni con chiusura a pentagono, basta al più una nuova
chiusura. Si riusa la seconda colorazione quando la sua firma è
fra quelle già ottenute per la prima sponda. L'eventuale chiamata
aggiuntiva usa una chiusura da uno o tre vertici, perché in presenza
di tutte le cinque firme del pentagono si trova già una corrispondenza.

Per un pezzo di $m$ vertici e un taglio dato, il raccordo dopo le
chiamate sui minori costa $O(m)$, poiché ciascun cammino è semplice
e se ne visitano al più quattro. La stima si somma sulle dimensioni
dei pezzi ricorsivi, che possono diminuire di una quantità costante
per molti livelli. La somma può allora essere quadratica. L'induzione
permette comunque di escludere questi tagli ciclici non banali da un
controesempio minimo.

## 3. Una scelta fissata prima delle colorazioni

Se si vuole fissare tutte le chiusure dalla sola rotazione, bastano
il pentagono e le tre stelle le cui triplette contengono una porta
fissata, per esempio $4$. Le triplette sono $234,304,014$. Per ogni
sponda si parte dalle quattro firme delle chiusure, conservando
anche le firme ottenute spostando ciascun colore singolo una volta
da ogni nuovo testimone. Al termine, per ogni firma $ij$ la famiglia
contiene un'altra coppia fra $i$ e uno dei vicini di $j$ nel ciclo
senza $i$. In particolare, ogni porta non isolata nel grafo delle
firme ha almeno due vicini. Se ne ha due, questi sono consecutivi
nel ciclo che omette la porta.

Supponiamo che due famiglie $S,T$ così ottenute siano disgiunte.
Se $4$ è isolata in $S$, le tre stelle impongono $23,30,01$ in $S$.
Nell'ordine che omette $1$, il vicino $0$ richiede anche il vicino
$2$, perché $4$ è isolata. Analogamente i vicini $1$ di $0$ e
$0$ di $3$ richiedono rispettivamente $02$ e $13$. Pertanto $S$
contiene tutti e sei gli archi sugli altri quattro indici. Le
coppie rimaste sono tutte incidenti a $4$ e ogni altra porta
avrebbe al più un vicino in $T$, impossibile. Lo stesso vale se
$4$ è isolata in $T$.

I vicini di $4$ in ciascuna famiglia sono quindi due coppie
consecutive complementari nel ciclo $0,1,2,3$.

- Con $01$ come vicini in $S$ e $23$ in $T$, le triplette $234$
  e $014$ impongono $23$ in $S$ e $01$ in $T$. In $S$, il vicino
  $4$ di $0$ richiede $03$, perché $01$ è in $T$. In $T$, il
  vicino $4$ di $3$ richiede $03$ o $23$, entrambi già in $S$.
- Con $03$ come vicini in $S$ e $12$ in $T$, la tripletta $304$
  impone $03$ in $T$. I vicini $4$ di $0$ e di $3$ richiedono
  $01,23$ in $S$. Per lo stesso motivo i vicini $4$ di $1$ e di
  $2$ richiedono $13,02$ in $T$. Ora $T$ contiene le cinque
  diagonali e $S$ ha quattro lati. L'ultimo arco libero è $12$,
  che deve appartenere a $S$ per dare un secondo vicino alla
  porta $1$. Ma la chiusura a pentagono impone un lato anche a $T$.

Queste due contraddizioni danno una firma comune con al più otto
colorazioni di grafi minori quando la scelta è fissata in anticipo.

## 4. Controllo finito e taglio con un pentagono

Il riproduttore prova i $2^{10}-1$ insiemi non vuoti di firme.
Verifica che ogni famiglia chiusa sotto la condizione dei cammini
che contiene un lato include l'intero linguaggio di una chiusura.
Nel modello finito, fra il pentagono, le cinque stelle più arco
e i cinque alberi, quattro è il minimo di chiusure fissate uguali
per le due sponde che forza un'intersezione dalla sola condizione
dei cammini. Questa minimalità riguarda famiglie astratte di firme.
Il comando si esegue da `ct/`.
[Riproduttore matematico](../../ct/experiments/primal_five_cut_signatures.py)

```bash
../.venv/bin/python experiments/primal_five_cut_signatures.py
```

Se una sponda ha cinque vertici, ciascuno è un attacco e la sponda
è un pentagono. Chiudendo l'altra con un nuovo pentagono si ottiene
un grafo della stessa dimensione dell'originale. Le stelle e gli
alberi restano chiusure più piccole. Il ciclo delle diagonali è
compatibile con la condizione dei cammini e incontra ciascuno dei
loro linguaggi. È disgiunto dalle cinque firme del pentagono.
Il controllo del solo bordo lascia quindi aperto questo caso.
[Nota precedente sulle firme](reconstruction_from_theta-v3.md#3-cinque-semiarchi)
