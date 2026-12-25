# Riduzione di un eptagono con quattro pentagoni consecutivi

Sia $G$ una mappa cubica sferica connessa, senza cappi né
ponti, con facce di taglia almeno cinque e senza tagli
ciclici di meno di cinque archi. Se un eptagono ha quattro
pentagoni consecutivi intorno al suo contorno, si può
sostituire il loro disco con due raccordi e un albero
cubico di due vertici interni. Il ridotto perde quattordici
vertici. Ogni sua colorazione di Tait si estende al disco,
con al più un giro di scambi su due cammini della stessa
coppia. Il disco compare nel testimone da 180 vertici.
[Contorni del testimone](../../ct/experiments/data/primal_catalogue_obstruction_1801.json)

## 1. Il disco e le porte

Per una faccia centrale, i settori sono i vicini nell'ordine
dei suoi lati. I settori consecutivi si incontrano sul
raggio comune. Due settori non consecutivi sono disgiunti,
perché un loro contatto formerebbe una curva di tre
attraversamenti presso due lati disgiunti del centro.
Conserviamo il centro e i quattro settori consecutivi.
Il disco ha bordo $0,1,\ldots,12$ in ordine ciclico e
vertici interni $13,14,15$. I sette archi fuori dal bordo
sono, in quest'ordine,

$$
2\!-!13,\quad5\!-!14,\quad8\!-!14,\quad10\!-!15,\quad
12\!-!13,\quad13\!-!15,\quad14\!-!15.
$$

L'eptagono è $(2,13,15,14,5,4,3)$. I quattro settori
pentagonali, nell'ordine, sono
$(2,1,0,12,13)$, $(13,12,11,10,15)$,
$(15,10,9,8,14)$ e $(14,8,7,6,5)$.
Le otto porte si numerano $0,\ldots,7$ nelle
posizioni $0,1,3,4,6,7,9,11$ del bordo.

