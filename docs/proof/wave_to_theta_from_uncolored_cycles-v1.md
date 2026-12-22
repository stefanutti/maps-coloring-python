# Prova a colori assenti della riduzione per cicli

La riduzione oracolo parte da una coppia di colori e dai suoi cicli. La
prova qui parte invece dal file delle mappe non colorate, le cui righe
contengono soltanto i bordi orientati. Calcola un matching perfetto dalla
struttura, prova a riparare i cicli dispari e usa la riduzione per cicli
quando ottiene un fattore tutto pari. Una seconda modalità sceglie e
applica un’onda prima della colorazione completa. [Riduzione con i
cicli dell’oracolo](wave_to_theta_from_colored_cycles-v1.md)

## 1. Che cosa manca partendo da una mappa senza colori

Il complemento di un matching perfetto di un grafo cubico è un
2-fattore, cioè una copertura dei vertici con cicli disgiunti. Se i
cicli sono tutti pari, si alternano due colori sui cicli e si assegna
il terzo al matching. Viceversa una colorazione di Tait fornisce un
matching perfetto scegliendo un colore, e il complemento ha tutti i
cicli pari. Quindi produrre il fattore tutto pari è già equivalente
a produrre la colorazione di Tait.

In un cubico bipartito questa via è completa. Il conteggio delle
incidenze dà la condizione di Hall e quindi un matching perfetto. Ogni
ciclo del complemento è pari per bipartizione. Nelle altre mappe un
matching arbitrario può lasciare cicli dispari. Per esempio, nel prisma
triangolare il matching delle tre traverse lascia due triangoli.
Le mosse dell’oracolo accorciano di due i cicli toccati e sopprimono
digoni. Conservando quel fattore, i triangoli dispari non possono
scomparire con queste mosse.

Anche un bordo facciale pari scelto dalla sola lunghezza può essere
impossibile da rendere bicolore. Nel prisma, una faccia quadrata
contiene due vertici di una base triangolare. I loro due archi esterni
alla faccia arrivano entrambi al terzo vertice della base. Una
colorazione bicolore della faccia li costringerebbe allo stesso terzo
colore, impossibile in quel vertice.

## 2. Un’onda strutturale prima della colorazione

In un cubico piano non vuoto, connesso e senza ponti, si può seguire
un ciclo **pari** $K$ del complemento di un matching $M$ calcolato
senza colori, anche quando altri cicli del fattore sono dispari. Si
cerca un disco delimitato dal solo $K$. I suoi archi
interni sono corde di $M$. Si cancellano le corde e si sopprimono
i loro estremi, registrando la discendenza $K'$ dei lati. Il quoziente
che contrae i cicli del fattore perde solo cappi. La cancellazione
conserva quindi la connessione e l’assenza di ponti tra cicli, mentre
gli archi del fattore superstite appartengono ancora a un ciclo.
Si conservano almeno due vertici di $K$. Nel programma sperimentale si
sceglie una regione che lasci un grafo ridotto semplice e un bordo di
almeno quattro lati, perché il lettore dell’input usa archi senza ID.

**Regola di reinserimento.** Ogni colorazione del ridotto in cui $K'$
è bicolore si solleva a una colorazione dell’originale. Si espande
ciascun raccordo di $K'$ e si copia il suo colore su tutti i segmenti
che lo componevano. I vertici appena ripristinati vedono due archi di
uguale colore. Si accoppiano questi vertici a due a due nell’ordine
circolare e si scambiano i due colori sul tratto interno a ciascuna
coppia. Ogni vertice ripristinato è l’estremo di un solo scambio. Ogni
vertice interno a un tratto conserva due colori distinti. Si reinserisce
ogni corda col terzo colore. La costruzione vale anche quando gli
accoppiamenti usati per gli scambi sono diversi dagli accoppiamenti
delle corde.

La modalità `--wave-first` usa questa regola. Riduce prima il disco,
conserva il ciclo residuo a due colori mentre ripara il grafo ridotto
e poi esegue il reinserimento. La condizione sul bordo è ciò che
permette il reinserimento diretto. La ricerca di una colorazione del
ridotto che rispetti quella condizione può bloccarsi.

## 3. Come si tenta di eliminare i cicli dispari

