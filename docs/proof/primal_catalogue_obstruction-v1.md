# Una mappa che evita le corone certificate

La mappa qui fissata ha 180 vertici, 270 archi, 57 pentagoni,
25 eptagoni e 10 ottagoni. È sferica, cubica, semplice e connessa,
con girth cinque. Ogni arco appartiene a un contorno facciale
semplice, quindi la mappa è senza ponti.
Le facce sono date come cicli orientati di etichette da 0 a 179.
La mappa è stata ottenuta con rotazioni locali di archi a partire
da due espansioni facciali del dodecaedro.
[Contorni della mappa](../../ct/experiments/data/primal_catalogue_obstruction_1801.json)

Ogni faccia ha almeno due vicini di taglia superiore a sei.
Questa condizione esclude tutte le corone intere e con un settore
omesso certificate fin qui. Fra le quattro facce attorno a ogni
arco c'è almeno una faccia grande, quindi anche il diamante di
Birkhoff manca. L'assenza di esagoni esclude la sua variante con un
esagono e la doppia corona esagonale. Il testimone confuta
l'inevitabilità di questi blocchi nel nucleo con i vincoli sui tagli
usati per il caso delle sei facce grandi.
[Blocco di Birkhoff](choosing_primal_reduction_restarts-v1.md#3-due-blocchi-interamente-nel-primale) ·
[Corone certificate](primal_six_large_faces-v1.md)

Per verificare i tagli basta percorrere sequenze cicliche di
facce distinte, passando ogni volta per il lato comune. Da un
taglio ciclico prendiamo un sottoinsieme minimale che separa
due cicli scelti. Reinserendo qualunque arco di questo insieme
si ricollegano i due cicli, quindi i due estremi stanno nelle
rispettive componenti. Per connessione della mappa queste sono
le sole componenti. Ogni faccia incontra un numero pari di
archi del taglio. Un circuito semplice di questi passaggi
si disegna come curva di Jordan. Poiché attraversa soltanto archi
del taglio, le due sponde connesse giacciono sui due lati della
curva. La minimalità implica che la curva attraversi tutto il
taglio. Due facce condividono al più un lato, quindi basta
enumerare le sequenze di lunghezza tre, quattro e cinque.

## Una famiglia di ordine arbitrario

Numerando i contorni da zero, le facce 21 e 0 sono eptagoni
distanti sei passaggi fra facce adiacenti. Disponiamo $t$ copie
della mappa in catena. A ogni giunzione togliamo il contorno 21
dalla copia sinistra e il contorno 0 dalla destra. In ciascuna
copia i cammini dei settori collegano gli estremi delle gambe
fuori dal contorno tolto. I due gruppi di cammini sono disgiunti
quando si tolgono entrambi i contorni di una copia. Il grafo
rimasto da ogni copia è perciò connesso. Raccordiamo la gamba $i$
del primo contorno alla gamba $1-i$ modulo sette del secondo,
con gli indici letti nell'ordine dei contorni orientati. L'ordine
inverso incolla i due dischi e dà una mappa cubica sferica.

A ogni giunzione, due settori di taglie $a,b$ diventano una faccia
di taglia $a+b-4$. Con la rotazione indicata tutte e sette le
nuove facce sono grandi. Ognuna tocca le due consecutive alla
giunzione. Ogni faccia rimasta intera conserva almeno due vicini
grandi. Una faccia grande attorno a un arco rimasto è ancora
grande dopo le fusioni, e ogni arco aggiunto incide su due facce
grandi. L'intera catena evita quindi gli stessi blocchi, con
$166t+14$ vertici e $51t+6$ pentagoni.

Una sequenza di facce che passa fra due giunzioni distinte deve
attraversare un tassello. Le due fasce dei settori hanno distanza
almeno quattro, perché i loro centri distavano sei. Una sequenza
ciclica che incontra più giunzioni compie almeno due di questi
passaggi, quindi attraversa almeno otto archi. Fino a cinque
attraversamenti, si ritrova la stessa curva in un tassello solo
o in due tasselli con la giunzione incontrata. Le altre giunzioni
si fanno sulla sponda grande di quella curva. La curva evita i
settori da fondere e quindi anche gli archi dei rispettivi
eptagoni e le loro gambe. Ciascun eptagono intero, con sette
vertici, eccede infatti la sponda minore, che ha al più cinque
vertici nei due casi verificati. La sponda minore rimane così
intatta per qualsiasi $t$. Anche un'eventuale ripetizione del
lato comune a due facce coinvolgerebbe al più una giunzione
e sarebbe presente nel caso verificato con due tasselli.
Con i tagli da uno o due archi esclusi, un ciclo minimo di
meno di cinque archi sarebbe facciale. Anche la girth resta
quindi cinque.

| Archi attraversati | Sponda minore | Un tassello | Due tasselli |
|---:|:---|---:|---:|
| 3 | Un vertice | 180 | 346 |
| 4 | Due vertici | 270 | 519 |
| 5 | Tre vertici | 540 | 1.038 |
| 5 | Un pentagono | 57 | 108 |

Il verificatore legge i contorni, ricostruisce le rotazioni e
costruisce il caso di due tasselli. Per ciascuna curva calcola
le sponde nel grafo privo degli archi attraversati. Si esegue
da `ct/`.
[Verificatore](../../ct/experiments/primal_catalogue_obstruction.py)

```bash
../.venv/bin/python experiments/primal_catalogue_obstruction.py
```
