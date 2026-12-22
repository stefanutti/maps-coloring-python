# Riduzione a Theta con sole onde pari e ripartenza dalla faccia più grande

*Versione 1*

**Teorema.** Ogni multigrafo cubico finito, non vuoto, connesso, senza cappi,
senza ponti e immerso nella sfera si riduce a $\Theta$ con la seguente regola.
Per avviare un’onda si sceglie la faccia più lunga fra quelle che ammettono una
fusione sicura con una vicina della stessa parità. L’onda risultante assorbe
solo vicine pari. Quando esaurisce le continuazioni ammissibili, si cerca il
nuovo avvio in tutto il grafo. Quando manca un’onda attiva, si dà precedenza
alla riduzione dei digoni. Un digono attivo si riduce e chiude l’onda. Da
$n$ vertici si arriva a $\Theta$ in
esattamente $(n-2)/2$ riduzioni, indipendentemente dagli spareggi e dalle
continuazioni ammissibili scelte durante le onde.

La faccia più grande in assoluto può essere priva di una fusione iniziale
ammissibile. Il §4 dà un controesempio. La ripartenza globale può richiedere
di toccare il bordo appena abbandonato, come mostra il §5.

## 1. Fusioni sicure e digoni

Sia $\mathcal C$ la classe di grafi del teorema. La lunghezza $|F|$ di una
faccia è il numero di occorrenze di spigoli nel suo bordo. Nella classe
$\mathcal C$ ogni spigolo ha due facce distinte ai lati, perché appartiene a
un ciclo che separa i suoi due lati. Le tre facce incidenti a ogni vertice
sono quindi distinte, poiché ogni coppia occupa i due lati di uno dei tre
spigoli. In particolare il bordo di una faccia è un ciclo, eventualmente un
digono.

Una fusione singola cancella uno spigolo e sopprime i suoi due estremi,
diventati di grado due. Per $G\ne\Theta$ è sicura, cioè lascia un grafo di
$\mathcal C$, se e solo se le due facce ai lati dello spigolo condividono
soltanto quello spigolo. Equivalentemente, lo spigolo cancellato è fuori da
tutti i tagli di due spigoli.

