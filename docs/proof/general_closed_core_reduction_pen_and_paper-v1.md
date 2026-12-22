# Riduzione del nucleo chiuso, versione carta e penna

Il candidato è un’induzione sul numero di vertici. Si prova a togliere
un pentagono e scambiare colori all’esterno, oppure a togliere due pentagoni
adiacenti e identificare i loro due vicini comuni. La seconda mossa dà
un’identità di conteggio valida per qualunque dimensione. Resta da dimostrare
che nel nucleo chiuso esista sempre una scelta che permette il reinserimento.

Si lavora sul duale piano. I passi induttivi per il grado al più quattro,
le facce non triangolari e i separatori corti sono quelli dei §§1–3 della
versione precedente. Rimane una triangolazione semplice $T$ della sfera,
di grado minimo cinque, in cui ogni ciclo di lunghezza al più cinque ha
al più un vertice interno da uno dei due lati. I triangoli sono tutti
facce, poiché un triangolo con un solo vertice interno darebbe a quel
vertice grado tre. Per Eulero, $\sum_{v\in V(T)}(6-d(v))=12$, quindi
esiste almeno un vertice di grado cinque. Per assurdo, in un minimo
controesempio si possono colorare tutti i grafi piani con meno vertici.
[Passi induttivi sui separatori](general_closed_core_reduction-v1.md)

## 1. Un pentagono

Si toglie un vertice $v$ di grado cinque. Il suo bordo in $T-v$ è un
ciclo senza corde $q_0q_1q_2q_3q_4$. Una colorazione con tre colori sul
bordo si estende subito a $v$. Chiameremo cattivi gli altri schemi. A
meno di rinomina, ciascuno ha forma $B_i=(a,b,a,c,d)$ a partire da $q_i$,
con gli indici modulo cinque. Scriviamo $0,1,2,3,4$ per le cinque posizioni
a partire da $q_i$.

Se manca il cammino $bc$ fra $1$ e $3$, si scambia $b,c$ nella
componente di $1$. Sul bordo scompare $b$. Lo stesso vale se manca
il cammino $bd$ fra $1$ e $4$. Chiamiamo **bloccato** il caso in cui
entrambi i cammini esistono.

**Mosse in uno stato bloccato.** Le componenti di Kempe che incontrano
il bordo hanno esattamente queste intersezioni. Le parentesi separano
le componenti per una stessa coppia di colori.

| Colori | Intersezioni con il bordo |
| --- | --- |
| $ab$ | $(0,1,2)$ |
| $bc$ | $(1,3)$ |
| $bd$ | $(1,4)$ |
| $cd$ | $(3,4)$ |
| $ac$ | $(0),\ (2,3)$ |
| $ad$ | $(0,4),\ (2)$ |

Gli archi del bordo riuniscono $0,1,2$, $3,4$, $2,3$ e $0,4$
nelle rispettive coppie. I due cammini bloccanti danno le righe $bc$
e $bd$. Il cammino $bd$ separa $0$ da $2$ per i colori complementari
$ac$. Simmetricamente il cammino $bc$ li separa per $ad$.

Per una coppia con una sola componente sul bordo, scambiarla equivale,
a meno di rinomina globale, a scambiare tutte le componenti interne di
quella coppia. Se le componenti sul bordo sono due, uno scambio sulla
seconda equivale a uno sulla prima seguito dagli scambi interni.
Restano quindi due mosse sul bordo, oltre agli scambi sulle componenti
disgiunte dal bordo. Scambiare $ad$ nella componente di $2$ porta a
$B_{i+2}$. Scambiare $ac$ nella componente di $0$ porta a $B_{i-2}$
ed è la mossa inversa sul nuovo settore dopo la rinomina dei colori.

**Dove cercare uno scambio interno.** Per due coppie complementari
$ab$ e $cd$, ogni faccia limitata del sottografo indotto da $c,d$
contiene esattamente una componente $ab$ disgiunta dal bordo. Infatti
ogni triangolo contiene un vertice $a$ o $b$ e, passando fra triangoli
attraverso un arco che non è $cd$, si prosegue nella stessa componente
$ab$. Questo collega tutti i vertici $a,b$ della faccia limitata.
Dalla faccia illimitata si può invece proseguire fino a un arco del
bordo con almeno un estremo $a$ o $b$. Le componenti interne $ab$
corrispondono quindi alle facce limitate di $cd$, il cui numero
è il rango ciclico di quel sottografo.

