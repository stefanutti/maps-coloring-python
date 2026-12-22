# Riduzione a Theta seguendo i cicli della mappa colorata

Partiamo da una colorazione di Tait e fissiamo una coppia di colori $A,B$.
I loro archi formano cicli alternati disgiunti che coprono tutti i
vertici. Chiamiamo $C$ il terzo colore e scegliamo uno dei cicli $A,B$
come guida. L’esperimento segue questi cicli mentre la mappa si riduce.

**Risultato.** Ogni multigrafo cubico piano, connesso, senza cappi e
propriamente colorato con tre colori si può ridurre a $\Theta$
preservando la discendenza di un ciclo $A,B$ prescritto. A ogni passo si
sopprime un digono oppure si cancellano da uno a tre archi di colore $C$.
Ogni ciclo $A,B$ superstite si ottiene dal suo ciclo originale togliendo
vertici e raccordando i tratti consecutivi. Il digono $A,B$ finale
discende dal ciclo guida. La prova vale per qualsiasi dimensione.

La relazione più forte si ottiene dentro una regione delimitata da un
solo ciclo $A,B$. Lì si può prolungare una singola onda fino a far
coincidere il perimetro della faccia fusa con l’intero ciclo accorciato.
Sulle 151 mappe oracolo questa prima onda ha eseguito da 27 a 129
fusioni. Tutte le mappe sono poi arrivate a $\Theta$.

## 1. Cancellare una corda accorcia il ciclo

Sia $K$ un ciclo $A,B$ e sia $uv$ un arco di colore $C$ che unisce due
vertici di $K$. Lo si cancella e si scambiano $A,B$ lungo uno dei due
tratti di $K$ fra $u$ e $v$. Ai vertici interni del tratto si scambiano
due colori e la colorazione resta propria. Ciascuno dei due estremi ha
ora due archi dello stesso colore. Lo si sopprime sostituendo la coppia
con un solo arco di quel colore.

La topologia del ciclo è semplice. Dopo la soppressione rimangono gli
stessi vertici di $K$, meno $u,v$, nel medesimo ordine circolare. Il
ciclo si accorcia di due. I due nuovi raccordi, eventualmente coincidenti
se gli estremi erano consecutivi sul ciclo, stanno sul perimetro della
faccia risultante dalla fusione ai lati di $uv$. Altri tratti dello
stesso perimetro possono seguire $K$.

Lo stesso argomento vale in parallelo su più cicli se ogni ciclo
interessato contiene esattamente due estremi degli archi cancellati.
Per ottenere una mossa ammissibile bisogna che i cicli coinvolti abbiano
almeno quattro vertici e che la cancellazione lasci connesso il grafo.
Gli estremi sono tutti distinti perché $C$ è un matching. Si possono
quindi fare tutti gli scambi prima delle soppressioni. Il grafo ridotto
è ancora cubico e propriamente colorato. È anche senza ponti, perché
ciascun arco appartiene a un ciclo di due colori.

## 2. Un’onda il cui perimetro diventa il ciclo intero

I cicli $A,B$ sono curve semplici disgiunte nella sfera. Consideriamo
una regione del loro complementare che ha un unico ciclo $K$ come
bordo. La regione è un disco. Ogni vertice del grafo appartiene a un
ciclo $A,B$, quindi nel disco aperto non ci sono altri vertici. Gli
archi nel disco sono corde $C$ a due a due non incrociate. Il grafo
delle adiacenze fra le facce del disco attraverso queste corde è un
albero. Ogni nuova corda divide una faccia in due e aggiunge un’adiacenza.

Si sceglie una di queste facce e la si fa crescere lungo l’albero.
A ogni passo si cancella una corda del suo perimetro e si assorbe la
faccia vicina dall’altro lato. Il §1 accorcia $K$ e conserva la traccia
dei suoi tratti sul nuovo perimetro. Dopo $r$ corde, la lunghezza di
$K$ è $|K_0|-2r$. Quando sono state cancellate tutte le corde del disco,
la faccia attiva ha perimetro esattamente $K$. Questo vale se sono
rimasti almeno due vertici di $K$. Se tutte le uscite $C$ di $K$ erano
corde di quel disco, per connessione l’intera mappa aveva un solo ciclo
$A,B$. In quel caso si lascia l’ultima corda e si arriva direttamente
a $\Theta$.

Si può seguire l’onda contando i lati comuni. Siano $L$ il perimetro
della faccia attiva e $a$ i suoi lati su $K$. Per la faccia che entra
siano $\ell$ e $b$ i conteggi corrispondenti. La cancellazione toglie
due occorrenze della corda e le soppressioni tolgono due lati dal
conteggio dei tratti di $K$. Si ottengono

