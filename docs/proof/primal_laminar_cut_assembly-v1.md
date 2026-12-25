# Raccordo lineare di tagli lamellari nel primale

Una famiglia data di tagli ciclici di tre, quattro o cinque archi
si può raccordare in tempo lineare quando le frontiere sono
disgiunte come insiemi di archi e gli atomi che lasciano sono
connessi. Il lavoro comprende le scelte delle chiusure, gli scambi
e la scrittura dei colori sugli archi originali. Restano da
colorare le basi chiuse, con al più due chiamate per atomo.
La rappresentazione per parole di bordo conserva i testimoni
necessari senza ripercorrere i sottoalberi già colorati.

## 1. Atomi e ordine delle gambe

Sia $G$ una mappa cubica sferica connessa, senza cappi né ponti.
Ogni taglio separa due sponde connesse e cicliche. Fissiamo un
vertice radice e per ciascun taglio consideriamo la sponda che lo
evita. Supponiamo che queste sponde siano a due a due annidate o
disgiunte. Un atomo è ciò che resta di una sponda dopo aver tolto le
sue sponde figlie massimali. L'atomo radice è ciò che resta di $G$
dopo aver tolto tutte le sponde massimali. Si assumono tutti gli
atomi non vuoti e connessi.

Poiché ciascun arco appartiene ad al più un taglio, attraversando
un'interfaccia si passa fra due atomi adiacenti nell'albero. In
particolare tutte le gambe di ciascuna interfaccia incidono
direttamente all'atomo considerato. Questo albero si può leggere
in tempo lineare dagli archi dei tagli. Tolti quegli archi, si
calcolano le componenti e si controlla che ogni taglio colleghi
una coppia di componenti. Si aggiunge un arco per taglio fra le
due componenti e si controlla che il quoziente sia un albero.

