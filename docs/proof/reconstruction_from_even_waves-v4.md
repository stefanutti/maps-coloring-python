# Il pentagono nella ricostruzione delle onde pari

I tagli ciclici corti riconducono il reinserimento a grafi più piccoli.
Quando il taglio isola un singolo pentagono, il pezzo esterno deve poter
raggiungere una coppia di colori singoli su terminali adiacenti. Qui si
restringe l’ostacolo delle cinque diagonali studiando che cosa accade
dopo un giro di scambi di Kempe.
[Ricostruzione delle onde pari, v3](reconstruction_from_even_waves-v3.md)

**Risultato.** In una classe di Kempe chiusa nelle cinque diagonali, ogni
diagonale ha un numero pari di colorazioni a meno di rinomina dei colori,
almeno quattro. I giri normalizzati hanno periodo pari e i periodi uno e due
sono esclusi. La prova usa la planarità, le facce triangolari e una tabella
di sei casi verificabile a mano. Un esempio realizza il periodo quattro
con entrambi i cammini di Kempe richiesti, e mostra quale scambio aggiuntivo
può superare quel giro. Una classe interamente chiusa però esiste: la
realizza una mappa di 87 facce, con quattro colorazioni per diagonale (§6).

## 1. Il passo di Kempe in un disco pentagonale

Nel duale triangolato $T$, il pentagono corrisponde a un vertice $v$ di
grado cinque. Sia $Q=T-v$, con bordo semplice e senza corde
$q_0q_1q_2q_3q_4$. Nel nucleo della v3, una corda darebbe con $v$ un
triangolo separatore, perché divide in due le altre vicine nella
rotazione di $v$. Si numerano i vertici in ordine ciclico. Tutte le
facce interne di $Q$ sono triangoli. Una colorazione propria **buona** usa
tre colori sul bordo e si estende assegnando a $v$ il quarto colore. Una
colorazione **cattiva** ne usa quattro. Chiamiamo $B_i$ il settore in cui
il colore ripetuto occupa $q_i,q_{i+2}$, con indici modulo cinque.
Le permutazioni globali si possono ottenere scambiando i colori su tutte
le componenti di ciascuna coppia via via scambiata. Possiamo quindi
studiare una classe di Kempe a meno di rinomina e scrivere il bordo in
$B_i$ sempre come $(a,b,a,c,d)$ a partire da $q_i$.

Da questo bordo basta che manchi uno dei due collegamenti bicolori fra
$q_{i+1},q_{i+3}$ nei colori $b,c$ e fra $q_{i+1},q_{i+4}$ nei colori
$b,d$. Se il primo manca, si scambiano $b,c$ sulla componente di
$q_{i+1}$. Se manca il secondo, si fa lo stesso con $b,d$. In entrambi i
casi un colore scompare dal bordo e il pentagono si può richiudere.

Se entrambi esistono, un cammino semplice $b,c$ fra $q_{i+1}$ e
$q_{i+3}$ separa nel disco $q_i$ da $q_{i+2}$. La componente $a,d$ di
$q_{i+2}$ evita quindi $q_i$. Evita anche $q_{i+4}$, che è adiacente a
$q_i$ ed è nella sua componente $a,d$. Lo scambio sulla componente di
$q_{i+2}$ cambia solo quel vertice sul bordo. Il bordo, letto da
$q_{i+2}$, diventa $(d,c,d,a,b)$. Si rinominano i colori mediante

$$
\rho(a)=c,\qquad \rho(b)=d,\qquad \rho(c)=b,\qquad \rho(d)=a.
$$