$$
L'=L+\ell-4, \qquad a'=a+b-2.
$$

Se le facce iniziali del disco hanno almeno cinque lati, ogni faccia
che entra ha $b\ge3$. Le corde sono un matching, quindi costituiscono
al massimo metà del suo perimetro. Una faccia del disco ancora fuori
dall’onda conserva il bordo fino a quando vi entra. A un estremo di
una corda cancellata, le due facce del disco sono quelle che si
fondono e la terza è sull’altro lato di $K$. In queste condizioni il
numero di lati condivisi con la faccia cresce a ogni fusione, anche
se il ciclo guida si accorcia. I lati comuni possono occupare più
tratti prima dell’ultima fusione.

### Quando i lati comuni formano un solo tratto

Finché sul perimetro della faccia attiva rimangono $k>0$ corde,
i lati su $K$ formano esattamente $k$ tratti massimali. Le corde
separano questi tratti e due corde non sono consecutive perché
appartengono a un matching. Per avere sempre un solo tratto, già dalla
faccia iniziale, bisogna partire da una foglia dell’albero. Si può
proseguire finché si incontrano facce con al massimo due corde. Alla
prima ramificazione, la faccia che entra ha almeno tre corde. Una
viene cancellata e almeno due restano sul perimetro. Una sola faccia
attiva può quindi completare la regione con un tratto continuo a ogni
passo esattamente quando l’albero delle facce è un cammino, compreso
il caso di una sola faccia.

Si può anche lavorare con una faccia attiva per ogni ramo. Si radica
l’albero e si compattano prima i sottoalberi figli. Quando tocca a una
faccia, ciascun figlio è già ridotto a una faccia con una sola corda
verso il padre. Le corde dei figli delimitano dischi disgiunti dal
lato dei figli. Si possono quindi eseguire i mezzi scambi sui rispettivi
tratti di $K$, poi togliere tutte quelle corde in un gruppo. Rimane al
più la corda del padre e il tratto sul ciclo risultante è continuo.
Alla radice il perimetro è l’intero ciclo. In questa variante la
garanzia sul tratto vale alla fine di ogni gruppo.

## 3. Come proseguire con la stessa coppia di colori

Sia $H$ il grafo quoziente con un vertice per ogni ciclo $A,B$ e un arco
per ogni arco $C$. Il grado di un vertice di $H$ è la lunghezza del ciclo
corrispondente. Dunque $H$ è connesso e ha tutti i gradi pari. Una corda
del §1 è un cappio di $H$, e la sua cancellazione conserva la connessione.

Un vertice di grado due di $H$ corrisponde a un digono $A,B$. Se $H$ ha
più di un vertice, i due archi $C$ escono dal digono e si possono
raccordare in un unico arco $C$ sopprimendo il digono. I due estremi
esterni sono distinti perché prima della mossa appartenevano a due archi
dello stesso matching. I due raccordi sono sullo stesso lato del digono.
Se fossero sui lati opposti, ciascuno sarebbe un ponte. Nel quoziente
si sopprime un vertice di grado due. Si possono sopprimere tutti i
digoni disponibili eccetto il ciclo guida.

Restano il caso terminale e il caso in cui $H$ è senza cappi, con tutti
i gradi almeno quattro eccetto al più il grado due del ciclo guida.
In quest’ultimo caso cerchiamo un ciclo di due o tre archi $D$ di $H$
tale che $H-E(D)$ sia ancora connesso. A ogni ciclo $A,B$ interessato
corrispondono esattamente due estremi di archi da cancellare. Il ciclo
guida, quando ha grado due, non può stare in $D$ perché altrimenti
resterebbe isolato in $H-E(D)$. Il §1 si applica quindi a tutti i cicli
interessati. Contraendo i cicli accorciati si ottiene proprio
$H-E(D)$, quindi il grafo colorato più piccolo è connesso.

### Esistenza di una cancellazione di due o tre archi

Il quoziente $H$ è piano. Si possono contrarre tutti gli archi di un
cammino di lunghezza $|K|-1$ su ciascun ciclo $K$ e cancellare il suo
ultimo arco, diventato un cappio. Per ora scegliamo un embedding sferico
di $H$. Poiché i gradi di $H$ sono pari, $H$ non ha ponti. Poiché è privo
di cappi, il suo duale $J$ è senza ponti. Le facce di $J$ hanno tutte
lunghezza almeno quattro eccetto l’eventuale digono corrispondente al
ciclo guida. $J$ è senza cappi perché $H$ è senza ponti.

