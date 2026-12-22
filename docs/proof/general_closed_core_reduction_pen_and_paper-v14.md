# Tutti i bordi raggiungibili in due scambi

Per il ridotto comune della
[v13](general_closed_core_reduction_pen_and_paper-v13.md),
i nove primi scambi del caso difficile portano, dopo una
seconda mossa, a **tre sole forme di bordo ancora da chiudere**.
Per ciascuna la tabella del §3 dà un criterio necessario e
sufficiente per chiudere con il terzo scambio. Rimane da
provare che, nella stessa colorazione iniziale, almeno uno
dei criteri sia soddisfatto lungo qualche ramo.

## 1. I nove primi scambi

Numeriamo le posizioni del bordo da $0$ a $5$ in ordine
ciclico, con i privati nelle posizioni pari e i condivisi
nelle dispari. Nelle parole di sei cifre $0,1,2,3$ sono
colori. Quando indichiamo una componente nella tabella,
scriviamo soltanto le posizioni del bordo che essa incontra.
Lo scambio agisce comunque sull’intera componente del disco.

Dopo aver sciolto l’identificazione, il triangolo si
reinserisce subito se i privati usano almeno due colori.
Se il bordo è `010101` e una fra le coppie $02,03$ separa
i tre privati, basta lo scambio su una delle sue componenti
di bordo. Nel caso restante i tre privati sono connessi
in entrambe le coppie. Per alternanza degli estremi, i
condivisi sono allora separati a due a due sia in $12$
sia in $13$. Pertanto i primi scambi sono esattamente questi.

| Colori del primo scambio | Posizioni nella componente | Bordo risultante |
| --- | --- | --- |
| $01$ | `012345` | `101010` |
| $02$ | `024` | `212121` |
| $03$ | `024` | `313131` |
| $12$ | Una fra `1`, `3`, `5` | Cambia un solo condiviso, da $1$ a $2$ |
| $13$ | Una fra `1`, `3`, `5` | Cambia un solo condiviso, da $1$ a $3$ |

La coppia $23$ non incontra il bordo. Qui e nel seguito
possiamo rinominare i colori, ruotare il bordo di due
posizioni o rifletterlo mantenendo le posizioni dei privati.
Queste operazioni preservano il problema di reinserimento.

## 2. Bordi dopo il secondo scambio

### Il primo scambio lascia il bordo alternato

Si rinominano i colori per ottenere `010101`. I collegamenti
del disco si controllano nella colorazione dopo la mossa.
Nella tabella $e$ è $2$ oppure $3$ e il sottoinsieme indicato
è esattamente quello incontrato dalla componente scelta.

| Colori del secondo scambio | Terminali cambiati | Bordo risultante o sua forma a meno delle simmetrie |
| --- | --- | --- |
| $01$ | Tutto il bordo | `101010`, equivalente a `010101` |
| $0e$ | Tutti i privati | `212121` oppure `313131`, equivalenti a `010101` |
| $0e$ | Una parte propria non vuota dei privati | Si reinserisce subito |
| $1e$ | Tutti i condivisi | `020202` oppure `030303`, equivalenti a `010101` |
| $1e$ | Uno o due condivisi | `010102` |

La verifica è diretta. Derivando le liste dei colori liberi
per i tre vertici da reinserire, una parte propria dei
privati ricolorata rende le liste diverse. Se cambiano uno
o due condivisi, tutti i privati conservano lo stesso
colore e un solo condiviso ha un colore diverso dagli altri
due, a meno di rinomina. La coppia $23$ è assente dal bordo.

### Il primo scambio cambia un solo condiviso

Per simmetria la parola dopo il primo scambio è `020101`.
Il primo scambio è stato $12$ nella componente che tocca
la posizione $1$. Per costruire la tabella, si osserva che
in $12$ le tre componenti dei condivisi sono ancora le
stesse. In $03$ i privati rimangono tutti connessi, perché
$03$ è complementare a $12$. Per le altre coppie bastano
gli spigoli di bordo e le connessioni indicate nella tabella.

| Colori del secondo scambio | Posizioni nella componente | Bordo risultante | Forma o esito |
| --- | --- | --- | --- |
| $01$ | `02345` | `121010` | `010102` |
| $02$ | `0124` se connessi | `202121` | `010102` |
| $02$ | `012` se separato da `4` | `202101` | `010212` |
| $02$ | `4` se separato da `012` | `020121` | `010212` |
| $03$ | `024` | `323131` | `010102` |
| $12$ | `1` | `010101` | `010101` |
| $12$ | `3` | `020201` | `010102` |
| $12$ | `5` | `020102` | `010102` |
| $13$ | `3` se separato da `5` | `020301` | Si reinserisce subito |
| $13$ | `5` se separato da `3` | `020103` | Si reinserisce subito |
| $13$ | `35` se connessi | `020303` | `010102` |
| $23$ | `1` | `030101` | `010102` |

