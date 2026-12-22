# Scegliere la tripla identificazione sul diamante

In un nucleo internamente 6-connesso che contiene un diamante di
Birkhoff si può scegliere un suo lato esterno prima di colorare.
Con l’orientamento giusto, la tripla identificazione della
[v9](general_closed_core_reduction_pen_and_paper-v9.md) si reinserisce
da qualunque colorazione con **al più due scambi sul bordo**.
Sul lato centrale si può scegliere una delle due triple e bastano
al più tre scambi. La prova non ricorre alle mappe oracolo.

## 1. La scelta prima della colorazione

Togliamo due pentagoni adiacenti $u,v$ e usiamo il bordo
$(x,p,q,y,r,s)$ di $E=T-\{u,v\}$. Identifichiamo $p,y,s$ e,
quando $x$ ha grado cinque in $T$, togliamo anche $x$ dal ridotto.
Come nella v9, si colora una sola triangolazione più piccola,
si ridà un colore disponibile a $x$ e si scioglie la tripla.
Gli scambi successivi agiscono su componenti intere che toccano
il bordo originale di $E$.

La regola vale nelle geometrie seguenti.

| Geometria in $T$ | Identificazione | Scambi sul bordo |
| --- | --- | ---: |
| $x$ e almeno uno fra $p,s$ sono pentagoni | $p=y=s$ | Al più 2 |
| $y$ e almeno uno fra $q,r$ sono pentagoni | $x=q=r$ | Al più 2 |
| $x$ e $y$ sono pentagoni | Una delle due triple | Al più 3 |

Per un lato esterno del diamante si orienta il bordo in modo che
$x$ sia il vertice del lato centrale rimasto nell’esterno. Il
quarto pentagono sta in $p$ oppure $s$. Per il lato centrale,
entrambi i vertici comuni $x,y$ sono pentagoni. Si può scegliere
dunque usando soltanto gradi e adiacenze.

## 2. Il caso che richiede scambi

Per simmetria basta esaminare $p=y=s$. Come nella v9, l’unica
parola che non si reinserisce direttamente è `012121`, nell’ordine
$(x,p,q,y,r,s)$. Uno scambio basta se $x,q,r$ non sono tutti
collegati in $02$ oppure se $q,r$ sono separati in $23$.
Supponiamo che siano presenti entrambi i collegamenti. Per
alternanza sul bordo, $p,y,s$ sono in tre componenti $13$ distinte.

Sia $z$ il solo vicino di $x$ fuori dal bordo in $E$. Il suo
colore è $2$ oppure $3$. Se fosse $3$, il cammino $p,z,s$
collegherebbe due dei tre terminali separati in $13$. Quindi
$z=2$. Se $z$ è separato da $q,r$ in $23$, si scambia $03$
su $x$, che è isolato in quei colori. Poi si scambia $23$
in $x$, che ora raggiunge $z$ ma non $q,r$. La parola è
`212121` e si chiude con due colori distinti.

Resta il caso in cui $z,q,r$ sono tutti nella stessa componente
$23$. Su questo caso si appoggiano le due dimostrazioni seguenti.

## 3. Lato esterno del diamante

Per riflessione basta supporre che $p$ sia il secondo pentagono
sul bordo. I vicini di $x$ in $E$ sono $s,z,p$ e quelli di $p$
sono $x,z,w,q$, in ordine. Il disco ottenuto togliendo $x,p$
ha bordo $(z,w,q,y,r,s)$. Il colore di $w$ è $0$ oppure $3$.

**Se $w=0$**, $p$ è isolato in $13$. Si scambia $13$ in $p$.
Per questo scambio il disco piccolo conserva tutti i colori.
Sul suo bordo, i terminali $z,q,r$ sono collegati in $23$, perciò
separano a due a due $w,y,s$ nei colori $01$. Ora la componente
$01$ di $x$ entra in quel disco solo per $s$, quindi evita $y$.
Scambiando $01$ in $x$ si ottiene `132120`. Si danno $0$ a $u$
e $3$ a $v$.

**Se $w=3$**, $w$ appartiene alla componente $13$ di $p$, distinta
da quella di $s$. Scambiamo $13$ in $s$. Il colore di $w$ resta
$3$ e i soli vertici della componente $01$ di $x$ sono $x,p$.
Infatti tutti i loro altri vicini hanno colore $2$ o $3$.
Lo scambio $01$ in $x$ dà `102123`. Si danno $3$ a $u$ e $0$ a
$v$. In entrambi i casi sono bastati due scambi. $\square$

## 4. Lato centrale del diamante

Anche $y$ è un pentagono. Ha come vicini in $E$ i due terminali
$q,r$ e un vertice $t$ fuori dal bordo. Il colore di $t$ è $0$
oppure $3$. Il disco ottenuto togliendo $x,y$ ha bordo
$(z,p,q,t,r,s)$. I vertici $z,t$ sono distinti perché $x,y$
hanno già $u,v$ come vicini comuni in $T$.

**Se $t=3$**, $y$ è isolato in $01$. Scambiando $01$ in $y$
si ottiene `012021`. I terminali $p,s$ restano separati in $13$,
perché lo scambio ha solo rimosso $y$ da quella coppia di colori.
Lo scambio $13$ in $p$ dà `032021`, con $1$ libero per $u$ e
$3$ libero per $v$.