Infatti, cancellato uno spigolo $e$, il grafo resta connesso. Uno spigolo $f$
diventa un ponte esattamente quando $\{e,f\}$ è un taglio. Due spigoli di un
taglio di taglia due hanno le stesse due facce ai lati perché ogni bordo
attraversa il taglio un numero pari di volte. Viceversa, se due spigoli hanno
le stesse due facce ai lati, i loro duali formano un ciclo di lunghezza due
che separa la sfera e attraversa proprio quei due spigoli. Poiché $G$ ha
almeno quattro vertici, dopo la cancellazione restano vertici di grado
tre. La soppressione sostituisce ciascun cammino massimale attraverso
vertici di grado due con uno spigolo, conservando immersione e connessione.
Lo spigolo sostitutivo appartiene a un ciclo esattamente quando il cammino
che sostituisce apparteneva a un ciclo. Un tale cammino con entrambi gli
estremi nello stesso vertice di grado tre avrebbe come unica uscita il
terzo spigolo di quel vertice, che sarebbe un ponte. [Diestel, *Graph
Theory*, §4.6, proposizione
4.6.1](https://www.math.uni-hamburg.de/home/diestel/books/graph.theory/preview/Ch4.pdf#page=23)

La fusione sicura di $F$ e $B$ dà un bordo di lunghezza $|F|+|B|-4$. Si
perdono le due occorrenze dello spigolo cancellato e un’altra occorrenza per
ciascuno dei due vertici soppressi. In particolare due lunghezze della
stessa parità producono una lunghezza pari.

Un digono di $G\ne\Theta$ ha due vicine distinte, una per lato, perché le
tre facce attorno a ciascuno dei suoi vertici sono distinte. Si può dunque
cancellare uno qualunque dei suoi due spigoli. La riduzione accorcia di due
entrambe le facce vicine e conserva la parità di ogni faccia superstite.
Inoltre, in assenza di digoni il grafo è semplice. Due spigoli paralleli
formano un ciclo di lunghezza due. Se i due spigoli rimanenti ai loro
estremi uscissero su lati opposti del ciclo, sarebbero ponti. Escono quindi
dallo stesso lato e il lato opposto è un digono. Se c’è un terzo spigolo
parallelo, per connessione il grafo è già $\Theta$.

## 2. Esistenza di un nuovo avvio

**Lemma.** Se $G\in\mathcal C$ è privo di digoni, c’è sempre uno spigolo
ammissibile per l’avvio di un’onda.

*Dimostrazione.* Cerchiamo un vertice di cui nessuno dei tre spigoli
incidenti appartenga a un taglio di taglia due. Se il grafo è privo di tali
tagli, va bene ogni vertice. Altrimenti, fra tutti i lati dei tagli di
taglia due, si scelga un insieme di vertici $S$ di cardinalità minima. Il
conteggio dei gradi in $S$ dà $3|S|=2|E(G[S])|+2$. Dunque $|S|$ è pari e
$|S|\ge4$, perché con due vertici servirebbero due spigoli paralleli.

Supponiamo che uno spigolo interno a $S$ attraversi un altro taglio
$\delta(T)$ di taglia due. Scegliamo il lato $T$ che esclude un vertice
fissato fuori da $S$. Allora $S\cap T$ è un sottoinsieme non vuoto e proprio
di $S$, e $S\cup T$ è un sottoinsieme proprio di $V(G)$. Contando gli spigoli
che attraversano i tagli si ottiene

$$
|\delta(S\cap T)|+|\delta(S\cup T)|
\le |\delta(S)|+|\delta(T)|=4.
$$

Ciascuno dei due tagli a sinistra ha almeno due spigoli, perché $G$ è
connesso e senza ponti. Quindi $\delta(S\cap T)$ ha taglia due, in
contraddizione con la scelta di $S$. Ogni spigolo interno a $S$ è dunque
fuori da tutti i tagli di taglia due. I due spigoli uscenti toccano al
massimo due vertici di $S$. Scegliendo uno degli altri vertici otteniamo il
vertice cercato.

Fra le tre facce attorno a questo vertice almeno due hanno la stessa
parità. Lo spigolo tra quelle due facce è fuori da ogni taglio di taglia
due, perciò la loro fusione è sicura e produce una faccia pari. $\square$

Il lemma è il Teorema 5 della [v8](wave_to_theta-v8.md). Qui lo si applica
anche quando un’onda si arresta su una faccia di lunghezza almeno quattro.

## 3. Regola di riduzione e terminazione

Si parte senza onda attiva. Prima della prima mossa e dopo ogni riduzione
si termina se il grafo è $\Theta$.

1. **Onda attiva su un digono.** Ridurre il digono e terminare l’onda.
2. **Onda attiva su $W$ con $|W|\ge4$.** Se $W$ ha una vicina pari con cui
   condivide un solo spigolo, fonderle e rendere attiva la faccia risultante.
   Altrimenti disattivare $W$ e passare al punto 3 sullo stesso grafo.
3. **Grafo senza onda attiva.** Se c’è un digono, ridurlo e restare senza
   onda. Altrimenti, fra tutti gli spigoli ammissibili per l’avvio, scegliere
   quello che massimizza $\max(|F|,|B|)$ per le sue due facce $F,B$. Fondere
   $F$ e $B$ e rendere attiva la faccia risultante.

Lo spigolo di avvio è ammissibile quando $F$ e $B$ hanno la stessa parità e
condividono soltanto quello spigolo. La scelta al punto 3 equivale a
scorrere le facce dalla più lunga alla più corta fino alla prima con una
vicina ammissibile. Si può fissare un ordine degli spigoli per risolvere gli
spareggi e rendere deterministiche anche le altre scelte.

*Dimostrazione del teorema.* Ogni fusione prescritta è sicura per il §1. La
faccia attiva è pari all’avvio e dopo ogni continuazione, grazie alla
formula delle lunghezze. Se una continuazione manca, il punto 3 riduce un
digono oppure trova una fusione iniziale grazie al lemma. Quindi ogni stato
diverso da $\Theta$ ha una riduzione disponibile. La sola disattivazione
dell’onda non cambia il grafo ed è seguita subito da una riduzione. Ogni
riduzione sopprime esattamente due vertici. Un grafo di $\mathcal C$ con due
vertici ha tre spigoli paralleli fra loro ed è $\Theta$. Si raggiunge dunque
$\Theta$ dopo esattamente $(n-2)/2$ riduzioni. $\square$

## 4. La faccia più grande in assoluto

Nel prisma pentagonale, le due basi di lunghezza cinque sono le uniche
facce di lunghezza massima. Entrambe hanno soltanto vicine quadrilatere.
L’avvio è impossibile da ciascuna base per ragioni di parità. Due quadrilateri
consecutivi condividono invece un solo spigolo e danno un avvio ammissibile.

L’ostacolo si presenta anche con una faccia massima **unica e pari**. In un
cubo, tronchiamo due vertici diagonalmente opposti di una stessa faccia
quadrata. Troncare un vertice cubico significa sostituirlo con un triangolo,
collegando ciascuno dei tre spigoli originari a un vertice diverso del
triangolo. L’operazione mantiene il grafo in $\mathcal C$. Ogni spigolo sul
triangolo appartiene a quel ciclo e gli altri appartengono a cicli ereditati
dal cubo. La faccia scelta diventa un esagono, le quattro facce laterali
diventano pentagoni e la faccia opposta resta un quadrato. L’esagono è
l’unica faccia massima e tutte le sue vicine sono pentagoni o triangoli.

## 5. Quanto lontano può ripartire l’onda

Se $W$ si arresta con $|W|\ge4$, una nuova fusione ammissibile sullo stesso
grafo usa due facce diverse da $W$. Una fusione che usasse $W$ richiederebbe
infatti una sua vicina pari con un unico spigolo in comune e sarebbe già
una continuazione. Un digono che incontrasse $W$ in un vertice ne
condividerebbe anche uno spigolo, quindi darebbe una continuazione. Ogni
digono da semplificare prima del nuovo avvio ha dunque i due vertici fuori
dal bordo di $W$. La sua riduzione lascia intatti il bordo di $W$ e le
incidenze con le vicine lungo il bordo, e conserva le parità delle vicine.
Iterando questo argomento, $W$ resta esclusa dopo le semplificazioni.

Un vincolo più forte, che richieda **entrambi gli estremi dello spigolo di
ripartenza fuori dal bordo di $W$**, può bloccare la riduzione per tutte le
scelte iniziali dalla faccia massima. Consideriamo il grafo cubico piano
definito da questi bordi orientati, chiusi dal ritorno al primo vertice.

$$
\begin{gathered}
(1,8,6,12,4,9,3,2),\quad(1,7,8),\quad(7,2,3,5,6,8),\quad(1,2,7),\\
(9,4,10),\quad(10,11,5,3,9),\quad(11,10,4,12),\quad(12,6,5,11).
\end{gathered}
$$

I bordi accoppiano ogni spigolo nei due versi. In ciascun vertice i tre
angoli delle facce formano un unico giro attorno ai tre spigoli incidenti.
L’incollaggio delle facce dà quindi una superficie chiusa orientabile e
connessa con caratteristica di Eulero $12-18+8=2$, cioè la sfera. Ogni
spigolo appartiene a un ciclo. L’ottagono iniziale è la faccia più grande.
Condivide un solo spigolo con ciascuno dei due quadrilateri, lungo i lati
$6$–$12$ e $4$–$12$, e due spigoli con l’altra vicina pari, l’esagono. Le
sole fusioni ammissibili dalla faccia massima sono quindi sui due
quadrilateri.

| Scelta di avvio e continuazioni | Bordo di $W$ all’arresto | Vertici fuori da $W$ |
| --- | --- | --- |
| Eliminare $6$–$12$. Tutte le altre facce diventano o rimangono dispari. | $(1,8,5,11,4,9,3,2)$ | $7,10$ |
| Eliminare $4$–$12$. L’unica continuazione assorbe il digono su $9,10$. L’esagono superstite condivide ancora con $W$ gli spigoli $2$–$3$ e $6$–$8$. | $(1,8,6,11,3,2)$ | $5,7$ |

In entrambi i casi i due vertici fuori da $W$ non sono adiacenti, quindi
la ripartenza con entrambi gli estremi fuori dal bordo è impossibile. Nel
secondo caso le ripartenze ammissibili sono sugli spigoli $1$–$7$ e
$5$–$11$. Ciascuna sopprime un vertice di $W$ e ne accorcia il bordo da
sei a cinque. La parità garantita dal teorema è quella del perimetro
dell’onda attiva al momento di ogni fusione.
