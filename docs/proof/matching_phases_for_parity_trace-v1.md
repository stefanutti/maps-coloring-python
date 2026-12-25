# Scelta della traccia con più fasi di matching aperte

Una fusione ordinaria compromette la chiusura quando impone lo
stato $M$ a un arco che non appartiene ad alcun completamento.
Qui teniamo aperte tutte le combinazioni degli scambi su una
famiglia di cicli alternati disgiunti. Ne risulta un test
deterministico lineare per le famiglie descritte nel §3 e un
controesempio alla possibilità di proseguire sempre con fusioni
fra facce della stessa parità. Tutte le costruzioni sono nel
primale. [Tabelle di parità e scelta della traccia](choosing_parity_factor_trace-v1.md)

## 1. La rete dei cammini fissi

Si parte da un matching che rispetta le liste, con complemento
eventualmente dispari. Si scelgono cicli alternati disgiunti
per vertici. Su ciascuno, la fase zero conserva il matching
attuale e la fase uno lo scambia. Negli stati compressi ogni
arco usato dallo scambio deve essere libero. Ammette quindi
$M$ e $F_1$.

A un vertice di un ciclo scelto resta un’incidenza $F$ che
non cambia mai. Gli archi $F$ fissi formano cammini fra tali
vertici e cicli che evitano la famiglia. Questi ultimi devono
già avere parità zero. Per ogni cammino fisso si registrano
gli estremi e un bit $w$ pari alla sua parità più uno. I due
appaiamenti di una fase uniscono coppie di vertici consecutivi
del ciclo alternato. Ogni circuito risultante percorre tanti
cammini fissi quanti appaiamenti, e ciascun appaiamento vale
uno nella parità del fattore. Il suo bit è dunque esattamente
lo XOR dei bit $w$ dei cammini percorsi.

Possiamo studiare la rete come un multigrafo, con un nodo per
ciclo alternato, un terminale per vertice del ciclo e un
arco per cammino fisso. Un arco della rete può essere un
cappio. La struttura dipende solo dalle incidenze e dalle
parità. L’ordine dei terminali è quello lungo il ciclo
alternato. I risultati qui sotto valgono anche quando alcuni
cammini escono da lati opposti del ciclo.

Se si vuole usare un arco $e$ nella prossima fusione, si
impone la fase che lo mette in $M$ sul suo ciclo alternato.
Fuori dai cicli scelti, il suo stato è già fissato. Un
testimone positivo fornisce un completamento prima di
cancellare $e$, a condizione che la cancellazione sia
strutturalmente sicura. Un esito negativo esclude tutte
le combinazioni della famiglia scelta.

## 2. Riduzioni esatte della rete

**Cappio fra due terminali consecutivi.** Una delle due fasi
li appaia direttamente. Se il cappio ha bit uno, quella fase
è vietata. Si fissa l’altra e si raccordano i cammini lungo
i suoi appaiamenti. Se il bit è zero, si possono togliere
i due terminali conservando entrambe le fasi. La fase che
li appaiava perde soltanto un circuito pari. Nell’altra
fase il percorso attraverso il cappio raccorda i due
terminali accanto al tratto tolto, con bit zero. Restano
esattamente i due appaiamenti alternati sulla lista accorciata.

**Raccordo con fase fissata.** Si percorre la lista delle
coppie. I due cammini incidenti a una coppia si uniscono e
i loro bit si sommano modulo due. Se questo chiude un
circuito, il bit deve essere zero. A due terminali i
due appaiamenti coincidono, quindi basta un raccordo.

**Pezzo con due uscite.** Qualunque scelta di fasi sul
pezzo dà un cammino che collega le due uscite e alcuni
circuiti interni. Se i circuiti interni sono pari, il
bit del cammino è la somma dei bit di tutti gli archi
interni. È quindi lo stesso in ogni soluzione del pezzo.
Per verificare il pezzo lo si chiude con un arco di
quel bit. Se si trova una fase valida all’interno, si
rimpiazza il pezzo con un solo collegamento, sommando
anche i bit delle due uscite. Il prototipo usa questa
regola per un nodo con due uscite, provandone le due fasi.

Le regole si possono applicare con due code, una per
i cappi e una per i nodi da chiudere. Un raccordo modifica
le connessioni di due terminali. Accorciare un nodo elimina
almeno due terminali e fissa al più due nuovi appaiamenti.
La parte eliminata viene letta una sola volta. Il costo
totale delle riduzioni è lineare.

