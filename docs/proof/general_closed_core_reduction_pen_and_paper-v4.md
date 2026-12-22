# Reinserire due pentagoni con un cammino che sopravvive allo scambio

La riduzione della [v3](general_closed_core_reduction_pen_and_paper-v3.md) toglie
due pentagoni adiacenti e identifica due vertici di bordo. Qui si prova una regola
di reinserimento con due scambi dopo aver sciolto l’identificazione. Se uno dei
vertici identificati è un terzo pentagono e i due vertici identificati sono
collegati in almeno una coppia di colori contenente il loro colore comune,
bastano al più tre scambi. Il caso generale richiede ancora una prova di
esistenza di una coppia per cui ogni partenza si possa estendere.

## 1. La riduzione

Sia $T$ il duale triangolato di un nucleo internamente 6-connesso e siano $u,v$
due vertici adiacenti di grado cinque. Il disco $E=T-\{u,v\}$ ha bordo
$(x,p,q,y,r,s)$. I vicini di $u$ in $E$ sono $x,p,q,y$ e quelli di $v$
sono $y,r,s,x$. I due triangoli su $uv$ hanno come terzi vertici $x,y$.
Il quoziente $K=E/(x=y)$ è una triangolazione con tre vertici in meno di $T$.
Una colorazione di $K$ dà una colorazione di $E$ in cui $x,y$ hanno lo stesso
colore $a$. Da questo punto tutti gli scambi si fanno in $E$.
[Costruzione del quoziente](general_closed_core_reduction_pen_and_paper-v3.md#2-quando-gli-scambi-sul-quoziente-sono-solo-rinomine)

Se le coppie di colori su $pq$ e $rs$ differiscono, i due colori liberi per
$u,v$ sono distinti e il reinserimento è immediato. Altrimenti scriviamo $b,c$
per i colori di $p,q$ e $d$ per il quarto colore. Il bordo è $abcabc$ oppure
$abcacb$. Se i due terminali di colore $b$ sono in componenti $bd$ distinte,
scambiare $b,d$ su una delle due componenti rende diversi i colori liberi.
Lo stesso vale per $c,d$. Restano le partenze in cui esistono entrambi i
cammini, uno $bd$ e uno $cd$, fra i rispettivi terminali dello stesso colore.

## 2. Due scambi se un cammino sopravvive

**Lemma.** Supponiamo che il bordo sia $abcacb$ e che esista un cammino $cd$
fra $q$ e $r$. Sia $U$ la componente $ab$ di $y$. Se esiste un cammino $bd$
fra $p$ e $s$ disgiunto da $U$, si possono reinserire $u,v$ dopo due scambi
di Kempe.

**Dimostrazione.** Il cammino $cd$ fra $q$ e $r$ separa $x$ da $y$ nella
coppia $ab$. Infatti gli estremi si alternano sul bordo e i due cammini
userebbero colori disgiunti. Quindi $x\notin U$. Anche $p,s$ sono fuori da
$U$ perché sono adiacenti a $x$ e hanno colore $b$. Scambiare su $U$ cambia
solo $y$ sul bordo e lascia intatto il cammino $bd$ fra $p$ e $s$.

Ora il bordo è $abcbcb$. Il cammino $bd$ fra $p$ e $s$ separa $x$ e $r$
nella coppia $ac$, di nuovo per l’alternanza degli estremi. Scambiamo $a,c$
sulla componente di $r$. Il bordo dei vicini di $v$ usa soltanto $a,b$ e
quello dei vicini di $u$ usa al più $a,b,c$. Diamo $c$ a $v$ e $d$ a $u$.
Gli argomenti valgono anche scambiando i ruoli di $x$ e $y$ e leggendo il
bordo a partire da $y$. $\square$

Il lemma si applica in particolare se il cammino dei vicini di $x$ nella
rotazione di $E$, da $p$ a $s$, usa soltanto $b,d$. Tutti i suoi vertici di
colore $b$ sono adiacenti a $x$ e tutti quelli di colore $d$ sono fuori da
$U$. Il cammino ha $\deg_T(x)-3$ archi. Dato che parte e arriva sullo
stesso colore, questa condizione locale richiede che $\deg_T(x)$ sia
dispari. Se $x$ ha grado cinque in $T$, il cammino è $p,z,s$, dove $z$ è
l’unico altro vicino di $x$ in $E$. In tal caso basta che $z$ abbia colore $d$.

## 3. Un collegamento fra i vertici identificati

**Proposizione.** Sia $x$ di grado cinque in $T$. Se $x$ e $y$ sono collegati
in almeno una delle coppie $ab$, $ac$, $ad$, la partenza si estende dopo
al più tre scambi nell’esterno.

**Dimostrazione.** Un cammino $ab$ fra $x,y$ esclude il cammino bloccante
$cd$. Un cammino $ac$ esclude quello $bd$. In entrambi i casi basta lo
scambio del §1. Consideriamo quindi un cammino $ad$ fra $x,y$. Nessuna
componente $bc$ può toccare entrambi gli archi del bordo fra $x$ e $y$,
di nuovo per l’alternanza degli estremi.

Se il bordo è $abcacb$, il colore di $z$ è $c$ oppure $d$ perché $z$ è
adiacente a $x,p,s$, che usano $a,b,b$. Il colore $c$ darebbe il cammino
$bc$ vietato $p,z,s$. Dunque $z$ ha colore $d$ e si applica il lemma.

Se il bordo è $abcabc$, i vicini $x,p,s$ di $z$ usano $a,b,c$, quindi
$z$ ha colore $d$. Scambiamo $b,c$ sulla componente di $rs$, che è
distinta da quella di $pq$. Si ottiene $abcacb$ e $z$ conserva il colore
$d$. Se uno dei cammini del §1 manca basta uno scambio ulteriore.
Altrimenti si applica il lemma con altri due scambi. $\square$

Si può tentare la preparazione $bc$ anche senza un cammino $ad$. Basta
che le componenti di $pq$ e $rs$ siano distinte. Scambiando su una delle
due si arriva al bordo del lemma e si verifica se il cammino richiesto
esiste. Lo stesso tentativo si può fare sull’altra componente.

Perciò, in un’orbita priva di estensioni su una coppia appartenente a un
triangolo di pentagoni, ogni stato con $x,y$ dello stesso colore li lascia
separati in tutte e tre le coppie che contengono quel colore. Nello stato
$abcacb$ con $x$ di grado cinque, il vicino $z$ deve inoltre avere il
colore $c$ e appartenere alla componente $cd$ di $q,r$. Se $z$ fosse
fuori da quella componente, potremmo scambiarlo a $d$ con uno scambio
interno, conservando il bordo e il cammino $cd$ fra $q$ e $r$.

## 4. Le due rotazioni di un solo pentagono

Quando esistono entrambi i cammini bloccanti del §1, la v3 mostra che uno
scambio sicuro separa i colori di $x,y$ e lascia il colore $d$ disponibile
per ciascun pentagono preso singolarmente. Possiamo quindi reinserire $u$
e provare la rotazione su $T-v$, oppure reinserire $v$ e provare su $T-u$.
[Rotazione sul bordo pentagonale](reconstruction_from_even_waves-v4.md#1-il-passo-di-kempe-in-un-disco-pentagonale)

Se una rotazione arriva a un’estensione, anche l’orbita nell’esterno $E$
la contiene. Per ogni scambio, togliamo dalla componente selezionata il
vertice reinserito provvisoriamente. La parte rimasta è unione di componenti
massimali della stessa coppia di colori in $E$. Scambiarle una alla volta
riproduce in $E$ l’effetto dello scambio. Se l’orbita in $E$ è priva di
estensioni, entrambe le rotazioni devono dunque restare bloccate. Il passo
normalizzato è iniettivo dove è definito, quindi entrambe devono essere
periodiche sin dalla rispettiva partenza.

## 5. Un limite che nemmeno la scelta della coppia evita

Su tutti i 62 nuclei di 20 vertici esaminati, le 917 coppie con almeno un
terzo pentagono comune hanno dato 3.392 partenze a meno di permutazioni
dei colori con entrambi i cammini bloccanti. Scegliendo il terzo pentagono
di etichetta minore quando ce ne sono due, 1.680 partenze soddisfano la
condizione locale del §2 e altre 338 la soddisfano dopo lo scambio
preparatorio del §3. La verifica della regola ha controllato la validità
dei colori su tutti gli spigoli dopo gli scambi e la disponibilità di due
colori distinti per $u,v$.

Nel [nucleo di 17 vertici della v3](general_closed_core_reduction_pen_and_paper-v3.md#3-un-esempio-che-richiede-tre-scambi),
nessuna coppia è coperta per tutte le partenze dalla regola del §2,
anche provando entrambi gli orientamenti del bordo e, quando possibile,
lo scambio preparatorio $bc$ su ciascuna delle due componenti del §3.
La tabella dà una partenza che sfugge a questa regola per ciascuna delle
17 coppie ammissibili. I colori sono scritti in ordine crescente dei
vertici di $E$. In ogni riga i due vertici da identificare hanno lo
stesso colore, quindi la partenza è una colorazione del quoziente.

| Coppia | Colori di $E$ |
| --- | --- |
| $(0,1)$ | `012012303123120` |
| $(0,2)$ | `001212123030312` |
| $(0,4)$ | `012213010130232` |
| $(1,2)$ | `012120230303121` |
| $(1,6)$ | `012133030210123` |
| $(2,8)$ | `012130203023121` |
| $(4,11)$ | `012320301231230` |
| $(6,12)$ | `012312302032131` |
| $(8,9)$ | `012132032132130` |
| $(8,14)$ | `012312300230231` |
| $(9,14)$ | `012132303010132` |
| $(9,15)$ | `012132303210123` |
| $(11,12)$ | `012312030101232` |
| $(11,16)$ | `012132303200213` |
| $(12,16)$ | `012132303021123` |
| $(14,15)$ | `012132303201023` |
| $(15,16)$ | `012313230102102` |

Lo stesso nucleo mostra la differenza fra una coppia fissata e la scelta
globale. Per $(9,14)$ e la partenza in tabella, un’enumerazione fino a
profondità tre non trova estensioni usando soltanto componenti che toccano
il bordo. In tre scambi si riesce partendo dalla componente interna
$\{4,5,6\}$ nei colori $2,3$, poi scambiando $0,3$ su $\{7,8\}$ e
$1,3$ su $\{1,5,7,11,13,15\}$. Con i colori originali, alla fine si dà
$3$ a $9$ e $2$ a $14$. Per la coppia $(0,1)$, invece, tutte le 12
partenze a meno di permutazioni si estendono con al più tre scambi sul
bordo. Questo criterio più ampio ha dato almeno una coppia in ciascuno
dei 102 nuclei enumerati fino a 20 vertici. Una volta fissata la coppia
e colorato il quoziente, provare gli scambi fino a profondità tre costa
tempo lineare nella taglia di $E$. Ci sono sei vertici di bordo e tre
possibili colori da scambiare con quello di ciascuno, quindi al più
diciotto componenti da provare per stato.

## 6. Passo mancante

La stessa riduzione chiuderebbe il caso adiacente se si provasse che in
ogni nucleo almeno una coppia $uv$ ha la seguente proprietà. Per ogni
colorazione del suo quoziente $K$, l’orbita della colorazione copiata in
$E$ contiene uno stato in cui si possono reinserire entrambi i pentagoni.
La coppia va scelta prima di colorare il quoziente, in modo da usare una
sola chiamata induttiva. La regola del cammino protetto dà un criterio
sufficiente per una singola partenza. Per dimostrare la scelta globale
occorre coprire tutte le partenze di almeno una coppia, comprese quelle
in cui il cammino protetto manca.