**Se $t=0$**, dal §2 siamo nel caso in cui $z,q,r$ sono collegati
in $23$. Questo collegamento sta interamente nel disco piccolo.
Sul bordo di quel disco $z,q,r$ separano a due a due $p,t,s$
in $01$. Scambiamo $03$ in $x$ e poi $13$ in $y$. Entrambe le
componenti sono singoletti e nel disco piccolo i colori non
cambiano. Ora $x,y$ hanno colore $3$, quindi $01$ in $p$ evita
$s$ e sul bordo cambia soltanto $p$. Il risultato `302321`
permette di dare $1$ a $u$ e $0$ a $v$. $\square$

## 5. Come si combinano i criteri

Si può usare l’identificazione doppia $x=y$ quando una coppia
soddisfa il criterio dei quattro vicini pentagonali della
[v7](general_closed_core_reduction_pen_and_paper-v7.md). La stessa
geometria contiene già un diamante, quindi rende disponibile
anche la tripla con la garanzia più stretta di due scambi. Appena
si riconosce un diamante si può scegliere direttamente un lato
esterno e orientare la tripla come nel §1. In particolare, per
il lato $(23,24)$ della [v6](general_closed_core_reduction_pen_and_paper-v6.md),
con $x=21$ e $p=22$ pentagonali, la tripla $p=y=s$ ha adesso
una prova uniforme in due scambi. La v9 ne aveva verificato il
risultato su tutte le colorazioni di quel singolo nucleo.

Questi criteri coprono ogni nucleo con un diamante e ogni nucleo
con un pentagono che ne tocca almeno altri quattro. La scelta con
limite tre rimane aperta per i nuclei senza queste geometrie, in
particolare per la coppia obbligata con tutti i vicini di bordo
di grado almeno sei.

## 6. Confronto sullo stesso contorno nelle mappe oracolo

Nelle prime dieci mappe di
`ct/maps_3000_maps_of_8000_faces.colored.planar` si sono scelti
160 contorni di due pentagoni, classificandoli dai gradi di bordo
prima di leggere i colori. Si è ricavata la colorazione duale
dall’oracolo e si sono campionate altre colorazioni dello stesso
esterno con scambi di Kempe. Ogni parola incontrata è stata
attribuita alle identificazioni compatibili. La tabella conta
soltanto le partenze campionate negli schemi che non si reinseriscono
direttamente. Le colonne danno la distanza minima sul bordo.

| Ridotto | Uno | Due | Tre |
| --- | ---: | ---: | ---: |
| $x=y$ | 1.553 | 535 | 2 |
| $p=y=s$ | 1.023 | 128 | 0 |
| $x=q=r$ | 1.206 | 164 | 0 |

Su 40 contorni, le posizioni pentagonali indicavano una sola tripla
con garanzia nei nuclei, secondo le prime due righe del §1. In
12 contorni il campione conteneva almeno quattro partenze difficili
per ciascun orientamento. Fra questi, la tripla indicata dai gradi
ha avuto una quota minore di partenze da due scambi in cinque
contorni, maggiore in quattro e uguale in tre. Questa quota misura
il costo nel campione. La garanzia per tutte le colorazioni viene
dalla prova del §3.

## 7. Il limite di un criterio basato solo sul grado minore

Nelle enumerazioni esatte sui nuclei piccoli, 131 scelte orientate
di tripla hanno una partenza che richiede più di tre scambi. In
129 di queste scelte il vertice lasciato fuori dalla tripla ha
grado maggiore dell’altro vertice opposto. In nessuna delle 131
è un pentagono. Nel campione esaminato, per la stessa coppia non
sono risultate bloccate entrambe le triple. Sono osservazioni
sui grafi esaminati. Il grado da solo non dà una regola generale.

Ecco un nucleo di 26 vertici in cui lasciare fuori dalla tripla
il vertice opposto di grado minore fallisce.

~~~text
Y|fIID@WH_b@A@B__OWE@?OC@?GB?G@?C?w@?B?W?GM_?``?@E@?@k?_
~~~

Per la coppia $(17,18)$ il bordo è $(22,19,8,7,16,23)$ e i
gradi sono $(6,5,6,7,5,5)$. La parola
`302012312312302021030131`, in ordine crescente dei vertici di
$E$, è una colorazione di partenza di $p=y=s$. Lascia fuori
dalla tripla $x=22$, di grado sei. La distanza minima è quattro.
Sul medesimo contorno si ottiene il confronto seguente enumerando
tutte le colorazioni dei tre ridotti a meno di rinomina.

| Ridotto | Zero | Uno | Due | Tre | Quattro |
| --- | ---: | ---: | ---: | ---: | ---: |
| $x=y$ | 89 | 42 | 19 | 1 | 0 |
| $p=y=s$ | 40 | 15 | 4 | 0 | 1 |
| $x=q=r$ | 107 | 34 | 4 | 0 | 0 |

Il caso con due vertici opposti non pentagonali richiede quindi
informazioni geometriche ulteriori. I dati oracolo aiutano a
prioritizzare le mosse. Le scelte già certificate sono quelle
dei §§1–5.
