# Esclusione del nucleo minimo con sei facce grandi

Un eventuale controesempio di ordine minimo alla colorabilità di Tait
ha almeno sette facce di taglia superiore a sei. Per escludere il caso
di sei facce grandi servono due ingredienti. Un conteggio locale limita
i lati in comune fra le facce grandi. Un certificato finito verifica
62 corone intere e 23 corone con un settore omesso. Sia il conteggio
sia il reinserimento usano archi e rotazioni della mappa cubica.

## 1. Deficit agli estremi dei lati tra facce grandi

Sia $G$ un controesempio di ordine minimo fra le mappe cubiche sferiche
connesse, senza cappi né ponti. Per le riduzioni precedenti ha girth
almeno cinque, nessun taglio ciclico di meno di cinque archi e nessun
taglio ciclico non banale da cinque. Ogni faccia piccola, cioè ogni
pentagono o esagono, tocca almeno una faccia grande. Se ha un solo
vicino grande, ha al più due vicini pentagonali. Due facce distinte
hanno al più un lato in comune.
[Proprietà del nucleo minimo](primal_isolated_wheels_and_minimal_core-v1.md#4-conteggio-nel-possibile-controesempio-minimo)

Supponiamo che ci siano sei facce grandi. Indichiamo con $p$ il numero
dei pentagoni, con $e$ il numero di archi fra due facce grandi e con
$u=\sum_H(|H|-7)$ l'eccesso totale delle loro taglie rispetto a sette.
Per una faccia $F$, siano $h(F)$, $z(F)$ e $a(F)$ rispettivamente il
numero dei vicini grandi, esagonali e pentagonali. Siano

$$D=\sum_{P\,\mathrm{pentagono}} (h(P)-1),\qquad
Z=\sum_{H\,\mathrm{grande}} z(H).$$

Eulero dà $p=18+u$. Contare i lati delle sei facce grandi dà

$$p+D+Z+2e=42+u,\qquad D+Z=24-2e.$$

Su ogni faccia piccola definiamo il deficit

$$\epsilon(P)=z(P)+2h(P)-4\quad\text{per un pentagono},\qquad
\epsilon(E)=2h(E)-a(E)\quad\text{per un esagono}.$$

I deficit sono non negativi. Con $h=1$ lo garantisce il limite
di due vicini pentagonali. Con $h\ge2$ vale direttamente per
un pentagono e segue da $a(E)\le6-h(E)$ per un esagono.
Nella somma il conteggio dei lati pentagono–esagono si cancella.
Otteneniamo

$$\sum_{F\,\mathrm{piccola}}\epsilon(F)=2(D+Z-p)=2(6-2e-u).$$

Questo implica già $e\le3$. Possiamo caricare il deficit sulle
coppie di lati consecutivi di $F$ che incontrano due facce grandi.
Con $h(F)=2$ c'è al più una tale coppia. Se i due lati sono
consecutivi e il deficit è zero, tutti gli altri lati incontrano
pentagoni. Scegliendo il lato verso il pentagono in mezzo a tre
pentagoni consecutivi si trova un diamante di Birkhoff se $F$ è
pentagonale, oppure la variante con un esagono se $F$ è esagonale.
Sono blocchi già riducibili. Si conservano i tre settori
pentagonali consecutivi nella corona di $F$. Il lato verso
il settore intermedio unisce i due vertici interni al disco.
Il contorno ha dieci o undici lati secondo la taglia di $F$.
Le intersezioni sono quelle della corona, per l'assenza di
tagli ciclici di meno di cinque archi. Il deficit deve perciò
essere almeno uno.
[Certificati dei due blocchi](choosing_primal_reduction_restarts-v1.md#3-due-blocchi-interamente-nel-primale)

Con $h(F)\ge3$, il deficit è almeno $2h(F)-4$ su un pentagono
e almeno $3h(F)-6$ su un esagono. Entrambi coprono le al più
$h(F)-1$ coppie se esiste un lato verso una faccia piccola. Se
tutti i vicini sono grandi coprono anche le $h(F)$ coppie.
Con $h(F)=1$ non ci sono coppie.

Sia $v_3$ il numero di vertici con tre facce grandi incidenti.
Ogni estremo di un lato fra due grandi ha o una terza faccia
piccola, che conta una coppia di lati consecutivi, oppure una
terza faccia grande, che contribuisce a tre estremi. Quindi

$$2(6-2e-u)\ge2e-3v_3.$$

Se $e=3$, la semplicità del grafo dà $v_3\le1$. Due vertici
distinti con tre facce grandi richiederebbero almeno cinque lati
fra facce grandi. Ma per $e=3$ il membro sinistro è zero, mentre
quello destro è almeno tre. Per $e\le2$ si ha $v_3=0$. Restano

$$e\in\{0,1,2\},\qquad u\le6-3e,\qquad Z\le24-2e.$$

## 2. Scelta della corona

Chiamiamo isolata una faccia grande senza un lato in comune con
un'altra grande. Usiamo le seguenti soglie, verificate al §4.

| Tipo di corona | Taglia del centro | Numero massimo di esagoni vicini |
|:---|---:|---:|
| Intera, centro isolato | 7, 8, 9 | 4 |
| Intera, centro isolato | 10 | 2 |
| Con un solo settore grande omesso | 7 | 2 |
| Con un solo settore grande omesso | 8, 9 | 1 |

**Nessun lato fra due grandi.** Se al più una faccia ha taglia
almeno dieci, ci sono almeno cinque centri isolati di taglia fra
sette e nove. Se tutti avessero almeno cinque vicini esagonali
si avrebbe $Z\ge25$. Altrimenti, poiché $u\le6$, le facce di
taglia almeno dieci sono esattamente due decagoni e le altre
sono eptagoni. Se questi quattro eptagoni hanno tutti almeno
cinque vicini esagonali, ai due decagoni restano in totale al
più quattro di tali vicini. Uno dei due ne ha al più due.

**Un lato fra due grandi.** Ci sono quattro grandi isolate e
due grandi con un solo vicino grande. Si ha $u\le3$ e $Z\le22$.
Se nessuna delle quattro isolate è un decagono, o una di queste
fornisce la corona oppure insieme contano almeno 20 incidenze
verso esagoni. Ai due centri con un vicino grande ne restano al
più due. Se entrambi hanno taglia al più nove, uno ha al più un
vicino esagonale. Se uno è un decagono, l'altro è un eptagono e
ha al più due vicini esagonali.

Se invece un decagono è isolato, tutte le altre grandi sono
eptagoni. In assenza di una corona intera certificata, il
decagono ha almeno tre vicini esagonali e gli altri tre centri
isolati ne hanno almeno cinque ciascuno. Restano al più quattro
incidenze verso esagoni per i due eptagoni adiacenti. Uno dei
due ha al più due vicini esagonali.

**Due lati fra due grandi.** Si ha $u=0$ e $Z\le20$. Tutte le
grandi sono eptagoni. Se i due lati comuni coinvolgono quattro
facce, restano due isolate. Se queste non forniscono corone
certificate, assorbono almeno dieci incidenze verso esagoni. Dei
quattro eptagoni con un solo vicino grande, almeno uno conta al
più due esagoni. Se i due lati coinvolgono tre facce, le grandi
isolate sono tre. In assenza di una corona intera certificata,
assorbono almeno 15 incidenze. Ai due eptagoni con un solo
vicino grande ne restano al più cinque. Uno ne conta al più due.

## 3. Geometria e chiusura

Per una corona intera vale la geometria dei due cicli e dei raggi.
Per una corona con un'omissione si parte dalla stessa geometria
delle intersezioni delle facce. Si conservano il ciclo centrale,
i raggi e il cammino di contorno dei settori di cinque o sei lati.
Il disco termina sul lato del centro verso il settore omesso.
Alle due estremità del cammino esterno, le gambe sono i primi
archi del contorno del settore omesso. Quel tratto ha almeno
quattro archi e i suoi vertici interni sono distinti dai vertici
dei settori conservati. Le altre gambe sono quelle dei settori
piccoli e i tagli di tre e quattro archi escludono corde fra le
loro porte come per la corona intera.
[Intersezioni e assenza di corde](primal_fullerene_coverage-v1.md#1-scelta-e-geometria-della-corona)

Siano $d$ la taglia del centro e $z$ il numero di esagoni nella
corona. La corona intera ha $k=d+z$ porte e la parziale ha
$k=d+z+1$ porte. Si sostituisce ogni corona con un ciclo di
$k$ vertici collegati alle gambe in ordine. Il ridotto perde
$2d$ vertici nel caso intero e $2(d-1)$ nel caso parziale.
Il nuovo ciclo ricollega le componenti esterne e aggira tutti
i loro eventuali ponti, perché ogni componente ha almeno due
gambe e ogni ponte interno ha una gamba da ciascuna parte.
La minimalità dà una Tait-colorazione del ridotto.
[Chiusura a ciclo nel primale](primal_five_large_faces-v1.md#2-riduzione-con-un-ciclo-sulle-porte)

## 4. Certificato dei ranghi

Il rango zero si ottiene enumerando i colori sui due cicli e
sui raggi nel caso intero, o sui lati del centro, sui raggi e
sul cammino esterno nel caso parziale. Per una coppia di colori
fissata, si fissano le posizioni del terzo colore e si scrivono
gli altri due come bit. Per ogni accoppiamento non incrociato,
due parole si raggiungono l'una dall'altra scambiando cammini
se e solo se coincidono gli XOR dei due bit di ciascuna coppia.
Infatti ogni scambio complementa entrambi i bit della coppia.
Questo permette di controllare l'intersezione con i ranghi già
raggiunti per classi di parole. Si possono saltare gli
accoppiamenti con meno di quattro estremi. In quei casi uno
scambio o lascia la parola invariata o rinomina globalmente
i due colori.
[Regola di discesa del rango](primal_five_large_faces-v1.md#3-certificato-del-reinserimento)

Per le corone intere si enumerano le taglie dei settori a meno
di rotazioni e riflessioni. Nel caso parziale il settore omesso
fissa l'inizio e resta la simmetria per inversione del cammino.
Tutte le parole normalizzate ammesse dalla parità ricevono rango.

| Centro | Settore omesso | Corone | Massimo di porte | Parole totali | Rango massimo |
|---:|:---:|---:|---:|---:|---:|
| 7 | No | 13 | 11 | 42.193 | 6 |
| 8 | No | 19 | 12 | 224.995 | 7 |
| 9 | No | 23 | 13 | 852.113 | 6 |
| 10 | No | 7 | 12 | 120.562 | 4 |
| 7 | Sì | 13 | 10 | 24.883 | 8 |
| 8 | Sì | 5 | 10 | 10.664 | 5 |
| 9 | Sì | 5 | 11 | 31.985 | 6 |

Da `ct/` il comando verifica ogni riga e stampa la distribuzione
dei ranghi per ciascuna corona.
[Verificatore](../../ct/experiments/primal_six_large_wheels.py)

```bash
../.venv/bin/python experiments/primal_six_large_wheels.py
```

Il rango scende usando i cammini reali nel disco esterno. Al
rango zero si rimette la corona e si ottiene la colorazione
di Tait di $G$. La contraddizione elimina le sei facce grandi.