Nella colorazione di Tait duale, gli archi che attraversano i lati
fra le due coppie di colori formano cammini e cicli bicolori. I
cammini terminano sul bordo del disco. Ogni ciclo chiuso separa
una regione interna, che corrisponde a una componente su cui si
può scambiare senza modificare il bordo.

Se tutte le colorazioni di $T-v$ sono cattive, sono anche tutte
bloccate. Le due mosse inverse mettono in biezione i cinque settori
$B_i$, che hanno pertanto lo stesso numero $m_v$ di colorazioni a
meno di rinomina.

**Un criterio sufficiente.** Si identifichino $q_i,q_{i+2}$ in $T-v$
e sia $N_i$ il numero di colorazioni del quoziente a meno di rinomina.
Sciogliendo l’identificazione si ottiene un bordo estendibile oppure
uno stato $B_i$. Si ruota finché compare uno stato sbloccato. Se la
rotazione prosegue indefinitamente, la mossa inversa implica che lo
stato iniziale è già su un’orbita periodica. A ogni quinto passo si
torna nel settore $B_i$. La v4 dimostra che un’orbita del genere ha
un numero pari di visite a quel settore, almeno quattro. Quindi,
se $1\le N_i\le3$, ogni colorazione del quoziente permette il
reinserimento dopo al più $5N_i$ rotazioni e uno scambio finale.
Se $N_i$ è dispari, almeno una colorazione del quoziente permette
il reinserimento, perché le orbite periodiche coprono un numero
pari di colorazioni del settore.
[Conteggio dei periodi](reconstruction_from_even_waves-v4.md#4-conseguenze-per-il-pentagono-e-per-lo-spigolo-reinserito)

### Limite dei rimpiazzi nel pentagono

Si disegnano dentro il buco le aggiunte e le eventuali diagonali
da contrarre, mantenendo gli spigoli di bordo e senza incroci.
Si richiede che, dopo le contrazioni, il grafo abbia meno vertici
di $T$. Ogni rimpiazzo di questo tipo ammette localmente uno schema $B_i$.

- Senza identificazioni il conto dei vertici esclude nuovi vertici.
  Al più due diagonali possono essere aggiunte. Si ripete il colore
  agli estremi di una diagonale rimasta libera e si usano altri tre
  colori sulle posizioni residue.
- Con identificazioni, al più una coppia del bordo può essere fusa.
  Tre vertici comprendono sempre una coppia adiacente in un pentagono,
  e due diagonali disgiunte del pentagono si incrociano. Contraendo
  l’unica diagonale si ottengono un digono e un triangolo del buco
  con il solo vertice fuso in comune. Si dà lo stesso colore solo
  alla coppia fusa. Il conto consente al più un nuovo vertice,
  che cade in una delle due regioni e vede al più tre colori.

Anche il solo controllo degli incroci fra componenti di coppie
complementari ammette un insieme costituito dalle cinque $B_i$. Per
ciascuna delle tre partizioni dei quattro colori in coppie si prendono
le intersezioni della tabella. Sono partizioni non incrociate. Gli
scambi su qualunque loro combinazione, a meno di rinomina, producono
solo $B_i$, $B_{i+2}$ o $B_{i-2}$. Questo spiega perché un rimpiazzo
locale di questo tipo e il solo schema del bordo lasciano un caso da
trattare con informazioni ulteriori sull’esterno.

## 2. Due pentagoni adiacenti

Siano $u,v$ due vertici di grado cinque uniti da uno spigolo. I loro
unici vicini comuni $x,y$ sono i terzi vertici dei due triangoli
sullo spigolo. Un ulteriore vicino comune darebbe un triangolo
separatore. Anche $xy$ è assente, perché un $K_4$ con altri vertici
attorno avrebbe un triangolo separatore. Tolti $u,v$, il buco ha
sei vertici distinti in ordine $x,p,q,y,r,s$. Il vertice $u$ vede
$x,p,q,y$ e $v$ vede $y,r,s,x$.

Si identifica $x$ con $y$ lungo una diagonale del buco. Il grafo piano
$K$ così ottenuto ha $|V(T)|-3$ vertici. Chiamiamo $w$ il vertice fuso.
Nel buco rimangono i triangoli $wpq$ e $wrs$. Qualunque colorazione di
$K$ assegna tre colori a ciascuno di essi. Dopo avere sciolto
l’identificazione, $u$ e $v$ hanno ciascuno un solo colore ammissibile,
quello mancante nel proprio triangolo. Ne segue il criterio esatto

$$
\text{la colorazione di }K\text{ si estende a }T
\quad\Longleftrightarrow\quad
\{c(p),c(q)\}\ne\{c(r),c(s)\}.
$$

Se le due coppie coincidono e il colore mancante è $d$, basta separare
uno dei due colori ripetuti. Per esempio, se $c(p)=c(r)=b$ e $p,r$
stanno in due componenti $bd$ distinte, scambiare sulla componente
di $p$ rende diversi i colori mancanti. Per bloccare gli scambi
che evitano il colore di $w$, i due vertici di ciascun colore ripetuto
devono essere collegati da un cammino che usa quel colore e $d$.
I due cammini possono incontrarsi su un vertice di colore $d$.

**Identità di conteggio.** Sia $b_v(u)$ il numero di colorazioni di
$T-v$, a meno di rinomina, in cui $c(x)=c(y)$ e il bordo di $v$ usa
quattro colori. Allora $b_v(u)=b_u(v)$. Infatti ogni colorazione di $K$
torna in modo unico a $T-v$ e a $T-u$ con $c(x)=c(y)$. In entrambi i
casi, il pentagono ancora assente si può reinserire direttamente
esattamente quando i due colori mancanti sono distinti. Si contano
perciò le stesse colorazioni di $K$ da entrambi i lati. In un minimo
controesempio $b_v(u)=m_v$ e $b_u(v)=m_u$. Il numero $m_v$ è dunque
costante su ogni componente connessa dei vertici di grado cinque.
È pari e almeno quattro per il conteggio dei periodi della v4.
[Conteggio dei periodi](reconstruction_from_even_waves-v4.md#4-conseguenze-per-il-pentagono-e-per-lo-spigolo-reinserito)

**Effetto di un giro.** Sempre in un minimo controesempio, si conserva
la colorazione di $K$ e si reinserisce solo $u$. Nel bordo di $T-v$
compaiono i lati $xu$ e $uy$. I loro triangoli esterni hanno terzi
vertici $p,q$. Dopo cinque rotazioni i colori del bordo tornano
uguali, e ciascuno di $p,q$ passa all’altro dei due colori consentiti
dai colori di $x,u,y$. In $K$ si ottiene dunque una biezione
che scambia l’ordine dei colori di $p,q$ e lascia fissi quelli di $r,s$.
I due ordini dei colori sulle coppie hanno la stessa molteplicità.
[Effetto del ritorno sui triangoli di bordo](reconstruction_from_even_waves-v4.md#2-ogni-giro-cambia-i-cinque-triangoli-sul-bordo)

## 3. Verifiche e passo aperto

- In una triangolazione internamente 6-connessa di 25 vertici, la mossa
  $B_i\to B_{i+2}$ torna alla stessa colorazione dopo 20 passi a meno di
  rinomina. Entrambi i cammini bloccanti sono presenti in tutti i 20
  stati. Nell’orbita completa la distanza minima da uno stato estendibile
  è tre, contando dalla colorazione iniziale. Il grafo in formato graph6
  è `X|fIID@WH_a@E@B?__GK@?_CB?GB?G@?C?{@?@wG?@o_?@N??Bp`. Si toglie
  il vertice 14, il bordo è $(5,13,21,22,15)$ e la colorazione iniziale
  per ordine di vertice è `1230201301213153021230213`, dove $5$ marca
  il vertice tolto.
- Su 14.914 triangolazioni internamente 6-connesse di 23–25 vertici,
  la ricerca esatta ha trovato per tutte le 290.701 coppie adiacenti
  di grado cinque una colorazione di $T$ con $c(x)=c(y)$. Il test ha imposto
  quell’uguaglianza sul grafo intero. Stabilisce il criterio del §2 in
  questi casi finiti.

Per chiudere l’induzione con queste mosse serve dimostrare che, in
ogni nucleo rimasto, almeno un pentagono ammette una colorazione esterna
estendibile. Per una coppia adiacente basterebbe forzare due colori
mancanti diversi in una colorazione del quoziente. L’ipotesi sui grafi
più piccoli garantisce una colorazione del quoziente e il conteggio
ne vincola i casi bloccati. Il passaggio dal conteggio all’esistenza
della colorazione estendibile resta aperto.
