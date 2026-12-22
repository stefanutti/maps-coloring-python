# Raccordi di Kempe e nucleo della ricostruzione

*Studio · 4 dicembre 2026*

Con un albero di ricostruzione a onde, il problema generale si
restringe alle mappe prive di tagli ciclici di due, tre o quattro
archi e di tagli ciclici di cinque archi con più
di un pentagono su entrambi i lati. Per i tagli esclusi qui si dimostra
un raccordo deterministico che usa solo colorazioni di grafi più piccoli
e scambi su cammini di Kempe. È la riduzione classica ai separatori
corti, espressa direttamente in termini di archi, fattori e raccordi
per il metodo delle onde. Il nucleo residuo richiede ancora un
reinserimento o una scelta di traccia garantiti. [Studio v2](reconstruction_from_theta-v2.md) · [Robertson, Sanders, Seymour e Thomas, §6](https://thomas.math.gatech.edu/PAP/fc.pdf#page=27)

## 1. Condizioni di raccordo

Lavoriamo sui grafi della v8, cubici piani, connessi, senza cappi né
ponti. Un **taglio ciclico** $\delta(S)$ ha un ciclo su ciascun lato.
Consideriamo tagli di ampiezza crescente. Si affronta un taglio
di quattro o cinque archi in assenza di tagli ciclici più corti.
In queste condizioni i due lati del taglio sono connessi. Se un lato
fosse sconnesso, una sua componente ciclica avrebbe un taglio più
corto, perché ciascuna delle altre componenti deve avere almeno due
archi in uscita e il lato opposto contiene ancora un ciclo. Per
tagli di due o tre archi la connessione dei lati segue direttamente
dallo stesso limite di due archi per componente.

Il taglio con lati connessi è minimale per inclusione. Gli archi
duali del taglio contengono un ciclo, perché attorno a ogni faccia
si entra ed esce da $S$ in numero pari. Un tale ciclo dà a sua volta
un taglio primale e quindi, per minimalità, comprende tutti gli archi
del taglio dato. La sua curva determina l'ordine ciclico comune dei
punti di raccordo. Dopo il taglio, teniamo i semiarchi verso quei punti.
[Riduzione v8, Lemma 3](wave_to_theta-v8.md#lemma-3-the-dual-test-for-deletion)

Una colorazione di Tait di un pezzo aperto deve usare tre colori
distinti a ogni suo vertice, contando anche i semiarchi. Per ogni
colore, il numero di semiarchi di quel colore ha la parità del numero
dei vertici del pezzo. Infatti le incidenze per ciascun colore sono
una per vertice, e gli archi interni ne contano due ciascuno.
La somma dei gradi mostra che tale parità coincide con quella
dell'ampiezza del taglio. Due pezzi si possono raccordare quando
le loro sequenze di colori sui semiarchi coincidono a meno di
permutazione dei nomi. Si permutano i colori su un pezzo e si
riuniscono i semiarchi corrispondenti.

Con due semiarchi il colore comune è unico. Si chiude ciascun pezzo
unendo i due semiarchi in un arco. Con tre semiarchi i colori sono
tutti distinti e si chiude ciascun pezzo con un nuovo vertice
cubico. Queste chiusure sono più piccole del grafo di partenza.
Per il taglio a due, i due attacchi in uno stesso pezzo sono distinti,
altrimenti l'unico arco interno al vertice comune sarebbe un ponte
del grafo originale. Nessuna chiusura introduce ponti. Un eventuale
ponte interno del pezzo ha semiarchi da entrambe le parti, poiché
il grafo originale è privo di ponti, e la chiusura ricollega le parti.

## 2. Quattro semiarchi

Supponiamo esclusi i tagli ciclici a due e tre archi. Nel taglio
ciclico a quattro, gli attacchi sono distinti su ciascun lato.
Un vertice con due archi del taglio sarebbe una foglia del suo lato.
Spostarlo sull'altro lato lascerebbe entrambi i cicli e abbasserebbe
l'ampiezza a tre.

Numeriamo i semiarchi in ordine ciclico. Per ciascun pezzo si
formano le due chiusure planari che uniscono le coppie
$12|34$ e $14|23$. Ogni chiusura è cubica e ha meno vertici
dell'input. Se un arco interno restasse ponte dopo la chiusura,
separerebbe due parti contenenti entrambe semiarchi. Le coppie
della chiusura starebbero interamente da un lato o dall'altro,
per cui le parti avrebbero due semiarchi ciascuna. Una delle parti,
con i due attacchi distinti, avrebbe nel grafo originale un taglio
di tre archi. È ciclica per il conteggio dei gradi. Infatti con
$v$ vertici e tre archi uscenti ha $(3v-3)/2$ archi interni, e
$v$ è dispari e almeno tre. L'altro lato del nuovo taglio contiene
il pezzo opposto e quindi un ciclo. Questo contraddice l'ipotesi.
Gli archi aggiunti stanno su cicli perché il pezzo è connesso.

Chiamiamo $U$ la sequenza con quattro colori uguali e chiamiamo
$A,B$ le sequenze con due colori distinti, appaiati rispettivamente
in $12|34$ e $14|23$. I colori delle due chiusure danno rispettivamente
un elemento di $\{U,A\}$ e uno di $\{U,B\}$. Se è disponibile $U$,
si prendono il colore comune e un altro colore. I quattro semiarchi
sono gli estremi di due cammini disgiunti della coppia. La planarità
permette solo uno dei due appaiamenti non incrociati. Scambiare i
colori su uno dei due cammini produce $A$ o $B$.

Ciascun lato ottiene così almeno due elementi di $\{U,A,B\}$.
Due sottoinsiemi di almeno due elementi di quel terzetto si
intersecano. Scegliamo il primo elemento comune in un ordine
fissato e utilizziamo le colorazioni registrate per raccordare
i pezzi. Dopo le quattro chiamate su grafi minori, bastano le
visite dei cammini di una coppia.

## 3. Cinque semiarchi

Supponiamo esclusi i tagli ciclici fino a quattro archi. Per un
taglio di cinque gli attacchi sono ancora distinti, perché
spostare una foglia di uno dei lati darebbe un taglio ciclico
di quattro archi. Ogni lato ha un numero dispari di vertici,
almeno cinque. Se ne ha esattamente cinque, ogni vertice è un
attacco e il lato connesso è un pentagono. Nel seguito entrambi
i lati hanno almeno sette vertici.

Per parità ogni sequenza dei cinque semiarchi ha molteplicità
$3,1,1$. La sua **firma** è la coppia degli indici dei colori
che compaiono una volta. Si identifica una famiglia di firme
con un grafo sui cinque indici. Un arco della famiglia significa
che abbiamo una colorazione con quei due colori singoli.

### Come ottenere firme da grafi più piccoli

Per ogni coppia adiacente dei cinque semiarchi si chiude il pezzo
unendo tale coppia con un arco e collegando i tre semiarchi
rimanenti a un nuovo vertice cubico. La chiusura è planare.
Un arco interno che restasse ponte partizionerebbe gli attacchi
in due e tre, oppure in zero e cinque. Il secondo caso darebbe
un ponte nel grafo originale. Nel primo il lato con due attacchi
ha un taglio originale di tre archi, con un ciclo per il conteggio
del §2. Anche in questo caso il lato opposto contiene un ciclo.
Gli archi aggiunti hanno percorsi alternativi attraverso il pezzo
connesso. Abbiamo quindi una chiusura valida su un grafo più
piccolo. La colorazione della chiusura ha lo stesso colore sulla
coppia collegata. I due indici singoli sono perciò fra i tre
indici consecutivi rimanenti.

Si fa una sesta chiusura collegando i cinque semiarchi, in ordine,
ai vertici di un nuovo pentagono. È più piccola dell'input perché
sostituisce un lato di almeno sette vertici con cinque. È priva
di ponti perché il nuovo pentagono collega tutti e cinque gli
attacchi e il pezzo è connesso. Nel pentagono un colore compare
su un solo arco interno e gli altri due su due archi ciascuno.
I quattro archi rimanenti alternano questi ultimi due colori.
I due semiarchi con colori singoli sono dunque agli estremi
dell'arco interno di colore unico, cioè sono adiacenti.
Ogni coppia adiacente può essere riprodotta da un pentagono
scegliendo quell'arco e alternando sugli altri quattro.

### Come ottenere altre firme con Kempe

Per una firma $\{i,j\}$ si prendono il colore singolo di $i$ e
quello ripetuto. I quattro semiarchi di quei due colori formano
gli estremi di due cammini disgiunti. Il cammino da $i$ termina
in uno dei due indici accanto a $i$ nell'ordine ciclico che
omette $j$, poiché l'appaiamento incrociato è impossibile.
Scambiare sul cammino sposta il colore singolo da $i$ a quell'indice.
La stessa operazione si può fare scambiando i ruoli di $i$ e $j$.

Si conserva una colorazione testimone per ogni firma e, per
ciascuna testimone, si eseguono queste due visite e si salvano le
eventuali nuove firme. Ci sono al massimo dieci firme per lato.
Al termine ogni vertice non isolato della famiglia di firme
ha almeno due vicini. Se ne ha esattamente due, questi sono
consecutivi nell'ordine ciclico ottenuto omettendo il vertice
stesso. Inoltre ogni tripletta di indici consecutivi contiene
un arco della famiglia, per come abbiamo colorato le cinque
chiusure con un arco e un vertice.

### Lemma delle dieci firme

Una famiglia con le ultime due proprietà ha almeno cinque
firme. Con esattamente cinque, è il ciclo delle coppie adiacenti
oppure quello delle coppie diagonali.

*Dimostrazione.* Due isolati possono sempre essere inclusi
nella stessa tripletta consecutiva dei cinque indici. Quella
tripletta resterebbe senza un arco. Se c'è un solo isolato,
rinominiamolo $4$. Le triplette contenenti $4$ impongono gli
archi $23$, $30$, $01$. Nel ciclo che omette $1$, il vicino
$0$ richiede anche il vicino $2$, perché $4$ è isolato.
Con questi quattro archi i due vicini di $0$ sono opposti
nell'ordine che omette $0$, e quelli di $3$ sono opposti
nell'ordine che omette $3$. Servono almeno i due archi
aggiuntivi $02$, $13$.

Se tutti gli indici sono non isolati, la somma dei gradi
è almeno dieci. Con esattamente cinque archi ogni grado è
due e la famiglia è un ciclo di lunghezza cinque. Se usa sia
lati sia diagonali, a un vertice si incontrano i due tipi.
Con una rotazione o una riflessione, e applicando la condizione
ai due vicini di quel vertice, questi archi sono $01$ e $02$.
Al vertice $2$ l'altro vicino deve essere $1$ o $4$. Il primo
caso darebbe un triangolo, quindi è $4$. Al vertice $4$ l'altro
vicino deve essere $1$ o $3$. Il primo caso darebbe un ciclo
di quattro, quindi è $3$. Per chiudere il ciclo serve $31$.
Ora i due vicini $4,1$ di $3$ sono opposti nell'ordine che
omette $3$, impossibile. Restano i due cicli uniformi.
$\square$

Le due famiglie dei pezzi devono avere una firma comune.
Se fossero disgiunte, ciascuna ne avrebbe esattamente cinque
e una sarebbe il ciclo delle diagonali. La chiusura a pentagono
ha già fornito a entrambe una coppia adiacente. Questo conclude
il raccordo usando soltanto le chiusure più piccole e gli
scambi lungo cammini. Il raccordo richiede al più dodici
colorazioni ricorsive delle chiusure. Una volta ottenute,
le visite di Kempe per ciascun lato sono al più venti.

Se un lato è un singolo pentagono, la chiusura a pentagono
del pezzo opposto ha la stessa dimensione dell'input. In
quel caso le cinque chiusure con arco e vertice sono ancora
più piccole. Il lemma riduce un eventuale blocco al caso
in cui tutte le firme ottenute sul pezzo esterno siano le
cinque diagonali. Per chiudere il pentagono bisogna ottenere
almeno una firma adiacente.

Le cinque diagonali passano anche il test di tutte le chiusure
più piccole del singolo pentagono. Una chiusura cubica a cinque
semiarchi con meno di cinque vertici aggiunge uno o tre vertici.
Ogni componente ammissibile ha almeno due semiarchi, altrimenti
la chiusura sarebbe sconnessa o introdurrebbe un ponte. Le
possibilità per le dimensioni delle interfacce sono quindi
$2+3$ oppure una sola interfaccia di cinque.

Nel primo caso il pezzo con due semiarchi è un arco diretto o
un digono. Il pezzo con tre è un vertice o un pezzo di tre
vertici che si contrae a un vertice con una riduzione di
triangolo o di digono. Il risultato permette qualunque coppia
di indici singoli fra i tre semiarchi della seconda interfaccia.
Fra tre indici del pentagono c'è sempre una diagonale. Nel
caso con una sola interfaccia, il pezzo è un cammino di tre
vertici. I due indici singoli si scelgono uno dai due
semiarchi di ciascun estremo. Le quattro scelte includono una
diagonale, perché i lati del pentagono non contengono un
$K_{2,2}$. Infine, per la condizione dei cammini di Kempe, da
una diagonale $\{i,j\}$ si può appaiare $i$ all'altro vicino
diagonale di $j$ nell'ordine che omette $j$. Lo scambio produce
una seconda diagonale. Lo stesso vale fissando $i$. Dunque
l'insieme astratto delle diagonali soddisfa entrambi i tipi di
condizione pur restando disgiunto dalle firme di un pentagono.

## 4. Il limite del solo bordo a sei semiarchi

Per sei semiarchi i colori hanno molteplicità pari. A meno di
rinomina ci sono 31 parole possibili. Si può imporre l'analogo
di due proprietà usate sopra.

1. Per ogni parola e ogni coppia di colori deve esistere un
   appaiamento non incrociato dei semiarchi della coppia tale che
   scambiare su qualunque sottoinsieme dei cammini conservi una
   parola della famiglia.
2. La famiglia deve avere una parola in comune con ciascuna
   chiusura planare che sia una foresta, oppure abbia al più un
   ciclo per componente e al più sei nuovi vertici. Ogni
   componente della chiusura ha almeno due semiarchi.

La seconda proprietà è una condizione di induzione se entrambi
i pezzi hanno più di sei vertici e il grafo è privo dei tagli
ciclici più corti pertinenti. Queste chiusure ricollegano
qualunque ponte del pezzo aperto, salvo se le sue due parti
suddividono le componenti della chiusura senza dividerne i
semiarchi. In tal caso la parte con meno semiarchi ne ha zero,
due o tre. Questo darebbe un ponte o un taglio ciclico originale
di ampiezza tre o quattro. Una parte con tre attacchi distinti
ha un numero pari di vertici di almeno quattro, quindi è
ciclica per il conteggio dei gradi. Ogni ponte nella sola
chiusura ha semiarchi da entrambe le parti e viene ricollegato
dal pezzo connesso. Infatti una parte con un solo arco uscente
avrebbe più di un ciclo, per cubicità e assenza di cappi.

Le due proprietà, da sole, permettono tuttavia famiglie astratte
disgiunte. Ecco un certificato. Le parole sono normalizzate
assegnando $1,2,3$ ai colori nell'ordine in cui compaiono.

| Famiglia | Parole |
|---|---|
| I | 111111, 111122, 112211, 112222, 112332, 121323, 121332, 122133, 122313, 123123, 123132, 123213, 123231, 123321 |
| II | 111212, 111221, 112121, 112233, 112323, 121112, 121211, 121222, 121233, 122111, 122212, 122221, 122331, 123312 |

Per verificare la prima proprietà, si elencano gli appaiamenti
non incrociati di zero, due, quattro o sei punti. Per ciascuna
coppia, almeno uno degli appaiamenti di ogni parola ha tutti i
risultati degli scambi nella famiglia di partenza.

Per la seconda proprietà si enumerano le partizioni non incrociate
dei sei semiarchi fra le componenti della chiusura. Un componente
ad albero è determinato scegliendo un semi-arco radice e un albero
binario ordinato sui semiarchi rimanenti. Un arco di raccordo
senza nuovi vertici è il caso a due semiarchi. Un componente
uniciclico si ottiene suddividendo i suoi semiarchi in intervalli
ciclici non vuoti e attaccando a ciascun vertice del ciclo un
albero radicato sul corrispondente intervallo. Si usano i tre
valori non nulli di $\mathbb F_2^2$. Il valore su un arco di
albero è la somma sulle foglie discendenti. Sul ciclo basta
provare i tre valori iniziali e propagare la somma ai vertici.
Si accettano le parole senza alcuno zero. Fra i supporti ottenuti
ci sono 41 insiemi minimali per inclusione. Le due famiglie in
tabella incontrano ciascuno di essi. Il certificato riguarda
queste condizioni combinatorie. Per trasformarlo in un
controesempio fra grafi reali occorrerebbe realizzare le due
famiglie con pezzi piani.

Con lo stesso test, il supporto di un esagono e quello di due
pentagoni adiacenti lasciano ciascuno una famiglia astratta
esterna disgiunta. Per l'esagono basta confrontare le chiusure
ad albero, che aggiungono al massimo quattro vertici. Per i
due pentagoni si possono includere le chiusure con cicli del
test precedente. Per questi blocchi la sola parola sul bordo
e le condizioni qui verificate lasciano quindi un caso aperto.
Una prova può cercare informazioni geometriche sulle connessioni
fra le tre coppie, o un blocco diverso.

## 5. Due ricostruzioni per raccordo

**I due esagoni della v1.** Applichiamo il §2 all'input in cui la fusione diretta
fra esagoni è bloccata. Con i vertici numerati come nel §6
della v2, il taglio ciclico in ordine di frontiera è
$18$–$19$, $16$–$17$, $2$–$15$, $1$–$6$. Taglia un pezzo
di quattro vertici e uno di sedici. Il primo arco è proprio
quello della fusione bloccata.

Ho ricostruito da Theta le quattro chiusure, due per pezzo.
Sul pezzo di sedici vertici si hanno sette passi per
chiusura, su quello di quattro un passo. Le colorazioni
più semplici da raccordare danno $U$ su entrambi i lati con
l'appaiamento $12|34$. Basta una permutazione dei colori su
un pezzo. Il risultato ha tre colori distinti in ciascuno
dei venti vertici del grafo originale. Qui il taglio offre
una seconda ricostruzione concreta oltre alla traccia
alternativa e alla correzione a più cammini della v2.
[Numerazione dell'esempio in v2](reconstruction_from_theta-v2.md#6-scegliere-una-traccia-compatibile)

**Due dodecaedri raccordati attorno a un pentagono.** Si rimuove
un pentagono da ciascuno, conservando i cinque semiarchi,
e si congiungono i due bordi in ordine ciclico. Il taglio
separa due pezzi da quindici vertici. Ho verificato la
ricostruzione da Theta per tutte le dodici chiusure del §3,
cinque con un arco e un vertice e una a pentagono per parte.
Dopo gli scambi su cammini si ottengono tutte e dieci le firme
su entrambi i lati. Raccordando per la firma $\{0,1\}$ si
verifica una colorazione di Tait sui trenta vertici.

## 6. Nel nucleo un solo mezzo scambio può già essere insufficiente

Il seguente cubico piano ha 24 vertici. Si prendono tre cicli
disgiunti con questi ordini.

| Ciclo | Ordine dei vertici |
|---|---|
| Centrale | $1,2,3,11,12,23,16,17,18,19,6,7$ |
| Esagono interno | $0,4,13,14,15,5$ |
| Esagono esterno | $9,10,22,21,20,8$ |

Si collegano i vertici in posizione pari del ciclo centrale,
partendo da zero, ai vertici dell'esagono interno nello stesso
ordine. Si collegano quelli in posizione dispari
all'esagono esterno. Le altre dodici facce sono pentagoni.

**Il grafo appartiene al nucleo.** Il suo ciclo più corto ha
lunghezza cinque. Un ciclo che usa un solo esagono e due
archi di collegamento deve percorrere almeno un lato di
quell'esagono e due del ciclo centrale. Un ciclo con più
archi di collegamento deve alternarli almeno con altrettanti
archi di ciclo.

In un taglio di ampiezza al più cinque, al massimo due dei
tre cicli possono avere vertici su entrambi i lati, poiché
ciascuno contribuirebbe almeno due archi. Se nessuno è
diviso, separare un esagono dal ciclo centrale costa già
sei archi. Se è diviso solo un ciclo e gli altri due sono
dallo stesso lato, l'altro lato è aciclico. L'unico caso
con un solo ciclo diviso e gli altri su lati opposti
che può costare meno di sei archi di collegamento è
quello con i due esagoni interi e separati. Per evitare
tagli sugli archi di collegamento, il ciclo centrale
dovrebbe essere assegnato ai lati in modo alternato.
Con $r$ archi di collegamento tagliati si cambiano $r$
assegnazioni, e gli archi del ciclo centrale tagliati
sono almeno $12-2r$. Con $r\le3$ questo supera il limite
di cinque archi complessivi, e per $r\ge4$ mancherebbe
spazio per i due archi del ciclo centrale.

Se sono divisi due cicli, resta al massimo un arco di
collegamento nel taglio. Due esagoni divisi con ciclo
centrale intero ne richiedono almeno due. Se sono divisi
un esagono e il ciclo centrale, consideriamo il lato
senza l'altro esagono. I suoi vertici del ciclo centrale
sono un solo intervallo e includono al massimo un vertice
collegato all'esagono intero, perché ogni tale vertice
consuma un arco di collegamento. Se non ce n'è nessuno,
il lato contiene al più un vertice del ciclo centrale e
al più due dell'esagono diviso. Altrimenti i collegamenti
all'esagono diviso devono tutti restare entro i lati.
L'intervallo centrale ha al più tre vertici e l'esagono
diviso ne dà al più due. Se il lato è ciclico dev'essere
il pentagono formato da tre vertici centrali consecutivi
e dai due vertici di esagono adiacenti ai loro estremi.
È dunque un taglio ciclico triviale di cinque archi.

**Ogni avvio ammissibile ha una colorazione ridotta incompatibile
con il mezzo scambio diretto.** I lati degli esagoni separano
facce di parità opposta. Restano i dodici archi del ciclo
centrale e i dodici archi di collegamento, ciascuno fra due
pentagoni. Ruotare di una posizione il ciclo centrale e
scambiare i due esagoni induce una simmetria che è transitiva
separatamente su questi due tipi di archi. Basta quindi
esibire un certificato per un arco di ciascun tipo.

| Arco cancellato | Sostitutivi | Cicli della coppia di lavoro nel grafo ridotto |
|---|---|---|
| 0–1 | 4–5 e 2–7 | $(2,9,8,7)$ da $2$, $(3,4,5,6,19,20,21,22,10,11)$ da $3$, $(12,13,14,15,18,17,16,23)$ da $2$ |
| 1–2 | 0–7 e 3–9 | $(0,4,13,12,23,22,21,20,8,7)$ da $1$, $(3,11,10,9)$ da $3$, $(5,6,19,18,17,16,14,15)$ da $1$ |

Nella prima riga si alternano $2,3$ sui cicli e si assegna
$1$ a tutti gli altri archi. Nella seconda si alternano $1,3$
e si usa $2$ sugli altri archi. Il valore indicato dopo ogni
ciclo è quello del suo primo arco. In entrambi i casi i due
sostitutivi hanno colori distinti, quindi la coppia è forzata,
e si trovano su cicli distinti.

Enumerando le colorazioni ridotte a meno di permutazione,
nella prima classe di avvii 12 su 14 passano il test diretto
e nella seconda 14 su 19. Per tutte le colorazioni rimanenti
ho verificato uno scambio di Kempe intero che prepara il mezzo
scambio. Ho verificato anche una traccia completa. Questo
esempio esclude il lemma di un avvio sempre diretto anche se
si restringe il problema al nucleo. Lascia utilizzabile un
avvio con una fase di preparazione.

## 7. Controlli su tracce intere

La ricerca esatta della v2 è stata estesa con il generatore
plantri fornito nel repository. Per ciascun ingresso si cercano
insieme una colorazione di Tait e una traccia con proiezioni a
una coppia. Si controllano gli archi con gli identificativi
del multigrafo, la parità dei marcatori, la sicurezza delle mosse
e la colorazione a tutti gli stati del certificato. Il criterio
è lo stesso della v2. La ricerca usa le due possibili scelte
di tratti su ogni ciclo marcato. Nella variante più stretta
si lasciano come sono i cicli senza marcatori.

| Classe enumerata | Vertici primali | Grafi | Tracce complete trovate |
|---|---:|---:|---:|
| Duale semplice, ordine 12 | 20 | 7.595 | 7.595 |
| Duale semplice, ordine 13 | 22 | 49.566 | 49.566 |
| Duale 4-connesso, ordine 15, variante più stretta | 26 | 6.244 | 6.244 |
| Duale 5-connesso, ordini 12–22, variante più stretta | 20–40 | 930 | 930 |
| Di cui interamente nel nucleo dei §§1–3 | 20–40 | 776 | 776 |

In queste enumerazioni non ci sono stati casi interrotti per
esaurimento del limite di ricerca. Le prime due aggiungono
57.161 grafi ai 1.555 della v2. Il test di esistenza parte dalle
possibili colorazioni dell'input. La colorazione trovata può
essere riprodotta dal Theta terminale sul certificato, per la
reversibilità delle proiezioni. L'esistenza di certificati su
queste taglie lascia aperta una selezione che funzioni su
qualsiasi input senza consultare una colorazione del grafo
originale. I 776 nuclei sono i grafi per cui, nel duale
5-connesso, nessun ciclo di lunghezza cinque separa almeno
due vertici per lato.
[Brinkmann e McKay, generazione con plantri](https://users.cecs.anu.edu.au/~bdm/plantri/)

## 8. Il problema che resta alle onde

Il risultato dei §§1–3 dà una riduzione per induzione. Si
cerca prima un taglio ammesso, si ricostruiscono le chiusure
più piccole e si raccordano i pezzi. Se manca un taglio ammesso,
serve il risolutore per il nucleo. Perciò una procedura a onde
garantita sul nucleo completerebbe un metodo deterministico
per tutte le mappe in esame. Le chiusure usano ricorsivamente
la procedura generale, sempre su grafi di ordine strettamente
minore. Il risultato sui separatori corti discende dai raccordi
dimostrati sopra.

Questo procedimento produce un albero di ricostruzione con
tracce a onde alle foglie. Per ottenere una singola traccia v8
sul grafo intero serve ancora un teorema di attraversamento
delle interfacce. In un incollaggio lungo un taglio a due, per
esempio, due facce incidenti agli archi di chiusura di lunghezze
$p,q$ diventano una faccia di lunghezza $p+q$. Una mossa locale
fra due triangoli può diventare una fusione fra un esagono e
un triangolo, esclusa come avvio dalla v8. Il raccordo dei colori
da solo non certifica l'ammissibilità globale delle mosse.

Nel nucleo rimangono i pentagoni elementari. Un obiettivo preciso
è trovare una configurazione inevitabile vicina a uno di essi
che costringa l'esterno a produrre una firma adiacente, o che
dia un diverso blocco con un inverso certificato. È anche il
punto in cui occorre collegare la scelta strutturale dell'onda
alla geometria dei cammini di Kempe. I risultati sui tagli a
cinque e sei indicano quali condizioni di frontiera sono già
sufficienti e dove i soli colori dei semiarchi lasciano
informazioni da recuperare.
