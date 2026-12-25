# Limite sui versamenti e distribuzione lungo le catene nel primale

Tre nuovi dischi coprono gli ultimi ottagoni con tre grandi consecutive e
carica sei. Nel solo caso rimasto a carica cinque si invia un'unità alla
faccia grande al capo di un raggio. Due versanti con il lato intermedio in
comune possono quindi spartire al più dieci unità fra i loro due estremi. Il
criterio di carica esclude quattordici dei diciotto profili in cui può mancare
la faccia aggiuntiva. Per altri tre la stessa carica impone due facce con cui
si costruisce un disco riducibile. Rimane un profilo. La densità si conserva
anche dopo aver tolto le coppie di carica zero dalla lista.
[Profili di partenza e riduzioni esterne](primal_octagon_two_esagons_cut_caps-v1.md)

Le ipotesi sono quelle del nucleo cubico sferico. Sono già trattati i ponti,
le facce di taglia minore di cinque, i diamanti, i tagli ciclici fino a
quattro archi e quelli non banali di cinque. Si usano $P,E,H$ per le facce di
taglia cinque, sei, almeno sette. La carica di una grande è $q=240-\sigma''$
prima dei versamenti fra grandi.

## 1. I versanti di carica sei

Per un ottagono con tre grandi consecutive si legge la striscia dei cinque
settori piccoli dopo i tre grandi. La base di $\sigma''$ è 228. La nota
precedente tratta gli extra fino a cinque sulla base. Per carica sei occorrono
esattamente sei unità di extra.
[Scarica e casi precedenti](primal_octagon_isolated_neighbour-v1.md#1-riduzioni-per-gli-ottagoni-di-carica-sette-e-otto)

Un estremo $P$ della striscia aggiunge una unità. Un $E$ estremo isolato ne
aggiunge due. Un esagono $L=HHEPPE$ all'estremo di un tratto di esagoni può
azzerare l'extra nel suo $EH$, e cede due unità anche nel suo $EE$. Il
pentagono all'altro capo del lato $EE$ esclude che anche l'esagono vicino
versi come $A=HPPEEE$ o come $HEPPEE$. Due $L$ consecutivi sono già trattati
dalla corona $HPEEP$. Per ogni altro angolo $EE$, i dischi già trattati
escludono due versamenti insieme. Il suo extra è quindi due o quattro. A un
angolo $PE$ gli extra possibili sono $0,2,2{,}5,4,6$.

Per un esagono fra due pentagoni, se a un angolo $PE$ sono esclusi i
versamenti esterni da sei e da quattro, o versa $7/2$ in entrambi i suoi
angoli come $HPPHPP$, oppure il primo angolo costa almeno quattro unità. In
particolare i tratti con un esagono isolato interno vicino all'estremo
pentagonale, o vicino a un esagono estremo dall'altro lato di un solo
pentagono, si valutano sui suoi due angoli insieme.

### Controllo delle strisce

Fino a riflessione, il controllo degli extra lascia le tre righe della tabella
seguente.

- Con due estremi $P$, le strisce con al più un esagono sono già trattate. In
  $PEPEP$ ciascuno dei due esagoni ha verso un estremo una perdita di almeno
  $2{,}5$. In $PEEPP$ il primo $PE$ deve pesare 20. Infatti l'angolo $EE$
  costa almeno due unità e un mancato versamento da sei nel primo $PE$ ne
  costa almeno quattro. Il versamento viene dall'esagono incidente e impone
  $R_4=P$ in $00056655$. In $PEEEP$ i due $EE$ consumano le quattro unità
  rimaste. I due $PE$ pesano 20 per versamenti diretti, imponendo $R_4=R_7=P$
  e $R_5=R_6=E$. L'esagono mediano vede lungo il suo bordo $H,E,E,X,E,E$ per
  qualche faccia $X$. Le due unità di ciascun $EE$ provengono quindi dai due
  $HPPEEE$ estremi con l'estremo della coppia $PP$ pentagonale. Ne segue
  $R_3=R_0=P$.
- Con un estremo $P$ e uno $E$, $PPPPE$ non dà extra sei. L'unico $PE$ pesa 20
  oppure 26. In $PPPEE$ si applica il disco con $R_7=P$ se c'è $L$. Senza $L$
  si pagano due unità all'estremo $EH$ e quattro all'$EE$, perché l'esagono
  interno ha due pentagoni al fianco. In $PPEPE$, $PEPPE$ e $PEPEE$ l'esagono
  interno isolato paga almeno quattro unità sui suoi due $PE$, oltre alle tre
  degli estremi e del tratto esagonale finale. In $PPEEE$, con $L$ manca il
  versamento di $HEPPEE$ accanto a esso e all'altro capo del tratto manca
  quello di $A$ con estremo pentagonale. Senza $L$ si pagano almeno due unità
  in ciascuno dei due $EE$ e due nell'$EH$. In entrambi i casi si aggiunge
  l'unità dell'estremo $P$ e si supera il margine. In $PEEPE$ la base sui due
  estremi e sul suo $EE$ è cinque. Tutti i $PE$ devono quindi pesare 20, caso
  già trattato. $PEEEE$ supera il margine con il tratto da quattro esagoni e
  l'estremo $P$.
- Con due estremi $E$, in $EPPPE$ entrambi i $PE$ devono pesare 20. L'altro
  peso possibile è 26, perché l'esagono estremo ha fianchi $H,P$ e oltre il
  pentagono c'è un pentagono. In $EEPPE$ deve esserci $L$ nel tratto da due.
  Altrimenti, il costo del tratto è sei e l'altro estremo ne aggiunge due. Con
  $L$, ciascuno dei due $PE$ pesa 20. Infatti all'esagono vicino a $L$ sono
  esclusi $A$ e il versamento esterno da quattro, e ogni alternativa al peso
  20 costa almeno quattro. Anche questo caso è già trattato. In $EEPEE$ con un
  $L$ il $PE$ sul suo tratto perde almeno quattro unità, oltre alla base di
  almeno quattro. Senza $L$ si pagano due unità a ciascun estremo e due a
  ciascun $EE$. In $EPEPE$ l'esagono interno perde almeno quattro unità in
  totale ai suoi due $PE$, oltre alle quattro degli estremi. In $EEEEE$ i due
  $EE$ interni perdono almeno due unità ciascuno. Ciascun estremo ne perde
  almeno altre due nell'$EH$ oppure nell'$EE$ verso un $L$. Il tratto rimasto
  è $EPEEE$. L'esagono singolo e il tratto da tre costano rispettivamente due
  e quattro unità. Entrambi i $PE$ verso il pentagono singolo devono pesare 20
  per versamento diretto, imponendo $R_4=R_5=P$. Nel tratto da tre, senza $L$
  all'estremo il costo sarebbe almeno sei. Il suo versamento impone $R_7=P$.

### I tre dischi

Si conserva tutto il profilo piccolo e si aggiungono le facce indicate. Le
facce al capo dei raggi sono incollate lungo i tratti del contorno con la
geometria già provata per l'ottagono. Le aggiunte non consecutive o si evitano
o danno il taglio non banale da cinque del test precedente. La numerazione di
un estremo esterno del raggio $i$ è $8+i$. Nella prima riga si cancella l'arco
$5,13$, comune ai settori 4 e 5, e si sopprimono i due estremi.

| Profilo | Aggiunte | Porte | Vertici tolti | Ranghi delle parole ammesse, da zero in poi |
|:---:|:---|---:|---:|:---|
| 00056655 | $R_4=P$ | 11 | 2 | $477,133,104,70,43,62,82,26,24,9,1$ |
| 00056665 | $R_0=R_3=R_4=R_7=P$ | 12 | 18 | $3933,2904,2674,2626,3199,3379,2318,753,345,13$ |
| 00065666 | $R_4=R_5=R_7=P$ | 12 | 16 | $3598,2435,2256,1989,2300,2416,2534,2512,1806,298$ |

Nella prima riga la fusione di due facce lungo il loro unico lato comune
lascia tutti gli archi interni su cicli. La chiusura mantiene le porte. Le
altre due righe usano un ciclo sulle porte e assegnano un rango a tutte le
22.144 parole di parità. Si replicano i conti con la ricorsione sugli
accoppiamenti non incrociati e con la prova dei tre colori sugli archi. Ne
segue $q\le5$ per ogni versante rimasto.
[Geometria dei dischi con raggi aggiunti](primal_octagon_isolated_neighbour-v1.md#i-cinque-dischi)

## 2. Quando è imposta la geometria della faccia aggiuntiva

Prendiamo la doppia corona di due ottagoni $A,B$ e la faccia $X$ al capo del
raggio fra i settori consecutivi $F,G$ di uno dei centri, diciamo $A$. Qui si
tiene conto anche dei settori grandi omessi dal disco. Fra $F,G$ almeno uno è
esclusivo di $A$.

La faccia $X$ è esterna alla corona. Se coincidesse con un settore diverso da
$F,G$ di $A$, il contatto con almeno uno dei due settori $F,G$ darebbe una
curva che taglia tre archi. Due di questi sono lati disgiunti di $A$. Se
coincidesse con un settore esclusivo di $B$, si userebbero $A$, il settore
esclusivo tra $F,G$, $X$ e $B$. I tre lati tagliati sui centri, incluso quello
comune ai centri, sono disgiunti. Si avrebbe un taglio ciclico da quattro. La
coincidenza con $A$ ripeterebbe il lato comune con un settore, e quella con
$B$ darebbe un vicino comune aggiuntivo.

Se $X$ tocca un terzo settore di $A$, si sceglie fra $F,G$ un settore di cui
il lato su $A$ è disgiunto dal lato del terzo settore. La curva che attraversa
$A$, questo settore, $X$ e il terzo settore taglia quattro archi. Su entrambe
le sponde ci sono almeno due vertici di $A$ e un estremo esterno di uno degli
archi tagliati. Il taglio è ciclico.

Per un contatto con un settore esclusivo di $B$, si attraversano $A$, il
settore esclusivo fra $F,G$, $X$, il settore esclusivo di $B$ e $B$. La curva
taglia cinque archi. Tre archi del taglio sono sui centri e sono a due a due
disgiunti. Ogni sponda contiene almeno tre vertici dei centri e almeno un
vertice esterno, dunque almeno cinque per parità.

Se una sponda contiene esattamente cinque vertici, per la girth questi formano
un pentagono e ciascuno incide a un arco del taglio. Sia $u$ l'estremo del
lato $AB$ sulla sponda. Lungo il contorno di $A$, il vertice dopo $u$ deve già
incidere al lato tagliato su $A$, perché ogni vertice della sponda incide al
taglio. Lo stesso vale su $B$. I due raggi da questi vertici restano nella
sponda, perché i due archi tagliati fuori dai centri non hanno estremi sui
centri. I loro estremi esterni devono essere adiacenti per chiudere il
pentagono. Ne segue che la sponda è il settore comune di taglia cinque
all'estremo $u$ del lato $AB$. Un settore comune esagonale avrebbe già un
cammino di due archi fra quegli estremi esterni, e il lato aggiuntivo darebbe
un triangolo. Nel caso pentagonale, $X$ è precisamente la faccia che tocca
l'unico lato esterno del pentagono comune. I due contatti con i settori
esclusivi ai suoi fianchi sono quelli forzati ai due estremi di quel lato.

Ne segue che una faccia aggiuntiva di taglia data ha la geometria di
incollaggio del disco precedente oppure produce un taglio corto. Se tocca il
pentagono comune sul suo lato esterno, le due etichette delle estremità
indicano la stessa faccia, $R_0=R_8$ al primo settore comune e $R_3=R_{13}$ al
secondo. Il tratto si ferma alle prime porte perché due lati di bordo che
s'incontrano in una porta hanno facce esterne distinte. Queste sono le due
facce ai lati dell'arco uscente dal disco, che non è un ponte.
[Aggiunte per le diciotto forme](primal_octagon_two_esagons_cut_caps-v1.md#3-le-altre-diciotto-forme)

## 3. Due versanti sullo stesso lato intermedio

Se due versanti hanno in comune il lato della grande intermedia, la relazione
è reciproca. Le due facce ai capi del loro lato sono entrambe fuori dalla
classe dei versanti. Infatti, se una di esse fosse un versante, vedrebbe i due
versanti consecutivi e uno di loro dovrebbe essere la sua grande intermedia.
Per reciprocità quel versante avrebbe allora due grandi intermedie. La regola
iniziale invia quindi a ciascuna delle due facce terminali una metà del
versamento di ciascun versante.

Si considerano insieme due versanti entrambi attivi sul medesimo lato
intermedio. Il loro versamento totale è $s=q_1+q_2+2\le12$. Lo si può dividere
fra le due facce terminali in qualunque modo intero con al più sei unità per
estremo. Restano valide le maggiorazioni per i tratti di grandi già provate.
Ogni angolo dove arrivano entrambi i versamenti contava due incidenze da al
più quattro, e ora riceve al più sei in tutto. I versanti singoli seguono la
regola precedente e danno al più tre unità per incidenza.

Un membro di una coppia reciprocamente isolata ha un solo angolo $H,H,H$. Se
riceve da entrambi gli ottagoni che vede lì, quegli ottagoni sono una coppia
di versanti del tipo descritto. Infatti, sul loro lato verso il ricevente
hanno una faccia grande a un estremo e una piccola all'altro. Quel lato è
quindi un fianco del tratto di tre grandi di ciascun versante. Il lato fra i
due versanti è il loro lato intermedio. Ogni membro di una coppia ricevente
prende al più sei unità, e al più tre se prende da un solo versante.

### Il deficit dei profili senza faccia aggiuntiva

Per due ottagoni $A,B$ poniamo $t=\sigma''(A)+\sigma''(B)-480$. Ciascuna base
per tre grandi in due tratti è 236. Si aggiunge una unità in un $PH$ e due in
un $EH$, salvo il versamento da due di $L$ in quest'ultimo angolo. Un $PE$
aggiunge sei al netto del versamento, ed $EE$ ne aggiunge quattro al netto dei
versamenti.

Per il conteggio si possono usare le seguenti maggiorazioni locali. Scriviamo
$R$ per la terza faccia all'altro estremo del lato incontrato nell'angolo.

- In un $PE$ con $R=P$, un esagono con fianchi $P,H$ può dare sei. Con fianchi
  $P,E$ può dare sei se il raggio verso $E$ termina su $E$, o due se termina
  su $P$. Con fianchi $P,P$ può dare $7/2$ se entrambi i raggi terminano su
  $P$, e al più due altrimenti.
- In un $PE$ con $R=H$, può arrivare un versamento diretto da due soltanto se
  l'altro fianco dell'esagono è piccolo e il raggio corrispondente termina su
  $P$.
- In un $PE$ con $R=E$ il versamento viene dall'esterno. Per dare sei occorre
  che il settore dopo il pentagono, proseguendo in direzione opposta
  all'esagono, sia pentagonale e che il raggio fra i due pentagoni termini su
  $P$. Per dare quattro quel settore deve essere $HPPHPP$, quindi avere due
  fianchi pentagonali con entrambi i raggi terminanti su $P$.
- In un $EE$ di un profilo con due soli esagoni, il versamento di un esagono è
  al più due e richiede $A$ se l'altro fianco è $P$, oppure $L$ se l'altro
  fianco è $H$. Il primo richiede $R=E$ e il raggio verso $P$ terminante su
  $P$. Il secondo richiede $R=P$ e il raggio verso $H$ terminante su $E$.
  Possono versare al massimo due unità in tutto nell'$EE$. Anche un versamento
  in $EH$ richiede quella stessa incidenza di $L$ al fianco esagonale.

Questi limiti si leggono dai profili della scarica. Quando un esagono è comune
ai due centri, il raggio di un angolo $EH$ al lato condiviso termina già su un
settore dell'altro centro. Quella taglia è quindi fissata.
[Versamenti agli angoli](primal_hexagon_residual_profiles-v1.md#6-tutta-la-carica-positiva-si-può-attribuire-a-facce-grandi)

Se manca ogni aggiunta certificata nella riga, si escludono le taglie
corrispondenti ai capi dei raggi. La geometria del §2 giustifica questa
esclusione nel nucleo. Sulle taglie rimanenti si applicano le maggiorazioni,
identificando i due raggi che arrivano alla stessa faccia dietro un pentagono
comune. Si ottiene la seguente tabella di limiti inferiori.

| $t$ almeno | Profili |
|---:|:---|
| 5 | `500555500665`, `555500600655` |
| 8 | `500555560065`, `555006600555` |
| 10 | `550055600655` |
| 11 | `500555550066`, `500555556600`, `500555566005`, `500665550055`, `500665555005`, `550055550066`, `550055566005` |
| 13 | `550055660055` |
| 14 | `500555556006`, `550055556006`, `550055560065`, `550065556005` |
| 15 | `550055656005` |

Per esempio, in `500555556006` un centro è pentagonale su tutti i settori
piccoli e ha $\sigma''=240$. L'altro ha due $PH$ che aggiungono due unità in
tutto, due $EH$ di esagoni isolati che ne aggiungono quattro, e due $PE$ ai
raggi $R_4,R_0$. Il primo non riceve un versamento da sei dall'esterno perché
richiederebbe $R_3=P$, cioè $R_{13}=P$, e non riceve da un esagono incidente
perché $R_4\ne P$ e l'esagono ha fianchi $P,H$. Il secondo $PE$ è al pentagono
comune, oltre il quale si incontra l'altro centro. Qui $R_0\ne P$, e anche
questo angolo aggiunge sei. Si ha $t\ge2+4+12-4=14$.

I sei profili con $t\ge13$ hanno carica netta negativa perché ricevono al più
dodici. Degli altri dodici, quelli con $t\ge10$ non raggiungono zero con un
solo versante anche se l'altro membro ha una coppia di versanti. Il massimo in
quel caso è $3+6=9$. Per tutti gli otto profili in quelle righe, i due angoli
$H,H,H$ devono quindi essere assistiti da due coppie di versanti, quattro
ottagoni distinti.

## 4. Ripartizione estendibile e intervalli in difetto

Si fissa l'insieme dei blocchi di due ottagoni per i quali manca una mossa. I
versamenti singoli sono assegnati come prima. Una coppia di versanti attivi
sul lato intermedio identifica un arco fra i blocchi riceventi, con quantità
$s_e$ da spartire. Fra i soli blocchi da tenere negativi, questi archi danno
un grafo di grado al più due. Ognuno dei due membri del blocco può ricevere da
una sola coppia di versanti. I due estremi di uno stesso arco non possono
appartenere allo stesso blocco. In tal caso i versanti sarebbero vicini grandi
comuni di due ottagoni reciprocamente isolati.

Sia $U$ il limite per estremo, pari a sei nel §3 e a cinque dopo il §5. Su
ciascun estremo di $e$ si attribuiscono prima $\ell_e=\max(0,s_e-U)$ unità. Le
$h_e=s_e-2\ell_e$ rimanenti possono essere suddivise liberamente. Se l'altro
estremo è fuori dall'insieme da tenere negativo, gli si assegnano tutte le
unità rimanenti. Per un blocco $i$ resti $c_i$ il suo deficit $t_i$ meno uno,
meno i suoi versamenti singoli e meno tutte le attribuzioni $\ell_e$
incidenti. Il blocco resta negativo se riceve al più $c_i$ unità rimanenti. Un
valore $c_i<0$ è già un testimone di insufficienza su un solo blocco.

Su un cammino $1,\ldots,m$ si decide da sinistra a destra. Sul collegamento
successivo si assegna a $i$ quanto più possibile della sua quantità $h_i$,
entro la riserva rimasta a $i$. Si passa il resto al blocco seguente. Se
quello che arriva a $i$ supera $c_i$, la parte a sinistra non poteva
trattenerne di più. Più precisamente, il resto dopo $i$, partendo da zero,
soddisfa

$$
r_i=\max(0,r_{i-1}+h_i-c_i).
$$

Se $r_{i-1}>c_i$, l'ultimo tratto partito con resto zero dà un intervallo $J$
in cui la somma degli $h_e$ degli archi interni supera la somma dei $c_i$. Si
registra l'inizio di quel tratto durante la scansione.

Su un ciclo, se la somma degli $h_e$ supera la somma dei $c_i$, l'intero ciclo
è un testimone. Altrimenti si spezza il ciclo dopo un minimo delle somme
prefisse di $h_i-c_i$, in un verso fissato. Ogni suffisso del giro così
orientato ha somma al più zero. Per i suffissi che oltrepassano l'origine
dell'ordine iniziale, si usa anche che la somma totale è non positiva.
Partendo con resto zero, il calcolo sul giro finisce quindi con resto zero,
salvo che trovi durante il percorso un intervallo in difetto. L'argomento vale
anche per un ciclo di due archi paralleli.

Gli intervalli con eccedenza interna sono ostacoli a qualunque ripartizione,
perché tutte quelle unità devono essere assegnate entro l'intervallo. Quando
non ce ne sono, il procedimento fissa la ripartizione intera,
indipendentemente dalla futura colorazione. In ordine fissato dei semiarchi,
la visita di tutti i cammini e cicli richiede $O(n)$ su una mappa. Il
risultato è una scelta estendibile dei versamenti oppure un intervallo
esplicito di coppie e versanti. Per la copertura generale resta da ricavare
una riduzione certificata o un taglio da ciascuno dei tipi di intervallo
ancora possibili.

## 5. Un'unità attraverso il raggio

### Il versante di carica cinque che rimane

Per $q=5$ l'extra sulla base 228 è sette. Si riusa il controllo per estremi
della striscia del §1. Con entrambi gli estremi $P$, in $PEPEP$ ciascuno dei
due esagoni perde almeno quattro unità sui suoi due angoli $PE$. In $PEEPP$
resta necessario il contributo diretto da sei al primo $PE$. In $PEEEP$ ogni
$PE$ deve ancora pesare 20, poiché altrimenti si aggiungono almeno due unità
alle sei degli estremi e dei due $EE$. Tornano quindi i dischi del §1. Con
entrambi gli estremi $E$, $EPPPE$, $EEPPE$ ed $EPEEE$ richiedono ancora il
peso 20 ai loro $PE$. In $EPEEE$ la base è sei, in $EPPPE$ e $EEPPE$ ogni
perdita non nulla in un $PE$ è di almeno quattro. Le altre strisce a due
estremi esagonali superano sette.

Con un estremo $P$ e uno $E$, si ottengono le condizioni seguenti, con
l'orientamento da $P$ verso $E$.

- In $PPPEE$, se $R_7=P$ c'è il disco precedente. Senza $L$ il primo $PE$ deve
  pesare 20. Il versamento diretto richiede $R_6=P$ e $R_5=E$. L'estremo della
  coppia $PP$ sarebbe altrimenti grande, senza versamento, oppure pentagonale,
  caso escluso dai pentagoni consecutivi. Il versamento esterno richiede
  invece $R_6=E$ e $R_5=P$. In quel caso $R_4=P$ darebbe tre vicini
  pentagonali consecutivi al settore 4. La tabella usa $R_4=E$ oppure $R_7=E$.
  Con $R_4=R_7=H$ si conserva questa configurazione come sola eccezione.
- In $PPEPE$ e $PEPPE$ gli estremi costano tre. L'esagono interno ha un $PE$
  in cui i versamenti esterni sono esclusi. Se è $HPPHPP$, perde cinque unità
  in tutto e supera il margine. Altrimenti quel $PE$ deve ricevere due unità e
  l'altro sei dall'esterno. In $PPEPE$ l'esagono estremo deve versare
  direttamente, imponendo $R_7=P$. Un versamento esterno da quattro
  richiederebbe l'esagono interno $HPPHPP$, già escluso dalla somma. In
  $PEPPE$ il contributo esterno all'esagono interno impone $R_6=P$. All'altro
  esagono, $R_7=P$ darebbe tre pentagoni consecutivi intorno al settore 6. Si
  ha quindi $R_7=E$.
- In $PPEEE$ l'unico $PE$ pesa 20. Con $L$ all'estremo i due $EE$ costano
  quattro e due. Senza $L$ il suo $EH$ costa due e i due $EE$ devono pesare
  22. In questo secondo caso l'esagono mediano versa in entrambi come
  $HEPPEE$. Il $PE$ riceve direttamente con $R_4=E,R_5=P$, oppure dall'esterno
  con $R_4=P,R_5=E$. Nel secondo caso, se $R_7=P$, si usa il ciclo della
  tabella. Altrimenti il mediano $HEPPEE$ impone $R_6=P,R_7=E$ e un pentagono
  $M_6$ sul suo lato esterno mediano.
- In $PEEEE$ l'unico $PE$ pesa 20 per versamento diretto, quindi
  $R_4=P,R_5=E$. L'esagono estremo è $L$, perché altrimenti i tre $EE$ e
  l'$EH$ costano già otto. Si ha $R_7=P$. L'esagono vicino a $L$ non versa. Il
  suo altro $EE$ riceve allora dall'esagono al posto 5, che ha i due raggi di
  taglie $E,P$. Ne segue $R_6=P$.

In $PPPPE$ la somma non vale sette. In $PEPEE$ la spesa sarebbe oltre sette,
perché il $PE$ opposto all'estremo pentagonale, per l'esagono isolato interno,
non può pesare 20. Oltre il suo pentagono c'è un esagono con fianchi $P,E$. In
$PEEPE$ anche con margine sette tutti i $PE$ devono pesare 20. Quello verso il
pentagono estremo non riceve dall'esterno, e gli altri due si affacciano su
esagoni che non sono $HPPHPP$ e su un solo pentagono. Tutti i contributi non
massimi darebbero un extra di almeno quattro. Si torna al disco precedente per
$PEEPE$.

Qui $M_6$ è la faccia sul lato mediano del tratto esterno del settore 6. Si
incolla sul settore e, dove conservati, su $R_6,R_7$ lungo i lati che escono
dai due estremi di quel tratto. Un contatto con un altro settore darebbe un
taglio di quattro passando per il centro e i due settori. Se i due lati sul
centro sono disgiunti, ogni sponda ha due vertici centrali e un estremo
esterno. Se sono consecutivi, una sponda aciclica dovrebbe avere il loro
estremo comune e un estremo del lato mediano. Quei due vertici non sono
adiacenti, poiché l'arco uscente dal centro è il raggio. Infine $R_6,R_7$ non
si toccano quando il settore 6 è esagonale, per il taglio di tre che passa per
quel settore e le due facce.

| Profilo | Aggiunte | Porte | Chiusura | Parole ammesse ai ranghi da zero in poi |
|:---:|:---|---:|:---|:---|
| 00055566 | $R_5=E,R_6=P$ | 11 | ciclo | $1583,984,850,664,698,990,1077,528,7$ |
| 00055566 | $R_4=E,R_5=P$ | 11 | soppressione $3,4$ | $610,223,142,133,90$ |
| 00055566 | $R_6=R_7=M_6=E$ | 13 | ciclo | $8649,9697,6980,6999,9186,10365,8965,4547,1042$ |
| 00055656 | $R_7=P$ | 11 | ciclo | $1313,579,495,443,533,676,839,952,841,477,221,12$ |
| 00055666 | $R_4=P,R_5=E,R_7=P$ | 12 | ciclo | $3641,2800,2127,2136,2650,2786,2609,2260,1021,114$ |
| 00055666 | $R_4=E,R_5=P$ | 12 | soppressione $3,4$ | $1282,335,259,138,253,192,43$ |
| 00055666 | $R_7=E,M_6=P$ | 13 | soppressione $6,14$ | $2070,958,149,241,261,285,298,266,277,214,181,133,82,58,24,27,20,1$ |
| 00056556 | $R_6=P,R_7=E$ | 11 | soppressione $0,7$ | $352,262,179,147,114,68,33,5$ |
| 00056666 | $R_4=R_6=R_7=P$ | 13 | soppressione $5,13$ | $3389,958,634,297,346,385,393,397,152,15$ |

In ciascuna soppressione il lato è comune a due facce conservate. La fusione
lascia tutti gli altri archi interni su cicli. La chiusura toglie due vertici
e mantiene le porte. I cicli sulle porte coprono tutte le parole di parità.

### Il trasferimento alla faccia al capo del raggio

Rimane il caso $00055566$ con $R_4=R_7=H,R_5=P,R_6=E$. Il versamento
all'angolo tra i settori 5 e 6 può provenire soltanto da $R_6$, un $HPPEEE$ o
$HEPPEE$ con l'estremo della coppia $PP$ su un pentagono. In entrambi i
profili, dopo il settore 6 e allontanandosi dal settore 5 lungo $R_6$, si
trova un esagono. È $M_6=E$.

Si trasferisce un'unità da questo ottagono a $R_7$, invece di inviarla da uno
dei due angoli $H,H,H$. Restano cinque unità da inviare fra i due angoli.
Sulla faccia $R_7$ l'unità va nell'angolo $EE$ dei settori 6 e 7. Il settore 6
ha i vicini in ordine $H,P,E,E,H,E$ e un solo pentagono. Il settore 7 tocca
tre grandi distinte, il centro, il settore 0 e $R_7$. Nessuno dei due esagoni
può versare secondo i profili della scarica. Quell'angolo pesa quindi 24 prima
dell'unità e 23 dopo. Ogni angolo potrebbe ricevere una sola unità di questo
tipo, perché il lato fra i due esagoni ha un unico altro estremo.

La faccia $R_7$ ha almeno tre esagoni consecutivi intorno a sé. Sono il
settore 7, il settore 6 e $M_6$. Il settore 6 è intermedio. I due raggi del
settore 6 verso questi vicini, ora letti intorno a $R_7$, terminano
rispettivamente sul centro grande e su $R_6=E$. In particolare nessuno dei
versanti residui di carica cinque riceve un'unità così, poiché ha due soli
esagoni.

Se un ottagono con tre grandi consecutive riceve l'unità, contiamo l'extra
dopo tutti questi nuovi trasferimenti.

- Un tratto da almeno quattro esagoni ha almeno tre angoli $EE$. Uno aggiunge
  tre unità e ciascuno degli altri almeno due. Su una striscia di lunghezza
  cinque c'è inoltre un estremo $P$, oppure c'è un quarto $EE$. L'extra è
  almeno otto.
- In un tratto da tre che arriva a un estremo della striscia, l'esagono
  estremo non può essere $L$. Se è il settore 7, ha tre vicini grandi. Se è
  $M_6$, il raggio verso l'esagono intermedio termina su $E$ e non su $P$. Il
  suo $EH$ aggiunge due unità. L'altro estremo della striscia ne aggiunge
  almeno una. I due $EE$ aggiungono almeno cinque in tutto. Si torna ad almeno
  otto.
- Un tratto da tre al centro della striscia è $PEEEP$. Il settore 7 è a un
  capo del tratto e non versa. Nel suo $PE$ non arriva nemmeno un versamento
  esterno, perché oltre il pentagono c'è una grande. L'extra supera sette.

Perciò tutti gli altri versanti hanno carica al più quattro anche dopo l'unità
ricevuta. Ciascuno può rendersi negativo mandando al più cinque unità dalla
coppia di angoli $H,H,H$. I due versanti reciproci possono spartire la loro
somma con al più cinque per estremo. La regola del §4 si applica con $U=5$.

### Conseguenze per la selezione

Un membro di una coppia che riceve l'unità ha una striscia con tre esagoni
consecutivi. I due $EE$ aggiungono almeno cinque unità e l'altra striscia
almeno due. Il suo punteggio dopo tali unità resta almeno 243 prima dei
versamenti dai $H,H,H$. Questo preserva le maggiorazioni sull'inoltro lungo il
lato isolato. Negli altri conti ogni $EE$ che riceve l'unità pesa ancora
almeno 23, mentre i $PH,EH$ e i tratti di facce grandi mantengono le stime
precedenti. In particolare nei casi di parità rispetto alla soglia 240 un
estremo pentagonale o un esagono estremo senza il versamento di $L$ dà ancora
un extra positivo. Con due estremi $L$, gli angoli $EE$ del tratto mantengono
un extra positivo. Il limite sulle taglie e il conteggio dei blocchi di carica
non negativa si conservano.

Una coppia con due esagoni in tutto non riceve queste unità. Riceve al più
dieci dai versanti. La tabella del §3 esclude quindi tredici dei diciotto
profili in assenza della loro faccia aggiuntiva. Restano i due profili con
limite 5, i due con limite 8 e quello con limite 10. Ciascuno richiede
rispettivamente almeno due, tre e quattro versanti. L'ultimo può raggiungere
al più carica netta zero.

### Densità con le sole coppie a carica positiva

Si possono escludere tutte le coppie di carica netta zero. Infatti, ogni
coppia rimasta ha almeno un esagono fra i settori piccoli, quindi un deficit
positivo prima dei versamenti fra grandi. Se riceve un'unità attraverso un
raggio, il conto per la striscia con tre esagoni lascia ancora un deficit
positivo. Per raggiungere zero deve dunque ricevere da almeno un versante
attraverso un angolo $H,H,H$.

Ciascun versante attivo finisce con carica negativa e partecipa al versamento
verso al più due coppie. Se si scartano $z$ coppie nulle, ci sono quindi
almeno $z/2$ blocchi singoli a carica negativa. Siano $m$ il numero totale di
blocchi negativi, $a$ il numero di candidati conservati e $b=a+z+m$ il numero
di blocchi grandi. Si ha $b\le a+3m$ e $480\le100a-m$. Ne segue

$$
301a\ge b+1440.
$$

Si conserva la densità lineare dei candidati. In particolare esce dalla lista
`550055600655`, l'unico dei diciotto profili con limite 10. I due profili con
limite 8, se ricevono da un solo versante su uno dei membri, prendono al più
$5+3=8$ e si scartano. Quando sono candidati richiedono quattro versanti
distinti.

### I versamenti singoli sui due profili con limite cinque

La costruzione del §4 vale anche mettendo i versanti singoli come archi, con
un limite $U_e$ specifico per arco. A una coppia ricevente, ognuno dei due
membri ha un unico angolo $H,H,H$. Quell'angolo riceve o da una coppia di
versanti o da uno singolo. Quindi il grafo degli archi fra le coppie scelte ha
ancora grado al più due.

Per un versante singolo con importo $s_e$ scegliamo $U_e=\lceil s_e/2\rceil$.
Con due versamenti singoli una coppia di deficit almeno cinque può avere
carica positiva solo se il deficit è cinque e entrambi i versanti devono
mandare cinque unità ciascuno. Entrambi gli archi hanno due unità obbligatorie
a ciascun estremo. Resta su ciascun arco un'unità da assegnare. Per mantenere
non positiva la coppia basta farle ricevere al più una di queste due unità.

Sul sottografo delle coppie in questa situazione, si mandano all'esterno le
unità degli archi che escono dal sottografo. In ogni cammino o ciclo si
orientano nello stesso verso gli archi interni e si assegna l'unità
all'estremo di arrivo. Ogni blocco riceve al più un'unità. L'ordine dei
semiarchi fissa il verso. Questo passo è lineare e preserva tutti i limiti per
angolo.

I due profili con limite cinque rimangono candidati solo con almeno una coppia
di versanti e un terzo versante. Una coppia di versanti da sola dà al più
cinque. Con i due profili con limite otto restano quattro profili dei diciotto
di partenza.

## 6. Tre nuovi dischi imposti da carica positiva

Per una coppia che rimane candidata si ha $t\le9$. Infatti si è esclusa la
carica zero e dalla prima scarica arrivano al più dieci unità. Assumiamo che
manchino le singole aggiunte del catalogo precedente. In tre delle quattro
righe restanti si possono allora determinare due facce vicine.

- In `500555500665`, il secondo centro ha tutti i settori piccoli pentagonali.
  Sul primo centro mancano $R_6=P$ e $R_7=P$. Il suo $EE$ perde quattro unità,
  perché il primo esagono non può essere $L$ e il secondo non può essere $A$
  versante. I $PH$ e l'$EH$ ne aggiungono altre cinque. L'unico $PE$, al
  raggio $R_7$, senza contributo porterebbe il deficit a undici. Non può
  ricevere direttamente da un $HPHPPE$, che richiederebbe $R_6=P$. Deve
  ricevere sei dall'esterno con $R_7=E,R_0=P$.
- In `500555560065`, il secondo centro ha ancora tutti i settori piccoli
  pentagonali. Sul primo entrambi gli esagoni sono isolati nella loro
  striscia, ciascuno con fianchi $H,P$. La somma nei $PH$ e negli $EH$ dà sei
  unità. Un $PE$ è al raggio $R_3=R_{13}=H$ e ne aggiunge altre sei. Il $PE$
  al raggio $R_7$ deve ricevere dall'esterno, altrimenti il deficit è
  quattordici. L'unico versamento possibile richiede $R_7=E,R_0=P$.
- In `555500600655`, sul primo centro il solo $PE$ è a $R_6$ e vede un esagono
  con fianchi $H,P$. Senza versamento questo centro aggiunge nove unità di
  deficit, contando i suoi $PH,EH$. Il secondo ne aggiunge due per i quattro
  pentagoni e l'esagono singolo. Occorre dunque un contributo esterno nel
  primo $PE$, che impone $R_6=E,R_7=P$.

Le due aggiunte di ogni riga sono al capo dei raggi consecutivi di un
pentagono. Condividono il lato che esce dal vertice mediano del suo tratto
esterno. La geometria del §2 esclude contatti ulteriori con la doppia corona
oppure dà un taglio corto. Fra le due facce aggiunte c'è un solo lato comune.
Si conservano gli otto settori e le due aggiunte. Il ciclo sulle quattordici
porte toglie 22 vertici.

| Profilo | Aggiunte | Nuove parole ai ranghi da zero in poi |
|:---:|:---|:---|
| 500555500665 | $R_0=P,R_7=E$ | $27349,33038,34252,34816,33560,24698,10488,1084,6$ |
| 500555560065 | $R_0=P,R_7=E$ | $27393,31565,33866,36019,34365,24698,10497,888$ |
| 555500600655 | $R_6=E,R_7=P$ | $27017,31416,35160,36366,35128,24093,8868,1243$ |

Ogni riga esaurisce le 199.291 parole di parità. Si può quindi scegliere la
riduzione prima di colorare.

### Il profilo con due esagoni ancora candidato

Rimane `555006600555` quando $R_0=H$ e $R_{13}$ è esagonale o grande. Sul
primo ottagono la striscia con un solo esagono e quella con quattro pentagoni
danno deficit due. Sul secondo ottagono le strisce sono tre pentagoni e due
esagoni. I due esagoni hanno fianchi $H,E$ e nessuno è $L$ perché $R_{13}\ne
P$. I due $EH$ aggiungono quattro unità, l'$EE$ ne aggiunge quattro e i due
$PH$ ne aggiungono due. Il deficit del secondo ottagono è sei. Dunque $t=8$ e,
per carica positiva, occorrono due coppie di versanti.

L'esagono comune ai due centri è il settore 6. Il vicino grande del primo
centro sul lato successivo è uno dei quattro versanti. Il suo lato verso il
primo centro è al fianco del tratto delle sue tre grandi. Il settore 6 è
quindi l'estremo della sua striscia piccola. La faccia $R_3$, che viene subito
dopo quell'estremo, è piccola.

Se $R_3=P$ e $R_{13}=E$, si aggiungono entrambe le facce. Tocca loro un lato
ciascuna sul tratto esterno del settore comune esagonale. I due lati sono
consecutivi e le due facce condividono l'arco uscente dal vertice mediano di
quel tratto. La geometria del §2 si applica a ciascuna aggiunta. Il disco ha
quindici porte. Il ciclo toglie 22 vertici. I ranghi da zero in poi
esauriscono le 597.871 parole di parità.

$$
65261,70408,78154,95054,110949,101529,57680,15258,3194,384.
$$

Per questo profilo restano $(R_3,R_{13})=(E,E),(P,H),(E,H)$, sempre con
$R_0=H$ e quattro versanti.

Nel sottocaso $(P,H)$, il versante che tocca l'esagono comune lo vede
isolato all'estremo della propria striscia. L'esagono ha tre vicini
grandi. Non può versare, e l'apice $R_{13}=H$ esclude un versamento
esterno nel suo $PE$. Il $PE$ e l'$EH$ costano dunque sei e due unità.
L'altro capo della striscia ne richiede almeno una. Anche dopo lo
spostamento di unità attraverso i raggi, la carica di questo versante
è al più tre. Al primo centro della coppia arriva quindi da quel
lato un versante che manda al più quattro unità in tutto. La sua
coppia di versanti ha importo complessivo al più nove.

I tre sottocasi escono tutti dalla selezione usando la riserva
dell'esagono comune. [Chiusura tramite le cariche delle facce piccole](primal_octagon_small_face_reserve-v1.md#3-chiusura-del-profilo-555006600555)

## 7. Verifica sui dischi e sulle mappe oracolo

Per ciascuna delle tre chiusure del §1 si è costruita una mappa aggiungendo un
ciclo esterno sulle porte. La riduzione fino a $\Theta$ e la risalita hanno
ricostruito la colorazione di Tait in tutti e tre i casi.

Nelle 151 mappe oracolo si contano 93 occorrenze del primo disco, una del
secondo e cinque del terzo. Per ciascun tipo è stata ripetuta la ricostruzione
da $\Theta$ ignorando i colori del file. Si sono controllati tutti gli archi e
le incidenze della mappa ricostruita.

| Disco | Riga della mappa | Vertici originali | Vertici con la chiusura | Rango iniziale |
|:---:|---:|---:|---:|---:|
| 00056655 con $R_4=P$ | 2 | 16098 | 16096 | 0 |
| 00056665 con quattro pentagoni aggiunti | 61 | 16068 | 16050 | 6 |
| 00065666 con tre pentagoni aggiunti | 19 | 16080 | 16064 | 5 |

Si sono verificate da $\Theta$ anche le nove chiusure della tabella del §5 e i
tre dischi su quattordici porte del §6 su mappe artificiali con un ciclo
esterno. Per `500555500665` è riuscita la stessa risalita con le due aggiunte
sulla riga 59 del file. La chiusura passa da 16.056 a 16.034 vertici e il
rango iniziale è 5. Per il disco a quindici porte di `555006600555`, la
mappa artificiale passa da 52 a 30 vertici e si ricostruisce da $\Theta$
partendo dal rango 5.

Il controllo della ripartizione ha confrontato la regola di cammino e ciclo
con le disuguaglianze di tutti gli intervalli su 349.524 istanze, con capacità
e quantità intere da zero a tre. I test finiti affiancano la prova delle
disuguaglianze del §4.
[File oracolo](../../ct/maps_3000_maps_of_8000_faces.colored.planar)