Si assegna il blu a $M$, si alternano rosso e verde nel complemento e
si lascia un arco senza colore per ogni ciclo dispari. Si ottiene una
colorazione parziale propria. Per colorare un arco $uv$ si prova prima
un colore che manca a entrambi gli estremi. Altrimenti, se a $u$ manca
$a$ e a $v$ manca $b$, si segue da $u$ il cammino $a,b$. Se il cammino
evita $v$, scambiare su di esso libera $b$ anche a $u$ e chiude l’arco.

Se il cammino termina a $v$, insieme a $uv$ forma un ciclo dispari.
Si può spostare l’arco senza colore lungo il ciclo. Si prende il colore
dell’arco successivo, lo si toglie da quell’arco e lo si assegna a
quello rimasto aperto. La colorazione resta propria. Nelle diverse
posizioni si prova uno scambio tra il colore mancante e il terzo colore
su un cammino che parte da un estremo. Se ciò non basta, si prova uno
scambio preparatorio e si ripetono i controlli. Ordine degli archi,
matching e spareggi sono deterministici. Una passata riesce quando
chiude un arco. Lo spostamento dei difetti lungo cammini alternati è
studiato anche da altri autori. [Fiol e Vilaltella](https://arxiv.org/abs/1210.5176)

## 4. Risultati su input non colorati

Il file usato è `ct/examples/planar/maps_3000_maps_of_8000_faces.planar`.
Gli indici nella tabella sono le righe fisiche di quel file. Il
programma prende solo coppie di vertici. Il matching è calcolato con
la ricerca di NetworkX, dopo avere ordinato gli archi.
[Algoritmo di Edmonds per il matching](https://math.nist.gov/~JBernal/p_t_f.pdf)

| Riga | Facce | Cicli dispari nel primo matching | Esito senza proteggere un bordo |
| ---: | ---: | ---: | --- |
| 1 | 8.034 | 180 | Colorata, poi Theta e replay esatto |
| 3 | 8.031 | 190 | Colorata, poi Theta e replay esatto |
| 106 | 8.050 | 190 | Colorata con uno scambio preparatorio in più, poi Theta e replay esatto |
| 152 | 8.030 | 212 | Colorata, poi Theta e replay esatto |

Con `--wave-first` le fusioni precedono la colorazione del grafo
ridotto. Ecco le tre prove complete con questo ordine.

| Riga | Ordine del matching | Fusioni prima della colorazione | Ciclo guida | Facce da colorare nel ridotto |
| ---: | --- | ---: | ---: | ---: |
| 1 | Standard | 6 | $30\to18$ | 8.028 |
| 106 | Inverso | 7 | $34\to20$ | 8.043 |
| 152 | Inverso | 8 | $36\to20$ | 8.022 |

La riga 1 ha risolto 180 difetti conservando bicolore il ciclo di 18
archi. Con il primo matching, le righe 106 e 152 si erano fermate con
due archi senza colore dopo rispettivamente otto e sei fusioni. Il
secondo matching ha selezionato un altro ciclo e ha permesso di
completare entrambe le mappe. In tutti e tre i casi ho reinserito le
corde e verificato separatamente i colori delle facce e l’ordine dei
bordi. La riduzione completa è poi arrivata a Theta con replay esatto.

### Limite verificato della ricerca locale

Anche senza un bordo protetto esistono stalli. Nel cubico piano con 14
vertici codificato da ``MtP@GcGB?A?D?H?E_``, l’ordine standard del
matching dà $01,26,37,48,59,(10,11),(12,13)$. La ricerca lascia senza
colore gli archi $(0,2)$ e $(8,11)$, anche con lo scambio preparatorio.
Invertendo l’ordine di inserimento degli archi nella ricerca del matching
si ottiene una colorazione propria dello stesso grafo. Questo verifica
che la regola di riparazione, applicata con la prima scelta, non basta
in generale.

Per ripetere la prova a colori assenti, da `ct/` si può usare

```bash
mkdir -p debug/blind-cycle-wave
../.venv/bin/python experiments/blind_cycle_wave.py \
  examples/planar/maps_3000_maps_of_8000_faces.planar --line 1 --wave-first \
  --output debug/blind-cycle-wave/wave-first-new.colored.planar
```

Per le righe 106 e 152 si aggiunge `--reverse-matching-order` e si
usa il corrispondente valore di `--line`.
Il file di output è creato solo quando la colorazione e la verifica
fino a Theta riescono. Il problema generale rimane garantire una
riparazione dei cicli dispari o una scelta compatibile del bordo,
senza ricorrere a una colorazione iniziale dell’intera mappa.
