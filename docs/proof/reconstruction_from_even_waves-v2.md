# Reinserimento sulla traccia delle onde pari

La [riduzione a Theta](wave_to_theta_only_even_waves-v1.md) fissa la traccia.
Qui studiamo l’inverso di una riduzione $G\to H$ partendo da una
colorazione di Tait qualsiasi di $H$. Il digono si ripristina con la [regola già dimostrata nella
v1](reconstruction_from_theta-v1.md#3-reinserimento-di-un-digono). Per una
fusione singola ordinaria indichiamo con $e$ lo spigolo cancellato e con
$p,q$ i due sostitutivi da suddividere nel verso inverso.

La garanzia per il reinserimento si estende ai passi in cui $H$ è
bipartito, è un prisma, o si scompone lungo tagli di due o tre spigoli in
pezzi di questi tipi o copie di $K_4$. L’obiettivo è una dimostrazione
autonoma di ogni passo inverso, a partire dalla colorazione ereditata.
[Passo di induzione attraverso tagli ciclici corti](reconstruction_from_even_waves-v3.md)

## 1. Il caso bipartito

**Proposizione.** Se il cubico piano ridotto $H$ è bipartito, qualunque
sua colorazione di Tait permette di ripristinare $e$ con una successione
finita di scambi interi di Kempe seguita da un mezzo scambio.

*Dimostrazione.* Il Teorema 5 di Diwan dà un 2-fattore di $H$ con i due
spigoli prescritti $p,q$ sulla stessa componente. Il risultato vale
anche se si prescrivono due spigoli che non siano su una faccia comune.
Per bipartizione ogni ciclo del fattore ha lunghezza pari. Alterniamo due
colori sui cicli e assegniamo il terzo al matching complementare.
Otteniamo una colorazione di Tait in cui $p,q$ sono sullo stesso ciclo
bicolore. Per la connettività di Kempe dei cubici piani bipartiti, la
colorazione ereditata può essere trasformata in questa con scambi interi.
Suddividiamo $p,q$ e facciamo il mezzo scambio su uno dei due tratti fra
i marcatori. Il terzo colore va allo spigolo ripristinato. $\square$
[Diwan, Teorema 5](https://arxiv.org/pdf/2110.12584#page=14) ·
[Belcastro e Haas, Corollario 4.3](https://arxiv.org/pdf/1209.1730#page=11)

I risultati comprendono i cubici con spigoli paralleli. Si può anche
trattare il digono a parte. Se il suo sostitutivo appartiene al fattore,
lo si espande in un cammino che usa uno dei paralleli. Se il sostitutivo
è nel matching, i due paralleli formano un ciclo del fattore. Nel verso
degli scambi, le due colorazioni del digono che estendono una stessa
colorazione ridotta sono collegate dallo scambio sul digono. Gli altri
cicli si sollevano seguendo il cammino registrato.
[Robert, Teorema 2.14](https://arxiv.org/pdf/1312.0361#page=10)

Fissando un ordine per colori, spigoli e cicli, anche una visita
sistematica della classe di Kempe è un procedimento deterministico.
La proposizione ne garantisce l’arresto alla prima colorazione con un
ciclo comune. Il test usa gli ID degli spigoli, compresi i paralleli.

## 2. Raccordo attraverso due o tre spigoli

Per un cubico colorabile consideriamo insieme queste due proprietà.

1. Tutte le colorazioni di Tait appartengono alla stessa classe di Kempe.
2. Per qualunque coppia di spigoli esiste una colorazione di Tait in cui
   i due spigoli sono sullo stesso ciclo bicolore.

Un taglio ciclico minimo di due o tre spigoli separa due pezzi aperti.
Li chiudiamo con uno spigolo nel caso a due, con un nuovo vertice e tre
spigoli nel caso a tre. Qui bastano i tagli con entrambi i lati connessi.
Per parità, i due spigoli del primo tipo di taglio hanno lo stesso
colore. I tre spigoli del secondo tipo hanno colori distinti. Si può
quindi riportare una colorazione del grafo sui pezzi chiusi e raccordare
colorazioni dei pezzi permutando i colori ai punti di attacco.
[Chiusure planari senza ponti](reconstruction_from_theta-v3.md#1-condizioni-di-raccordo)

### Raccordo delle classi di Kempe

Un ciclo di due colori attraversa il taglio su zero o due spigoli. Nel
secondo caso si divide in un cammino per lato, che si richiude usando la
chiusura del pezzo. Ogni scambio globale proietta quindi a scambi interi
sui pezzi interessati.

Nel verso opposto, supponiamo di avere sui due pezzi una colorazione
iniziale e una finale nella stessa classe per pezzo, con i colori sul
taglio di nuovo compatibili. Con una permutazione globale iniziale si
allineano i colori del taglio a quelli finali. Su ogni pezzo si può poi
trasformare la sua colorazione mantenendo fissa la chiusura. Infatti, se
uno scambio di una sequenza attraversa la chiusura, si scambiano invece
tutti gli altri cicli della stessa coppia e si rinominano i colori nelle
mosse successive. Questo ha l’effetto dello scambio prescritto composto
con la permutazione globale della coppia. Nel taglio a due, alla fine può
restare da permutare i due colori diversi da quello della chiusura.
Anche quella permutazione è una sequenza di scambi che evita la
chiusura. Nel taglio a tre i tre colori fissati determinano già i nomi.

Gli scambi che evitano la chiusura si eseguono direttamente sul pezzo
aperto. Dunque la classe globale corrisponde al prodotto delle classi
ereditate sui due pezzi, allineando i colori di frontiera. In particolare,
la proprietà 1 si conserva. [Belcastro e Haas, Teoremi 3.1 e 3.8](https://arxiv.org/pdf/1209.1730#page=10)

### Raccordo di un ciclo con due spigoli prescritti

Se entrambi gli spigoli sono nello stesso pezzo, basta cercare il ciclo
nel suo grafo chiuso. Uno spigolo prescritto del taglio è rappresentato
dallo spigolo di chiusura corrispondente. Un ciclo che interessa la
chiusura si prolunga nell’altro pezzo lungo il solo cammino della sua
coppia fra i due attacchi. Questo vale anche quando i due spigoli
prescritti del taglio a due hanno la stessa rappresentazione.

Se gli spigoli prescritti sono interni a pezzi diversi, le condizioni
esatte sono le seguenti.

- **Taglio di due.** Su ciascun lato deve esserci un ciclo che contiene
  lo spigolo prescritto e quello di chiusura. Si allineano per permutazione
  il colore della chiusura e l’altro colore della coppia. I due cicli
  chiusi diventano cammini e insieme formano il ciclo richiesto.
- **Taglio di tre.** Numeriamo gli attacchi $1,2,3$ sul taglio. Su ciascun
  lato si raccolgono le coppie di attacchi che possono stare con lo
  spigolo prescritto sullo stesso ciclo. Si deve trovare una coppia comune
  alle due liste. La stessa coppia è anche necessaria, perché un ciclo
  bicolore che attraversa il taglio usa quei due attacchi su entrambi i lati.

Le condizioni valgono anche limitando le due ricerche alle classi di Kempe
ereditate dalla colorazione corrente. Si possono quindi cercare i cicli
nei pezzi chiusi e raccordarli usando le coppie di attacchi, anziché
enumerare le combinazioni delle colorazioni globali. Per un taglio a
tre, la proprietà 2 di un pezzo fa sì che ciascuno dei tre attacchi
compaia in almeno una coppia disponibile. Servono almeno due delle tre
coppie. Le due liste si intersecano e la proprietà 2 si conserva.

### Pezzi per cui la prova si chiude

I cubici bipartiti piani hanno le due proprietà per il §1. Anche $K_4$
le ha, perché le tre classi di colore sono i tre matching perfetti e
ogni coppia di colori forma un ciclo passante per i quattro vertici.

I prismi hanno una sola classe di Kempe. Per l’altra proprietà,
consideriamo un prisma su due cicli di lunghezza $m$. Togliendo dalle
due basi le copie di uno stesso lato e usando i pioli ai suoi due
estremi si forma un ciclo hamiltoniano. Si può scegliere il lato rimosso
per conservare due lati prescritti delle basi, oppure un lato e un
piolo, oppure due pioli consecutivi. Per due pioli non consecutivi, con
$m\ge5$, si usa un ciclo sulle colonne dell’intervallo più corto fra
i pioli e un secondo ciclo sulle colonne complementari, che sono almeno
due. Entrambi sono pari. Il caso $m=4$ è già bipartito.
[Belcastro e Haas, Teorema 5.1](https://arxiv.org/pdf/1209.1730#page=15)

Per induzione sui pezzi, un grafo ridotto ottenuto raccordando questi
tipi lungo tagli di due o tre spigoli permette sempre la preparazione
seguita dal mezzo scambio, per qualunque colorazione ereditata.
L’espansione di un vertice in un triangolo è il caso del raccordo col
$K_4$ lungo tre spigoli.

## 3. Una riduzione ausiliaria che preserva la colorazione ereditata

Si può cercare il ciclo comune anche riducendo un quadrato facciale di
$H$ che evita $p,q$ sui suoi quattro lati. I colori sui quattro spigoli
uscenti, in ordine ciclico, sono tutti uguali oppure hanno due coppie
adiacenti di colori uguali. Per parità, l’unica altra possibilità sarebbe
la disposizione alternata. In quella disposizione ogni lato del
quadrato dovrebbe avere il terzo colore, in conflitto con la colorazione
propria ai vertici del quadrato.

Si toglie il quadrato e si ricuciono a coppie le uscite adiacenti di
uguale colore. Il grafo più piccolo eredita la colorazione e si
trasportano $p,q$, sostituendo un eventuale spigolo uscente col suo
raccordo. Se un ciclo usa un solo raccordo, si prolunga lungo l’unico
cammino dei suoi due colori che unisce i relativi attacchi. Se usa
entrambi, con raccordi di colori diversi i due lati fra attacchi di
colore diverso hanno il terzo colore. I percorsi del ciclo usano quindi
i due lati che rispettano le coppie della ricucitura. Con raccordi dello
stesso colore, uno scambio sul quadrato, se necessario, sceglie quale
delle due coppie di lati opposti forma quei percorsi. I colori delle
uscite restano fissi durante questo scambio.

Si possono quindi sollevare gli scambi interi di una soluzione trovata
sul grafo ricucito e alla fine sollevare il ciclo comune ai marcatori.
Questa è una riduzione ausiliaria per preparare l’inverso sullo stesso
$H$. Per un grafo ricucito che si separa in più componenti, il criterio
richiede che le due rappresentazioni stiano nella stessa componente.
[Sollevamento dei cicli attraverso un quadrato in Robert, Teorema 2.14](https://arxiv.org/pdf/1312.0361#page=10)

## 4. Controlli

- Sul grafo `graph6` ``KsP`__HB?E?F``,
  lo spareggio per ID della riduzione dalla faccia massima produce cinque
  fusioni. Al reinserimento della seconda fusione, il ridotto ha otto
  vertici ed è bipartito. I due sostitutivi sono $6$–$3$ e $9$–$4$.
  Dalla colorazione ricevuta da Theta sono serviti due scambi interi su
  cicli di lunghezza quattro prima del mezzo scambio. Tutti e cinque i
  reinserimenti sono stati verificati.
- Per otto grafi ottenuti raccordando cubi, prismi pentagonali e copie di
  $K_4$ lungo tagli di due o tre spigoli, ho enumerato le colorazioni a
  meno di rinomina. In ciascun grafo ho verificato la singola classe di
  Kempe e il ciclo comune per tutte le coppie di spigoli. Per il quadrato
  ho verificato le 18 colorazioni locali etichettate e il sollevamento per
  tutte le coppie di colori e tutte le ricuciture compatibili.
- Per i 138 cubici piani triconnessi con due facce dispari nel censimento
  `plantri -d -g` fino a 20 vertici, ho enumerato le classi di Kempe e le
  coppie di spigoli su una stessa faccia pari. Nella verifica finita ogni
  classe conteneva una preparazione per ogni coppia. Un grafo aveva più
  classi. Questo lascia aperta una dimostrazione per il caso di due facce
  dispari, anche quando il criterio della classe unica è inapplicabile.
