# Ricostruzione lungo le onde pari dalla faccia ammissibile più grande

La [riduzione a Theta con sole onde pari](wave_to_theta_only_even_waves-v1.md)
garantisce una traccia di fusioni singole. Studiamo l’inverso **sulla traccia
scelta da quella regola**, con precedenza alla faccia ammissibile più grande
all’avvio e ripartenza globale quando la continuazione pari si esaurisce.

La regola può imporre già al primo passo una fusione per cui nessuna
colorazione ridotta ammette l’inverso a una sola coppia. Un esempio di 30
vertici si ricostruisce con una correzione a tre cammini. Più in generale,
fissati un numero di raccordi e un raggio nel duale, c’è un input in cui
la fusione di avvio è obbligata e ogni suo inverso supera entrambi i
limiti. Le costruzioni danno anche una riparazione deterministica per
composizione su questi input.

## 1. Un criterio duale per escludere il mezzo scambio

Sia $e$ lo spigolo cancellato dalla fusione singola e $xy=e^*$ il suo duale
prima della fusione. Espandiamo la colorazione ridotta sui cammini soppressi
e assegniamo temporaneamente $0$ a $e$. I valori primali in
$\mathbb F_2^2$ hanno somma zero a ogni vertice e si integrano in colori
delle facce. Nel duale otteniamo $\eta$ con $\eta(x)=\eta(y)$ e con colori
distinti ai capi di tutti gli altri spigoli.