Non ci sono archi aggiuntivi fra le porte. Per le
porte sui quattro settori conservati vale la prova
delle corde della corona. Le due porte sul bordo
centrale hanno un raggio ciascuna che va fra due
settori omessi, fuori dal disco. Le due porte ai
raggi estremi sono ciascuna su un settore omesso.
Una loro corda darebbe un lato comune al primo
e all'ultimo dei tre settori omessi, che sono
non consecutivi. Una corda verso una porta su un
settore conservato darebbe un contatto ulteriore
tra il settore omesso e quello conservato.
[Geometria primale delle corone](primal_fullerene_coverage-v1.md#1-scelta-e-geometria-della-corona)

## 2. La chiusura

Appaiamo le porte $01$ e $45$ con due archi. Sulle
altre quattro, in ordine $2,3,6,7$, mettiamo due
vertici uniti fra loro. Uno raccoglie $27$ e l'altro
raccoglie $36$. Il cap sta nel disco senza incroci.

L'esterno è connesso. Se fosse disconnesso, le
sue componenti partizionerebbero le otto porte
in blocchi non incrociati. In una tale partizione
con almeno due blocchi ci sono almeno due blocchi
che sono intervalli ciclici. Infatti, da un blocco
che non è un intervallo si può scendere in
ciascuno dei suoi due intervalli liberi non vuoti,
fino a un blocco interamente contiguo. Almeno
uno dei blocchi contigui ha al più quattro porte.
Il suo pezzo è aciclico, altrimenti il suo taglio
di al più quattro archi sarebbe ciclico. Per
cubicità un albero su $v$ vertici ha $v+2$
gambe. Restano un vertice con tre porte o due
vertici con quattro. Un singolo vertice con
tre porte è incidente a due porte consecutive.
Con due vertici, ciascuno porta una delle due
coppie non incrociate di quattro porte
consecutive, e almeno una coppia è consecutiva.
Poiché due porte consecutive del disco distano
al più due lati, si avrebbe un ciclo di
lunghezza al più quattro.

Un ponte dell'esterno con al più tre porte
su una sponda separerebbe un albero di al
più due vertici, contando il ponte come
ulteriore arco di taglio in $G$. La foglia
dalla parte opposta al ponte, oppure l'unico
vertice, avrebbe due porte consecutive sul
bordo. Per la consecutività si usa che la
foglia ha un solo arco nell'esterno e il
resto è connesso. Ne seguirebbe ancora un
ciclo troppo corto. Un eventuale ponte
divide quindi le porte come $4+4$, su due
intervalli. Un tale ponte viene sempre
aggirato dal cap. Le uniche unioni di
componenti del cap con quattro porte sono
$\{2,3,6,7\}$ e $\{0,1,4,5\}$, e nessuna
delle due è un intervallo ciclico.

I raccordi $01$ e $45$ hanno estremi
esterni distinti, perché le rispettive
porte sono adiacenti sul bordo. Tutti gli
archi aggiunti stanno su cicli grazie
alla connessione dell'esterno. Il ridotto
è sferico, cubico, connesso, senza cappi
né ponti e ha $16-2=14$ vertici in meno.

## 3. Certificato del reinserimento

Se $w$ sono i colori sulle porte della chiusura, valgono
$w_0=w_1$, $w_4=w_5$, $w_2\ne w_7$, $w_3\ne w_6$ e
$w_2\oplus w_7=w_3\oplus w_6$. Si normalizzano i nomi
dei colori per ordine di apparizione. Le 18 parole
normalizzate scendono a dodici rappresentanti sotto
la riflessione delle porte $(5,4,3,2,1,0,7,6)$.
Tre di questi richiedono gli scambi sotto riportati
e gli altri nove sono nella tabella delle estensioni.
Per controllare il conto si fissano il colore comune
delle due differenze e l'ordine degli altri due
colori su ciascuna delle coppie $27,36$. Sulle
coppie $01,45$ ci sono tre scelte indipendenti.

Per `11111122` e `11122212` si usano i colori
1 e 2. Ogni cammino è indicato dai suoi estremi.
La prima riga raccoglie i cinque accoppiamenti
che contengono $01$. Gli altri nove sono
elencati uno per uno.

| Accoppiamento | Scambi per `11111122` | Scambi per `11122212` |
|:---|:---:|:---:|
| Contiene $01$ | $01$ | $01$ |
| $03,12,45,67$ | $45$ | $12$ |
| $03,12,47,56$ | $56$ | $12$ |
| $05,12,34,67$ | $05,67$ | $12$ |
| $05,14,23,67$ | $05,14$ | $14$ |
| $07,12,34,56$ | $07$ | $12$ |
| $07,12,36,45$ | $07$ | $12$ |
| $07,14,23,56$ | $07$ | $14$ |
| $07,16,23,45$ | $07$ | $45$ |
| $07,16,25,34$ | $07$ | $34$ |

Per `11221133` si usano i colori 1 e 3 sui
sei terminali $0,1,4,5,6,7$.

| Accoppiamento | Scambi per `11221133` |
|:---|:---:|
| Contiene $01$ | $01$ |
| $05,14,67$ | $67$ |
| $07,14,56$ | $07$ |
| $07,16,45$ | $45$ |

I cammini effettivi dell'esterno sono disgiunti,
quindi compaiono fra questi accoppiamenti non
incrociati. Gli scambi indicati danno, a meno
di riflessione e rinomina, una delle parole
seguenti. Nella stessa tabella ci sono le nove
estensioni dirette. I colori sul bordo si leggono
dal lato $0-1$ e gli altri sette nell'ordine
del §1.

| Porte | Lati del bordo | Altri archi |
|:---:|:---:|:---:|
| `11111212` | `3232323132312` | `1121323` |
| `11112222` | `2323213131313` | `1322231` |
| `11112233` | `3232313121212` | `1233321` |
| `11121112` | `2323123232313` | `1311232` |
| `11123312` | `2323121232313` | `1311232` |
| `11212221` | `2313213131323` | `2322131` |
| `11213321` | `2313212131323` | `2322131` |
| `11221111` | `2313123232323` | `2311132` |
| `11221313` | `2313132123123` | `2232131` |
| `11223311` | `2313121232323` | `2311132` |
| `11231123` | `3231232313212` | `1121323` |
| `12121212` | `3123123132132` | `3323121` |
| `12222122` | `3131313213132` | `2232131` |

Ogni riga si verifica con i tre colori incidenti
a ogni vertice. La chiusura limita le parole
iniziali, poi si usa al più un giro di scambi
prima di applicare una riga.

## 4. Uso nella scelta della riduzione

Si riconosce il disco leggendo in ordine i lati
di ogni eptagono e dei suoi vicini pentagonali.
La prima occorrenza secondo l'ordine dei
semiarchi dà una mossa deterministica.
Il riconoscimento su tutta la mappa è lineare
e la risalita di una singola mossa può visitare
un numero lineare di archi. Il conteggio
complessivo dei cammini di mosse successive
richiede un ammortamento separato.

Nel testimone da 180 vertici, la faccia 57 ha
i settori 24, 4, 2, 77 in questo ordine o al
rovescio. La mappa evita i diamanti e le
corone già usate per i casi con poche facce
grandi. Contiene però questo disco e si
riduce da 180 a 166 vertici. Nella catena di
copie del testimone il disco resta in ciascuna
copia, perché le sue cinque facce distano
almeno due adiacenze facciali dagli eptagoni
usati per le giunzioni.
[Testimone e giunzioni](primal_catalogue_obstruction-v1.md)

Sul testimone singolo ho verificato la traccia
$180\to166\to\Theta$. Dopo questa prima mossa,
bastano la pulizia delle facce piccole e un
blocco di tre pentagoni con un esagono. Nel
ritorno al disco eptagonale la parola delle
porte è `11123312` a meno di rinomina. La
tabella la estende direttamente. La traccia
parte dai tre colori di $\Theta$ e la
colorazione finale è stata controllata a
tutti i vertici.

Il disco sviluppa uno dei sette tipi di
vertice a carica positiva. Ha tre vertici
di tipo $(5,5,7)$ sul contorno dell'eptagono.
La carica di un singolo vertice di questo
tipo non impone da sola quattro settori
pentagonali consecutivi. Per la copertura
generale occorrono altri sviluppi certificati
dei tipi positivi oppure tagli che li
sostituiscano nella scelta.
[I sette tipi a carica positiva](https://four-color-theorem.com/2026/08/03/unavoidable-sets-and-next-steps/)

## 5. Un insieme inevitabile con pochi contatti per eptagono

Supponiamo che le facce siano tutte pentagoni o
eptagoni e che ciascun eptagono tocchi al più due
altri eptagoni. Sotto le ipotesi sui tagli del §1,
compare il diamante oppure il disco di questa nota.
Il numero di facce è arbitrario.

In assenza dei due dischi, ogni eptagono ha
esattamente due lati verso eptagoni. Con zero o
un lato verso eptagoni avrebbe infatti almeno
sei settori pentagonali consecutivi. I due
lati verso eptagoni separano cinque settori
pentagonali in tratti di lunghezza due e tre.
Altre distanze lascerebbero un tratto di
almeno quattro.

Ogni pentagono ha almeno due contatti con
eptagoni, perché tre settori pentagonali
consecutivi darebbero un diamante. Se ha
due contatti con eptagoni, essi sono disgiunti,
per la stessa ragione. Tre contatti consecutivi
con eptagoni sono impossibili. Nell'eptagono
centrale dei tre, i lati verso gli altri due
sarebbero separati soltanto dal settore del
pentagono, mentre i tratti di pentagoni sugli
eptagoni hanno lunghezza due e tre.
Restano perciò solo pentagoni con due
contatti disgiunti o con tre contatti
nell'ordine $H,H,P,H,P$.

Con $r$ eptagoni ci sono $r$ lati comuni
fra loro. A ogni estremo di ciascuno
si trova un pentagono del secondo tipo,
che ha esattamente una coppia consecutiva
di contatti $H$. Questi pentagoni sono
quindi $2r$. Ognuno tocca anche un
eptagono nella posizione $H$ separata.
Su quest'ultimo il pentagono si trova
fra due settori pentagonali. Può essere
soltanto il settore centrale dell'unico
tratto di tre pentagoni. Ogni eptagono
accoglie al più un pentagono in tale
posizione, quindi il totale è al più $r$.
La contraddizione dà la mossa certificata.
Se mancano gli eptagoni, un pentagono
fornisce direttamente il diamante.

Il controllo e la scelta sono lineari
nella taglia del nucleo. Le sostituzioni
possono cambiare lunghezza e vicini delle
facce rimaste. L'inevitabilità qui
dimostrata riguarda ogni passo in cui
vale l'ipotesi sui contatti.