Le condizioni delle righe $02$ e $13$ sono legate. Nel
disco triangolato, o la posizione $4$ si collega alle
posizioni `012` in $02$, oppure $3$ e $5$ si collegano
in $13$. Vale esattamente una delle due. I due collegamenti
hanno estremi alterni, quindi non possono coesistere.
Per l’esistenza, si tracciano le interfacce fra i due
gruppi di colori, unendo in ogni triangolo i punti medi
dei lati che passano da un gruppo all’altro. Le interfacce
sono curve senza incroci. I quattro cambi di gruppo sul
bordo sono accoppiati da due archi. Ciascuno dei due
accoppiamenti piani lascia connesse le due porzioni di
bordo di uno dei gruppi. Nei triangoli, il passaggio da
una porzione all’altra segue lati o vertici del gruppo,
perciò dà anche un cammino nel grafo.

## 3. Criterio esatto per il terzo scambio

Il vertice da reinserire davanti alla posizione privata
$i\in\{0,2,4\}$ deve evitare i colori delle posizioni
$i-1,i,i+1$, con gli indici modulo sei. Le tre liste
risultanti devono ammettere tre rappresentanti distinti.
Si può quindi verificare una parola a mano. Per trovare
tutti gli scambi riusciti si considerano, per ciascuna
coppia, le porzioni del bordo indotte da quei colori.
Una porzione connessa lungo il bordo deve essere cambiata
tutta o lasciata tutta. La tabella elenca i soli insiemi
di posizioni che, scambiati, danno tre rappresentanti
distinti. Un insieme della tabella si può scambiare se
è l’intersezione con il bordo di una sola componente.

| Bordo | $01$ | $02$ | $03$ | $12$ | $13$ | $23$ |
| --- | --- | --- | --- | --- | --- | --- |
| `010101` | — | Parte propria non vuota di `024` | Parte propria non vuota di `024` | — | — | — |
| `010102` | — | — | `0`, `4`, `02`, `24` | — | `1`, `3` | — |
| `010212` | — | — | — | `1`, `345` | — | `3`, `5` |

Per la prima parola, il criterio è che almeno una delle
due coppie $02,03$ separi i privati. Per la seconda, i due
vertici interni adiacenti al condiviso in posizione $5$
vedono già $1,2$ e il proprio privato $0$. Si ottengono
due colori liberi distinti cambiando esattamente uno dei
loro privati in $03$, oppure cambiando esattamente uno dei
condivisi $1,3$ in $13$. Per la terza parola, lo scambio
$12$ su `1` produce tre condivisi dello stesso colore e
due colori sui privati. Scambiare su `345` dà la stessa
parola a meno di rinomina. L’altro modo è separare i due
condivisi $3,5$ in $23$ e cambiare uno dei due. Per le
coppie escluse dalla tabella, provando le unioni delle
porzioni contigue restano due liste singolette uguali
oppure le tre liste usano complessivamente due soli colori.

In termini di connessioni, una partenza che richieda più
di tre scambi deve lasciare, **per ogni prefisso di due
scambi**, uno dei tre bordi seguenti con entrambi i
collegamenti della sua riga. È anche sufficiente per
impedire tutti i reinserimenti entro tre scambi, purché
nessun prefisso sia già estendibile.

| Bordo dopo due scambi | Primo collegamento che deve esserci | Secondo collegamento che deve esserci |
| --- | --- | --- |
| `010101` | `024` connesso in $02$ | `024` connesso in $03$ |
| `010102` | $0$ collegato a $4$ in $03$ | $1$ collegato a $3$ in $13$ |
| `010212` | $1$ collegato a `345` in $12$ | $3$ collegato a $5$ in $23$ |

La tabella comprende anche il secondo scambio $02$ sulla
componente `012`, oltre allo scambio sul privato opposto
della v11. I due scambi danno parole equivalenti sul bordo.
Le colorazioni interne possono differire, quindi il test
del terzo scambio va fatto in entrambi i rami. Lo stesso
vale quando più prefissi arrivano alla forma `010102`.

## 4. Dove serve una relazione fra rami

