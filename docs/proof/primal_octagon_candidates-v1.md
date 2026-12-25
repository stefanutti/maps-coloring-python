# Selezione e reinserimento attorno a un ottagono nel primale

Tutti i trenta profili di un ottagono circondato
soltanto da pentagoni ed esagoni offrono una
riduzione certificata. Se l'ottagono tocca tre grandi
consecutive, due corone con un solo esagono si
chiudono con un albero, anche quando il ciclo di
chiusura lascia parole di bordo senza rango.

Lavoriamo nel nucleo residuo della scarica $\sigma''$,
con facce di taglia almeno cinque, senza tagli
ciclici più corti di cinque, senza tagli di cinque
non banali e senza diamanti. I simboli $P,E,H$
indicano rispettivamente facce di taglia cinque,
sei e almeno sette. La geometria si legge
dalle facce e dagli archi della mappa originale.
[Nucleo e scarica](primal_hexagon_residual_profiles-v1.md#6-tutta-la-carica-positiva-si-può-attribuire-a-facce-grandi)

## 1. Condizioni di carica

Sia $h$ il numero di grandi sul contorno
dell'ottagono e $j_H$ il numero dei loro
tratti. Un angolo che incide su una grande
adiacente ha peso almeno 34. Se entrambe
le facce del contorno sono grandi il peso
è 40. Rispetto alla base 20 per angolo
si contano quindi almeno $14(h+j_H)+6(h-j_H)$
unità, se c'è almeno un settore piccolo.

$$
\sigma''\ge20(8+h)+8j_H .
$$

Con otto vicini grandi il peso è 40 in
ogni angolo. Un candidato di taglia otto
ha dunque al più tre vicini grandi, disposti
in al più due tratti quando sono tre.

Il limite si può affinare guardando una
posizione ulteriore del contorno su ciascun
lato. In un angolo $EE$ il peso è almeno
22 se i due esagoni hanno anche l'altro
fianco piccolo. In quel caso nessuno
dei due versa come $HHEPPE$. Gli altri
versamenti possibili sono quelli degli
$HPPEEE$ e $HEPPEE$ con $Y=P$, che non
possono versare entrambi grazie ai dischi
per coppie di esagoni adiacenti.
In un angolo $EH$ il peso resta 36 se
l'altro fianco dell'esagono è $P$ o $H$.
Altrimenti il minimo è 34, perché può
versare un $HHEPPE$.
[Dischi di due esagoni versanti](primal_eleven_face_candidates-v1.md#1-due-esagoni-che-versano-allo-stesso-angolo)

Contando le parole su $P,E,H$ di lunghezza
otto, a meno di rotazione e riflessione,
questo filtro lascia al più 285 profili.
La tabella indica anche quante chiusure
sono state verificate nella prima corona.
Per i dischi parziali si sono provate
la corona con tutti i settori piccoli e
fino a quindici scelte con almeno tre
settori piccoli conservati, in ordine
decrescente di numero di settori e poi
crescente di numero di porte. Le chiusure
a ciclo per le scelte parziali usate hanno
al più quattordici porte.

| Vicini grandi | Profili ammessi dal filtro | Chiusure a ciclo trovate | Altre chiusure certificate qui |
|---:|---:|---:|---:|
| 0 | 30 | 22 | 8 a coppie |
| 1 | 72 | 25 | |
| 2 | 136 | 8 | |
| 3 | 47 | 1 | 2 ad albero |

Il filtro è calcolabile dalla rotazione
prima di colorare. I numeri dei profili
caratterizzano il filtro locale, quindi
possono comprendere contorni geometricamente
impossibili o coperti da altri dischi.

### Tre grandi in due tratti

Se i tre vicini grandi occupano due
tratti, i tratti di facce piccole
hanno lunghezze $(1,4)$ oppure $(2,3)$.
La base del §1 è 236. Ogni angolo
$PH$ aggiunge una unità. Ogni
angolo $EH$ aggiunge due unità
salvo se l'esagono versa come
$HHEPPE$. In quest'ultimo caso
il suo altro angolo sul contorno
dell'ottagono è $EE$. Chiamiamo
$L$ un esagono che fa questo
versamento.

Nel lato fra un $L$ e l'esagono
vicino lungo l'ottagono, l'estremo
opposto all'ottagono tocca un
pentagono. Sul contorno di $L$
segue un secondo pentagono.
Tre conseguenze servono per
contare gli angoli.

- Un $HPPEEE$ non può versare
  dall'altra parte dello stesso
  angolo $EE$. Il suo lato fra
  i due esagoni lungo la grande
  termina su un esagono.
- Due $L$ non possono incontrarsi
  lungo l'ottagono. Il pentagono
  all'altro estremo del loro lato
  comune ha due esagoni adiacenti
  e un pentagono a ciascun fianco.
  Si ottiene la corona $HPEEP$.
- Un $HEPPEE$ non può usare il
  suo lato verso un $L$ come lato
  che termina su un pentagono.
  Si otterrebbe la stessa corona
  $HPEEP$.

Per un tratto di lunghezza due
gli extra minimi sulla base
236 sono 2 per $PP$, 3 per
$PE$ o $EP$, e 4 per $EE$.
Nel caso $EE$ almeno uno dei
due esagoni non è un $L$ e
si perdono 2 nel suo $EH$
e 2 nell'$EE$. Per un tratto
di lunghezza tre, gli extra
minimi sono i seguenti, a meno
di riflessione.

| Tratto | Extra minimo |
|:---:|---:|
| $PPP$ | 2 |
| $PPE$ | 3 |
| $PEP$ | 2 |
| $PEE$ | 3 |
| $EPE$ | 4 |
| $EEE$ | 4 |

Per $PEE$, il $PH$ aggiunge
una unità e l'$EE$ almeno
due se l'estremo è un $L$,
perché l'esagono interno ha
fianchi $P,E$ e potrebbe
versare solo come $HPPEEE$.
Se l'estremo non è un $L$
le due unità si perdono
nell'$EH$. Nel tratto $EEE$,
se entrambi gli estremi sono
$L$, l'esagono intermedio
non può versare come $HEPPEE$,
perché dovrebbe avere un lato
che termina su un pentagono
verso uno dei due $L$. Se
non lo sono, ogni $L$ mancante
costa due unità nell'$EH$
e due nell'$EE$. Quindi
con tratti $(2,3)$ restano
solo $PP$ con $PPP$ o $PEP$,
entrambi a carica al più
zero.

Con tratti $(1,4)$, se il
tratto singolo è $E$ le due
unità perse a ciascun $EH$
consumano tutto il margine
rispetto a 236. Servirebbero
allora due $L$ agli estremi
del tratto da quattro, che
dovrebbe essere $EEEE$.
Il suo angolo $EE$ centrale
pesa almeno 22.

Se il tratto singolo è $P$,
rimangono due unità di
margine. Con un esagono
estremo isolato nel suo
tratto se ne consumano
già due e, all'altro
estremo, un pentagono
ne richiederebbe una
oppure un tratto finale
$EE$ ne richiederebbe
due per la coppia $A,L$
incompatibile. Se solo
un estremo è esagonale
e fa parte di un tratto
di esagoni, si hanno
$PPEE$ o $PEEE$ a meno
di riflessione. In
entrambi c'è l'unità
del $PH$ e almeno due
unità in un $EE$.
Nel primo caso per
l'incompatibilità
$A,L$, nel secondo
perché i due esagoni
più lontani da $H$
non possono versare
entrambi. Se i
quattro settori sono
esagoni, anche con due
$L$ agli estremi i due
esagoni interni non
possono essere entrambi
$HEPPEE$ versanti.
La somma sui tre
angoli $EE$ supera
il minimo di almeno
quattro unità.
Restano $PPPP$ e
$PPEP$ a meno di
riflessione del tratto
da quattro. Sono di
carica al più zero.

Nei due tratti $PEP$
e $PPEP$, all'esagono
singolo sarebbe
necessario il peso 20
in entrambi gli angoli
$PE$. Questo esige
due versamenti esterni
da 6, perché il lato
verso l'ottagono ha
due fianchi
pentagonali. Ma
almeno uno dei due
pentagoni è a un
estremo del tratto
piccolo. Dall'altro
lato di quel pentagono
lungo l'ottagono c'è
una grande. Il
versamento esterno
da 6 richiede invece
un pentagono in
quella posizione.

Pertanto, con tre
grandi in due tratti,
un ottagono può avere
carica zero solo nei
profili $00505555$
e $00550555$, a meno
di simmetria. Per
avere carica positiva
le tre grandi devono
essere consecutive.

## 2. Tutti gli ottagoni isolati dalle grandi

I trenta contorni piccoli sono tutte le
parole cicliche su $\{P,E\}$ di lunghezza
otto, a meno di rotazione e riflessione.
Le cifre 5,6 nelle tabelle indicano i
settori pentagonali ed esagonali.

Per i profili
$55555555$, $55555566$, $55556556$,
$55556666$, $55655666$, $55665566$,
$55666666$ e $66666666$ i tratti
pentagonali sono pari. Si appaiano le
gambe degli esagoni e si appaiano i
pentagoni a due a due dentro ogni
tratto. Il reinserimento è diretto
perché il centro è pari.
[Chiusura a coppie](primal_hexagon_residual_profiles-v1.md#corone-pari-con-tratti-pentagonali-pari)

Per gli altri ventidue contorni si
conserva la corona intera e si chiude
con un ciclo. Si tolgono sedici
vertici. La somma dei ranghi è il
numero di tipi di parola il cui XOR
è zero, per il numero di porte
indicato.
[Ricorsione per i ranghi](primal_hexagon_residual_profiles-v1.md#3-chiusure-con-un-ciclo-per-tutti-e-sette-i-profili)

| Vicini | Porte | Nuove parole ai ranghi da zero in poi |
|:---:|---:|:---|
| 55555556 | 9 | $387,208,189,36$ |
| 55555656 | 10 | $903,638,594,322,4$ |
| 55565556 | 10 | $860,644,649,308$ |
| 55555666 | 11 | $1882,1644,1483,1443,847,82$ |
| 55556566 | 11 | $1965,1540,1626,1615,608,27$ |
| 55565566 | 11 | $1894,1509,1655,1576,690,57$ |
| 55565656 | 11 | $2000,1355,1830,1704,488,4$ |
| 55655656 | 11 | $1947,1450,1725,1726,529,4$ |
| 55565666 | 12 | $4210,3507,3593,4375,3929,2140,387,3$ |
| 55566566 | 12 | $4235,2980,3277,3995,4355,2843,459$ |
| 55656566 | 12 | $4218,3034,3246,4592,4196,2533,325$ |
| 55656656 | 12 | $4226,3005,3564,4533,4106,2443,267$ |
| 56565656 | 12 | $4232,2318,2392,4178,3688,4232,1104$ |
| 55566666 | 13 | $8853,8548,6952,7053,9588,11173,8429,4826,1008$ |
| 55656666 | 13 | $8838,7914,6519,7667,9867,11211,8576,5104,734$ |
| 55665666 | 13 | $8910,7159,6240,7752,9365,10928,9325,5478,1266,7$ |
| 56565666 | 13 | $8967,5209,4732,6531,8570,10265,9628,8338,3985,205$ |
| 56566566 | 13 | $9069,4624,4808,6597,8673,10710,10758,7395,3601,195$ |
| 56566666 | 14 | $18605,15710,8698,10877,12349,15548,20008,24176,25284,23450,15698,8168,720$ |
| 56656666 | 14 | $19023,12014,9561,10133,12230,16023,19910,22597,25325,23864,17252,9821,1535,3$ |
| 56665666 | 14 | $19054,12224,10167,9351,12513,15632,19321,22315,25110,23592,18570,10391,1051$ |
| 56666666 | 15 | $38970,40786,18748,16252,17691,19674,23216,28070,34442,42490,49356,54885,58129,61504,48191,27955,16780,732$ |

## 3. Due corone con tre grandi consecutive

Numeriamo il centro da 0 a 7 e mettiamo
le tre grandi sui lati $01,12,23$.
I cinque settori conservati sono, in
ordine, $PPPEP$ oppure $PPEPP$.
Il disco ha venti vertici e dieci porte.
Con il raggio da $i$ numerato $8+i$
al suo estremo esterno e i vertici
nuovi dei settori numerati da 16
lungo il bordo, le porte nell'ordine
sono ai vertici

$$
1,2,11,16,17,18,19,20,21,8 .
$$

### Il complementare è connesso

Consideriamo l'esterno con le porte come
estremi delle gambe. Gli eventuali
segmenti esterni fra porte sono
componenti con due porte. Le componenti
esterne determinano una partizione
non incrociata del bordo. Se ce ne
sono almeno due, almeno due dei
blocchi della partizione sono
intervalli. Infatti, fra due porte
successive di un blocco possono
comparire solo blocchi interi.
Scendendo nei rispettivi intervalli
si raggiunge un blocco contiguo. Se
il primo blocco non è contiguo,
ci sono almeno due intervalli
da cui partire. Se è contiguo,
si parte dal suo complementare
per trovare il secondo.
Uno dei due blocchi contigui ha
quindi al più cinque porte.

Due porte consecutive del disco
distano al più due lungo il bordo.
Una componente fatta da un segmento
fra due porte consecutive darebbe
un ciclo di al più tre archi.
Una componente esterna che contiene
vertici e ha al più cinque gambe
è un albero oppure un pentagono
facciale con cinque gambe, dato
che il ciclo centrale resta nel
complementare. Un albero con
tre gambe ha un solo vertice.
Con quattro o cinque gambe ha
almeno due foglie che portano
ciascuna due gambe. Le due gambe
di una foglia sono consecutive
fra le porte della componente,
perché il resto dell'albero
è connesso. Solo una foglia
potrebbe usare le due porte
estreme dell'intervallo. In
ogni caso due gambe consecutive
sullo stesso vertice esterno
chiudono un ciclo di al più
quattro archi.

Se la componente è un pentagono
facciale, le sue cinque gambe
raccordano i due contorni nello
stesso ordine ciclico o al
rovescio. Le quattro coppie di
gambe successive, nell'intervallo
di porte, danno cicli lunghi
quattro o cinque. I cicli da
quattro sono esclusi. Quelli
da cinque sono facciali per
l'assenza di tagli ciclici
non banali di cinque archi.
Il pentagono esterno avrebbe
così pentagoni consecutivi
attorno a sé e dunque un
diamante. Anche questo caso
è escluso.

### Chiusura e certificato

Si sostituisce il disco con
un albero cubico sulle sue
dieci porte. Un albero con
dieci gambe ha otto vertici
interni. Il ridotto toglie
quindi dodici vertici. Ogni
arco dell'albero è su un
ciclo perché entrambe le
parti da esso separate
hanno gambe, e l'esterno
è connesso. Gli archi
vecchi mantengono percorsi
alternativi attraverso la
chiusura connessa.

Nella tabella, alla radice
si attacca la porta 0 su un
lato e, sugli altri due,
i rami indicati dalle due
componenti della parentesi
esterna. Ogni parentesi
interna indica a sua volta
due rami verso due porte
o sottorami. Il colore di
ogni ramo è lo XOR delle
gambe che serve. Si
prendono quindi solo le
parole di parità con
XOR non nullo su ogni
ramo interno.

| Settori conservati | Rami dalla radice | Parole ammesse ai ranghi da zero in poi |
|:---:|:---|:---|
| 00055565 | $(1,((2,(3,(4,5))),(6,(7,(8,9)))))$ | $27,8,14,9,6,4,13,15,16,10,6$ |
| 00055655 | $((((1,(2,(3,4))),5),6),(7,(8,9)))$ | $46,32,12,4,2,2,7,8,9,2,4$ |

In entrambi i casi le 128
parole ammesse a meno di
rinomina hanno rango al
più dieci. Lo si verifica
applicando la condizione
dei cammini non incrociati
alle parole di parità
del disco. I ranghi
completi sul disco, prima
di limitarsi alle parole
dell'albero, sono i
seguenti.

| Settori conservati | Nuove parole ai ranghi da zero in poi | Parole rimaste senza rango |
|:---:|:---|---:|
| 00055565 | $514,201,154,110,127,156,201,214,199,165,134,2$ | 284 |
| 00055655 | $500,225,119,109,126,114,141,165,180,100,73,38,1$ | 570 |

La chiusura ad albero fa
parte della regola sulla
mappa non colorata. La
risalita parte da una
parola ammessa e abbassa
il rango fino al
reinserimento diretto.

Il contorno $00055555$
ha anche una chiusura a
ciclo su nove porte,
con ranghi
$235,127,75,66,92,79,88,58$.
Quello con l'unico
esagono a un estremo
della striscia di
cinque settori resta
fuori da questi tre
certificati.

## 4. Verifica sulle mappe oracolo

Nelle 151 mappe oracolo compaiono 3.040 ottagoni
senza vicini grandi. Seguendo il verso della
rotazione del file, si trovano 145 occorrenze di
$00055655$ e 182 di $00055565$. Per la faccia
2376 della prima mappa il cap ad albero di
profilo $00055655$ ha dato un ridotto a 16.052
vertici, dai 16.064 iniziali. Si è colorato il
ridotto a partire da $\Theta$ e si è
reinserito il disco passando dal rango 1 a 0.
Sono state verificate tutte le incidenze della
mappa ricostruita.
[File oracolo](../../ct/maps_3000_maps_of_8000_faces.colored.planar)
