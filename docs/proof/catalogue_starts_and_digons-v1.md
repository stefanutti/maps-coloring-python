# Scelta delle configurazioni da ridurre e normalizzazione degli F2

Le scelte esaminate sono i blocchi D-riducibili del catalogo di
Steinberger che compaiono con contorno semplice nel duale delle mappe
oracolo. Si confrontano tutte queste partenze prima di assegnare i
colori al ridotto. La colorazione oracolo serve anche a misurare i
cicli di Kempe che attraversano ciascun contorno.
[Catalogo di Steinberger](https://arxiv.org/abs/0905.0043) · [File delle configurazioni](https://github.com/danromik/4ct/blob/main/configurations/U_2822.conf)

## 1. La relazione fra le partenze

Sia $T$ il duale semplice di una mappa. Dopo aver scelto un blocco
$S$, si cancellano i suoi vertici. Si cerca poi di cancellare un
vertice alla volta quando il suo grado corrente è al più quattro.
Il residuo è il 5-core di $T-S$, cioè il massimo sottografo indotto
di grado minimo almeno cinque, ed è indipendente dall’ordine delle
cancellazioni. Infatti, nessuna cancellazione di grado al più quattro
può toccare un sottografo che ha grado minimo cinque. Se il procedimento
si ferma con vertici residui, questi stessi formano un tale sottografo.

Supponiamo che il grado minimo iniziale sia cinque. Consideriamo
le componenti connesse formate dai vertici di grado cinque. Appena
una di queste componenti perde un vertice, oppure perde un vicino
esterno, almeno uno dei suoi vertici diventa eliminabile. Dato che
era di grado cinque, basta la perdita di un vicino. Il passo si
propaga quindi lungo ogni cammino della componente.

Si può contrarre ciascuna componente di grado cinque in una sola
unità per simulare la scelta. Un altro vertice di grado originario
$d$ diventa eliminabile quando ha perso almeno $d-4$ vicini.
Se si attiva una componente di grado cinque, a un vertice adiacente
si sottrae il numero di vicini che aveva in quella componente.
Questa simulazione dà esattamente lo stesso nucleo. Due blocchi
con gli stessi vertici scelti di grado superiore a cinque e le
stesse componenti di pentagoni toccate danno lo stesso nucleo.

Quando il nucleo si svuota, si colora risalendo le cancellazioni di
grado al più quattro e poi si usa la D-riducibilità per reinserire
il blocco. Le colorazioni del suo contorno raggiungibili con
gli scambi di Kempe sull’esterno formano un insieme consistente
nel senso di Steinberger. La D-riducibilità garantisce che una
di esse si estenda all’interno. Il criterio vale anche se
l’esterno ha altre facce non triangolari. [Steinberger, §3](https://arxiv.org/abs/0905.0043) · [Reinserimento di grado quattro](degree_six_reduction-v1.md#1-da-due-vertici-adiacenti-al-grafo-vuoto)

Per una scelta con più blocchi, la condizione esatta è che la loro
unione incontri ogni sottografo indotto di grado minimo cinque.
Se uno di questi sottografi viene evitato, sopravvive. Se tutti
sono incontrati, il grafo ridotto ha 5-core vuoto.

Se si aggiunge una scelta $B$ dopo aver misurato
$H=\operatorname{core}_5(T-S)$, il nuovo nucleo è
$\operatorname{core}_5(H-B)$. Ogni sottografo indotto di grado
minimo cinque che sopravvive a $S\cup B$ era già contenuto in
$H$ e sopravvive alla cancellazione di $B$ da $H$. Perciò
un blocco che evita $H$ lascia il nucleo invariato.

Per i soli diamanti di Birkhoff, tutte le combinazioni dei
blocchi iniziali si possono coprire con una sola verifica.
I quattro vertici interni di ogni diamante appartengono alla
stessa componente di grado cinque. Si scelga un diamante per
ciascuna componente che ne contiene almeno uno. I blocchi
scelti sono disgiunti e non adiacenti, perché sono interni a
componenti diverse. Attivano tutte le componenti attivabili
con diamanti iniziali. Per monotonia danno il minimo 5-core
fra tutte le scelte di soli diamanti già presenti, seguite
dalle cancellazioni di grado al più quattro.

## 2. Confronto di tutte le partenze del catalogo sui dati

Per ciascuna delle 2.822 configurazioni si è fissato un triangolo
della sua completazione libera. Sono state provate entrambe le
orientazioni e tutte le possibili immagini del triangolo nel duale.
Le facce successive si determinano attraversando ogni lato verso
il triangolo vicino. Si richiede una copia di tutta la
completazione, con vertici distinti e con i gradi prescritti
sui vertici interni.
Il conteggio registra una sola scelta per insieme di vertici
interni. Il filtro del contorno semplice permette di applicare
direttamente il certificato sul bordo.

Sulle 151 mappe si ottengono 951.884 partenze. In 896.641 casi
il nucleo si svuota. Ogni mappa ha almeno una di queste partenze.
Il raggruppamento strutturale riduce le partenze a 707.939
insiemi distinti di unità iniziali da attivare.

| Regola di scelta | Mappe in cui la scelta svuota il nucleo |
|---|---:|
| Prima occorrenza nell’ordine provato del catalogo | 136 / 151 |
| Minimo numero di loop di Kempe incontrati dal contorno | 143 / 151 |
| Massimo numero di pentagoni attivati subito | 148 / 151 |
| Simulazione esatta del nucleo per ciascuna candidata | 151 / 151 |

Il numero di loop è sommato sulle tre coppie di colori. Nel
confronto dei pentagoni attivati, a parità si preferisce il blocco
più piccolo. Per ciascun blocco trovato, almeno uno dei
suoi vertici appartiene a un triangolo di uno dei sette tipi
di curvatura positiva usati da S5. Questo criterio di
prossimità lascia quindi tutte le partenze della tabella.
[I sette tipi geometrici di S5](../algorithm-unavoidable-sets-method.md#2-perché-i-sette-tipi-sono-inevitabili)

Nella mappa 99, il primo diamante rimuove il blocco
$\{3,10,14,29\}$ e rimangono 8.046 vertici nel nucleo.
La configurazione 4, nella posizione
$\{16,18,23,26,35\}$, svuota il nucleo. In questo secondo
caso si è ricostruita una colorazione propria a partire
dal grafo vuoto. Lo stesso controllo è stato eseguito
su una configurazione 4 nelle mappe 39 e 134.

In ciascuna delle 151 mappe esiste anche un singolo diamante
che svuota il nucleo. Una seconda esecuzione ha scartato i
colori in ingresso, cercato il primo diamante con nucleo
vuoto, ricostruito la colorazione e verificato i tre colori
sugli archi della mappa cubica in tutti i 151 casi.

La scansione copre le partenze statiche con contorno semplice del
catalogo. Per ciascuna si verifica lo svuotamento del 5-core con
sole cancellazioni di grado al più quattro dopo la partenza.

## 3. Verifica sulle 3.000 mappe in ingresso senza colori

Si legge il file di 3.000 mappe non colorate con circa
8.000 facce ciascuna. Si cerca il primo diamante con 5-core
vuoto in un ordine fissato. Se la ricerca si esaurisce,
si prova un diamante per componente di pentagoni.
Fra queste scelte compatibili si conserva una traccia più
corta scegliendo a ogni passo il blocco che lascia il nucleo
minore. Quando nemmeno la scelta di tutti i rappresentanti
svuota il nucleo, si cercano anche le altre configurazioni
del catalogo sulla mappa iniziale.

Su 2.972 mappe basta un solo diamante. Delle 28 restanti,
25 si risolvono con due diamanti e una con tre. In altre due
entra la configurazione 2 del catalogo. Tutte le 3.000
colorazioni sono state costruite dal grafo duale vuoto
e verificate come Tait-colorazioni sulla mappa originale.
In quattro duali si sono incontrati archi paralleli. Si
conserva un solo arco per coppia durante la riduzione,
perché entrambi impongono la stessa disuguaglianza fra
colori di facce. La verifica finale include anche gli
archi paralleli originali.

Le due configurazioni bastate per la ricostruzione delle
3.000 mappe hanno lo stesso grafo interno, un quadrilatero
con una diagonale. Nella configurazione 2 si inserisce un
vertice sul contorno di lunghezza sei e lo si unisce
a uno degli estremi della diagonale, che passa da grado
cinque a sei. I contorni da certificare hanno quindi
sei e sette vertici.

Per riprodurre i due certificati, si considerano le
colorazioni proprie del contorno a meno di permutazioni.
Il rango zero comprende le estensioni dirette. Per ogni
altra colorazione, si provano le tre divisioni dei colori
in coppie complementari. Si enumerano le partizioni
non incrociate del contorno compatibili con le componenti
di Kempe, unendo sempre due vertici consecutivi
che usano la stessa coppia. Una divisione certifica
un nuovo rango se ogni partizione ammette una scelta
di scambi sulle sue componenti che raggiunge un rango
già certificato. Il conteggio indipendente è il seguente.

| Configurazione | Stati di contorno | Stati per rango crescente |
|---|---:|---|
| 1 | 31 | 16, 5, 2, 4, 3, 1 |
| 2 | 91 | 39, 7, 6, 9, 12, 11, 7 |

Nella mappa 189, i diamanti compaiono in 189 componenti
distinte di pentagoni. Sono state verificate tutte le
17.766 coppie di componenti. La migliore lascia 19
vertici, mentre i tre diamanti registrati nei risultati
svuotano il nucleo e permettono la ricostruzione.

Nella mappa 1966 tutti i diamanti iniziali insieme lasciano
17 vertici nel nucleo. La configurazione 2 con interno
$\{7793,7801,7849,7873\}$ lo svuota da sola.

Nella mappa 2785 si sono confrontati tutti i 6.215 blocchi
iniziali del catalogo con contorno semplice. Il miglior
blocco singolo lascia 18 vertici nel nucleo. Il diamante
$\{8,16,19,30\}$ e la configurazione 2 con interno
$\{3160,3184,3268,3301\}$ sono compatibili e insieme lo
svuotano. Il ricollocamento dei due blocchi e la verifica
della mappa con 16.082 vertici cubici sono riusciti.
[Risultati della verifica](../../ct/debug/unavoidable-oracle/verified-blind-3000.jsonl)

## 4. Una partenza sola può lasciare più nuclei

Si parte da quindici copie disgiunte dell’icosaedro con ogni
triangolo suddiviso in nove triangoli. In ciascuna copia
si tolgono uno o due centri di triangoli grandi, sufficientemente
distanti fra loro. Ogni centro ha grado sei e vicini di
grado sei. I buchi hanno sei lati e il sottografo di ciascuna
copia mantiene grado minimo cinque.

Si collegano le copie in catena con anelli triangolati fra i
rispettivi buchi, senza identificare vertici. Ogni vertice del
bordo aggiunge due vicini in un’altra copia. Il risultato ha
1.352 vertici e grado massimo sette. Mantiene quindici
sottografi indotti disgiunti di grado minimo cinque. Un primo
blocco con al massimo quattordici vertici lascia almeno uno
di questi sottografi intatto. Quindi una sola partenza del
catalogo di Steinberger non può innescare la cancellazione
completa di grado al più quattro.

Nel grafo costruito si sono verificati tutti i cicli senza
corde di lunghezza tre, quattro e cinque. Ogni triangolo è
facciale, non ci sono quadrilateri senza corde e ciascuno
dei 180 pentagoni senza corde circonda un unico vertice di
grado cinque. Un ciclo corto con corda si scinde in cicli
più corti e non dà un separatore ostruttivo in assenza dei
precedenti. Il caso è quindi internamente 6-connesso nel
senso usato per il catalogo.

La scansione ha trovato 1.128 partenze del catalogo, ciascuna
con tutti i vertici interni in una sola delle quindici copie.
Con una sola partenza restano almeno 1.261 vertici. Qualunque
gruppo di meno di quindici partenze iniziali lascia almeno
una copia intatta. Quindici copie non adiacenti della
configurazione 25 svuotano il nucleo e permettono di ricostruire
una colorazione verificata dei 1.352 vertici, senza leggere
la colorazione iniziale. I blocchi non adiacenti si possono
togliere insieme e reinserire uno dopo l’altro. Ciascun
contorno è ancora presente quando si applica il suo certificato.

### Un nucleo che nessuna partenza iniziale tocca

Si prenda l’icosaedro $H$. Dentro ciascuna delle sue venti
facce si incolli una copia di un icosaedro privato della
faccia aperta, identificando soltanto i tre vertici del
contorno. Si ottiene una triangolazione con 192 vertici.
I 180 vertici nuovi hanno grado cinque. Ogni vertice di
$H$ guadagna tre vicini per ciascuna delle sue cinque
facce e ha quindi grado venti nella triangolazione finale.

Il massimo grado interno prescritto nel catalogo è undici.
Nessun vertice di $H$ può quindi essere interno a uno dei
blocchi iniziali, anche ammettendo contorni con vertici
identificati. Qualunque unione di blocchi iniziali lascia
$H$ intatto. Poiché $H$ ha grado minimo cinque, le
cancellazioni successive non lo raggiungono. Ripetendo
l’incollaggio su tutte le facce, il grado di ciascun vertice
già presente viene moltiplicato per quattro a ogni
passo. La stessa costruzione vale per ogni famiglia con
un limite fisso sui gradi interni prescritti.
[Limite dei gradi interni, Steinberger, §3](https://arxiv.org/abs/0905.0043)

In questo esempio le facce originarie di $H$ sono triangoli
separatori. Si può risolvere ciascun lato di un separatore
e raccordare le soluzioni permutando i colori sui tre
vertici del triangolo, che hanno colori distinti in
entrambe le soluzioni. La colorazione così composta è
stata verificata sui 192 vertici. Nelle triangolazioni
senza questi separatori resta da dimostrare quando si
possono scegliere più blocchi compatibili, oppure
aggiornare le mosse dopo che compare un nuovo nucleo.

## 5. F2

Sia $uv$ un digono di una mappa cubica senza ponti diversa da
$\Theta$. Siano $xu$ e $vy$ gli archi uscenti. I due archi del
digono devono avere colori distinti, quindi $xu$ e $vy$ hanno
lo stesso terzo colore. Si eliminano $u,v$ e si raccordano
gli archi uscenti in $xy$ con quel colore.

Viceversa, per qualunque colorazione propria della mappa
ridotta, si assegna a $xu,vy$ il colore di $xy$ e si danno ai
due archi del digono gli altri due colori in ordine fissato.
Il reinserimento è sempre possibile e non richiede scambi.
Per la sicurezza topologica si veda la riduzione del digono
nella v8. [Regola del digono](wave_to_theta-v8.md#digon-reduction)

Se $C$ è il colore sul raccordo, il loop nei due colori
complementari a $C$ costituito dal digono scompare. In ciascuna
delle altre due coppie, si accorcia il loop che passa per
il digono. Gli altri loop conservano gli stessi vertici,
colori e ordine.

In una mappa con più di due vertici, due digoni distinti
hanno estremi disgiunti. Se esiste al più un arco fra i loro
estremi, le due soppressioni si possono fare in entrambi gli
ordini e producono gli stessi raccordi. Con due archi di
collegamento, i due digoni formano l’intera mappa e ciascuna
delle due scelte arriva a $\Theta$. Poiché il numero di
vertici scende sempre, l’ordine dei soli passi F2 non cambia
la forma finale a meno di isomorfismo. Questo permette di
normalizzare gli F2 prima di dover scegliere un’altra mossa.

Se tutte le facce hanno almeno cinque lati, una singola
fusione sicura non produce subito un F2. La faccia fusa
ha almeno sei lati e ogni altra faccia perde al massimo
due lati. La regola F2 entra quindi in gioco quando la
riduzione ha già creato facce abbastanza piccole.

Il confronto esaustivo degli ordini F2 su quattordici mappe
piccole con digoni ha visitato 295 stati e 688 mosse,
verificando anche il raccordo dei tre fattori di Kempe a
ogni mossa. Su una mappa oracolo grande si sono aggiunti
sette digoni, poi soppressi in due ordini, recuperando la
mappa colorata di partenza. La riduzione per cicli già
implementata, sulla stessa mappa prima delle aggiunte, ha
eseguito 341 soppressioni F2 con replay esatto fino a $\Theta$.

## 6. Confronto con la cancellazione di una classe di colore

L’oracolo permette anche di scegliere un insieme indipendente $I$
che si reinserisce tutto con uno stesso colore. Si prende una
classe di colore e si fanno rientrare i vertici della classe che
vedono al massimo due colori fra i vicini, assegnando loro
uno dei colori mancanti fra gli altri tre. I buchi lasciati
dagli altri vertici usano tutti e tre
i colori sul bordo. Un poligono con tre colori sul bordo
si triangola fra vertici di colore diverso. Si taglia
un orecchio con tre colori distinti, mantenendo almeno
un’occorrenza di ogni colore.

La parità delle diagonali incidenti a un vertice del bordo è
dispari esattamente quando i suoi due vicini lungo il bordo
hanno lo stesso colore. I gradi pari della triangolazione
completata permettono di ricalcolare i tre colori da una
faccia iniziale. Si reinserisce poi $I$ col quarto colore.
Il procedimento completo è stato verificato per tutte e
quattro le classi di ciascuna delle 151 mappe.

La parte binaria della scelta si può risolvere anche senza i
colori, fissato $I$. Si fa un grafo di incidenza con un lato
per ogni contatto fra un buco e un suo vertice di bordo.
Sul lato si mette un bit che indica la parità del numero di
diagonali da aggiungere a quel contatto. A un buco la somma
dei bit deve essere pari. Su un vertice superstite deve
coincidere con la parità del suo grado corrente. Una prima
soluzione si ottiene risalendo un albero per componente, se la
somma dei bersagli in ciascuna componente è pari. Tutte le
altre soluzioni si ottengono cambiando i bit lungo cicli del
grafo di incidenza.

Resta una condizione per ciascun buco. Si leggono i colori
come elementi di $\mathbb F_3$ e i passi fra colori lungo il
bordo come $+1$ o $-1$. Un bit dispari cambia il segno del
passo successivo. Si deve chiudere con somma zero modulo tre
e usare tutti e tre i colori. In un caso di sette vertici con
una scelta valida di $I$, una soluzione della sola parità
lascia due buchi non chiusi. Nessuno dei tredici cicli
semplici del grafo di incidenza riduce quel numero da solo.
La scelta dei cicli deve quindi gestire congiuntamente le
condizioni dei buchi.
