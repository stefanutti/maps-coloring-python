# Riduzioni dinamiche del nucleo

Si lavora sul grafo duale planare. Dopo aver rimosso un blocco
riducibile e cancellato i vertici di grado al più quattro, può
restare un 5-core. Il nucleo è il grafo sul quale si scelgono le
mosse successive. I gradi e i contorni usati per queste scelte
sono quelli correnti. [Confronto con la scelta dei blocchi iniziali](catalogue_starts_and_digons-v1.md)

## 1. Identificare due vertici di una faccia

Sia $H$ un grafo piano semplice. Siano $x,y$ due distinti vertici
della stessa faccia, non adiacenti in $H$. Si disegna un arco
$xy$ nell’interno della faccia, poi si contrae quell’arco. Si
tiene una sola copia degli eventuali archi paralleli. Il grafo
ottenuto è planare, semplice e ha un vertice in meno.

Qualunque sua colorazione propria si riporta a $H$ assegnando a
$x,y$ il colore del vertice ottenuto dalla contrazione. Ogni arco
originario ha come immagine un arco del quoziente, anche quando
più archi hanno la stessa immagine. L’identificazione quindi si
inverte direttamente con qualunque colorazione del ridotto.
L’uso delle identificazioni come riduzioni per la colorazione
compare, per esempio, nel lavoro di Chiba, Nishizeki e Saito sui
cinque colori. [Chiba, Nishizeki e Saito, §§2–3](https://www.ecei.tohoku.ac.jp/alg/nishizeki/sub/j/DVD/PDF_J/J035.pdf)

**Ogni faccia con contorno semplice di lunghezza almeno quattro
ammette questa mossa.** Si prendano quattro vertici consecutivi
$a,b,c,d$ del contorno. Se esistessero entrambi gli archi $ac$
e $bd$, dovrebbero stare nel disco esterno alla faccia. I loro
estremi sono alterni sul bordo e i due archi si incrocerebbero.
Almeno uno degli archi manca e i suoi estremi si possono
identificare.

Per una componente con vertici di taglio si possono trattare i
blocchi separatamente e permutare i colori sul solo vertice in
comune quando si raccordano due blocchi. Ponti e vertici isolati
sono casi diretti. In ciascun blocco 2-connesso i contorni delle
facce sono semplici. Ne segue che un residuo senza mosse di
questo tipo, dopo le separazioni ai vertici di taglio e i casi
di grado basso, è una triangolazione della sfera.

Il primo effetto sul nucleo si calcola con i vicini comuni. Ogni
vertice in $N(x)\cap N(y)$ perde esattamente un vicino, mentre
gli altri vertici diversi da $x,y$ mantengono il proprio grado.
Il nuovo vertice ha grado

$$
d(x)+d(y)-|N(x)\cap N(y)|.
$$

In particolare, un pentagono comune a $x,y$ diventa di grado
quattro. Da lì riparte la propagazione delle cancellazioni di
grado basso. Questo dà un criterio prima della colorazione.
Si confrontano le diagonali ammissibili simulando il nuovo
5-core, esattamente come si confrontano le partenze.

## 2. Ridurre un vertice a quattro vicini

Se due vicini consecutivi $a,b$ nell’ordine attorno a $v$ sono
non adiacenti, la diagonale $ab$ si può disegnare nel settore
fra $va$ e $vb$. Dopo averla contratta, $v$ ha un vicino in
meno. Se $d(v)=5$, ora si può togliere $v$ come un normale
vertice di grado quattro.

Più in generale, si può dividere l’ordine ciclico attorno a $v$
in al più quattro intervalli consecutivi, ciascuno formato da
vertici a due a due non adiacenti. In ciascun intervallo si
contraggono le coppie consecutive nell’ordine, mantenendo $v$.
Ogni gruppo così identificato resta distinto dagli altri.
La condizione di indipendenza dei gruppi evita i loop.

Al ritorno si reinserisce prima $v$ nel quoziente, con al più
quattro vicini. Se compaiono quattro colori distinti, almeno
una delle due coppie opposte si può rendere monocromatica con
uno scambio di Kempe. Le due connessioni che impedirebbero gli
scambi usano coppie di colori disgiunte e, per l’ordine
ciclico, dovrebbero incrociarsi. Dopo aver dato a $v$ il colore
libero si sciolgono le identificazioni, copiando il colore di
ciascuna classe a tutti i suoi membri.
[Reinserimento di grado quattro](degree_six_reduction-v1.md#1-da-due-vertici-adiacenti-al-grafo-vuoto)

Ogni coppia consecutiva già adiacente deve stare in due
intervalli diversi. Perciò cinque o più adiacenze consecutive
attorno a $v$ bloccano questa regola. La mossa del §1 resta
disponibile se il grafo corrente ha una faccia non triangolare.

## 3. Verifica sui dati

Per ciascuna delle 151 mappe oracolo si è scelto un diamante
che lascia il massimo 5-core dopo le cancellazioni di grado
al più quattro, risolvendo le parità in ordine fissato.
La regola del §2 ha portato al grafo vuoto in 150 casi,
ricostruiti e verificati come Tait-colorazioni.

Nel primo nucleo di questi esperimenti c’erano in totale 502
scelte disponibili. In 190 i vertici da identificare avevano
già lo stesso colore nell’oracolo. Nei 150 casi che offrivano
una mossa, la prima scelta deterministica rispettava i colori
dell’oracolo in 58 casi. Tutte le ricostruzioni riuscite
partono dalla geometria e calcolano i propri colori.

Il caso oracolo 71 lascia un nucleo di 8.032 vertici con
un’unica faccia non triangolare. Il suo contorno è
$(6672,7052,7068,7156,7030,6955)$. Sono state provate tutte
le nove diagonali iniziali. Tre identificazioni rispettano i
colori dell’oracolo, e ognuna delle nove lascia 8.031 vertici
dopo le ulteriori mosse del §2. Due identificazioni successive
lasciano una triangolazione di 8.030 vertici. Un diamante
trovato in quella triangolazione la svuota e la ricostruzione
verifica i tre colori su tutti i 16.068 vertici cubici.
[Scelte sul contorno](../../ct/debug/dynamic-core/verified-cofacial.jsonl)

Nel file di 3.000 mappe senza colori c’erano 28 casi in cui
un solo diamante seguito dalle cancellazioni di grado al più
quattro lasciava un nucleo. Il §2 ne ha risolti 14. Gli
altri 14 lasciavano triangolazioni chiuse da 12 a 25 vertici.
Dieci sono state risolte dalle due ruote già certificate per
il grado massimo sei. Nelle quattro restanti si è trovato un
nuovo diamante nel nucleo corrente. Tutte le 28 colorazioni
sono state ricostruite e verificate sulla mappa cubica di
partenza. In questa seconda strategia bastano il diamante
di Birkhoff e le due ruote sulle 3.000 mappe del file.
[Primi residui](../../ct/debug/dynamic-core/verified-exceptions.jsonl) · [Ricostruzioni dinamiche](../../ct/debug/dynamic-core/verified-dynamic-replay.jsonl)

## 4. Ostacoli costruiti

### Il buco esagonale con soli vertici di grado sei

Si suddivide uniformemente ogni triangolo di un icosaedro
a frequenza nove. Nel reticolo di un triangolo originario
si toglie il disco dei 19 vertici a distanza al più due
dal centro. Il bordo a distanza tre è un esagono con tre
archi per lato. Si aggiunge un anello triangolato fra questo
bordo di 18 vertici e un nuovo ciclo di sei vertici.
Si assegnano i tre archi di ciascun lato esterno a un
singolo vertice interno e si inserisce un triangolo di
raccordo a ogni angolo esterno.

Ogni nuovo vertice interno ha esattamente quattro vicini
verso l’esterno e due lungo l’esagono. Gli angoli del
bordo di 18 vertici guadagnano ciascuno un vicino netto,
passando da grado sei a sette. Gli altri vertici di quel
bordo perdono ciascuno un vicino netto, passando a grado
cinque. Il risultato è un grafo di 799 vertici, con una
faccia esagonale e tutte le altre facce triangolari.
Ogni vertice sulla faccia esagonale ha grado sei e cinque
adiacenze consecutive fra vicini. Su ogni altro vertice
tutti i settori sono triangolari e il grado è almeno cinque.
Quindi il §2 e le cancellazioni di grado basso si fermano
immediatamente.

Si chiude l’esagono con la completazione del diamante di
Birkhoff e si ottiene una triangolazione di 803 vertici.
Le componenti di pentagoni sono dodici singole, sei coppie e
il solo diamante appena aggiunto. I soli cicli corti senza
corde sono 1.602 triangoli facciali e 28 pentagoni che
circondano ciascuno un vertice. Tolto il diamante, si
ritorna al nucleo descritto sopra. Due identificazioni del
§1 portano a 797 vertici, dove una ruota di grado sei
permette di finire. La ricostruzione completa è verificata.
[Costruzione e primo nucleo](../../ct/debug/dynamic-core/verified-ring-obstruction.jsonl) · [Ricostruzione](../../ct/debug/dynamic-core/verified-dynamic-replay.jsonl)

### Una triangolazione chiusa di soli gradi cinque e sette

Si parte dall’icosaedro suddiviso a frequenza tre. I dodici
vertici originari hanno grado cinque e gli altri ottanta
hanno grado sei. Si scelgono venti quadrilateri disgiunti,
ciascuno unione di due triangoli adiacenti, che coprono
esattamente gli ottanta vertici di grado sei. In ciascuno
si cambia diagonale. I due vecchi estremi scendono a grado
cinque e i due nuovi estremi salgono a grado sette.

Il risultato verificato ha 52 vertici di grado cinque e
40 di grado sette. I soli cicli corti senza corde sono
180 triangoli facciali e i 52 pentagoni che circondano
ciascuno un vertice di grado cinque. La triangolazione è
internamente 6-connessa. La scansione delle occorrenze con
contorno semplice non trova né un diamante di Birkhoff né
la sua variante con un vertice di grado sei. È assente
anche la ruota di grado cinque con tutti i vicini di
grado cinque. I gradi escludono la ruota di grado sei.

Fra le 121 occorrenze del catalogo, il blocco minimo è
la configurazione 41. È un vertice di grado sette con
quattro vicini consecutivi di grado cinque. Nella
posizione trovata, togliendo i cinque vertici si svuota
il resto con le sole cancellazioni di grado al più
quattro. Sul contorno di otto vertici, il certificato
controlla tutti i 274 stati modulo permutazioni di colore
e la ricostruzione completa dei 92 vertici è verificata.
[Steinberger](https://arxiv.org/abs/0905.0043) · [Lista delle diagonali cambiate](../../ct/debug/dynamic-core/verified-flips-f3.jsonl) · [Configurazioni e ricostruzione](../../ct/debug/dynamic-core/verified-next-f3.jsonl)

### Una triangolazione senza la configurazione 41

Lo stesso procedimento a frequenza cinque dispone di 240
vertici di grado sei. Si scelgono 60 quadrilateri disgiunti
che li coprono e si cambiano le diagonali. Nella 192ª
copertura nell’ordine provato si ottiene una triangolazione
internamente 6-connessa di 252 vertici, 132 di grado
cinque e 120 di grado sette. Qui nessun eptagono ha
quattro pentagoni consecutivi. Mancano ancora i diamanti
e le due ruote.

Il primo blocco per dimensione è la configurazione 271.
Ha due eptagoni adiacenti e quattro pentagoni. I due
triangoli incidenti all’arco fra gli eptagoni hanno
entrambi un pentagono opposto. Gli altri due pentagoni
proseguono queste adiacenze sui due lati opposti
dell’arco. Si trovano 45 copie di questo blocco.
Per tutte e 45, le cancellazioni di grado al più quattro
svuotano il resto. In una posizione si è verificato il
certificato di reinserimento sui 2.461 stati del
contorno e si è ricostruita l’intera colorazione.
[Triangolazione di 252 vertici](../../ct/debug/dynamic-core/no-d41-f5.json) · [Certificati e ricostruzione](../../ct/debug/dynamic-core/verified-next-f5.jsonl)

## 5. Una partenza garantita con soli gradi cinque e sette

Sia $T$ una triangolazione semplice della sfera con soli
gradi cinque e sette, senza triangoli o quadrilateri
separatori. Indichiamo con $T_5$ e $T_7$ il numero dei
triangoli con tutti i vertici rispettivamente di grado
cinque e sette. Indichiamo con $A_0$ il numero di vertici
di grado cinque privi di vicini di grado cinque e con
$B_3$ il numero di vertici di grado cinque con esattamente
tre vicini di grado cinque.

**Se mancano sia il diamante sia la configurazione 41,**

$$
T_5 + T_7 \;\ge\; 8 + A_0 + B_3.
$$

In particolare, meno di otto triangoli dei tipi $555$
e $777$ garantiscono una delle due partenze.

Geometricamente, due triangoli $555$ che condividono un
arco danno il diamante. I due vertici opposti non sono
adiacenti, poiché altrimenti i quattro vertici formerebbero
un $K_4$ con un triangolo separatore. I vertici
opposti ai quattro lati esterni del diamante sono
distinti. Se due coincidessero, si avrebbe un
triangolo separatore oppure uno dei due vertici centrali
avrebbe soltanto quattro vicini. I due ulteriori vicini
dei vertici opposti sono distinti dai primi quattro per
l’assenza di triangoli separatori, e fra loro per l’assenza
di quadrilateri separatori. Il contorno ha quindi sei
vertici.

Se un eptagono ha quattro pentagoni consecutivi, il
contorno del blocco è dato dai tre restanti vicini
dell’eptagono e da cinque vertici opposti ai lati
consecutivi della sua corona. La corona non ha corde.
Se due dei cinque vertici opposti coincidessero, il
vertice comune, l’eptagono e due suoi vicini non
consecutivi formerebbero un quadrilatero separatore.
Dunque il contorno è semplice e si ha la
configurazione 41.

**Conteggio.** Supponiamo assenti entrambe le configurazioni.
Attorno a un vertice di grado cinque non ci sono tre
vicini di grado cinque consecutivi. I tipi possibili
sono zero o un vicino di grado cinque, due separati,
due consecutivi, oppure tre in una coppia consecutiva e
un singolo. Chiamiamo $A_0,A_1,A_2,B_2,B_3$ i rispettivi
conteggi. Ogni vertice contato in $B_2$ o $B_3$ appartiene
a un solo triangolo $555$, perciò $B_2+B_3=3T_5$.

Per $j=0,1,2,3$, sia $R_j$ il numero, sommato sugli
eptagoni, di intervalli di $j$ pentagoni fra due
eptagoni successivi nell’ordine dei vicini. I valori
$j\ge4$ sono esclusi dall’ipotesi. In particolare,
$R_0=3T_7$. Il pentagono al centro di un intervallo di
tre forma con l’eptagono e i due pentagoni adiacenti
due triangoli consecutivi. Leggendo lo stesso tratto
dall’ordine dei vicini del pentagono centrale, si conta
una volta ciascun tipo $A_2$ e due volte ciascun tipo
$B_3$. Quindi $R_3=A_2+2B_3$.

Ogni intervallo di due pentagoni dà un triangolo $557$,
ogni intervallo di tre ne dà due. Contando i triangoli
$557$ dai due pentagoni di ciascuno, si ottiene
$R_2+2R_3=A_1+2A_2+B_2+2B_3$. Quindi
$R_2=A_1+B_2-2B_3$. Contando infine gli archi con
estremi di gradi diversi da entrambi i lati si ricava

$$
R_1+2R_2+3R_3=5A_0+4A_1+3A_2+3B_2+2B_3,
\qquad R_1=5A_0+2A_1+B_2.
$$

Se $n_7$ è il numero di eptagoni, ogni intervallo con
$j$ pentagoni conta per $j+1$ vicini. Perciò
$7n_7=R_0+2R_1+3R_2+4R_3$. Euler dà
$n_5-n_7=12$. Sostituendo i conteggi si ottiene

$$
3A_2+2B_2+5B_3=R_0+3A_0+84.
$$

Attorno a ciascun eptagono c’è almeno un intervallo di
lunghezza zero o due. Altrimenti ciascun contributo
$j+1$ sarebbe pari, incompatibile con sette vicini.
Quindi $n_7\le R_0+R_2$, da cui
$A_0+A_2+3B_3\le R_0+12$. Combinando le due
disuguaglianze si ottiene
$R_0+B_2-2B_3\ge 3A_0+24$. Sostituendo
$R_0=3T_7$ e $B_2+B_3=3T_5$ segue la tesi.

La mappa di 92 vertici ha $T_5=T_7=0$ e ricade nel
criterio. Quella di 252 vertici ha $T_5=8$ e $T_7=18$.
Il criterio dà una garanzia per la prossima partenza.
I gradi del residuo possono cambiare dopo la rimozione.
[Conteggi verificati sui due esempi](../../ct/debug/dynamic-core/verified-angle-counts.jsonl)

## 6. Estensione del conteggio e verifica dei ridotti locali

Lo stesso conteggio vale geometricamente con tutti i
gradi almeno cinque. Sia $H$ l’insieme dei vertici di
grado almeno sei e sia $T_H$ il numero dei triangoli
con tutti i vertici in $H$. Se manca il diamante e
nessun vertice di $H$ ha quattro vicini consecutivi di
grado cinque, allora vale

$$
T_5+T_H \;\ge\; 8+A_0+B_3+\sum_{v\in H}\left\lfloor\frac{d(v)-7}{2}\right\rfloor.
$$

Basta porre $\varepsilon=\sum_{v\in H}(d(v)-7)$ e
$e_H=|\{v\in H:d(v)\text{ è pari}\}|$. Euler dà
$|H|=n_5-12-\varepsilon$. Il peso degli intervalli
è $7|H|+\varepsilon$ e la parità impone
$|H|-e_H\le R_0+R_2$. Le due relazioni usate alla
fine del §5 diventano
$3A_2+2B_2+5B_3=R_0+3A_0+84+6\varepsilon$ e
$A_0+A_2+3B_3\le R_0+12+\varepsilon+e_H$.
Si conclude come nel §5, scrivendo
$(\varepsilon-e_H)/2$ come la somma indicata.

Nel grado massimo sette, l’unico contributo della
somma è $-n_6$. Anche il blocco con centro di grado
sei e quattro pentagoni consecutivi è stato
certificato. Ha contorno di sette vertici e 91
stati modulo permutazioni di colore. Dei 91 stati,
45 si estendono direttamente, 18 sono di rango uno,
18 di rango due e 10 di rango tre.
Così, nel grado massimo sette, violare
l’ineguaglianza garantisce un blocco riducibile.
[Certificato del centro di grado sei](../../ct/debug/dynamic-core/verified-four-consecutive-six.jsonl)

Per un centro di grado otto o nove, la sola
geometria dei quattro pentagoni consecutivi lascia
stati scoperti dal certificato D. Si sono provati
anche tutti i riempimenti triangolati del contorno
semplice con zero, uno o due nuovi vertici. Nella
migliore scelta restano rispettivamente 8 e 19
stati non certificati. La stessa prova su ognuno
dei sette triangoli a curvatura positiva lascia
almeno uno stato scoperto per ogni riempimento
con zero, uno o due nuovi vertici. Il controllo
riguarda i riempimenti che mantengono distinti
tutti i vertici del contorno e usano i ranghi di
Kempe calcolati per il blocco originario.
[Centri di grado otto e nove](../../ct/debug/dynamic-core/four-consecutive-fillings-up-to-two.jsonl) · [Sette triangoli](../../ct/debug/dynamic-core/positive-corner-fillings-up-to-two.jsonl)

## 7. Passo rimasto

La presenza di un buco con contorno semplice garantisce
sempre una discesa in numero di vertici. La ricerca di una
nuova partenza si concentra sulle triangolazioni chiuse,
applicando le separazioni disponibili. Anche nei soli
gradi cinque e sette, il caso di 252 vertici richiede
una scelta oltre al diamante e alla configurazione 41.
Il conteggio del §5 localizza questo caso nelle
triangolazioni con abbastanza triangoli $555$ e $777$.
Resta da trovare una famiglia piccola di mosse
riducibili che copra anche questi nuclei e quelli con
gradi diversi.
