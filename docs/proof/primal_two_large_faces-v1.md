# Copertura nel primale con due facce grandi

Ogni mappa cubica semplice, connessa e sferica con facce di taglia almeno cinque,
al più due facce di taglia superiore a sei e nessun taglio ciclico di
taglia inferiore a cinque ammette una Tait-colorazione costruita nel
primale. Una corona certificata permette di iniziare le rimozioni.
Le mosse successive tolgono al più tre vertici e la risalita parte dal
semigrafo vuoto. Le due facce grandi possono anche avere un lato in
comune. I casi con zero o una faccia grande sono già trattati nella
[prova per i fullereni e la sua estensione](primal_fullerene_coverage-v1.md).

## 1. Connessione fuori dalle due facce

Siano $H,K$ le due facce grandi, di taglia $h,k\ge7$. Una sponda
aciclica con $v$ vertici e $c$ componenti ha $v+2c$ archi di taglio.
Quindi un taglio di tre archi con una sponda aciclica isola un vertice
e un taglio di quattro archi ne isola due, uniti da un arco. La mappa
è 3-connessa, ha girth almeno cinque e i suoi contorni facciali sono
cicli semplici senza corde. Due facce distinte possono incontrarsi
solo lungo un singolo lato, con i suoi estremi. Valgono gli argomenti
del [§1 sulle corone](primal_fullerene_coverage-v1.md#1-scelta-e-geometria-della-corona).

**Facce con contorni disgiunti.** Se due facce distinte $A,B$ sono
adiacenti sia a $H$ sia a $K$, prendiamo la curva che passa negli interni
di $H,A,K,B$, attraversando i quattro lati comuni indicati. La sponda
aciclica contiene un vertice di $H$ e uno di $K$, perché due lati di
ciascun contorno attraversano il taglio. Questi sono i due vertici della
sponda e sono adiacenti. Inoltre i lati di $H$ verso $A,B$ sono entrambi
incidenti al vertice isolato su $H$. Pertanto due vicini comuni forzano
un arco diretto fra i contorni e occupano due lati consecutivi su
ciascuno. Tre vicini comuni darebbero due lati non consecutivi su $H$,
quindi i vicini comuni sono al più due. Questa osservazione vale anche
se una delle due facce ha taglia cinque o sei.

- Se la distanza è almeno due, c'è al più un vicino comune. A distanza
  esattamente due, sia $x,w,y$ un cammino minimo da $H$ a $K$. La faccia
  alla svolta in $w$ contiene $xw$ e $wy$. Per cubicità essa condivide
  un lato con $H$ in $x$ e uno con $K$ in $y$, quindi il vicino comune
  esiste.
- Se la distanza è uno, le due facce incidenti a un arco diretto $xy$
  sono vicini comuni, e sono quindi gli unici. Ogni altro arco diretto
  avrebbe le stesse facce ai suoi lati. Il suo estremo su $H$ dovrebbe
  coincidere con $x$, il solo vertice incidente a entrambi i lati di $H$
  verso quelle facce. Poiché $x$ ha un solo arco fuori dal contorno,
  l'arco $xy$ è unico.

**Facce con un lato in comune.** Sia $xy$ il lato fra $H,K$. Un vicino
comune $A$ dà la curva attraverso $H,K,A$ che taglia tre archi. Il
vertice isolato è incidente a $xy$, dunque è $x$ oppure $y$. I soli
vicini comuni sono quindi le terze facce in $x,y$. Sono distinti perché
una stessa faccia condividerebbe due lati di $H$. Su $H$ i lati verso
queste due facce sono il lato che precede $xy$ e quello che lo segue.
I loro estremi sono tutti distinti, poiché $H$ è un ciclo semplice di
lunghezza almeno sette. Un arco da $V(H)\setminus V(K)$ a
$V(K)\setminus V(H)$ avrebbe come facce incidenti proprio quei due
vicini comuni. Il suo estremo su $H$ dovrebbe incidere a entrambi i
lati disgiunti, impossibile.

**Il grafo rimanente è connesso.** Per prima cosa $G-V(H)$ è connesso.
Ogni sua componente contiene l'estremo esterno di un raggio di $H$,
cioè il terzo arco di un vertice del contorno. Per ogni lato di $H$,
il resto della faccia vicina collega gli estremi dei due raggi
consecutivi con un cammino fuori da $H$. Questi cammini collegano tutti
gli estremi fra loro.

In $G-V(H)$ togliamo ora i vertici ancora presenti di $K$. Per ogni lato
di $K$ la cui faccia opposta è disgiunta da $H$, lo stesso cammino
collega gli estremi dei due raggi fuori da entrambe le facce. I lati
che forniscono questi cammini si leggono lungo $K$.

- A distanza almeno due si omette al più un lato, quello verso il
  vicino comune. Restano collegati gli estremi di tutti i raggi di $K$.
- A distanza uno si omettono i due lati consecutivi verso i vicini
  comuni, che incidono entrambi in $y$ su $K$. La catena rimanente
  collega gli estremi di tutti i raggi tranne $yx$, già tolto.
- Con il lato $xy$ in comune si omettono tre lati consecutivi, cioè
  $xy$ e i due lati verso i vicini comuni. Gli estremi dei raggi dai
  vertici di $K$ diversi da $x,y$ restano tutti fuori da $H$ e sono
  collegati dalla catena rimanente.

Ogni componente rimasta contiene uno degli estremi collegati, per la
connessione di $G-V(H)$. Quindi $R=G-(V(H)\cup V(K))$ è connesso. In
particolare ogni faccia piccola ha un vertice in $R$, perché condivide
al più due vertici con ciascuna faccia grande e ha taglia almeno cinque.

## 2. Scelta del primo blocco

Eulero e la cubicità danno $\sum_f(6-|f|)=12$. Con due facce grandi ci
sono esattamente $h+k$ pentagoni.

Se esiste un pentagono $P$ disgiunto da $H,K$ con un vicino pentagonale,
usiamo la corona ordinaria centrata in $P$. Altrimenti, se $P$ è
disgiunto da $H,K$ e ha cinque vicini esagonali, al più due di essi
sono adiacenti a $H$. Sono infatti vicini comuni di $P,H$, che hanno
contorni disgiunti, e vale il §1. Lo stesso conto vale per $P,K$. Uno
dei cinque esagoni è quindi disgiunto da entrambe le facce grandi e
ha $P$ fra i suoi vicini. La sua corona è certificata. In entrambi i
casi il centro è interamente in $R$.

Se ogni pentagono tocca una faccia grande, occorrono almeno $h+k$
incidenze fra pentagoni e facce grandi. Le incidenze disponibili sono
al più $h+k$, perché una faccia di taglia $s$ ha $s$ lati verso vicini
distinti. L'uguaglianza impone che tutti i vicini di $H,K$ siano
pentagoni e che ciascun pentagono tocchi esattamente una delle due.
Scegliamo un pentagono $P$. La corona parziale comprende $P$ e i suoi
quattro vicini pentagonali, consecutivi all'esterno di $P$. Si omette
il settore della faccia grande. I tre vertici di $P$ fuori dal lato
omesso appartengono a $R$ e hanno tutte le facce incidenti nel blocco.

## 3. Certificato dei cinque pentagoni

Siano $v_0,\ldots,v_4$ i vertici di $P$, con il lato omesso $v_0v_1$.
Il blocco contiene il ciclo centrale, il cammino $b_0,\ldots,b_8$ e i
cinque raggi

$$v_1b_0,\quad v_2b_2,\quad v_3b_4,\quad v_4b_6,\quad v_0b_8.$$

La geometria delle intersezioni fra settori è quella della corona
ordinaria. Il bordo chiude il disco percorrendo il cammino, i raggi
agli estremi e il lato $v_0v_1$. I soli archi della corona piena
omessi sono sul cammino nel settore grande da $b_0$ a $b_8$, lungo
almeno quattro archi. Il terzo arco di ciascun $b_i$ dispari esce
dalla corona piena. I quattro $b_i$ dispari stanno in settori
distinti e gli argomenti dei tagli di tre e quattro archi del
[§1 sulle corone](primal_fullerene_coverage-v1.md#1-scelta-e-geometria-della-corona)
escludono una corda fra di loro indipendentemente dalla taglia del
settore omesso. Il blocco ha dunque 14 vertici e le sue sei porte
in ordine sono $b_0,b_1,b_3,b_5,b_7,b_8$.

Le sei gambe esterne hanno molteplicità pari per ogni colore. A
meno di rinominare i colori in ordine di prima occorrenza, ci sono
31 parole. Per controllare l'estensione diretta, si provano i colori
$c_0,\ldots,c_4$ del ciclo centrale con $c_i\ne c_{i-1}$, usando gli
elementi non nulli di $\mathbb F_2^2$. Il raggio di $v_i$ riceve
$c_{i-1}\oplus c_i$. Il colore di $b_0b_1$ è lo XOR del raggio e
della gamba di $b_0$. Ogni vertice interno del cammino forza il colore
successivo tramite XOR con il colore del raggio o della gamba. La
prova riesce se tutti i colori del cammino sono non nulli e l'ultimo
è lo XOR del raggio e della gamba di $b_8$.

La tabella riporta le 12 parole di rango positivo e una coppia per
ciascuna.
Per ogni accoppiamento non incrociato delle posizioni di quei due
colori, almeno un sottoinsieme dei cammini produce una parola di rango
minore. Le altre 19 parole si estendono direttamente e hanno rango zero.

| Rango | Coppia | Parole |
|---:|:---:|:---|
| 1 | $12$ | `111212`, `112211`, `121222`, `122221` |
| 2 | $12$ | `122313`, `123321` |
| 2 | $23$ | `121332` |
| 3 | $12$ | `122331` |
| 3 | $13$ | `123123`, `123132` |
| 3 | $23$ | `123213` |
| 4 | $12$ | `123231` |

I cammini bicolori reali dell'esterno sono disgiunti nel disco
complementare e hanno quindi uno degli accoppiamenti della verifica.
In risalita si eseguono gli scambi su un sottoinsieme che abbassa il
rango e si ripete fino a un'estensione diretta. Il controllo finito
calcola il rango zero sia per XOR sia assegnando direttamente i
colori di tutti gli archi del blocco. Poi enumera le coppie, gli
accoppiamenti e i sottoinsiemi dei cammini.
[Certificato riproducibile](../../ct/experiments/primal_five_pentagons.py)

## 4. Propagazione e risalita

Si marcano le facce del primo blocco e se ne rimuovono i vertici.
Quindi si marca e si svuota qualunque faccia piccola che abbia al più
tre vertici ancora presenti. Da un vertice con tutte le facce marcate,
seguendo un arco in $R$ si arriva a un vertice con almeno due facce
marcate. La terza faccia è piccola e ha già tre vertici rimossi sui
due lati consecutivi verso le facce marcate. Può quindi essere marcata.
Entrambi i tipi di primo blocco forniscono un vertice iniziale in $R$
con tutte le facce marcate. Per connessione si raggiunge ogni vertice
di $R$ e si marca ogni faccia piccola. Anche ogni vertice delle due
facce grandi viene rimosso, poiché incide ad almeno una faccia piccola.

La risalita reinserisce i gruppi in ordine inverso a partire dal
semigrafo vuoto. Ciascun gruppo ha al più tre vertici e ogni suo
vertice ha al più un arco verso il semigrafo già colorato. Si applica
quindi il [passo per tre vertici](primal_fullerene_coverage-v1.md#3-propagazione-fino-al-grafo-vuoto).
Il certificato del primo blocco conclude la Tait-colorazione sugli
archi originali.

## 5. Riproduzione sul barile originale

Il barile di 28 vertici ha due eptagoni a distanza tre e un anello
di 14 pentagoni. I vertici dei due eptagoni si collegano con raggi a
vertici alterni di un ciclo di 14 vertici. Un taglio di al più quattro
archi può dividere al più due dei tre cicli, perché dividere un ciclo
richiede almeno due archi. Se si divide un solo ciclo e gli altri due
stanno sullo stesso lato, la sponda opposta contiene soltanto un
sottoinsieme proprio del ciclo diviso ed è aciclica. Due cicli interi
su lati opposti richiedono almeno sette archi di taglio. Ci sono
infatti sette raggi disgiunti fra il ciclo interno e ciascun eptagono
e sette cammini disgiunti fra gli eptagoni, ciascuno con due raggi e
un lato del ciclo interno.

Se si dividono due cicli, i quattro archi del taglio appartengono a
quei cicli e ciascun raggio ha entrambi gli estremi sullo stesso lato.
Il ciclo intero deve essere un eptagono, perché il ciclo interno intero
terrebbe interi anche gli eptagoni tramite i raggi. Sul lato opposto
all'eptagono intero, i vertici del ciclo interno sono alterni e ognuno
è unito per un solo raggio a un sottoinsieme proprio dell'altro
eptagono. Quel lato è aciclico. Il barile soddisfa quindi l'ipotesi sui
tagli.

Ogni pentagono incontra un eptagono. Il riproduttore usa il blocco
parziale, arriva al semigrafo vuoto e controlla i colori su tutti gli
archi e in tutti i vertici della mappa originale. Registra otto mosse
aperte, zero scambi in queste mosse e zero giri per il blocco.

Da `ct/` si può riprodurre sia il certificato sia la risalita.

```bash
../.venv/bin/python experiments/primal_five_pentagons.py
```