## 3. Scelta congiunta delle fasi

Fissiamo i nodi residui con più di quattro terminali e
lasciamo liberi i quadrati. Per dare tutte le fasi in
una volta, partiamo da una fase arbitraria dei quadrati.
Facciamo un grafo con un vertice per circuito ottenuto.
Ogni quadrato in cui passano due circuiti distinti li
collega. Si sceglie una foresta ricoprente di questo
grafo. Cambiare la fase dei quadrati della foresta
fonde in un unico circuito tutti i circuiti di ciascun
albero. Quando si usa un quadrato, i gruppi che collega
sono ancora distinti, perché gli archi usati formano
una foresta.

Le componenti del grafo corrispondono alla connettività
della rete che considera tutto il quadrato come un
nodo e i nodi con fase fissata come coppie di terminali
separate. Ogni scelta di fasi produce circuiti interni
a quelle componenti. Quindi **la somma dei bit in ogni
componente deve essere zero, ed è anche sufficiente**
perché la foresta può riunire tutto in un circuito.
Il test dà anche il minimo numero di circuiti dispari
per fasi fissate sui nodi lunghi. È il numero di
componenti con somma uno.

Ne segue un criterio esatto. Se dopo le riduzioni
ciascuna componente della rete ha al più $b$ nodi
lunghi liberi, bastano al più $2^b$ prove per componente.
Per $b$ fissato tempo e memoria sono lineari nella
mappa. I quadrati non compaiono nell’esponente. Si
possono decidere insieme anche molte fasi, purché le
riduzioni spezzino la rete in quelle componenti.

### Una prova su tutti i singoli cambiamenti di un nodo lungo

Per una componente più grande, si possono esaminare
insieme tutti i singoli cambiamenti di un nodo lungo,
lasciando liberi tutti i quadrati. Si usa il grafo di
connettività appena descritto. Il bit di un cammino si
assegna a uno dei suoi estremi, perché il cammino resta
presente in tutte le prove. Le somme di componente si
mantengono con unione per taglia e annullamento delle
ultime unioni.

Si dividono in due gli indici dei nodi lunghi. Nel
visitarne una metà si inseriscono le coppie della fase
zero dell’altra metà. A una foglia sono presenti tutte
le coppie di fase zero, tranne quelle del nodo che si
vuole provare. Si inserisce la sua fase uno e si conta
quante componenti hanno bit uno. Ogni coppia di fase
zero si inserisce al più una volta per livello. Se la
rete ha taglia $N$, un giro costa $O(N\log^2 N)$ usando
alberi per le unioni di profondità logaritmica.
Si recupera poi la foresta dei quadrati per la fase
scelta. Il costo si riferisce a un giro. Ripeterlo
finché migliora è una regola sperimentale.

## 4. Due applicazioni alla scelta di un arco