Per un ostacolo a due scambi, dopo i primi scambi che
lasciano il bordo alternato le due connessioni dei privati
devono restare intere. Dopo ciascun primo scambio su un
condiviso, in `020101` le posizioni $3,5$ devono essere
connesse in $13$, quindi `4` è separato da `012` in $02$.
Queste condizioni fissano tutte le partizioni del bordo
per le sei coppie dopo il primo scambio.

Per esempio, dopo `020101` i blocchi richiesti dal §3
si possono riscrivere nelle etichette originali, evitando
le rinomine della tabella precedente. In grassetto sono
indicati i collegamenti già imposti dagli scambi fatti.

| Secondo scambio | Bordo risultante | Collegamenti che impediscono il terzo |
| --- | --- | --- |
| $01$ | `121010` | $3$ con $5$ in $03$ e $0$ con $2$ in $13$ |
| $02$ in `012` | `202101` | $1$ con $3$ in $01$ e **$3$ con $5$ in $13$** |
| $02$ in `4` | `020121` | $1$ con $3$ in $12$ e **$3$ con $5$ in $13$** |
| $03$ | `323131` | $3$ con $5$ in $01$ e **$0$ con $2$ in $03$** |
| $12$ in `1` | `010101` | Si torna alla colorazione iniziale |
| $12$ in `3` | `020201` | $1$ con $3$ in $23$ e **$0$ con $4$ in $03$** |
| $12$ in `5` | `020102` | $1$ con $5$ in $23$ e **$2$ con $4$ in $03$** |
| $13$ in `35` | `020303` | $0$ con $2$ in $01$ e **$3$ con $5$ in $13$** |
| $23$ in `1` | `030101` | $0$ con $2$ in $02$ e $3$ con $5$ in $12$ |

Ho controllato anche il sistema ottenuto conservando a
ogni mossa l’invarianza delle due partizioni della coppia
scambiata e della sua complementare, la compatibilità
piana dei collegamenti e lo stesso esito quando due
scambi su coppie complementari o su componenti distinte
della stessa coppia sono eseguiti in ordine inverso. A
questo livello si possono assegnare alle partizioni dopo
due mosse tutti i collegamenti bloccanti del §3. Un modo
per controllare la compatibilità è partire dalle
partizioni forzate del paragrafo precedente. Per ogni
seconda mossa si conserva la partizione del proprio
gruppo di due coppie, si impongono i due collegamenti
della forma risultante e si separano i terminali
complementari che avrebbero estremi alterni. Quando due
primi scambi indipendenti possono essere invertiti,
entrambi preservano lo stesso gruppo di due coppie e
consentono la stessa assegnazione nel ramo comune.

Questa assegnazione riguarda le partizioni astratte. Il
passo a carta e penna rimasto è provare che tali
collegamenti non si possono realizzare simultaneamente
nelle diverse colorazioni ottenute da un unico disco.

## 5. Ricerca sui nuclei ottenuti per incollaggio

Si sono incollati dischi su bordi esagonali con parole di
colori compatibili, come nella v13. Il campione contiene
1.231 triangolazioni distinte certificate internamente
6-connesse, con il sottografo dei pentagoni formato da
triangoli e singoletti. Si sono tenute 3.878 partenze nel
caso difficile. Per ciascuna si sono esplorati tutti gli
scambi su componenti che toccano il bordo, fino al primo
reinserimento o alla profondità tre.

| Minimo numero di scambi | Partenze |
| ---: | ---: |
| 2 | 3.854 |
| 3 | 24 |
| Più di 3 | 0 |

Una seconda ricerca ha variato i colori interni in otto
nuclei certificati scelti fra i casi difficili. Sono stati
verificati 74.979 tentativi di colorazione che bloccano sia
la v11 sia la v12, contando anche le ripetizioni fra le
diverse enumerazioni parziali. In ciascun tentativo è
stata trovata una sequenza di tre scambi.

Come controllo su mappe dell’oracolo, si sono inoltre
considerati 360 triangoli isolati, 18 per mappa nelle prime
20 mappe di `ct/maps_3000_maps_of_8000_faces.colored.planar`.
Le colorazioni proprie dopo la rimozione sono state
perturbate con scambi di Kempe sul bordo e nei suoi
vicini. Su 3.168 partenze distinte con bordo alternato,
contate per triangolo e a meno di rinomina dei colori,
è bastato uno scambio in 2.934 casi e ne sono bastati due
nei restanti 234.
I nuclei incollati hanno fornito le partenze da tre scambi
di questo esperimento.

La ricerca è esaustiva sulle mosse di ciascuna partenza
campionata. Il limite generale di tre scambi resta aperto.