Le sponde da sostituire attorno a un atomo sono disgiunte. Ciascuna
è connessa e ha l'esterno connesso. Una circonferenza sul bordo di
un suo intorno regolare attraversa tutte le gambe una volta, come
per il taglio singolo. Si possono prendere intorni disgiunti. I
dischi in cui si disegnano le chiusure sono allora disgiunti e
ogni chiusura segue l'ordine ciclico originario delle gambe. Nella
rotazione dell'atomo si può leggere quell'ordine percorrendo la
faccia che contiene le gambe dell'interfaccia. Le gambe sul
contorno si possono numerare con gli archi del taglio.
[Contorno di un taglio da cinque archi](primal_five_edge_cut-v1.md#1-sponde-e-chiusure-planari)

## 2. Chiusure che coprono i ponti dell'atomo

Ogni componente delle chiusure usate ha almeno due gambe. Ogni
ponte interno alla chiusura separa due parti con gambe. Poiché
l'atomo è connesso, gli archi nuovi stanno su cicli. Ogni arco
dell'atomo che era già su un ciclo vi rimane.

Un ponte dell'atomo divide l'atomo in due parti connesse. Almeno
un'interfaccia ha gambe da entrambe le parti, altrimenti sarebbe
un ponte di $G$. Per ciascuna interfaccia vietiamo ogni chiusura
che lascerebbe sconnessi i due gruppi di gambe di uno di questi
ponti. Se ogni chiusura rispetta questo vincolo, tutti i ponti
dell'atomo sono aggirati. Una chiusura connessa attraversa ogni
ripartizione non vuota delle sue gambe e quindi è sempre ammessa.

A quattro porte si possono vietare soltanto accoppiamenti in
due archi. Il divieto può venire solo da una ripartizione $2+2$
coincidente con l'accoppiamento. Per una data interfaccia ce n'è
al più una. Le ripartizioni indotte da due archi dell'albero dei
ponti sono infatti compatibili, cioè almeno una delle quattro
intersezioni fra le due coppie di parti è vuota. Due ripartizioni
$2+2$ distinte delle stesse quattro porte sarebbero incompatibili.

A cinque porte si vieta al più qualche chiusura $H_i$, quella
con un arco sulle porte $i,i+1$ e una stella sulle altre tre.
La ripartizione che la vieta ha proprio le porte $i,i+1$ sul
lato da due. Due lati da due distinti, per compatibilità, sono
disgiunti. Perciò al più due chiusure $H_i$ possono essere vietate
sulla stessa interfaccia. Il pentagono e le chiusure ad albero
$T_i$ sono connessi e rimangono sempre ammessi.

Un arco di chiusura potrebbe dare un cappio solo unendo due gambe
dello stesso vertice $u$ dell'atomo. Con quattro o cinque porte,
l'atomo ha più di un vertice e $u$ ha un unico arco nell'atomo.
Quell'arco è un ponte e il suo lato da due per l'interfaccia
consiste proprio nelle due gambe di $u$. La chiusura che le
abbina è quindi già vietata. Una stella o un albero può dare
archi paralleli, ammessi nelle basi cubiche.

I divieti si possono ricavare in tempo lineare. Si contraggono
le componenti ottenute togliendo i ponti di ogni atomo e si
ottiene un albero. Una chiusura disconnessa è vietata se i
sottoalberi generati dai suoi due gruppi di gambe sono disgiunti.
Ciascun gruppo ha al più tre gambe, quindi il suo sottoalbero
è l'unione di al più due cammini. Per due cammini $uv$ e $xy$
la disgiunzione equivale a

$$\min\{d(u,x)+d(v,y),d(u,y)+d(v,x)\}>d(u,v)+d(x,y).$$

Se i cammini si incontrano si può passare per un vertice comune.
Se sono disgiunti entrambi i collegamenti incrociati percorrono
anche il tragitto fra i due cammini. Con una preparazione
lineare per gli antenati comuni più bassi, ciascuna distanza si
ottiene in tempo costante. Per atomi di taglia limitata si può
anche controllare direttamente ogni ponte.

## 3. Scelta delle chiusure per le tabelle di firme

In fondo a ogni sponda costruiremo una tabella di parole di
bordo con testimoni, chiusa rispetto agli scambi sui propri
cammini bicolori e alle permutazioni globali. Una chiusura da
passare all'atomo padre è utilizzabile se tutte le parole che
ammette compaiono nella tabella e se rispetta i divieti di
quell'atomo. Poiché memorizziamo anche le permutazioni, basta
parlare di tipi o firme di parole.

**Tre porte.** La parità impone tre colori distinti. La stella
si usa sia per inizializzare la tabella sia per chiudere
l'interfaccia presso il padre.

**Quattro porte.** Usiamo $S$ per il tipo uniforme e $P,Q,X$
per le due coppie uguali secondo $01|23$, $03|12$, $02|13$.
Se un accoppiamento è vietato lo chiamiamo $P$. Altrimenti
scegliamo arbitrariamente quale chiamare $P$. Come chiusura
d'ingresso usiamo l'albero di due vertici con le due coppie di
$P$ sui suoi estremi. La sua parola ha tipo $Q$ oppure $X$.

- Da $Q$ si scambia un cammino nella coppia dei due colori
  presenti. L'accoppiamento planare è $Q$ oppure $P$. Nel primo
  caso si ottiene $S$ e la tabella ammette l'accoppiamento
  sicuro $Q$. Nel secondo si ottiene $X$ e si può usare l'albero
  d'ingresso, che ammette $Q,X$.
- Da $X$ uno scambio analogo produce $P$ oppure $Q$. Uno dei
  due alberi connessi ammette allora esattamente i due tipi
  disponibili, compreso $X$.

**Cinque porte.** La firma è la coppia delle posizioni dei due
colori singoli. Si usano il pentagono $C_5$, le stelle con arco
$H_i$ e gli alberi $T_i$ del taglio singolo. Una famiglia chiusa
soddisfa la condizione dei cammini del [§2 sulle firme](primal_five_edge_cut-v1.md#2-da-una-coppia-adiacente-alla-scelta-della-seconda-chiusura).
Fissata una posizione della firma, quella mobile può spostarsi
su almeno uno dei suoi due vicini nell'ordine che omette la
posizione fissa.

Il controllo su tutti i sottoinsiemi non vuoti delle dieci
firme dà le seguenti famiglie chiuse che non contengono l'intero
linguaggio di alcuna chiusura ammessa. Qui $D$ è la famiglia
delle cinque diagonali e $L(H_i)$ è il triangolo delle firme
sulle tre porte complementari alla coppia $i,i+1$.

| Chiusure vietate | Famiglie senza una chiusura ammessa |
|---|---|
| Nessuna | $D$ |
| $H_i$ | $D$, $L(H_i)$ |
| $H_i,H_j$ con coppie disgiunte | $D$, $L(H_i)$, $L(H_j)$, $L(H_i)\cup L(H_j)$ |

Per ripetere il controllo bastano i tre casi a meno delle
simmetrie cicliche e una enumerazione di 1.023 sottoinsiemi.
Il file delle firme fornisce i linguaggi e il controllo della
condizione sui vicini. [Funzioni di verifica](../../ct/experiments/primal_five_cut_signatures.py)

```python
from itertools import combinations
from primal_five_cut_signatures import SIGNATURES, cap_languages, kempe_closed

caps = cap_languages()
closed = [frozenset(s) for k in range(1, 11) for s in combinations(SIGNATURES, k)
          if kempe_closed(frozenset(s))]
assert len(closed) == 153
diagonals = frozenset(SIGNATURES) - caps['P']
for forbidden in ((), ('H0',), ('H0', 'H2')):
    expected = {diagonals, *(frozenset(caps[name]) for name in forbidden)}
    if len(forbidden) == 2:
        expected.add(frozenset(caps['H0'] | caps['H2']))
    assert {family for family in closed
            if not any(words <= family for name, words in caps.items()
                       if name not in forbidden)} == expected
```

Il pentagono $C_5$ inizializza la tabella con un lato, quindi la
famiglia risultante è diversa da $D$. Se ci sono
divieti si usa anche una seconda chiusura d'ingresso. Si sceglie
l'albero $T_j$ le cui coppie ai vertici estremi sono proprio le
coppie vietate. Se c'è una sola coppia vietata, la si completa
con un'altra coppia adiacente disgiunta. Una firma dell'albero
usa una porta di ciascuna coppia, quindi esclude tutti i
triangoli vietati e la loro unione. Entrambe le chiusure
d'ingresso sono connesse. La tabella alimentata dai due semi
contiene dunque tutto il linguaggio di una chiusura ammessa.

Se c'è un $H_i$ vietato, il solo modello delle firme richiede
due semi. Una singola chiusura che escludesse $D$ dovrebbe
ammettere solo lati. Una famiglia non vuota chiusa nei soli
lati contiene tutti e cinque i lati, per la condizione sui
vicini. Incontra allora il triangolo $L(H_i)$.

## 4. Un testimone per parola

Si elaborano gli atomi dalle foglie alla radice. Per un atomo,
i figli hanno già indicato una chiusura ammessa. Si chiude
l'atomo con tutte queste chiusure e con una chiusura d'ingresso
sulla frontiera verso il padre. Si colora questo solo grafo
locale. Per ogni figlio, la parola sulla sua chiusura indica
quale testimone disponibile scegliere. Si registrano i colori
dell'atomo e le scelte dei figli, scartando gli archi dei cap.
Se serve un secondo seme si colora una seconda chiusura dello
stesso atomo con gli stessi figli.

Si memorizza al più un testimone per parola esatta, con i nomi
dei colori. Un testimone contiene i colori sugli archi e le
gambe dell'atomo, un indice di testimone per ogni figlio e gli
accoppiamenti alle proprie porte per ciascuna coppia di colori.
Con al più cinque porte ci sono al più $3^5$ testimoni per
atomo.

Per elaborare un testimone si segue ciascuna coppia di colori
sugli archi dell'atomo. All'entrata in un figlio si usa il suo
accoppiamento per avanzare fino all'altra porta del cammino.
In questo modo si ricavano i cammini fino alle porte esterne
del testimone. Per ogni sottoinsieme di questi cammini si
calcola il risultato dello scambio. Si cambiano i colori sugli
archi dell'atomo e si legge la nuova parola di ogni figlio
sulle gambe visitate. In ciascun figlio è stato selezionato un
sottoinsieme dei cammini del suo testimone corrente, quindi
la sua tabella chiusa contiene già quella parola.

Si può ora usare il testimone già disponibile per la nuova
parola del figlio. Gli archi si raccordano perché il colore
concorda su ogni gamba. I suoi futuri accoppiamenti si leggono
dal testimone appena scelto. Lo stesso procedimento si applica
alle permutazioni globali dei colori. Se la parola esterna
dell'atomo è nuova, si memorizza il risultato e lo si mette
in coda. Se la parola è già presente, il testimone conservato
fornisce le sue transizioni. La coda termina con una tabella
chiusa. Questa chiusura richiede la possibilità di scambiare
sui cammini del testimone conservato per ciascuna parola.

Per ottenere la colorazione finale si sceglie il testimone
della radice, che ha frontiera vuota, e si scende seguendo i
puntatori. Si scrivono così i colori sugli archi della mappa
originale.

## 5. Costo, basi e dimensioni

Per un testimone ciascuna coppia di colori richiede una sola
scansione degli archi locali e delle porte dei figli. Ci sono
al più due cammini per la coppia che raggiungono il bordo
esterno, quindi un numero costante di sottoinsiemi. Anche il
numero di testimoni è costante. La somma del lavoro sugli
atomi e sulle interfacce è $O(n)$, compresa la scrittura dei
colori finali. A questa somma si aggiungono al più due
colorazioni di basi chiuse per atomo. Il secondo seme riusa le
tabelle dei figli.

Se l'atomo ha $v$ vertici, la connessione dà almeno $v-1$
archi interni e quindi al più $v+2$ gambe. Ciascuna chiusura
aggiunge un numero di vertici al più pari alle proprie gambe.
Ne segue una base di taglia al più $2v+2$. Il vincolo di almeno
sette facce grandi in un controesempio minimo impone almeno
19 pentagoni e 26 facce, dunque almeno 48 vertici. Pertanto
con atomi di al più 22 vertici, tutte le basi chiuse hanno
al più 46 vertici e una ricerca esaustiva a costo costante
trova sempre la colorazione. [Esclusione di sei facce grandi](primal_six_large_faces-v1.md)

Se c'è un solo atomo oltre la soglia, lo si può prendere
come radice. Si ha allora una sola chiamata su una base grande.
Supponiamo che tutti i tagli scelti da cinque archi siano non
banali. Una sponda ciclica figlia di $s$ vertici ha $s\ge k$
se ha $k$ gambe. Per tre e quattro archi il cap aggiunge al
più uno e due vertici, rispettivamente. Per cinque ne aggiunge
al più cinque e $s\ge7$. Quindi la chiusura della radice
elimina almeno $2/7$ dei vertici che stanno fuori dal suo
atomo. Se questi sono almeno una frazione fissa positiva della
mappa a ogni chiamata grande, il costo si somma geometricamente.

## 6. Contrazione delle catene fra atomi grandi

Consideriamo una catena di atomi di taglia limitata. Dopo aver
chiuso gli eventuali rami laterali, ogni pezzo della catena ha
solo un'interfaccia sinistra e una destra. Le due sponde esterne
alla catena sono connesse. Ogni interfaccia ha al più cinque
gambe. Si fissa l'ordine ciclico delle gambe su ciascun contorno,
con lo stesso orientamento attraverso la catena. Siano $W_k$ le
parole di lunghezza $k$ nei tre colori effettivi. Per il pezzo
$i$ si enumera esattamente la relazione

$$R_i\subseteq W_{k_{i-1}}\times W_{k_i}$$

delle coppie di parole che si estendono, conservando un
testimone per coppia. Le interfacce si raccordano per uguaglianza
delle parole nell'ordine fissato. Ogni pezzo è di taglia limitata
anche dopo la chiusura dei rami laterali, perché il suo numero
di gambe è limitato.

La relazione esatta di un prefisso è la composizione booleana
delle sue relazioni, con l'identità come prefisso vuoto. Lo
stato del prefisso contiene quella relazione e la taglia
dell'interfaccia destra. Ci sono un numero costante $M$ di
stati possibili, che dipende solo dalla taglia delle interfacce.
Se due prefissi hanno lo stesso stato, si toglie il tratto fra
loro e si raccordano le gambe in ordine. La composizione con
tutto il suffisso conserva la relazione esatta da un capo
all'altro. Una pila conserva soltanto i prefissi con stati
distinti. A una ripetizione si tolgono gli elementi successivi
alla precedente occorrenza. Restano al più $M$ pezzi e ogni
pezzo entra ed esce dalla pila al più una volta.

Ogni cancellazione di un tratto è una sostituzione nell'anello
fra due contorni. I due lati rimasti sono disgiunti e connessi,
perché la catena è priva di ramificazioni residue. Si collegano
le estremità corrispondenti con archi disgiunti nell'anello.
Ogni ponte interno a una sponda ha gambe da entrambe le parti,
altrimenti sarebbe già un ponte prima della cancellazione. I
raccordi e la connessione dell'altra sponda lo aggirano. Ogni
nuovo raccordo sta su un ciclo che usa un secondo raccordo.
Il grafo rimane quindi cubico sferico, connesso, senza cappi né
ponti.

Si comprime così un lotto di catene a interni disgiunti, poi si
effettua una sola chiamata sul grafo ridotto, che può contenere
più atomi grandi. Le parole ai due estremi di ogni catena
appartengono alla sua relazione originaria. Le tabelle dei
prefissi permettono di risalire al colore di ogni interfaccia
intermedia e ai testimoni sui pezzi originari. Il costo totale
oltre alla chiamata è lineare nella taglia del lotto.

### Una famiglia densa di tagli dati

Supponiamo che ci siano almeno $\alpha n$ tagli, con $\alpha>0$
costante, che soddisfino le ipotesi del §1. I tagli da cinque
archi sono non banali. Scegliamo una soglia costante $B$ e
chiamiamo grandi gli atomi con più di $B$ vertici. Assumiamo
di poter colorare tutte le basi chiuse di taglia al più $2B+2$.
Se tutti gli atomi sono piccoli si applica direttamente il §5.

Altrimenti, il sottoalbero minimo che unisce i $b$ atomi grandi
ha al più $b-2$ altri nodi di ramificazione quando $b\ge2$.
Si elaborano prima i sottoalberi che ne sono fuori, composti
solo da atomi piccoli. Ogni loro chiusura dipende dai ponti
dell'atomo a cui si attacca, come al §2. Dopo averle inserite,
gli atomi trattenuti sono ancora connessi. Un ponte di un
atomo è aggirato da una chiusura ammessa oppure da un'altra
sponda ancora collegata tramite l'albero. Ogni arco fra due
atomi trattenuti sta su un ciclo che usa un'altra gamba della
stessa interfaccia. I pezzi piccoli rimasti hanno taglia al
più $2B+2$.

Fra gli atomi grandi e i nodi di ramificazione rimangono al
più $2b$ catene di atomi piccoli. Comprimendole restano al più
$(2+2M)b$ atomi originari. Lo stesso limite vale se $b=1$.
Si ha $b\le n/B$. Scegliendo $B>(4+4M)/\alpha$ rimangono meno
di $\alpha n/2$ atomi originari. Almeno $\alpha n/2$ atomi,
tutti non vuoti, sono quindi spariti. I cap dei sottoalberi
tolti consumano al più $5/7$ dei vertici che sostituiscono,
come nel §5. Nei tratti di catena cancellati si tolgono tutti
i vertici. La sola chiamata grande ha quindi al più
$(1-\alpha/7)n$ vertici.

Se la condizione di densità si ripete a ogni chiamata grande,
il costo si somma geometricamente. La soglia $B$ dipende da
$\alpha$ e da $M$ e può superare 22. In quel caso la colorabilità
delle basi richiede un argomento aggiuntivo rispetto al limite
di 46 vertici del §5. L'ammortamento assume inoltre una famiglia
data di tagli con frontiere disgiunte e atomi connessi. Per
tagli arbitrari restano da garantire queste condizioni.
