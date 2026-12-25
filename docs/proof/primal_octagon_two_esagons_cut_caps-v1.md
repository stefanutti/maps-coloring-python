# Chiusure e tagli per le doppie corone con due esagoni

Dei 27 profili rimasti nella doppia corona di due ottagoni reciprocamente
isolati, otto ammettono una chiusura ad albero e uno ammette la soppressione
di due lati. Per ciascuno degli altri 18 c'è una chiusura subordinata
all'occorrenza di una faccia esterna specificata. Il criterio di scelta
può contare la carica netta dell'intera coppia. Una coppia candidata deve
allora toccare almeno un ottagono che le ha versato carica.
[Profili di partenza](primal_octagon_isolated_neighbour-v1.md#due-settori-esagonali)

Lavoriamo sulla rotazione della mappa cubica sferica, priva di ponti, con
girth almeno cinque. Le mosse preliminari trattano i diamanti, i tagli
ciclici fino a quattro archi e quelli da cinque con più di cinque vertici
in entrambe le sponde. Sotto queste ipotesi la doppia corona è un disco
con 32 vertici e 14 porte. La numerazione dei centri è
$(0,1,2,3,4,5,6,7)$ e $(2,1,8,9,10,11,12,13)$.
[Geometria e ordine dei settori](primal_octagon_charge_transfer-v1.md#8-una-coppia-di-ottagoni-legata-dal-versamento)

## 1. Un ponte nella chiusura dà un taglio nel primale

Sia $D$ il semigrafo del disco e si sostituisca il suo interno con un
semigrafo connesso sulle stesse porte in ordine circolare. Un arco della
chiusura che sta su un ciclo interno resta su un ciclo. Anche gli archi
esterni conservano i cammini alternativi perché la chiusura connette tra
loro le porte.

Un ponte interno della chiusura divide le porte in due insiemi $I,J$.
Se all'esterno c'è un cammino che collega una porta di $I$ a una di $J$,
il ponte interno sta su un ciclo della mappa ridotta. Altrimenti ogni
componente esterna con vertici tocca soltanto $I$ oppure soltanto $J$.
Anche i segmenti esterni senza vertici hanno entrambe le porte da una
sola parte.

Per qualunque $W\subseteq V(D)$, nella mappa originale consideriamo la
sponda composta da $W$ e dai vertici esterni delle componenti attaccate
a $I$. Sia $k(W,I)$ la somma

$$
k(W,I)=|\delta_D(W)|+
\#\{i\in I:v_i\notin W\}+
\#\{j\in J:v_j\in W\},
$$

dove $v_i$ è il vertice interno della porta $i$ e $\delta_D(W)$
conta soltanto archi interni al disco. La sponda ha al più $k(W,I)$
archi di taglio. Ciascun segmento esterno contato due volte può
soltanto diminuire il numero effettivo.

Una sponda aciclica di un taglio da $k$ archi ha al più $k-2$ vertici,
poiché, se contiene $v$ vertici in $c$ componenti, vale $k=v+2c$.
Quindi il test dà un taglio ciclico se $k(W,I)\le4$ ed entrambe le
parti interne hanno almeno $k(W,I)-1$ vertici. Lo dà anche se
$k(W,I)=5$ ed entrambe ne hanno almeno sei. In quest'ultimo caso
entrambe le sponde hanno più di cinque vertici. Se una sponda è
sconnessa, si prende una sua componente ciclica. Un'altra componente
le sottrae almeno due archi di taglio, perché la mappa è priva di ponti.
Ne segue un taglio ciclico più corto.

Dunque, con un test del genere per ogni ponte della chiusura, si ottiene
una riduzione senza ponti oppure uno dei tagli preliminari. Il test usa
solo un sottoinsieme di vertici e le incidenze degli archi del primale.
Si può registrare $W$ in una tabella finita e verificare a mano il
numero $k(W,I)$.

### Intervalli piccoli di porte

Si misurano le distanze fra porte consecutive lungo il bordo del
disco. Nei profili di questa nota sono tutte al più tre. Si possono
escludere sponde esterne isolate nelle situazioni seguenti.

- Due porte consecutive non possono essere collegate da un segmento
  esterno. Chiuderebbe un ciclo di al più quattro archi. Una componente
  esterna con vertici collegata soltanto a quelle porte darebbe un
  taglio ciclico di due.
- Per tre porte consecutive basta che uno dei due intervalli interni
  al gruppo abbia lunghezza al più due. L'unica possibile sponda
  esterna isolata è un vertice con tre gambe. Due di quelle gambe e il
  tratto di bordo corto chiuderebbero un ciclo di al più quattro archi.
- Per quattro porte consecutive basta che l'intervallo centrale e
  almeno uno dei due laterali abbiano lunghezza al più due. Una sponda
  esterna isolata sarebbe composta da due segmenti oppure da due
  vertici adiacenti con due gambe ciascuno. Gli accoppiamenti senza
  incroci sono $12,34$ e $14,23$, numerando le quattro porte in
  ordine. In entrambi c'è una coppia consecutiva con tratto di bordo
  corto. Ciò darebbe un ciclo di lunghezza minore di cinque.
- Per cinque porte consecutive bastano i quattro intervalli interni
  di lunghezza al più due. Un albero esterno da cinque gambe ha due
  foglie con due gambe ciascuna. Almeno una coppia è consecutiva in
  ordine lineare e chiude un ciclo di al più quattro archi. Se un
  segmento si aggiunge a un vertice da tre gambe, la planarità impone
  il segmento fra porte consecutive in ordine ciclico. Se usa le
  porte estreme, le tre rimanenti sono consecutive e danno il ciclo
  corto con il vertice. La sola sponda ciclica residua è un pentagono
  facciale da cinque gambe. Le coppie consecutive nell'intervallo
  chiudono cicli di quattro o cinque archi. I quattro cicli da cinque
  sarebbero facce. Infatti un 5-ciclo non facciale ha vertici da
  entrambi i lati, ma da un lato escono al più due archi. Quel lato
  darebbe un taglio di al più due. Il pentagono esterno avrebbe così
  almeno tre pentagoni consecutivi come vicini, cioè un diamante.

Questi conteggi comprendono il caso di più componenti esterne.
Con una gamba una componente violerebbe l'assenza di ponti. Con due
gambe ci può essere soltanto il segmento. Una componente con tre o
quattro gambe e vertici è un albero, perché il lato del disco ha già
un ciclo. Con cinque gambe una componente ciclica isolata ha esattamente
cinque vertici per l'ipotesi sui tagli da cinque.

## 2. Nove profili chiusi

Numeriamo le porte da 0 a 13 percorrendo il bordo della corona a partire
dal suo vertice di indice minimo e seguendo l'orientamento dei contorni
facciali. I capi esterni dei raggi da $i$ hanno indice $14+i$. Gli altri
vertici di bordo si numerano da 28, scorrendo i dodici settori nell'ordine
della parola e il tratto esterno di ciascuno nello stesso verso.

Nella tabella, le tre voci esterne indicano i rami che partono dalla
radice dell'albero. Una coppia ordinata indica i due rami al nodo
successivo. Un numero è una porta. L'albero ha 12 vertici interni e
14 gambe, dunque toglie 20 vertici. Le sue parole ammesse sono
esattamente le parole di parità con XOR non nullo sulle porte di
ciascun sottoalbero. Ogni parola ammessa ha un rango finito nel disco
originale. Si calcolano i ranghi con gli accoppiamenti non incrociati e
si verifica l'XOR sui rami, operazioni finite specificate dal contorno.

Due porte servite dallo stesso nodo dell'albero sono consecutive. Un
cappio nel ridotto richiederebbe un segmento esterno fra queste
porte, escluso dalle distanze di bordo.

| Profilo | Rami della chiusura | Rango massimo fra le 2048 parole ammesse |
|:---:|:---|---:|
| 500655550065 | `((((((1,2),3),4),5),6),(7,(8,(9,10))),(((11,12),13),0))` | 13 |
| 500655556005 | `(((((0,1),2),3),4),(5,(6,(7,(8,9)))),(((10,11),12),13))` | 12 |
| 500655655005 | `(((((0,1),2),3),4),(5,(6,(7,8))),((((9,10),11),12),13))` | 14 |
| 550055650065 | `(0,((1,(2,(3,((4,5),6)))),7),(((((8,9),10),11),12),13))` | 13 |
| 550055655006 | `(0,((1,(2,(3,4))),(5,6)),(((((7,8),9),10),11),(12,13)))` | 12 |
| 550065550065 | `(0,((1,(2,(3,((4,5),6)))),7),(8,(9,(10,((11,12),13)))))` | 26 |
| 550065555006 | `(0,((1,(2,(3,4))),(5,6)),((((7,8),9),10),((11,12),13)))` | 14 |
| 550065560055 | `(0,((((1,2),3),4),(5,6)),(((7,8),9),(((10,11),12),13)))` | 14 |

Il conto di 2048 parole si può ripetere anche colorando l'albero dalla
radice. I tre rami della radice fissano la permutazione dei colori. A
ognuno degli altri undici vertici si hanno due ordini dei colori sui
rami in uscita. Uno stesso insieme di colori sulle porte forza tutti
i colori interni per la legge dello XOR.

Per i ponti si applica il §1 al più corto dei due intervalli di porte.
Con una sola porta la sponda esterna non può isolarsi. I ponti che
richiedono un testimone $W$ oltre ai casi piccoli sono nella tabella.
Si legge $(i,s)$ come l'intervallo da $i$ lungo $s$ porte, con ritorno
a 0 dopo 13. Dove si riusa una riga di un altro profilo, gli indici
dei vertici vanno letti nella corona della riga corrente.

| Profilo | $(i,s)$ | $k(W,I)$ | Vertici di $W$ |
|:---:|:---:|---:|:---|
| 500655550065 | $(1,6)$ | 3 | $0,1,6,7,8,9,14,20,21,22,33,34,35$ |
| 550055650065 | $(1,7)$ | 3 | $0,1,6,7,8,9,10,14,20,21,22,23,28,33,34,35$ |
| 550055650065 | $(1,6)$ | 3 | $0,1,6,7,8,9,14,20,21,22,23,28,33,34,35$ |
| 550055650065 | $(2,5)$ | 4 | lo stesso insieme della riga $(1,6)$ |
| 550055650065 | $(3,4)$ | 4 | $0,1,7,8,9,14,21,22,23,28,34,35$ |
| 550055650065 | $(8,6)$ | 3 | $2,3,4,11,12,13,17,18,25,26,27,29,30,31,32$ |
| 550055655006, 550065555006 | $(1,6)$ | 3 | $0,1,7,8,9,10,14,21,22,23,28,34,35$ |
| 550055655006, 550065555006 | $(7,7)$ | 3 | $2,3,4,5,11,12,13,17,18,19,25,26,27,29,30,31,32,33$ |
| 550065550065 | $(1,7),(1,6),(2,5),(3,4),(8,6)$ | come sopra | le cinque righe di $550055650065$ |
| 550065550065 | $(9,5)$ | 4 | $2,3,4,11,12,13,17,18,25,26,27,29,30,31,32$ |
| 550065550065 | $(10,4)$ | 4 | $2,3,4,12,13,17,18,26,27,30,31,32$ |
| 550065560055 | $(1,6)$ | 3 | $0,1,6,7,8,9,10,14,20,21,22,23,28,34,35$ |
| 550065560055 | $(7,7)$ | 3 | $2,3,4,11,12,13,17,18,25,26,27,29,30,31,32,33$ |

Nel profilo `550056550056` si cancellano insieme i lati $0,1$ e
$2,13$ e si sopprimono i quattro estremi. I due lati separano coppie
disgiunte di facce conservate. Le coppie sono il primo ottagono con
il settore comune iniziale, e il secondo ottagono con il settore
comune finale. Ogni arco interno conservato sta sul contorno di una
faccia intatta o sul contorno della fusione della propria coppia.
I tre nuovi lati sono $7,14$, $3,8$ e $12,27$, tutti fra vertici
distinti. La chiusura è connessa, priva di ponti e mantiene le porte. I conteggi
delle parole ammesse, dal rango zero in poi, sono

$$
2563,1622,1027,911,1061,1145,1039,1004,1078,805,552,266,79.
$$

La somma è 13.152. Durante la risalita si segue una coppia di colori
certificata e si sceglie in ordine fissato un sottoinsieme dei suoi
cammini esterni che raggiunge un rango strettamente inferiore.
Il test scarta i sottoinsiemi che producono una parola senza rango.

### Scelta della chiusura

Si provano le forme orientate del disco e si sceglie la prima
corrispondenza nell'ordine dei semiarchi. Si può cercare la chiusura
ad albero enumerando tre intervalli contigui di al più sette porte
e le loro parentesizzazioni binarie. Ogni albero planare su
quattordici porte può essere radicato in un nodo con al più sette
porte per ramo. Per trovarlo si cammina verso l'unico ramo con più
di sette porte, finché manca un simile ramo. La ricerca scarta i
rami privi del test per gli intervalli piccoli o del testimone $W$ e
le chiusure che ammettono una parola senza rango.

I ranghi e i testimoni sono su dischi di taglia fissa. Il loro
riconoscimento segue rotazioni a distanza limitata e resta compatibile
con l'aggiornamento locale lineare già provato per le chiusure connesse.
Quando si apre un taglio, il raccordo è quello in gambe del primale.
[Aggiornamento locale](primal_octagon_isolated_neighbour-v1.md#5-aggiornamento-deterministico-della-scelta-dei-dischi) ·
[Raccordo su cinque archi](primal_five_edge_cut-v1.md)

## 3. Le altre diciotto forme

Per tutte c'è una riduzione condizionata alla presenza di un settore
esterno aggiuntivo. $R_i$ è la faccia al capo esterno del raggio che
esce dal vertice $i$. Una voce $R_i=5$ o $R_i=6$ richiede quella
taglia e che la faccia si incolli lungo il tratto di bordo previsto.
Il tratto si trova partendo dal lato di $R_i$ sul settore conservato
e proseguendo in entrambi i versi fino alle prime porte. Si verifica
che i lati comuni siano precisamente quelli del tratto e che le
facce conservate con l'aggiunta formino il disco previsto.

Una chiusura a ciclo copre tutte le parole di parità del disco
allargato. Una soppressione usa le parole ammesse dalla chiusura dopo
aver cancellato un lato interno e soppresso i suoi estremi. In
entrambi i casi si enumerano le parole dirette e si assegnano i
ranghi sul nuovo contorno.

| Profilo | Pentagoni con ciclo | Esagoni con ciclo | Soppressione dopo l'aggiunta |
|:---:|:---|:---|:---|
| 500555500665 | $R_6,R_7$ | | |
| 500555550066 | $R_0,R_{13},R_7$ | $R_{13}$ | |
| 500555556006 | $R_0,R_{13},R_4$ | $R_{13}$ | |
| 500555556600 | $R_{13},R_4,R_5$ | $R_{13}$ | |
| 500555560065 | $R_{13},R_7$ | $R_{13}$ | |
| 500555566005 | $R_{13},R_4$ | $R_{13}$ | |
| 500665550055 | $R_{11},R_{12},R_{13}$ | $R_{13}$ | |
| 500665555005 | $R_{11},R_{12}$ | | $R_{13}=5,6$ |
| 550055550066 | $R_0,R_7$ | $R_0$ | $R_{13}=5,6$ |
| 550055556006 | $R_0,R_4$ | $R_0$ | $R_{13}=5,6$ |
| 550055560065 | $R_0,R_{13},R_7$ | $R_0,R_{13}$ | |
| 550055566005 | $R_0,R_{13},R_4$ | $R_0,R_{13}$ | |
| 550055600655 | $R_0,R_{12},R_{13},R_6$ | $R_0$ | |
| 550055656005 | $R_{12},R_{13},R_4$ | | $R_0=5,6$ |
| 550055660055 | $R_0,R_{12},R_{13},R_3$ | $R_0$ | |
| 550065556005 | $R_0,R_{12},R_{13},R_4$ | $R_0,R_{13}$ | |
| 555006600555 | $R_0,R_{13}$ | $R_0$ | |
| 555500600655 | $R_0,R_6$ | $R_0$ | |

Per una soppressione, basta enumerare i lati comuni a due facce
del disco allargato e applicare il criterio già usato per il
disco intero. Per la chiusura a ciclo si tolgono venti vertici.
Queste aggiunte coprono ogni riga sotto l'ipotesi corrispondente.
Rimane il caso in cui nessuna aggiunta della riga si presenti
con quella geometria.

Per questi diciotto profili è stata ripetuta l'enumerazione di
tutti gli alberi sulle quattordici porte, includendo i rami
privi di garanzia contro i ponti. Ogni albero ammette almeno
una parola senza rango per il contorno originale. La ricerca
di altre chiusure deve quindi cambiare il disco, la chiusura
ad albero oppure il certificato usato per la parola di bordo.

Il seguito usa i versamenti e le facce esterne imposte dalla carica.
Quattordici profili escono dalla scelta, tre ammettono altri dischi
e rimane il solo profilo `555006600555`. [Raffinamento della scarica e nuovi dischi](primal_octagon_donor_cap_and_offsets-v1.md)

## 4. La carica netta seleziona coppia e versante

Consideriamo insieme le due facce di ogni coppia reciprocamente
isolata. Le altre facce grandi contano ciascuna come un blocco
singolo. Si eseguono i versamenti dagli ottagoni con tre grandi
consecutive come nella nota di partenza. Gli ottagoni con tre
grandi in due tratti inoltrano lungo il lato isolato se hanno carica
non negativa e quel lato non li accoppia. All'interno di una coppia si usa la somma
delle due cariche. La mappa dei versamenti fra blocchi resta locale.
[Regole di partenza](primal_octagon_isolated_neighbour-v1.md#3-inoltro-lungo-il-lato-isolato)

Per una coppia $A,B$ poniamo $t=\sigma''(A)+\sigma''(B)-480$.
Se resta almeno un esagono fra i settori piccoli, $t\ge1$.
La sola carica che entra nel blocco viene dai versanti della prima
scarica. Infatti, un altro ottagono che potesse inoltrare verso
un membro della coppia lungo il lato isolato ne sarebbe, per
reciprocità, il compagno. La prima scarica manda al più quattro
unità per versante nell'unico angolo $H,H,H$ di ciascun membro.
Un versante che tocca $A$ non può toccare anche $B$. I soli due
vicini comuni sono le facce piccole agli estremi del lato condiviso.

Dunque una coppia di carica netta non negativa richiede almeno
$\lceil t/4\rceil$ ottagoni versanti distinti, al massimo quattro.
Alcune coppie possono essere tralasciate soltanto calcolando la
carica netta. Le altre, anche a carica netta zero, hanno un
versante adiacente con tre grandi consecutive. Si può fissare il
primo di questi versanti nella rotazione come terzo centro del
testimone. Tutta la scelta precede la colorazione.

La somma delle cariche sui blocchi resta almeno 480. Una faccia
grande singola contribuisce al più 100, come nella scarica di
partenza. Una coppia contribuisce al più $16-t\le15$. Le
cariche sono intere. Se $b$ è il numero di blocchi e $a$ quello
dei blocchi non negativi, allora $101a\ge b+480$ e $2b\ge r$,
dove $r$ è il numero delle facce grandi. Nel nucleo della scarica
vale $r\ge(n+52)/26$, quindi i candidati hanno ancora densità
lineare. Per completare la copertura con questo criterio,
manca una mossa per ogni testimone residuo con il suo versante,
oltre alla copertura dei blocchi singoli ancora aperti.
[Densità delle facce grandi](primal_mixed_face_discharge-v1.md#6-densità-e-parte-della-copertura-che-resta)

## 5. Sostituzioni in lotti e risalita

Se si sostituiscono dischi disgiunti con chiusure connesse, la
connessione esterna fra le porte di un disco è la stessa prima
e dopo le sostituzioni degli altri. Un cammino che passa per uno
di quegli altri dischi può attraversarne la chiusura e viceversa.
Quindi il test del §1 per le chiusure ad albero vale anche quando
se ne installa un lotto. Se un ponte della mappa ridotta si trova
in una di esse, si prende la sua partizione delle porte. Le altre
chiusure sono ciascuna da una sola parte del ponte. Si può
ricostruire la sponda esterna originaria e usare il testimone $W$.
Una sola visita del ridotto basta per questa verifica del lotto.

Per la risalita, le parole ammesse dalle chiusure ad albero hanno
rango finito all'inizio. In una risalita a singola mossa, le altre
chiusure restano colorate e fanno parte dell'esterno. In un lotto
di più buchi aperti, uno scambio scelto per un buco può cambiare
la parola di un altro in una parola senza rango. Serve una garanzia
aggiuntiva per il reinserimento in lotti.

Una condizione sufficiente per un giro lineare si può formulare
su una coppia di colori fissata. In ogni chiusura colorata, i
cammini interni della coppia accoppiano le porte della coppia.
Sia $O_i$ l'insieme delle parole ottenibili al buco $i$ scambiando
su un sottoinsieme di quei cammini interni. Si apre idealmente solo
il buco $i$ e si cerca una scelta di cammini esterni il cui effetto
sulle porte mandi **ogni** parola di $O_i$ a rango zero.

Si possono eseguire contemporaneamente tutte le scelte così trovate
per quella coppia. Una scelta al buco $j$ attraversa gli altri
dischi ancora chiusi lungo cammini interni interi. Pertanto la
somma modulo due delle scelte altrui cambia la parola di $i$ solo
entro $O_i$. La scelta di $i$ la manda a rango zero. Ai vertici
esterni e nelle chiusure mantenute, la somma degli scambi conserva
i tre colori distinti.

Per calcolare il giro si numerano gli archi su ciascun ciclo
bicolore della mappa con tutte le chiusure. I cammini ottenuti
aprendo un buco sono tratti fra occorrenze delle sue porte su quei
cicli. Si leggono ordinando le posizioni delle sue porte sui cicli,
un numero limitato per buco. Le scelte si registrano come
cambi di parità ai capi dei tratti. Una scansione dei cicli applica
la loro somma. Per ciascun buco si verificano solo un numero
limitato di scelte di tratti e di parole in $O_i$. Il giro costa
$O(n)$, inclusi i reinserimenti diretti
dei buchi scelti. La disponibilità di questo certificato uniforme
in numero sufficiente rimane aperta.

## 6. Verifica delle ricostruzioni

Nelle 151 mappe oracolo compaiono 12 occorrenze dei 27 profili di
partenza. Una usa la chiusura ad albero e undici usano il ciclo
dopo aver aggiunto $R_i$. Per ciascuna occorrenza si è ignorata la
colorazione del file, si è ridotta la mappa chiusa a $\Theta$ e si
è verificata ogni incidenza dopo la ricostruzione della mappa
originaria. Alla riga 29 e alla riga 97 compaiono due occorrenze
distinte, verificate in due riduzioni separate.

| Riga del file | Profilo | Chiusura | Vertici originali | Vertici con la chiusura | Rango iniziale |
|---:|:---:|:---|---:|---:|---:|
| 21 | 550055655006 | Albero | 16058 | 16038 | 7 |
| 27 | 500665555005 | Ciclo con $R_{12}=5$ | 16082 | 16062 | 6 |
| 28 | 500665555005 | Ciclo con $R_{11}=5$ | 16058 | 16038 | 5 |
| 29 | 555006600555 | Ciclo con $R_0=6$ | 16090 | 16070 | 1 |
| 29 | 550055600655 | Ciclo con $R_0=6$ | 16090 | 16070 | 6 |
| 59 | 500555500665 | Ciclo con $R_6=5$ | 16056 | 16036 | 6 |
| 82 | 550055550066 | Ciclo con $R_0=6$ | 16074 | 16054 | 3 |
| 94 | 500555560065 | Ciclo con $R_7=5$ | 16088 | 16068 | 0 |
| 97 | 550055566005 | Ciclo con $R_4=5$ | 16062 | 16042 | 4 |
| 97 | 550055600655 | Ciclo con $R_{13}=5$ | 16062 | 16042 | 0 |
| 99 | 500665550055 | Ciclo con $R_{13}=5$ | 16096 | 16076 | 2 |
| 143 | 550065556005 | Ciclo con $R_{12}=5$ | 16056 | 16036 | 2 |

Per le nove chiusure del §2 si è anche verificata l'intera
ricostruzione su mappe artificiali. Per ciascun disco si è posto
un ciclo esterno sulle sue quattordici porte. La mappa iniziale
ha 46 vertici. Scende a 26 con l'albero, a 42 con la soppressione.
[File oracolo](../../ct/maps_3000_maps_of_8000_faces.colored.planar)
