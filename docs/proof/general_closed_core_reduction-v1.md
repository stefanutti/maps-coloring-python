# Riduzione induttiva del nucleo triangolato chiuso

La riduzione completa si può dimostrare usando l’inevitabilità
e la D-riducibilità del catalogo di Steinberger come lemmi
separati. L’ipotesi induttiva dà la colorazione solo sui grafi
con meno vertici. Il catalogo fornisce la scelta del blocco
nelle triangolazioni internamente 6-connesse e il relativo
certificato di reinserimento. Per i separatori corti si dà
qui una riduzione diretta. [Steinberger, §§3–4](https://arxiv.org/abs/0905.0043)

## 1. Induzione sul grafo duale

L’enunciato induttivo riguarda ogni grafo piano semplice.
Si risolve una componente connessa alla volta. Se c’è un
vertice di taglio, si colorano i blocchi e si allineano
i colori sul vertice comune. Se c’è un vertice di grado
al più quattro, lo si toglie e lo si reinserisce con il
consueto argomento delle due coppie opposte. Almeno una
delle due componenti di Kempe non collega gli estremi
opposti, perché i due cammini avrebbero colori disgiunti
e dovrebbero incontrarsi.

In un blocco con una faccia di lunghezza almeno quattro,
si identifica una diagonale mancante di quella faccia.
Al ritorno si assegna ai suoi estremi il colore del
vertice del quoziente. Questo riduce il numero di vertici
anche se dopo il passo il grafo smette di essere una
triangolazione. Rimane quindi il caso della triangolazione
chiusa di grado minimo cinque.
[Riduzione delle facce non triangolari](dynamic_core_reduction-v1.md#1-identificare-due-vertici-di-una-faccia)

## 2. Separatori di lunghezza tre e quattro

Su un triangolo separatore si colorano i due dischi e
si allineano per permutazione i tre colori distinti
del bordo.

Si consideri poi un quadrilatero separatore. Se una
diagonale è già un arco della triangolazione, almeno
uno dei triangoli che essa forma è separatore. Basta
quindi trattare il caso senza diagonali. Ciascun disco
ha almeno due vertici interni. Un unico vertice interno
avrebbe grado quattro.

Si colora il primo disco aggiungendo un vertice
temporaneo collegato ai quattro del bordo, poi lo si
toglie. Se il bordo usa due colori, si prende una coppia
opposta per ciascun colore e si associa a ciascuna uno
dei colori assenti. I cammini bicolori che impedirebbero
entrambi gli scambi si incrocerebbero. Uno scambio
dà dunque esattamente tre colori sul bordo.

Si scriva il bordo risultante come $(a,b,c,d)$ con
uguale colore in $a,c$. Se si può spezzare questa
uguaglianza scambiando il colore di $a$ con quello
assente, si ottengono quattro colori. I due schemi
disponibili sul primo disco coprono esattamente le
colorazioni con $b,d$ diversi. Si può quindi
colorare il secondo disco con la diagonale $bd$.
Altrimenti la componente con il colore assente
collega $a$ e $c$, così la componente complementare
non può collegare $b$ e $d$. Uno scambio li rende
uguali. Ora i due schemi del primo disco coprono
esattamente le colorazioni con $a,c$ uguali.
Si identifica quella coppia nel secondo disco.
In entrambi i casi si incollano due colorazioni
coincidenti sul bordo dopo una permutazione.

## 3. Separatore pentagonale

Un pentagono separatore è utile qui se ciascun lato
contiene almeno due vertici interni. Una sua eventuale
diagonale dà un separatore più corto, perciò si assume
il contorno senza corde. Gli indici del bordo sono
modulo cinque.

Ci sono dieci schemi propri a meno di permutazioni.
Chiamiamo $A_i$ lo schema con tre colori e l’unico
colore singolo in $v_i$. Chiamiamo $B_i$ lo schema
con quattro colori e $v_{i-1},v_{i+1}$ dello stesso
colore. Aggiungendo una stella temporanea al primo
disco si ottiene almeno un $A_i$. La chiamata ricorsiva
ha meno vertici del grafo di partenza.

### Quattro implicazioni di Kempe

Da una colorazione effettiva del primo disco si possono
produrre i seguenti schemi. Ciascuna parentesi indica
che è ottenibile almeno una delle due alternative.

$$
\begin{aligned}
A_i &\Longrightarrow (A_{i+1}\lor B_{i+2})
                    \ \land\ (A_{i-1}\lor B_{i-2}),\\
B_i &\Longrightarrow (A_{i-2}\lor B_{i+2})
                    \ \land\ (A_{i+2}\lor B_{i-2}).
\end{aligned}
$$

Per $A_0$, si scrivano i colori $0,1,2,1,2$. Se
$v_3$ sta fuori dalla componente di colori $0,1$
di $v_0$, scambiare su quella di $v_3$ produce $A_1$.
Altrimenti un cammino di colori $0,1$ fra $v_1,v_3$
impedisce il cammino complementare fra $v_2,v_4$.
Scambiare i colori $2,3$ nella componente di $v_2$
produce $B_2$.

Per $B_0$, si scrivano i colori $0,1,2,3,1$. Se
$v_0,v_2$ sono separati nei colori $0,2$, lo scambio
sulla componente di $v_0$ dà $A_3$. Altrimenti
$v_1$ è separato da $v_3,v_4$ nei colori $1,3$.
Scambiare sulla componente di $v_1$ dà $B_2$.
Le altre due implicazioni si ottengono leggendo il
bordo in senso inverso.

### Quale quoziente usare per il secondo disco

Si conservi una colorazione testimone per ciascuno
schema ottenuto e si eseguano le due implicazioni su
ogni nuovo schema. Bastano al più venti scambi per
chiudere questo procedimento. Si ottiene uno degli
insiemi seguenti, eventualmente insieme ad altri
schemi.

- Tutti gli $A_i$. Si chiude il secondo disco con
  una stella, quindi il suo bordo ha uno di questi
  schemi.
- $A_i,B_i,B_{i-2},B_{i+2}$ per qualche $i$. Si
  aggiungono al secondo disco le due diagonali
  incidenti a $v_i$. Precisamente questi schemi gli
  assegnano un colore singolo.
- $B_i,A_{i-2},A_{i+2}$ per qualche $i$. Si
  identificano $v_{i-1},v_{i+1}$ nel secondo
  disco. Precisamente questi schemi assegnano
  loro lo stesso colore.

Per verificare che la lista sia esaustiva, basta
considerare l’insieme degli indici degli $A_i$
effettivamente ottenuti a meno di simmetria del
pentagono. La colonna centrale usa solo le quattro
implicazioni.

| Indici degli $A$ | Indici dei $B$ forzati | Riduzione disponibile |
|---|---|---|
| $0$ | $0,2,3$ | Due diagonali in $v_0$ |
| $0,1$ | $3$ | Identificare i vicini di $v_3$ |
| $0,2$ | $0,2,3,4$ | Due diagonali in $v_0$ |
| $0,1,2$ | $3,4$ | Identificare i vicini di $v_3$ |
| $0,1,3$ | $0,1,3$ | Due diagonali in $v_3$ |
| $0,1,2,3$ | $0,3$ | Identificare i vicini di $v_3$ |
| Tutti | — | Stella |

Si colora il secondo pezzo così modificato, che ha
strettamente meno vertici dell’originale anche quando
si aggiunge una stella. Lo schema sul bordo compare
fra le colorazioni conservate del primo pezzo. Si
togliano le aggiunte o si sciolga l’identificazione,
si allineino i nomi dei colori e si incollino i dischi.

Le stesse tre sostituzioni compaiono nel Lemma 13.2
di Inoue et al., con un argomento diverso che usa
al più sei scambi. Qui la tabella e le quattro
implicazioni danno una verifica diretta. La
ricostruzione è stata verificata su triangolazioni
di 17, 77 e 177 vertici. Un ulteriore esempio
verifica la sostituzione con due diagonali.
[Inoue et al., §13](https://arxiv.org/html/2603.24880v3) · [Ricostruzioni](../../ct/debug/general-step/verified-five-separator.jsonl) · [Esempio con due diagonali](../../ct/debug/general-step/verified-five-separator-fan.jsonl)

## 4. Il passo generale con un insieme inevitabile

La triangolazione rimasta è internamente 6-connessa.
L’inevitabilità di $U_{2822}$ è un enunciato sulla
sola geometria, ottenuto con le regole di scarica
di Steinberger. La somma delle cariche finali è 12.
Un centro con carica positiva fornisce un’occorrenza
del catalogo attraverso i Lemmi 4.1–4.3. Si può
scegliere la prima occorrenza in un ordine fissato.

Si cancellano i vertici interni di quell’occorrenza.
Si colora per induzione il grafo piano con meno
vertici che rimane. È qui che si possono applicare
le cancellazioni, le identificazioni e le nuove
partenze sul nucleo corrente.

Se il contorno effettivo ripete vertici, si legge
la sua colorazione sul ciclo astratto della
completazione libera, una volta per ogni
occorrenza sul bordo. Le occorrenze dello stesso
vertice hanno sempre lo stesso colore e
appartengono alla stessa componente di Kempe
quando si usa una coppia che lo contiene.
La geometria di questa lettura è quella del
§3 di Steinberger. Equivalentemente, si può
tracciare nel buco un piccolo contorno semplice
che segue i settori del cammino facciale e
collegare ogni occorrenza al suo vertice.
I collegamenti corrispondenti alle componenti
restano non incrociati, come nel caso di un
contorno semplice.

Il caso con contorno ripetuto si verifica già su una
triangolazione internamente 6-connessa di 34 vertici.
La configurazione 31 ha un contorno di dodici posizioni
in cui il vertice 1 compare due volte. Il certificato
indipendente copre tutti i 22.144 schemi del ciclo
astratto. La colorazione trovata all’esterno parte
da rango quattro e uno scambio di Kempe consente
il reinserimento verificato di tutti i vertici.
In questo esempio la scansione con il contorno
avvolto trova 70 occorrenze, contro le 63 con
contorno semplice.
[Esempio con contorno ripetuto](../../ct/debug/general-step/verified-wrapped-example.jsonl)

La D-riducibilità dice che un insieme consistente
di schemi non può essere interamente esterno
agli schemi che si estendono nel blocco. Si
applica all’orbita della colorazione già ottenuta
rispetto agli scambi di Kempe del grafo esterno.
È dunque possibile scegliere gli scambi dal
certificato del blocco fino a uno schema estendibile
e ricollocare tutti i vertici cancellati.

Ogni chiamata diminuisce il numero di vertici.
I passaggi insieme dimostrano la ricostruzione
generale, usando i lemmi locali del catalogo.
Per una mappa cubica senza ponti, si possono
sopprimere prima gli F2. Gli archi paralleli
del duale rimanente impongono la stessa
disuguaglianza e si possono rappresentare
con un solo arco. La colorazione delle facce
si trasforma in una colorazione di Tait
assegnando a ogni arco la differenza dei
colori delle sue due facce in $\mathbb Z_2^2$.
[Scarica e certificati di Steinberger](https://arxiv.org/abs/0905.0043)

## 5. Tentativo di sostituire il catalogo con poche regole

Si è controllata una famiglia con centro di grado
$d$ e $k$ pentagoni consecutivi intorno al centro.
I certificati di Kempe trovano come primo valore
sufficiente $k=4$ per $d=6,7$ e $k=d-3$ per
$8\le d\le11$. In questi ultimi gradi, lasciare
quattro vicini del centro fuori dal blocco
lascia stati di contorno non certificati. La
tabella riguarda soltanto la famiglia provata.

| Grado del centro | Minimo tratto consecutivo certificato |
|---:|---:|
| 6 | 4 |
| 7 | 4 |
| 8 | 5 |
| 9 | 6 |
| 10 | 7 |
| 11 | 8 |

[Verifica della famiglia](../../ct/debug/general-step/fan-certificates.jsonl)

### Limite della scarica basata sul solo pentagono mittente

Si consideri il caso con soli gradi cinque e sette.
Ogni pentagono manda la sua unità di carica ai vicini
di grado sette. Si consente alla quota di dipendere
dall’ordine dei gradi attorno al pentagono, con il
ricevente come primo vicino. Sia $w_s$ la quota per
la parola di quattro bit $s$ che descrive gli
altri vicini, con 1 per il grado cinque e 0 per il
grado sette. Si identificano le parole riflesse.

Si escludono le occorrenze rilevabili dal vicinato
di raggio due del diamante, del blocco con quattro
pentagoni consecutivi attorno a un eptagono e
della configurazione 271. Fra i vicinati che
superano questi controlli restano tre righe di
carica ricevuta

$$
\begin{aligned}
L_1 &= w_{0001}+3w_{0011}+w_{1011},\\
L_2 &= w_{0010}+2w_{0101}+w_{1001},\\
L_3 &= 3w_{0110}.
\end{aligned}
$$

La conservazione sui pentagoni con uno, due
consecutivi, due separati e tre vicini di grado
cinque dà rispettivamente

$$
2(w_{0001}+w_{0010})=1,\qquad
2w_{0011}+w_{0110}=1,\qquad
2w_{0101}+w_{1001}=1,\qquad
2w_{1011}=1.
$$

Ne segue $2L_1+2L_2+L_3=7$. Almeno una riga
riceve dunque almeno $7/5$, oltre la capacità
unitaria di un eptagono. I tre vicinati e i loro
profili sono registrati nel risultato. Questo
esclude di chiudere la scarica con queste sole
informazioni e quote uscenti dal pentagono.
Si possono rafforzare i test del vicinato
oppure redistribuire fra eptagoni.
[Vicinati e vincoli della scarica](../../ct/debug/general-step/verified-discharge57.jsonl)

La questione per una prova più corta è dimostrare
l’inevitabilità di una famiglia di questo tipo
o trovare una regola che tratti i casi senza
tali tratti. Anche con i soli gradi cinque e
sette, la triangolazione di 252 vertici già
costruita esclude una famiglia con soltanto
diamanti, ruote e i tratti consecutivi della
tabella. Vi si trova invece un blocco che
coinvolge due eptagoni. [Caso di 252 vertici](dynamic_core_reduction-v1.md#una-triangolazione-senza-la-configurazione-41)

## 6. Una garanzia senza limite al grado massimo

Sia $T$ internamente 6-connessa. Sia $H$ l’insieme
dei vertici di grado almeno sette. Si indichi con
$e_{56},e_{55},e_{5H},e_{6H},e_{HH}$ il numero degli
archi fra i corrispondenti insiemi di vertici.
Sia $t_{556}$ il numero dei triangoli di tipo $556$.

C’è una mossa riducibile in ciascuno di due casi
locali. Nel primo, un vertice di grado sei ha un
vicino di grado cinque e tutti i suoi vicini
hanno grado al più sei. Si usa la ruota già
certificata. Nel secondo, il vertice di grado
sei ha tre vicini di grado cinque alterni,
due di grado sei e uno di grado almeno sette.
Si tolgono il centro e i cinque vicini bassi,
lasciando fuori il vicino alto. Il blocco ha
un contorno di nove vertici. I suoi 820
schemi di colore sono tutti certificati.
[Certificato della ruota](degree_six_reduction-v1.md#3-le-due-ruote-da-reinserire) · [Certificato del blocco con un vicino alto](../../ct/debug/general-step/mixed-low-fan-ranks.jsonl)

Se entrambi questi casi mancano, si ha

$$
60+e_{5H}+4e_{HH}
\;\le\;
\sum_{v\in H}(30-3d(v))+2e_{55}+t_{556}.
$$

Per dimostrarlo, per ogni vertice $x$ di grado sei
siano $p$ il numero dei suoi vicini di grado
cinque, $h$ quello dei vicini in $H$ e $q$ quello
delle coppie consecutive di pentagoni attorno a $x$.
Si ha $p\le 2h+q$. Infatti, se $p>0$, l’assenza
della prima ruota dà $h\ge1$. Per $h\ge2$ basta
$p\le6-h$. Per $h=1$ rimangono da esaminare
$p=3,4,5$. Con tre pentagoni, o c’è una coppia
consecutiva o vale il secondo caso locale.
Con quattro o cinque pentagoni ci sono almeno
$2p-6$ coppie consecutive, che bastano.

Sommando $p\le2h+q$ si ottiene
$e_{56}\le2e_{6H}+t_{556}$. Inoltre

$$
e_{56}+e_{5H}=5n_5-2e_{55},
\qquad
e_{6H}=\sum_{v\in H}d(v)-e_{5H}-2e_{HH},
\qquad
n_5=12+\sum_{v\in H}(d(v)-6).
$$

Le sostituzioni danno l’ineguaglianza. In
particolare, **se i pentagoni sono indipendenti e
tutti i gradi maggiori di sei sono almeno dieci,
una delle due mosse è inevitabile**, qualunque
sia la dimensione o il grado massimo. Infatti
il membro sinistro è almeno 60 e quello destro
è al più zero.

Per una verifica su una famiglia di esempi si
uniscono due cicli di lunghezza dieci con un
anello triangolato e si chiude ciascun ciclo
con un vertice di grado dieci. Le suddivisioni
uniformi di frequenza due, tre e cinque danno
triangolazioni con 82, 182 e 502 vertici e
pentagoni indipendenti. È stata trovata e
verificata una ricostruzione completa in
ciascuna delle tre.
[Verifiche sulla famiglia di grado massimo dieci](../../ct/debug/general-step/verified-high-degree-isolated-pentagons.jsonl)