**Due scambi neutri da combinare.** Nella mappa a 18
vertici dello [studio precedente](choosing_parity_factor_trace-v1.md#un-caso-in-cui-nessun-ciclo-alternato-migliora-da-solo),
si parta dal matching $M_0$ indicato lì. I cicli
alternati $(5,0,12,1,3,15)$ e $(2,6,4,14,9,8)$ sono
disgiunti. Le fasi $(0,0),(0,1),(1,0),(1,1)$ lasciano
rispettivamente $2,2,2,0$ cicli dispari. Per cancellare
$0$–$5$ in una fusione sicura si fissa la prima fase
a uno. Il test sceglie la seconda fase a uno e
certifica la possibilità di chiudere. Si ottiene un
ciclo di 18 e si colora la mappa ritornando da $\Theta$.

### In una mappa a dieci vertici è necessario cambiare parità

Si prendano i bordi orientati

$$
\begin{gathered}
(0,6,8,9,2,3),\ (8,7,9),\ (6,5,7,8),\ (0,4,5,6),\\
(4,1,2,9,7,5),\ (1,4,0,3),\ (2,1,3).
\end{gathered}
$$

Si cancella $0$–$6$ fra un esagono e un quadrilatero.
Le due facce condividono solo quell’arco e si
ottiene un grafo semplice con i raccordi $3$–$4$
e $5$–$8$, entrambi $F_0$. Il ridotto consiste
di due pezzi a forma di due triangoli adiacenti.
I due archi fra i pezzi sono $2$–$9$ e $4$–$5$.

Il taglio ha due archi. Il matching deve usarli
entrambi o evitarli entrambi. Nel primo caso gli
altri archi del matching sono $1$–$3$ e $7$–$8$.
Il fattore ha due quadrati, uno per pezzo, ciascuno
con un solo $F_0$ e quindi dispari dopo l’espansione.
Nel secondo caso si deve usare $1$–$4$, $2$–$3$,
$5$–$7$ e $8$–$9$. Le altre scelte interne userebbero
i raccordi $F_0$ come archi del matching. Il fattore
è un unico ciclo, con parità zero. I due matching
differiscono sul solo ciclo alternato
$(1,3,2,9,8,7,5,4)$. Si può scegliere la fase giusta
con il test del §2, partendo dal solo matching
ordinario del primo caso.

Le due facce lunghe del ridotto sono esagoni e
condividono entrambi gli archi del taglio. Cancellarne
uno lascerebbe un ponte. Le sole fusioni sicure
fra facce della stessa parità sono quindi sui due
lati comuni ai triangoli, $1$–$3$ e $7$–$8$.
Entrambe impongono il matching con due cicli
dispari. Il ridotto ammette ancora una chiusura,
ma per proseguire da questo stato bisogna ammettere
una fusione fra parità diverse. Per esempio $2$–$3$
separa un esagono e un triangolo, è sicuro
e appartiene al matching compatibile.

Nel [caso a 14 vertici](choosing_parity_factor_trace-v1.md#variante-su-una-sola-onda-pari),
dopo la prima fusione le due continuazioni in
parità dell’esagono attivo sono $7$–$11$ e $11$–$13$.
La prima perde tutti i completamenti. La seconda
impone nel ridotto $\{(0,12),(1,7),(3,5),(6,10),(8,9),(11,13)\}$,
che ha due cicli dispari. In quel caso si può
ancora scegliere una fusione tra due quadrilateri
fuori dal bordo attivo, su $10$–$11$, compatibile
con il completamento già esibito. I due esempi
distinguono la ripartenza dell’onda dal cambio
di parità della fusione.

## 5. Limite della scelta di due matching con pochi archi comuni

Due matching ordinari $M,N$ forniscono una famiglia senza
cercare cicli uno per uno. I componenti di $M\triangle N$
sono i cicli alternati disgiunti da scambiare. Se il
complemento di $M$ ha $o$ cicli dispari, allora
$|M\cap N|\ge o/2$. Su ogni ciclo dispari almeno un
vertice deve essere accoppiato da $N$ lungo un arco
di $M$, perché altrimenti sarebbe coperto da archi
interni del ciclo. Un arco comune può contare al più
per due di questi vertici. Se si raggiunge l’uguaglianza,
ogni ciclo dispari contiene esattamente un estremo di
un arco comune. Tutti gli altri suoi vertici sono
sui cicli alternati della famiglia.

Questo limite può essere raggiunto e tutte le scelte
ottime di $N$ possono ancora lasciare una famiglia
incompatibile. Ecco un esempio con dodici vertici,
dato dai bordi

$$
\begin{gathered}
(2,1,10,11),\ (10,5,3,11),\ (4,8,9),\ (8,3,5,9),\\
(0,6,7),\ (6,2,11,3,8,4,7),\ (1,0,7,4,9,5,10),\ (0,1,2,6).
\end{gathered}
$$

Prendiamo $M=\{(0,6),(1,10),(2,11),(3,8),(4,7),(5,9)\}$.
I cicli del fattore sono $(0,1,2,6,7)$, $(3,5,10,11)$
e $(4,8,9)$. L’unico arco $M$ che collega direttamente
i due dispari è $4$–$7$. Per avere un solo arco comune,
$N$ deve quindi usare $4$–$7$. Sui resti dei due cicli
dispari si scelgono per forza $0$–$1$, $2$–$6$ e $8$–$9$.
Sul quadrilatero rimasto ci sono due scelte, $N_1$ con
$(3,5),(10,11)$ e $N_2$ con $(3,11),(5,10)$.

| Alternativa | Cicli della differenza | Lunghezze del fattore nelle fasi possibili |
| --- | --- | --- |
| $N_1$ | $(1,10,11,2,6,0)$ e $(5,3,8,9)$ | $(3,4,5)$, $(5,7)$, $(3,3,6)$, $(3,9)$ |
| $N_2$ | $(1,10,5,9,8,3,11,2,6,0)$ | $(3,4,5)$ in entrambe le fasi |

Anche consentendo tutti gli archi di $M\cup N_1\cup N_2$,
le scelte sono esattamente i cinque matching distinti
della tabella. Infatti $4$–$7$ è obbligatorio. Scegliendo
$0$–$6$, sono forzati $1$–$10$ e $2$–$11$, con due
scelte sui quattro vertici restanti. Scegliendo
$0$–$1$, è forzato $2$–$6$. La scelta $10$–$11$
lascia gli stessi quattro vertici, mentre $5$–$10$
forza $3$–$11$ e $8$–$9$. Ogni fattore conserva
due cicli dispari. Il grafo ha invece un completamento
$\{(0,6),(1,2),(3,5),(4,7),(8,9),(10,11)\}$, il cui
complemento è un ciclo di 12. Esso usa $1$–$2$, fuori
dall’unione dei matching di sovrapposizione minima.

## 6. Verifiche e limite del metodo

Ho confrontato il test esatto con tutte le combinazioni
di fase su 1.950 casi piccoli, di cui 613 con fasi già
fissate. Per il giro su un solo nodo lungo ho confrontato
906 previsioni con il calcolo diretto di tutte le fasi
dei quadrati e di al più un cambio lungo.
Una rete sintetica a catena di 10.000 nodi a sei
terminali si è ridotta tutta con le regole del §2,
senza dover enumerare fasi dei nodi lunghi.

| Ingresso sperimentale | Mappe | Cicli dispari prima e dopo |
| --- | ---: | --- |
| Matching oracolo perturbato, un giro | 151 | 28.908 → 4.110 |
| Prime venti mappe perturbate, fino a dodici giri | 20 | 3.852 → 350 |
| Matching trovato dalle incidenze e migliorato con gli scambi precedenti, poi fasi sulle famiglie locali | 5 | 666 → 664 |
| Prime due mappe senza colori, fasi della differenza con un secondo matching a sovrapposizione minima | 2 | 122 → 56 e 136 → 64 |

Nei controlli perturbati esisteva una soluzione nella
famiglia per costruzione. Nessuna delle ricerche limitate
ha raggiunto quella soluzione completa. Nei cinque
ingressi senza colori, 232 cicli dispari restavano fuori
dalle famiglie locali selezionate. La scelta della
famiglia è quindi un vincolo ulteriore rispetto a
quello di scegliere le fasi al suo interno. Con il
secondo matching, nelle prime due mappe ogni ciclo
dispari incontra la famiglia. Dopo dodici giri ne
restano ancora alcuni. Proseguendo il primo caso,
il diciassettesimo giro si arresta a 48 cicli dispari.

Da `ct/`, per ripetere

```bash
../.venv/bin/python experiments/phase_factor_completion.py \
  maps_3000_maps_of_8000_faces.colored.planar \
  --perturb-oracle --one-long-sweep
../.venv/bin/python experiments/phase_factor_completion.py \
  maps_3000_maps_of_8000_faces.colored.planar --first 1 --last 20 \
  --perturb-oracle --one-long-sweep --phase-rounds 12
../.venv/bin/python experiments/phase_factor_completion.py \
  maps_3000_maps_of_8000_faces.colored.planar --first 1 --last 5 \
  --prepare-rounds 32 --one-long-sweep --phase-rounds 12
../.venv/bin/python experiments/phase_factor_completion.py \
  maps_3000_maps_of_8000_faces.colored.planar --first 1 --last 2 \
  --prepare-rounds 32 --second-matching --one-long-sweep --phase-rounds 12
```

Il controllo lineare certifica una fusione scelta
quando la famiglia soddisfa le condizioni del §3.
Per estenderlo a tutte le mappe occorre costruire
famiglie sufficienti dalle sole incidenze, oppure
risolvere con costo controllato i gruppi di scambi
lunghi che sopravvivono alle semplificazioni. Il
controesempio del §4 richiede di mantenere aperte
anche fusioni fra facce di parità diversa.