Un inverso a una sola coppia aggiunge il colore reinserito $d\ne0$ su un
ciclo primale contenente $e$. In termini duali, equivale a traslare di $d$
i colori di un insieme di vertici. Nella colorazione finale $\gamma$, ogni
spigolo fra i due colori $\gamma(x),\gamma(y)$ ha differenza $d$. Se
attraversa il bordo dell’insieme traslato, aveva differenza zero in $\eta$.
Il solo spigolo di quel sottografo che attraversa il bordo è dunque $xy$,
che è un ponte nel sottografo dei suoi due colori. Il reciproco vale
scambiando i due colori da una parte di quel ponte. La componente del
supporto della differenza che contiene $e$ è allora un ciclo a valore
costante. [Criterio duale nella v2](reconstruction_from_theta-v2.md#2-come-riconoscere-una-mossa-compatibile-nel-verso-diretto)

Prendiamo come base la triangolazione $T$ costruita nel §7 della v1.
Partendo dall’icosaedro con poli $N,S$ e anelli $A_i,B_i$, si cambia la
diagonale $NA_0$ in $xy=A_1A_4$. In ogni colorazione propria di $T$, $xy$
appartiene a un ciclo del sottografo dei colori dei suoi estremi. Questo
esclude il mezzo scambio per ogni colorazione ridotta. Se suddividiamo
facce triangolari di $T$ inserendovi vertici, ogni colorazione propria
della triangolazione ampliata si restringe a una di $T$. Il ciclo
bicolore che contiene $xy$ sopravvive. L’ostruzione è quindi stabile per
questi inserimenti. [Dimostrazione per l’icosaedro con la diagonale cambiata](reconstruction_from_theta-v1.md#7-una-fusione-fra-esagoni-senza-alcun-mezzo-scambio)

## 2. Un avvio obbligato su 30 vertici

Inserire un vertice in un triangolo significa collegarlo ai tre vertici
del triangolo, conservando i tre lati. Eseguiamo, nell’ordine, questi
inserimenti in $T$.

| Triangolo | Nuovo vertice |
| --- | --- |
| $(x,N,A_2)$ | $P$ |
| $(x,N,P)$ | $Q$ |
| $(N,A_2,P)$ | $R$ |
| $(A_0,B_0,B_4)$ | $U$ |
| $(B_0,B_4,U)$ | $V$ |

La triangolazione semplice ottenuta ha 17 vertici. Il suo duale è un
cubico piano senza ponti, senza digoni e con 30 vertici. Il grado di $x$
sale da sei a otto e nessun altro vertice supera il grado sette. I vicini
di $x$ sono i seguenti.

| Vicino di $x$ | $A_0$ | $A_2$ | $y$ | $B_0$ | $B_1$ | $N$ | $P$ | $Q$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Grado | 5 | 7 | 6 | 7 | 5 | 7 | 5 | 3 |

La faccia primale corrispondente a $x$ è la massima unica e $y$ è la sua
unica vicina pari. La semplicità del duale rende la fusione ammissibile.
La regola impone dunque di cancellare $e$, indipendentemente dagli
spareggi. Per il §1, anche scegliendo liberamente una colorazione del
grafo ridotto, il reinserimento di $e$ richiede una correzione più ampia
del mezzo scambio. Gli scambi interi sul grafo ridotto non possono
prepararne uno, perché il criterio fallisce per tutte le colorazioni.

## 3. Due raccordi bastano per questo avvio

Consideriamo la differenza $\delta$ fra la colorazione primale espansa e
quella finale. È ancora un campo di somma zero a ogni vertice. Sul
supporto di $\delta$, un vertice di grado due ha lo stesso valore sui due
spigoli. In un vertice di grado tre, detto *raccordo*, i tre valori sono
distinti. Nel duale corrisponde a un triangolo su cui il cambiamento dei
colori dei vertici assume tre valori distinti.

Con due raccordi nel supporto, la componente che contiene $e$ è formata
da tre cammini internamente disgiunti tra i raccordi, ciascuno con un
valore costante diverso. Infatti, senza raccordi in quella componente
si avrebbe un inverso a una coppia. Sopprimendo i vertici di grado due,
restano due vertici di grado tre. Un cappio in un raccordo avrebbe lo
stesso valore sulle sue due incidenze e violerebbe la condizione di somma
zero. Restano quindi tre rami fra i due raccordi. Le altre componenti si
possono scartare. [Correzione a tre cammini nella v2](reconstruction_from_theta-v2.md#4-reinserire-con-tre-cammini)

La tabella dà un certificato per ciascuna colorazione ridotta dell’esempio
di 30 vertici, a meno di permutazione. Normalizziamo $x=y=0$, $N=1$ e
$A_2=2$. La base forza $A_3=3$ e lascia le sei righe elencate. In entrambe
le colorazioni, i cinque vertici aggiunti si colorano nell’ordine del §2
con il quarto colore rispetto al triangolo che li contiene. La colonna
delle modifiche elenca solo le assegnazioni da cambiare nella base. I
raccordi si leggono dopo aver colorato di nuovo anche i cinque vertici.

| $S$ | $A_0$ | $(B_0,B_1,B_2,B_3,B_4)$ prima | Nuove assegnazioni nella base | Triangoli dei due raccordi |
| ---: | ---: | --- | --- | --- |
| 0 | 1 | $(2,3,1,2,3)$ | $x=3, A_2=0, A_3=1, B_1=1, B_2=3, N=2$ | $(x,B_0,B_1), (N,A_3,y)$ |
| 0 | 2 | $(1,3,1,2,3)$ | $x=3, A_2=1, B_0=0, B_1=2, B_2=0, N=2, S=1$ | $(A_0,x,B_0), (A_2,A_3,B_2)$ |
| 0 | 3 | $(2,3,1,2,1)$ | $A_3=1, y=2, B_2=0, B_3=3, B_4=0, N=3, S=1$ | $(A_2,A_3,B_2), (y,A_0,B_4)$ |
| 1 | 1 | $(2,3,0,2,3)$ | $A_0=3, y=2, B_0=1, B_3=1, B_4=0, S=2$ | $(A_0,x,B_0), (A_3,y,B_3)$ |
| 2 | 2 | $(1,3,0,1,3)$ | $A_3=0, y=3, B_0=3, B_1=1, B_2=3, B_3=2, B_4=1, S=0$ | $(A_2,B_1,B_2), (y,A_0,B_4)$ |
| 3 | 3 | $(2,1,0,2,1)$ | $A_0=1, A_3=0, y=2, B_2=3, B_3=1, B_4=3, S=0$ | $(N,A_3,y), (S,B_4,B_0)$ |

Ogni riga produce una colorazione propria e ha esattamente due triangoli
con tre cambiamenti distinti. La normalizzazione preserva il conteggio.
Ogni permutazione dei quattro colori di $\mathbb F_2^2$ è affine, perché
tolta la traslazione dell’origine una permutazione dei tre valori non
nulli è lineare.
Quindi il minimo è esattamente due raccordi in tutte le fasi ridotte di
questo esempio.

Si può trovare la correzione senza la tabella. Per ogni valore non nullo
$s$, gli spigoli sui quali è lecito aggiungere $s$ sono quelli dei due
colori diversi da $s$ nell’espansione. Formano cicli, salvo i vertici
isolati. Si enumerano i due raccordi e il valore da aggiungere a $e$. Per
i due rami che evitano $e$ ci sono al massimo due tratti fra i raccordi
sui rispettivi cicli. Per il ramo che attraversa $e$ si provano i due
versi di $e$ e i tratti di ciclo ai suoi due lati, includendo il tratto
vuoto se un raccordo coincide con un estremo di $e$. Si accetta il primo
terzetto di cammini semplici con interni disgiunti e senza spigoli in
comune. È un test deterministico polinomiale per questa forma di inverso.

## 4. La faccia massima può imporre un numero arbitrario di raccordi

Per $k\ge3$ dispari riprendiamo la famiglia a strisce della v2. Si prendono
$k$ copie del disco duale $T-xy$ con i soli $x,y$ in comune. Il bordo di
ogni copia è il quadrilatero $(x,N_i,y,A_{0,i})$. Fra le copie consecutive
si triangola il quadrilatero $(x,A_{0,i},y,N_{i+1})$ con la diagonale
$A_{0,i}N_{i+1}$. Nell’ultimo quadrilatero si aggiunge $xy$. I gradi di
$x,y$ sono entrambi $5k+1$, pari. I vertici $N_1$ e $A_{0,k}$ sono i soli
altri vertici di grado pari, entrambi di grado quattro.
[Costruzione a strisce e limite ai raccordi](reconstruction_from_theta-v2.md#una-famiglia-che-esclude-un-limite-fisso-al-numero-di-difetti)

Nel triangolo $(N_1,A_{2,1},A_{3,1})$ inseriamo un vertice $z$ e nel
triangolo $(A_{2,1},A_{3,1},z)$ ne inseriamo un altro. Il grado di $N_1$
sale di uno, quelli di $A_{2,1},A_{3,1}$ salgono di due. Ripetiamo
l’operazione nei triangoli analoghi a partire da $(A_{0,k},B_{0,k},B_{4,k})$.
Ora tutti i vicini di $x,y$ sono dispari, eccetto $x,y$ l’uno per l’altro.
I nuovi vertici sono fuori dalle loro corone e ogni altro grado è al
massimo sette. Nel primale, di $20k+8$ vertici, l’avvio dalla massima
ammissibile impone quindi ancora $e$.

In ciascuna copia, confrontiamo la colorazione ereditata con una qualunque
colorazione finale. Chiudendo idealmente la copia con $xy$, si ottiene il
problema del §1. Deve comparire almeno un raccordo in uno dei triangoli
interni della copia. Infatti, se i soli raccordi fossero i due triangoli
incidenti a $xy$, il supporto sarebbe un sistema di tre cammini e $e$
sarebbe un intero ramo. Uno degli altri rami sarebbe un tratto di un ciclo
alternato espanso che contiene entrambi i marcatori, consentendo il mezzo
scambio. Anche zero raccordi consentirebbero il mezzo scambio. Nessun
triangolo interno appartiene a più di una copia, anche dopo gli
inserimenti.
Se si suddivide un triangolo che contiene un raccordo, i tre cambiamenti
sui suoi vertici sono distinti e quello sul nuovo vertice è il quarto
valore, quindi ciascuno dei tre triangoli figli contiene un raccordo.
Occorrono pertanto almeno $k$ raccordi, per qualsiasi colorazione ridotta.

**Una riparazione della famiglia.** Si usa nella prima copia la seguente
colorazione della base completa $T$.

$$
N=1,\quad S=2,\quad A=(1,0,2,3,2),\quad B=(3,1,0,1,0).
$$

Nelle altre copie si alterna questo schema con la sua permutazione
$1\leftrightarrow3$. I valori di $x=0,y=2$ restano uguali fra le copie,
mentre $A_{0,i}$ e $N_{i+1}$ ricevono colori distinti. Si estendono poi
gli inserimenti triangolari dando a ogni nuovo vertice il quarto colore.
Questo produce una correzione simultanea esplicita per l’arco imposto,
qualunque sia la colorazione ereditata. Per $k=3,5,7$ ho ricostruito la
traccia intera a partire da Theta, usando questo schema per l’ultimo
reinserimento e gli inversi precedenti negli altri passi.

## 5. Anche il raggio della riparazione può crescere

Per **raggio $r$** intendiamo la distanza nel duale dalle due facce da
separare, $x,y$. Una riparazione di raggio $r$ lascia i colori ereditati
sulle facce a distanza maggiore di $r$. Per ogni $k\ge3$ dispari e ogni
$r$ si può ampliare la famiglia del §4 in modo che la stessa fusione sia
obbligata e che nessuna colorazione ridotta ammetta una riparazione di
raggio $r$.

In un triangolo di vertici $a,b,c$ si può inserire una catena di triangoli.
Ogni volta si inserisce un vertice nel triangolo corrente e si prosegue
nel triangolo con gli ultimi tre vertici della catena. In una colorazione
propria il colore inserito è il quarto, quindi i colori dell’ultimo
triangolo determinano a ritroso quelli di $a,b,c$. Con $3r+6$ inserimenti
l’ultimo triangolo sta a distanza maggiore di $r$ da $x,y$, se il
triangolo iniziale li evita. Infatti si può assegnare indice $0$ ai
vertici esterni al triangolo, poi $0,1,2$ ad $a,b,c$ e gli indici
successivi alla catena. Ogni spigolo cambia l’indice di al più tre.

Le tre aggiunte ai gradi di $a,b,c$ sono rispettivamente $1,2,3$. Se $t$
è il primo vertice della catena, compensiamo le parità inserendo un
vertice in $(a,b,t)$ e uno nel triangolo figlio opposto ad $a$. Facciamo
lo stesso in $(c,a,t)$, scegliendo il successivo triangolo opposto a $c$.
I tre gradi iniziali salgono così di quattro ciascuno. I nuovi vertici
hanno grado al massimo dieci. Attribuendo ai quattro vertici laterali
lo stesso indice $3$ di $t$, resta valido il limite sulle distanze.

In una copia interna della famiglia applichiamo questa costruzione ai
quattro triangoli $(N,A_2,A_3)$, $(A_0,B_4,B_0)$, $(S,B_1,B_2)$ e
$(S,B_2,B_3)$. In quella copia tutti i gradi diversi da quelli di $x,y$
erano cinque e ogni vertice appartiene al massimo a due dei triangoli
scelti, quindi raggiunge al più il grado tredici. Le parità dei vicini
di $x,y$ e i gradi di $x,y$ sono preservati. La scelta iniziale resta $xy$.

I quattro triangoli iniziali coprono tutti i vertici della copia diversi
da $x,y$. Congelando i quattro triangoli terminali, lontani più di $r$,
si congelano dunque tutti quei colori nella copia originale. In ogni
fase ereditata ciascuno di $x,y$ vede, fra i suoi vicini originari, tutti
e tre gli altri colori. Se ne mancasse uno, basterebbe cambiare il solo
estremo cui manca per rendere $xy$ proprio. Nel sottografo dei due colori
il solo spigolo incidente all’estremo appena cambiato sarebbe $xy$.
Sarebbe quindi un ponte, contro il §1. Nessuno
dei due estremi può quindi cambiare colore lasciando fissi i vicini
originari. Questo impedisce la riparazione entro il raggio fissato.

Le modifiche lontane possono essere semplici da calcolare. Se un
triangolo separatore delimita un disco che evita lo spigolo da
ripristinare, la colorazione ereditata è già propria in quel disco. Dopo
aver riparato l’altro lato, si prende l’unica permutazione dei quattro
colori che manda i tre colori ereditati del triangolo nei rispettivi
nuovi colori. Si applica la permutazione a tutto il disco. Per le catene
qui costruite è equivalente a propagare il quarto colore dall’esterno
verso il nuovo triangolo terminale. Si può così riparare questa famiglia
con lo schema del §4 e propagare i colori lontano senza allargare la
regione da risolvere. [Raccordi lungo tagli di tre spigoli](reconstruction_from_theta-v3.md#1-condizioni-di-raccordo)

## 6. Prova sulla traccia deterministica

Ho usato `plantri -d -g` sugli ordini duali da 4 a 12, da cui si
ottengono i grafi cubici a duale semplice da 4 a 20 vertici. Ho
ricostruito la rotazione dalle liste `graph6` con NetworkX e fissato il
minimo ID dello spigolo per gli spareggi e le continuazioni. In ricostruzione
ho usato, in sequenza, l’inverso dei digoni o la regola già disponibile
per le fusioni singole, poi il test a due raccordi. Per le fusioni ancora
bloccate ho provato i raggi crescenti nel duale, a partire da zero,
lasciando fissi i colori all’esterno e cercando un’estensione in ordine
deterministico. Dopo ogni inverso ho verificato i tre colori a ogni
vertice e la riproduzione dello stato registrato nella traccia.

| Procedura usata | Grafi ricostruiti su 9.150 |
| --- | ---: |
| Regole già disponibili per le fusioni singole e i digoni | 3.665 |
| Con la correzione a due raccordi | 8.811 |
| Con la riparazione nel duale a raggio crescente | 9.150 |

Negli ultimi 339 grafi è servita una sola riparazione aggiuntiva per
traccia, sempre di raggio uno. Nella famiglia del §4, per $k=3,5,7$, il
reinserimento imposto ha richiesto raggio due con la stessa procedura.
La costruzione del §5 esclude che uno qualunque di questi raggi sia una
garanzia generale. Per una dimostrazione autonoma con le onde resta da
garantire una regola di riparazione o di decomposizione che trovi sempre
la prossima colorazione lungo la traccia.
[Passo di induzione attraverso tagli ciclici corti](reconstruction_from_even_waves-v3.md)