Cerchiamo in $J$ un vertice di grado al più tre i cui spigoli hanno tutti
estremi distinti dall’altra parte. Se $J$ è semplice, tutte le sue facce
hanno lunghezza almeno quattro e la disuguaglianza di Eulero dà un grado
medio minore di quattro.

Se $J$ ha archi paralleli, consideriamo i dischi delimitati da due di
questi archi. Scegliamo un disco che evita la faccia eccezionale di
lunghezza due, se presente, e che minimizza il numero di vertici
interni. Quando la faccia eccezionale esiste, almeno un disco adatto si
ottiene prendendo l’altro lato del suo bordo. In ogni disco adatto ci
sono vertici interni. Se vi fossero solo i due estremi di bordo, gli
eventuali archi interni lascerebbero comunque una faccia di lunghezza due.

Nessun vertice interno del disco minimo è incidente ad archi paralleli.
Una coppia di tali archi delimiterebbe un disco contenuto in quello
scelto, ancora privo della faccia eccezionale. Avrebbe meno vertici
interni perché almeno un vertice interno del vecchio disco starebbe
sul nuovo bordo. Siano $n$ il numero di vertici interni e $m$ il numero
di archi del disco, inclusi i due al bordo. Per Eulero e contando le
incidenze con le facce interne si ha $2m\le4n+2$. I due vertici del
bordo contribuiscono almeno quattro alla somma dei gradi. I gradi degli
interni hanno quindi somma al più $4n-2$. Uno di essi è al più tre e
soddisfa il requisito.

Il vertice trovato in $J$ ha grado due o tre, perché $H$ è senza cappi
e senza ponti. La faccia corrispondente di $H$ è delimitata da un ciclo
semplice $D$ di quella lunghezza, eventualmente un digono. Gli archi
duali di $D$ formano una stella con foglie distinte. Se cancellando
$E(D)$ si disconnettesse $H$, esisterebbe un taglio non vuoto di $H$
contenuto in $E(D)$. Il duale di qualunque taglio ha gradi pari perché
ogni bordo di faccia attraversa un taglio un numero pari di volte.
Una stella con foglie distinte non contiene un sottografo non vuoto
di gradi tutti pari. Si ottiene la contraddizione richiesta.

### Scelta della faccia da fondere nel grafo originale

Si può costruire l’embedding di $H$ in modo da leggere la mossa su una
faccia del grafo ancora colorato. In ciascuna regione delimitata dai
cicli $A,B$, si collassa ciascuna curva di bordo a un vertice. La regione
diventa una sfera con gli archi $C$ che stavano al suo interno, e le sue
facce aperte restano le stesse. Le regioni sono collegate ad albero
attraverso i cicli $A,B$, perché aggiungere una curva disgiunta divide
in due una sola regione. Il quoziente $H$ si ottiene identificando a
coppie i vertici corrispondenti lungo quest’albero. Si possono fare le
identificazioni inserendo la rotazione di un pezzo in un settore
dell’altro, conservando l’ordine circolare di ciascun pezzo.

Un ciclo semplice di $H$ appartiene a un solo pezzo regionale. Se
usasse archi di due pezzi separati, passerebbe due volte per il vertice
che li raccorda. Quando il ciclo è facciale in $H$, è facciale anche nel
suo pezzo. Quindi il ciclo $D$ trovato sopra corrisponde a **tutti i
lati di colore $C$ di una singola faccia $W$** del grafo corrente. I
restanti lati di $W$ sono tratti dei cicli $A,B$ coinvolti. Cancellando
questi due o tre lati, $W$ assorbe le facce che li toccavano dal lato
opposto. Dopo le soppressioni, i raccordi stanno sui cicli accorciati
e sul perimetro della faccia appena fusa. Il risultato è garantito
per la mossa simultanea.

Ogni mossa riduce il numero di vertici. Finché rimangono più di due
vertici, si può sopprimere un digono diverso dalla guida, cancellare
una corda, oppure applicare la cancellazione di due o tre archi appena
dimostrata. Se in $H$ rimane un solo vertice, tutti gli archi $C$ sono
corde del ciclo guida, finché ne rimane una sola sui due vertici di
$\Theta$. Questo prova l’arresto annunciato. $\square$

Il limite di tre archi è necessario per una coppia fissata. Si può
sostituire ogni vertice dell’ottaedro piano con un quadrato $A,B$ e
usare un arco $C$ per ciascun arco dell’ottaedro. Il quoziente è
l’ottaedro stesso, che è semplice. Nello stato iniziale non ci sono
corde, digoni o coppie di archi da cancellare mantenendo la coppia
fissata. Una prima mossa a tre è disponibile.