Si ottiene il bordo canonico $(a,b,a,c,d)$ nel settore $B_{i+2}$.
Indichiamo il passo normalizzato con $g$. Dal suo risultato si può
risalire univocamente alla partenza, annullando $\rho$ e scambiando sulla
stessa componente, ancora individuata da $q_{i+2}$. Perciò in una classe
interamente cattiva $g$ è un’iniezione della classe finita in sé, dunque
una permutazione. I suoi cicli hanno lunghezza $5k$ perché il settore
avanza sempre di due. Il ritorno $F=g^5$ agisce su ciascun settore con
periodo $k$ sul ciclo considerato. Ogni settore ha la stessa cardinalità
$m$, somma dei periodi di $F$ sulle sue orbite.
[Scambi fra settori nella dimostrazione precedente](../llm-vs-4ct/4ct-v17.md#106-vertex-kempe-exchanges-extension-or-transfer)

## 2. Ogni giro cambia i cinque triangoli sul bordo

Consideriamo una sequenza periodica di $L=5k$ passi $g$. Ogni vertice
segue la stessa regola temporale. Si può scambiare la sua etichetta se è
$a$ o $d$, poi si applica $\rho$. Le transizioni possibili sono

$$
a\longrightarrow a\text{ oppure }c,\qquad
c\longrightarrow b,\qquad b\longrightarrow d,\qquad
d\longrightarrow a\text{ oppure }c.
$$

Per un vertice $x$, sia $S(x)\subseteq\mathbb Z/L\mathbb Z$ l’insieme
degli istanti in cui ha colore $c$. Un elemento di $S(x)$ avvia il blocco
$c,b,d$. Negli altri istanti il colore è $a$. Fra due inizi consecutivi
ci sono almeno tre passi. Su uno spigolo $xy$, la proprietà di avere
colori distinti a tutti gli istanti equivale alle due condizioni seguenti.

1. $S(x)\cap S(y)=\varnothing$.
2. Ogni finestra di tre istanti ciclici consecutivi incontra
   $S(x)\cup S(y)$.

La prima evita una coincidenza in $c,b$ o $d$. La seconda evita che i due
vertici abbiano entrambi colore $a$. Diremo che i due insiemi sono
compatibili. Sul bordo, se si parte dal settore $B_0$, il colore di
$q_j$ all’istante $t$ è la voce $j-2t$ modulo cinque del bordo canonico.
Perciò $S(q_j)$ è la classe degli istanti $t\equiv 3j+1\pmod 5$.

Per due vertici di bordo consecutivi, con una traslazione degli istanti e
scambiando l’ordine dei due vertici se serve, si possono prendere gli
insiemi $0\pmod 5$ e $2\pmod 5$. Sia $x$ il terzo vertice del triangolo
sullo spigolo di bordo. I suoi possibili inizi nel blocco $j$ sono
$5j+1,5j+3,5j+4$. Indichiamo con $u_j,v_j,w_j$ le tre variabili
indicatrici, rispettivamente. Le finestre che iniziano a $5j+1$, $5j+2$
e $5j+4$ impongono rispettivamente

$$
u_j+v_j=1,\qquad v_j+w_j=1,\qquad w_j+u_{j+1}=1.
$$

In ciascuna uguaglianza, almeno un inizio è necessario per la
compatibilità con uno dei due estremi. Al più uno è possibile perché
i due candidati distano meno di tre. Segue $u_{j+1}=1-u_j$, dunque $k$
è pari. Le due sequenze possibili per $x$ si scambiano dopo cinque
passi. I loro insiemi di inizi sono disgiunti e la loro unione incontra
ogni finestra di tre istanti, poiché contiene tutti gli istanti con
resto $1,3$ o $4$ modulo cinque. Le due sequenze hanno quindi colori
diversi in ogni fase. In particolare, a ogni applicazione di $F$ il
terzo vertice del triangolo passa all’altro dei due colori consentiti
dai colori agli estremi dello spigolo di bordo.

## 3. Due giri sono impossibili

Supponiamo $k=2$. Gli insiemi $S(x)$ vivono su dieci istanti ciclici.
Per ogni triangolo di $Q$, i tre insiemi dei vertici si completano con
il loro complemento a una partizione in quattro insiemi, ciascuno con
inizi a distanza almeno tre. Infatti, ogni finestra di tre istanti
contiene al più un inizio di ciascuno dei tre insiemi iniziali. Ne
contiene almeno due in totale, altrimenti una coppia violerebbe la
compatibilità. Il complemento ha dunque al più un inizio per finestra.
Reciprocamente, qualunque partizione con quella distanza ha tutti gli
insiemi compatibili a coppie, perché i tre istanti di una finestra non
possono essere coperti da due soli dei quattro insiemi.

Nelle tabelle, $036$ denota l’insieme $\{0,3,6\}$ e gli altri insiemi si
leggono allo stesso modo. Ogni parte ha al massimo tre elementi. Poiché
la somma delle taglie è dieci, le sole possibilità sono $(1,3,3,3)$ e
$(2,2,3,3)$. Nel primo caso si porta il singoletto a $0$. Ciascuna tripla
incontra esattamente una volta ciascuno dei blocchi $123$, $456$, $789$.
Il passaggio da un blocco al seguente non può diminuire la posizione
all’interno del blocco, per la distanza minima tre. Poiché le tre
posizioni sono sempre occupate, tutte restano costanti. Le triple sono
quindi $147,258,369$.

Nel secondo caso ogni tripla ha distanze cicliche $3,3,4$ in qualche
ordine. Si possono prendere $036$ e la sua traslata di $j$ passi, con
$j=1,2$ o $5$, a meno di scambiare le due triple. Sono le sole traslate
disgiunte a meno di inversione di $j$. Per $j=1,2,5$ rimangono
rispettivamente $2589$, $1479$, $2479$. Appaiando i quattro istanti a
distanza almeno tre si ottengono rispettivamente due, una e due
possibilità. Le sei righe della seconda tabella le elencano tutte.

Assegniamo un peso in $\mathbb Z/3\mathbb Z$ a ogni coppia compatibile
ordinata. La prima tabella dà i valori per le coppie scritte e per tutte
le loro traslate simultanee di tempo. Invertendo l’ordine si cambia
segno. Alle altre coppie si assegna zero. Le righe rappresentano orbite
distinte di coppie a meno di traslazione e inversione. Nessuna riga è
mandata nella propria inversa da una traslazione.

| Insieme di partenza | Insieme di arrivo | Peso |
| --- | --- | ---: |
| $0$ | $258$ | $1$ |
| $0$ | $369$ | $-1$ |
| $03$ | $47$ | $-1$ |
| $03$ | $158$ | $-1$ |
| $03$ | $258$ | $1$ |
| $04$ | $269$ | $1$ |
| $04$ | $369$ | $1$ |
| $05$ | $27$ | $-1$ |
| $05$ | $147$ | $1$ |
| $036$ | $147$ | $1$ |
| $036$ | $148$ | $1$ |

Su ciascuna delle sei partizioni, i sei pesi fra le parti sono differenze
dei quattro valori nella colonna di destra, presi nell’ordine scritto.
Si verifica ogni riga per confronto con la prima tabella. Segue che
la somma dei pesi lungo il bordo orientato di ogni triangolo è zero.

| Quattro parti della partizione | Valori sulle quattro parti |
| --- | --- |
| $(0,147,258,369)$ | $(0,0,1,-1)$ |
| $(036,147,28,59)$ | $(0,1,0,0)$ |
| $(036,147,29,58)$ | $(0,1,0,1)$ |
| $(036,258,17,49)$ | $(0,-1,-1,-1)$ |
| $(036,158,27,49)$ | $(0,0,0,-1)$ |
| $(036,158,29,47)$ | $(0,0,0,0)$ |

Orientando tutte le facce coerentemente, gli spigoli interni si
cancellano a due a due. Anche il peso totale del bordo deve dunque
essere zero. Ma per $q_j\to q_{j+1}$ i due insiemi sono classi di
resti modulo cinque che avanzano di $-2$. Ogni coppia orientata è la
traslata di $(27,05)$ e ha peso $1$. Il bordo ha allora peso $5$, diverso
da zero modulo tre. Contraddizione. $\square$

## 4. Conseguenze per il pentagono e per lo spigolo reinserito

In una classe interamente cattiva ogni orbita di $F$ ha periodo pari
e almeno quattro. Quindi $m$ è pari e almeno quattro. Se **tutte** le
colorazioni di $Q$ fossero cattive, la stessa conclusione varrebbe per
la somma $m$ sulle classi. Chiudendo $Q$ con il ventaglio di diagonali
centrato in $q_j$, si accettano esattamente le colorazioni cattive nelle
quali $q_j$ ha un colore singolo. Ogni ventaglio contiene dunque tre
settori da $24m$ colorazioni con nomi assegnati. Per corrispondenza di
Tait, quattro colorazioni duali, ottenute per traslazione in
$\mathbb F_2^2$, danno la stessa colorazione degli spigoli con nomi
fissati. Un eventuale fallimento del reinserimento attraverso tutti e
cinque i ventagli richiederebbe quindi, per ciascuno di essi,

$$
N_j=18m,\qquad 36\mid N_j,\qquad N_j\ge72.
$$

Basta un ventaglio con un numero positivo di colorazioni inferiore
a $72$ o non divisibile per $36$ per certificare l’esistenza di una
colorazione buona. Questa è una condizione sufficiente indipendente
dall’estensione che si cerca di dimostrare.

### Corrispondenza con i cinque terminali della v3

Il duale aperto del disco $Q$ ha un vertice trivalente per triangolo e
un terminale per spigolo del bordo. È il pezzo esterno del pentagono.
Identificando i quattro colori del disco con $\mathbb F_2^2$, le loro
differenze danno i colori di Tait del pezzo. Inversamente, la somma
zero attorno a ogni triangolo permette di integrare le differenze
su tutto il disco, una volta fissato il colore di un vertice.

I cambi di Kempe nei due modelli generano le stesse colorazioni fino
alla traslazione. Uno scambio di Tait sul cammino o ciclo dei colori
$\alpha,\beta$ trasla di $\alpha+\beta$ i colori duali su un lato
della curva. Nessuno spigolo della differenza $\alpha+\beta$ attraversa
la curva, quindi i vertici traslati sono un’unione di componenti delle
due coppie di colori duali che differiscono di $\alpha+\beta$.
Viceversa, uno scambio duale su una componente di una di quelle coppie
modifica solo le differenze sugli spigoli che ne attraversano il taglio.
Su ciascun triangolo il taglio attraversa zero o due lati e nessuno ha
differenza $\alpha+\beta$. Nel pezzo aperto questi spigoli formano
interi cammini o cicli di Kempe $\alpha,\beta$; scambiarli realizza la
stessa modifica.

Sul bordo cattivo $(a,b,a,c,d)$ le differenze hanno un valore ripetuto
tre volte, perché $a+b=c+d$. I due valori singoli sono su terminali
diagonali. Sul bordo buono i due valori singoli sono invece sugli
spigoli incidenti all’unico vertice del bordo col suo colore. Sono quindi
adiacenti e si raccordano al pentagono. Gli scambi sono sul pezzo
aperto comune. I passi possono uscire dal ventaglio corrispondente a una
singola cancellazione; una volta trovato il campo proprio, la correzione
si applica al reinserimento originario come nella
[v3, §6](reconstruction_from_even_waves-v3.md#6-dove-proseguire-linduzione).

## 5. Un periodo quattro realizzato da scambi effettivi

Il disco seguente mostra il limite della rotazione da sola. Ha tre
anelli di cinque vertici $o_i,r_i,s_i$, nell’ordine dall’esterno, e un
vertice centrale $z$. Ogni anello ha gli spigoli consecutivi. Si collega
$r_i$ a $o_i,o_{i+1}$, $s_i$ a $r_i,r_{i+1}$ e $z$ a tutti gli $s_i$.
Questi spigoli triangolano il disco. La chiusura aggiunge un vertice
adiacente a tutti gli $o_i$.

Si usano venti istanti. I colori sono determinati dagli insiemi di
inizi dei blocchi $c,b,d$ nel modo del §2. Gli insiemi per i vertici di
indice $i$ sono quelli per l’indice zero, traslati di $12i$ modulo venti.
La traslazione di dodici fissa $S(z)$.

| Vertice | Inizi |
| --- | --- |
| $o_0$ | $0,5,10,15$ |
| $r_0$ | $1,4,8,11,14,18$ |
| $s_0$ | $2,5,9,15,19$ |
| $z$ | $0,4,8,12,16$ |

Per verificare le colorazioni basta controllare otto spigoli a meno di
rotazione. I due insiemi di ogni spigolo sono disgiunti. La distanza
massima tra inizi consecutivi nella loro unione è due per $r_0r_1$ e
tre per $o_0o_1,s_0s_1,o_0r_0,o_1r_0,r_0s_0,r_1s_0,s_0z$.

All’istante $t$, l’ordine canonico del bordo parte da $o_{3-2t}$ e
procede in ordine di indice decrescente. La tabella dà i due cammini
richiesti e tutti i vertici della componente che si scambia. Ritardare
di dodici istanti equivale a ruotare gli indici di uno. Poiché dodici
genera gli istanti multipli di quattro modulo venti, le quattro righe
verificano tutti i passi. Le traiettorie risultanti sono proprio quelle
del passo $g$ e hanno periodo venti. Ad esempio il colore $c$ di $z$
ricorre ogni quattro istanti, mentre il settore torna dopo un multiplo
di cinque. Il ritorno $F$ ha perciò periodo quattro.

| $t$ | Cammino $b,c$ | Cammino $b,d$ | Componente $a,d$ scambiata |
| ---: | --- | --- | --- |
| $0$ | $o_2,r_1,s_0,z,s_2,r_3,r_4,o_0$ | $o_2,r_2,s_2,s_3,r_4,o_4$ | $o_1,r_0,s_3,s_4$ |
| $1$ | $o_0,r_0,r_1,s_1,z,s_3,r_3,o_3$ | $o_0,r_4,r_3,s_2,z,s_0,r_1,o_2$ | $o_4,r_4,s_0,s_4$ |
| $2$ | $o_3,r_2,s_1,s_0,r_0,o_1$ | $o_3,r_3,s_3,z,s_1,r_1,r_0,o_0$ | $o_2,r_1$ |
| $3$ | $o_1,r_1,s_0,s_4,r_4,o_4$ | $o_1,r_0,s_0,s_1,r_2,o_3$ | $o_0,r_0$ |

C’è però una via d’uscita. All’istante zero si scambiano $a,b$ sulla
componente interna $\{r_4,s_0,s_1,s_2,s_4\}$. Il bordo resta uguale,
ma $r_4$ passa da $b$ ad $a$. Ora $o_0$, di colore $c$, è isolato nel
sottografo $b,c$. Scambiando su $o_0$ sparisce il colore $c$ dal bordo.
La componente interna si trova dal ciclo $c,d$ che passa per lo spigolo
di bordo $o_0o_4$ e torna per $r_3,r_2,r_1,r_0$ (vedi §6).
Il giro di periodo quattro appartiene quindi a una classe che contiene
anche colorazioni buone. Nella triangolazione chiusa l’anello degli
$r_i$ è un separatore di cinque vertici con più di un vertice per
lato, già coperto dall’induzione della v3.

## 6. Il vincolo da usare per uscire da un giro

Su un’orbita periodica si guardi il vettore dei cinque colori dei
terzi vertici sui triangoli di bordo. Nel settore fissato, $F$ alterna
il vettore con quello ottenuto cambiando **tutti e cinque** i colori
nelle rispettive coppie consentite. Uno scambio interno di un’unica
coppia, se tocca almeno uno di quei vertici, cambia solo una parte
propria del vettore. Infatti già sui due spigoli di bordo $q_iq_{i+1}$
e $q_{i+3}q_{i+4}$ i colori consentiti ai terzi vertici sono
rispettivamente $\{c,d\}$ e $\{a,b\}$. Una sola trasposizione non può
mutarli entrambi. Quello scambio lascia il settore fisso e porta in
un’altra orbita di $F$, oppure a una sequenza in cui uno dei due
cammini richiesti si interrompe.

In particolare, se una classe interamente cattiva avesse $m=4$, ci
sarebbe una sola orbita di $F$ per settore. Ogni scambio interno
dovrebbe lasciare fisso tutto il vettore e portare da $\kappa$ a
$F^2(\kappa)$, l’unica altra colorazione del settore con quel vettore.
Da una stessa colorazione due scambi interni diversi producono
risultati diversi. Il confronto con la colorazione iniziale identifica
i vertici modificati e la coppia scambiata. Quindi una classe con
$m=4$ può avere **al più una**
componente bicolore interna per colorazione, contando tutte le coppie.

### Come individuare la componente con un ciclo di Kempe

Sia $xy$ uno spigolo del bordo con coppia di colori $P$. Il terzo
vertice del suo triangolo è in una componente interna della coppia
complementare **se e solo se $xy$ sta su un ciclo bicolore di $P$**.
Il criterio dà una scelta deterministica di una componente con cui
cambiare il vettore dei triangoli di bordo.

Per dimostrarlo, si chiude il disco con un vertice esterno collegato
ai cinque vertici di bordo e lo si assegna alla coppia complementare.
Qui basta l’appartenenza a una delle due coppie. Sia $H$ il sottografo
indotto sui vertici di $P$. Ogni triangolo della sfera ha almeno un
vertice complementare. Nel complementare di $H$ si può proiettare ogni
punto sulla faccia del suo triangolo formata dai vertici complementari,
normalizzando le relative coordinate baricentriche. Le
proiezioni coincidono sui lati comuni. Perciò le regioni del
complementare di $H$ corrispondono alle componenti del sottografo
indotto sui vertici della coppia complementare. Solo la regione del
vertice esterno raccoglie le componenti che raggiungono il bordo.

I due lati dello spigolo $xy$ sono nella stessa regione di $H$
esattamente quando lo spigolo è un ponte di $H$. Dal lato interno c’è
la regione del terzo vertice e dall’altro quella del vertice esterno.
Quindi il terzo vertice è separato dal bordo proprio quando $xy$ sta
su un ciclo di $H$. Inoltre, per Eulero, il numero di regioni di $H$
diverse da quella esterna è il suo rango ciclico. Per ogni coppia il
numero di componenti interne è dunque il rango ciclico della coppia
complementare. Una classe con $m=4$ ammetterebbe al massimo un ciclo
bicolore indipendente per colorazione, e nessuno dei suoi cicli
potrebbe contenere uno spigolo del bordo.

### Riscontro finito sul nucleo della v3

Ho enumerato le triangolazioni semplici 5-connesse fino a 22 vertici
con `plantri -m5 -c5 -g`. Un ciclo indotto di lunghezza cinque con almeno
due vertici su ciascun lato esclude la triangolazione dal nucleo.
Per ogni vertice $v$ di grado cinque ho enumerato le colorazioni di
$Q=T-v$ a meno di rinomina, fissando i colori su un triangolo. Da
ciascuna colorazione cattiva ho seguito la funzione parziale $g$ fino a
una colorazione già visitata o al primo cammino mancante.
[Generatore plantri](https://users.cecs.anu.edu.au/~bdm/plantri/)

| Triangolazioni | Grafi | Vertici di grado cinque esaminati | Colorazioni cattive | Giri chiusi di $g$ |
| --- | ---: | ---: | ---: | ---: |
| Senza separatore non banale di cinque | 776 | 10 912 | 1 484 708 | 0 |
| Con separatore non banale di cinque | 154 | 2 344 | 357 837 | 4 |

I quattro giri hanno tutti periodo quattro sotto $F$. Due vengono
dalla triangolazione del §5, partendo da un pentagono a ciascuna
estremità. Gli altri due si trovano a 22 vertici. Nel campione senza
separatori ogni rotazione si arresta per la scomparsa di un cammino,
che dà lo scambio di uscita del §1.

### Una classe interamente chiusa

Con più vertici il caso $m=4$ si presenta davvero. Nel dicembre 2026 Righi
ha pubblicato, in un preprint non ancora revisionato, una triangolazione $T$
con 87 vertici, un suo vertice $v$ di grado cinque e una colorazione di
$Q=T-v$ da cui gli scambi di Kempe raggiungono solo colorazioni cattive.
[Preprint](https://doi.org/10.5281/zenodo.25365237) ·
[Dati e programmi](https://github.com/righi/kempe-degree-five)

La mappa duale è in
[`s10-blocked-pentagon-87.planar`](../../ct/examples/planar/s10-blocked-pentagon-87.planar),
con $v$ come prima faccia. I test in
[`test_selection10.py`](../../ct/tests/test_selection10.py) ripetono il
controllo con i colori di Tait degli spigoli, che per il §4 danno le stesse
classi. Risulta che:

- $T$ è 5-connessa e ogni suo ciclo separatore di cinque vertici ne isola
  uno solo, quindi appartiene al nucleo della v3;
- la classe ha 20 colorazioni a meno di rinomina, quattro per settore e
  tutte cattive. È il minimo consentito dal §4;
- il passo $g$ le percorre tutte in un solo giro, quindi $F$ ha periodo
  quattro;
- lungo il giro una colorazione su due ha una sola componente interna, le
  altre nessuna. Lo scambio su quella componente porta da $\kappa$ a
  $F^2(\kappa)$, come previsto sopra.

Partendo da una di queste colorazioni, nessuna sequenza di scambi, di
qualunque lunghezza, permette di richiudere quel pentagono.

Per chiudere l’induzione basta trovare, in ogni nucleo della v3, un
pentagono e una colorazione iniziale, fornita da un ventaglio più piccolo,
da cui si raggiunge un bordo a tre colori. Se la rotazione si arresta, lo
scambio del §1 dà quel bordo. Se si chiude, un ciclo del §6 consente di
cambiare orbita quando passa per uno spigolo di bordo. L’esempio con 87
vertici mostra che non vanno bene un pentagono e una colorazione qualsiasi.
Resta da provare che una scelta adatta esista sempre.