## 4. Esperimento sulle mappe oracolo

Il programma considera le tre coppie e sceglie la regione con più
corde fra quelle delimitate da un solo ciclo che rimane di lunghezza
almeno due. In quella regione parte dalla faccia con la quota maggiore
di lati sul ciclo e a ogni fusione massimizza la stessa quota sul
perimetro risultante. Poi usa i digoni, le corde con precedenza alle
corde della guida, e le facce con due o tre archi $C$ ammissibili. Per
queste ultime controlla direttamente la connessione del quoziente
dopo la cancellazione, dando precedenza a quelle con più lati sulla
guida. Gli spareggi usano gli identificativi della mappa.

| Misura | Risultato |
| --- | ---: |
| Mappe del file arrivate a $\Theta$ | 151 su 151 |
| Facce iniziali per mappa | 8.019–8.054 |
| Fusioni consecutive nella prima onda | 27–129, mediana 53 |
| Perimetro finale interamente sul ciclo dopo la prima onda | 58–262 lati, mediana 112 |
| Fusioni singole su corde, incluse le prime onde | 768.162 |
| Fusioni di due archi | 195.982 |
| Fusioni di tre archi | 319 su 136 mappe |
| Semplificazioni di digoni | 52.330 |
| Perimetri fusi interamente su un solo ciclo | 44.654 su 964.463 |
| Lati sui cicli $A,B$ nei perimetri fusi | 10.772.890 su 13.582.949 |

Le ultime due righe contano una volta il perimetro prodotto da ogni
fusione. Il totale dei lati include i tratti lungo qualunque ciclo
della coppia fissata. Nella prima onda il confronto è sempre con lo
stesso ciclo guida.

La mappa 1 ha 8.034 facce. La coppia scelta è verde–blu e il ciclo
iniziale ha 224 archi. La prima corda è l’arco rosso tra 14992 e 15448.

| Fusioni eseguite sulla stessa faccia | Lunghezza del ciclo | Perimetro | Lati sul ciclo | Tratto consecutivo massimo |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 224 | 10 | 9 | 9 |
| 1 | 222 | 13 | 12 | 12 |
| 5 | 214 | 20 | 18 | 16 |
| 20 | 184 | 57 | 56 | 56 |
| 51 | 122 | 119 | 118 | 118 |
| 52 | 120 | 120 | 120 | 120 |

La mappa 106 ha dato l’onda più lunga. Comincia da un ciclo verde–blu
di 520 archi su una mappa di 8.053 facce. Dopo 129 fusioni sulla stessa
faccia, il suo perimetro coincide con i 262 archi rimasti del ciclo.

Tutte le 151 regioni scelte avevano un albero con ramificazioni. Il
prefisso più lungo con un solo tratto, scegliendo in ciascuna regione
la foglia migliore, va da 2 a 14 fusioni, con mediana 5. Ho verificato
l’ordine per rami sulle mappe 1 e 106. Le rispettive 52 e 129 fusioni
si raccolgono in 41 e 100 gruppi, e alla fine di ciascun gruppo la
faccia prodotta ha un solo tratto sul ciclo.

### Inversione e riproducibilità

L’esperimento verifica la colorazione, i bordi orientati e la connessione
lungo la riduzione. Il replay parte dal solo grafo terminale colorato.
Inverte i raccordi, copia i colori sui segmenti suddivisi, ripete gli
scambi sui tratti registrati e reinserisce gli archi di colore $C$.
Per un digono conserva quale dei due archi aveva il primo colore della
coppia, così da recuperare esattamente l’input. Tutte le 151 inversioni
hanno recuperato le incidenze e i colori originali. Se si cerca una
qualunque colorazione, la scelta locale dell’alternanza nel digono
può essere fissata senza conoscere il suo colore originale.

Da `ct/` si può rieseguire tutto il campione con il comando

```bash
../.venv/bin/python experiments/oracle_cycle_wave.py \
  maps_3000_maps_of_8000_faces.colored.planar
```

Per osservare i perimetri ordinati della prima onda si può salvare la
traccia, scegliendo un nuovo percorso di output.

```bash
mkdir -p debug/oracle-cycle-wave
../.venv/bin/python experiments/oracle_cycle_wave.py \
  maps_3000_maps_of_8000_faces.colored.planar --first 1 --last 1 \
  --trace-first debug/oracle-cycle-wave/map-1.json
```

Per ripetere la prova della mappa 106 si usano `--first 106 --last 106`.
La dimostrazione e l’esperimento partono da un fattore bicolore noto. Il
filo della riduzione individua la coppia, la discendenza dei cicli e i
tratti da scambiare.
