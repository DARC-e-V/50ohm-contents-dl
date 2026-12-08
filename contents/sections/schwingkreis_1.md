<margin>
[picture:1019:e_frequenzabhängiger_widerstand:Dépendance en fréquence du condensateur et de la bobine comparée à une résistance classique]
[picture:1020:e_herleitung_tiefpass:Dérivation du circuit passe-bas à partir d'un diviseur de tension]
</margin>

Dans les chapitres sur les condensateurs et les bobines, nous avons déjà appris que ces deux composants possèdent une résistance dépendante de la fréquence. La figure [ref:e_frequenzabhängiger_widerstand] montre qualitativement que la résistance d'une résistance ohmique est indépendante de la fréquence, tandis que la résistance d'un condensateur diminue hyperboliquement avec l'augmentation de la fréquence et que la résistance d'une bobine augmente linéairement avec l'augmentation de la fréquence.

À partir de ces composants, on peut construire ce qu'on appelle des filtres de fréquence passifs, que nous allons maintenant examiner de plus près. Dans la première partie de ce chapitre, nous nous intéressons à des filtres simples, à savoir les filtres passe-haut et passe-bas. Ces filtres permettent de supprimer des plages de fréquences indésirables au-dessus ou au-dessous d'une fréquence de coupure. Dans la deuxième partie, nous nous consacrons ensuite à des filtres plus complexes, comme par exemple les filtres passe-bande.

Nous commençons par la dérivation d'un filtre passe-bas en tant que *circuit RC*. Le point de départ est à l'étape (1) le circuit d'un diviseur de tension, comme illustré dans la figure [ref:e_herleitung_tiefpass] et que nous avons déjà rencontré. Nous rappelons que pour un diviseur de tension, la relation suivante s'applique : 

$\frac{U_1}{U_2} = \frac{R_1}{R_2}$

Cela signifie par exemple : si la résistance $R_2$ est deux fois plus grande que la résistance $R_1$, alors la tension $U_2$ est également deux fois plus grande que la tension $U_1$.

Dans l'étape (2), nous remplaçons la résistance $R_2$ par le condensateur $C_1$. Ensuite, nous redessinons légèrement le circuit à l'étape (3) pour obtenir la représentation usuelle d'un passe-bas.

---

Nous retenons : un passe-bas n'est au départ rien d'autre qu'un diviseur de tension. C'est pourquoi nous pouvons également le considérer exactement ainsi dans la suite. Dans la figure [ref:e_wiederstaende_tiefpass], les évolutions des résistances en fonction de la fréquence sont à nouveau représentées. Considérons d'abord les basses fréquences : dans ce cas, la résistance du condensateur est grande, de sorte qu'une tension élevée est présente à la sortie. Si la fréquence augmente, la résistance du condensateur devient de plus en plus petite, et selon le principe du diviseur de tension, la tension de sortie diminue également.

De cette manière, on obtient l'évolution de la tension, comme montré dans la figure [ref:e_tiefpass_frequenzgang]. Ainsi, l'idée centrale du passe-bas est également expliquée : les hautes fréquences sont fortement atténuées, tandis que les basses fréquences traversent le filtre en grande partie sans entrave. Un exemple d'application d'un passe-bas est son utilisation derrière les amplificateurs d'émission, pour filtrer les harmoniques qui apparaissent en raison des distorsions.

<margin>
[picture:1021:e_wiederstaende_tiefpass:Comportement qualitatif des résistances dans le diviseur de tension passe-bas]
[picture:1024:e_tiefpass_frequenzgang:Évolution qualitative de la tension $U_\text{A}$ au passe-bas]
</margin>

[question:ED208]
[question:ED201]

<indepth>
La *fréquence de coupure* ($f_\text{g}$) d'un passe-bas est la fréquence à laquelle le signal de sortie commence juste à être sensiblement atténué. Elle marque donc la transition entre la bande de fréquences que le filtre laisse passer en grande partie sans entrave et la bande dans laquelle l'atténuation augmente nettement. Formellement, la fréquence de coupure est définie de telle sorte qu'à cette fréquence, la puissance de sortie est tombée à la moitié de la puissance d'entrée ($\qty{-3}{\dB}$). Comme la puissance est proportionnelle au carré de la tension, cela correspond à une diminution de la tension de sortie à environ $\qty{70}{\percent}$ de sa valeur d'origine ($\frac{1}{\sqrt{2}}$). En pratique, on reconnaît donc souvent la fréquence de coupure au point où la tension de sortie devient nettement plus faible et où la réponse en fréquence commence à « plonger ». En dessous de la fréquence de coupure, les basses fréquences sont transmises presque sans modification ; au-dessus de la fréquence de coupure, les fréquences plus élevées sont de plus en plus atténuées.
</indepth>

---

Dans un passe-haut, en revanche, les basses fréquences sont fortement atténuées, tandis que les hautes fréquences traversent ce filtre à peine atténuées. On y parvient en échangeant le condensateur et la résistance comme illustré dans la figure [ref:e_wiederstaende_hochpass]. La réponse en fréquence d'un passe-haut est montrée qualitativement dans la figure [ref:e_hochpass_frequenzgang]. Un exemple d'application d'un passe-haut est son utilisation dans un coupleur d'antenne, par exemple pour filtrer la bande des ondes courtes avant un récepteur VHF afin d'éviter les interférences dues à l'exploitation des ondes courtes.

<margin>
[picture:1025:e_wiederstaende_hochpass:Comportement qualitatif de la résistance dans le diviseur de tension passe-haut]
[picture:1022:e_hochpass_frequenzgang:Évolution qualitative de la tension $U_\text{A}$ sur le passe-haut]
</margin>

[question:ED211]
[question:ED202]

---

Les circuits RC simples ont l'inconvénient que leurs flancs dans la zone limite sont plutôt plats. De plus, l'impédance minimale d'un passe-bas RC est déterminée par la résistance $R$. Cependant, la résistance $R$ peut être remplacée par une bobine, qui se comporte de manière opposée à un condensateur en fonction de la fréquence. Il est donc naturel de combiner des bobines et des condensateurs pour créer des passe-haut et des passe-bas.
Pour les *hautes fréquences, la résistance de la bobine est élevée*, tandis que la résistance du condensateur est faible.
Pour les *basses fréquences, la résistance de la bobine est faible*, tandis que la résistance du condensateur est élevée.
Selon le composant sur lequel la tension de sortie est mesurée, on obtient un passe-haut ou un passe-bas. En se rappelant que la résistance de la bobine $X_\text{L}$ est également élevée à haute fréquence, on peut rapidement identifier un circuit comme un passe-haut ou un passe-bas en regardant sur quel composant la tension de sortie est mesurée.

<tip>
Pour les circuits avec condensateur et bobine, la règle simple suivante s'applique également : si la branche supérieure du diviseur de tension contient un *H* droit – comme dans *H*aut (passe-haut), alors il s'agit d'un passe-haut. Si la branche supérieure contient une résistance ou une bobine, il s'agit d'un passe-bas.
[picture:1023:e_hochpass_tipp:Astuce pour mémoriser]
</tip>

[question:ED209]
[question:ED212]

---

Les questions suivantes concernent une application pratique de nos filtres. Bien sûr, plusieurs composants dépendant de la fréquence peuvent également être utilisés dans un circuit, de sorte que la transition dans la région de la fréquence de coupure devient plus raide. Avec l'indice donné, tu devrais maintenant pouvoir facilement reconnaître quels circuits sont utilisés dans les deux questions suivantes.

[question:ED210]
[question:ED213]

Un autre exemple pratique d'une combinaison de bobines et de condensateurs en tant que filtre est le diplexeur expliqué en marge.

<indepth>
*Exemple pratique Diplexeur :* Les passe-haut et passe-bas passifs sont également utilisés dans les diviseurs de fréquence. L'exemple ci-dessous montre un circuit pour un soi-disant diplexeur pour $\qty{2}{\meter}$ et $\qty{70}{\centi\meter}$. Il peut être utilisé, par exemple, pour connecter un appareil radio $\qty{2}{\meter}$ et un appareil radio $\qty{70}{\centi\meter}$ à une antenne double bande commune. Inversement, on pourrait aussi utiliser des antennes séparées pour $\qty{2}{\meter}$ et $\qty{70}{\centi\meter}$ sur un appareil VHF/UHF double bande, par exemple pour utiliser une antenne omnidirectionnelle pour la radio directe en $\qty{2}{\meter}$ et une antenne directionnelle pour la radio via relais en $\qty{70}{\centi\meter}$.
Avant la sortie $\qty{2}{\meter}$, on voit un passe-bas, avant la sortie $\qty{70}{\centi\meter}$ un passe-haut - chacun combiné à partir de 5 composants dépendant de la fréquence.
[picture:939:e_circuit_diplexer:Schéma du diplexeur $\qty{2}{\meter}$/$\qty{70}{\centi\meter}$]
[photo:171:e_example_diplexer:Exemple de montage]
</indepth>

<indepth>
*Deux termes similaires, mais qui signifient des choses différentes :*
  
Un *diplexeur* sépare ou combine différentes plages de fréquences, comme décrit ci-dessus. 

Un *duplexeur* permet l'émission et la réception simultanées sur la même antenne, bien que l'émetteur et le récepteur fonctionnent sur des fréquences proches, comme par exemple dans les relais FM. En Suisse, le [groupe UHF HB9UF](https://www.hb9uf.ch/), entre autres opérateurs, exploite de tels relais (en anglais *repeater*).

</indepth>

<indepth>
[photo:320:e_tiefpass_selbstbau:Filtre passe-bas auto-construit]
Les filtres mentionnés ci-dessus peuvent bien sûr être merveilleusement calculés et construits soi-même pour toutes les plages de fréquences. Le recueil de formules contient les formules nécessaires, et il existe naturellement aussi de nombreuses propositions de construction et programmes de calcul. Les bobines nécessaires peuvent souvent être facilement fabriquées soi-même. Pour cela, un petit stock de fil de cuivre émaillé de $\qty{0,8}{\milli\meter}$ suffit pour des bobines à air stables avec de petites valeurs d'inductance. Pour les grandes valeurs d'inductance, par exemple pour les bandes d'ondes courtes, on peut se débrouiller avec du fil de cuivre émaillé de $\qty{0,2}{\milli\meter}$ et du matériau de noyau avec les valeurs $A_\text{L}$ correspondantes, afin de pouvoir fabriquer soi-même les bonnes valeurs à tout moment. Les dimensions nécessaires, les nombres de spires, etc. peuvent également être facilement obtenus via le recueil de formules, les propositions de construction ou les programmes de calcul.
</indepth>  

---

Nous avons maintenant appris à connaître les circuits RC et LC simples comme filtres passe-haut et passe-bas. Cependant, à partir de condensateurs et de bobines, on peut réaliser d'autres types de filtres qui vont au-delà des simples passe-haut et passe-bas. Nous allons maintenant les examiner de plus près dans la deuxième partie, à savoir les *circuits oscillants*.

<margin>
[picture:1026:e_rp_schwingkreis:(a) Circuit oscillant série (b) Circuit oscillant parallèle]
</margin>

Dans les circuits oscillants, la bobine et le condensateur sont disposés – selon l'effet de filtrage souhaité – de manière à ce qu'une résistance particulièrement élevée ou particulièrement faible apparaisse à une certaine fréquence. Ainsi, les fréquences au-dessus ou en dessous de cette fréquence sont atténuées ou laissées passer de manière ciblée.

La disposition de la bobine et du condensateur peut se faire soit en série, soit en parallèle. On distingue ainsi les circuits oscillants série (a) et les circuits oscillants parallèle (b), comme représenté dans la figure [ref:e_rp_schwingkreis].

---

Si l'on connecte une bobine et un condensateur en parallèle et que l'on applique par exemple une impulsion rectangulaire à cet assemblage, celui-ci entre en oscillation. Le condensateur chargé a maintenant stocké de l'énergie dans le champ électrique, qui se dissipe cependant à travers la bobine. Le courant traversant la bobine crée un champ magnétique en son sein, ce qui oppose d'abord une résistance au passage du courant. Dès que le champ magnétique est établi, le condensateur se décharge complètement. L'énergie est maintenant stockée dans le champ magnétique de la bobine. Mais comme le condensateur ne peut plus se décharger davantage ni maintenir un courant, le champ magnétique ne peut être maintenu. Le champ magnétique de la bobine se décharge et génère une tension dans le sens opposé. Cette tension charge maintenant le condensateur dans le sens opposé, jusqu'à ce que le champ magnétique dans la bobine soit dissipé et ne puisse plus opposer de résistance au champ électrique dans le condensateur. Le processus recommence ensuite.

<margin>
[include:applet_schwingkreis]
</margin>

---

C'est pour cette raison que l'on parle de circuit oscillant. La fréquence à laquelle ce circuit oscillant oscille est appelée fréquence de résonance ($f_0$). Elle est comparable à la fréquence de résonance d'un diapason mis en oscillation par un choc. En résonance, les réactances de la bobine $X_\text{L}$ et du condensateur $X_\text{C}$ sont égales. De tels circuits oscillants peuvent d'une part être utilisés pour la génération d'oscillations, ce que nous examinerons de plus près dans le chapitre sur les oscillateurs. D'autre part, ils peuvent également être utilisés comme filtres – et c'est précisément le sujet de ce chapitre.

<margin>
[picture:1037:e_rsk_frequenzgang:Réponse en fréquence qualitative d'un circuit résonant série]
</margin>

---

Pour un *circuit résonant série* comme dans la figure [ref:e_rp_schwingkreis]a, l'impédance totale est minimale à la résonance. La figure [ref:e_rsk_frequenzgang] montre la réponse en fréquence. Pour des fréquences supérieures à la fréquence de résonance, la réactance de la bobine augmente, ce qui fait également croître l'impédance totale du circuit série. La même chose se produit pour des fréquences inférieures à la fréquence de résonance, mais ici c'est la réactance du condensateur qui est élevée. Pour les circuits résonants série, l'impédance est donc minimale à la fréquence de résonance. En raison de la connexion en série, c'est le composant présentant la plus grande réactance qui détermine l'impédance du circuit résonant pour des fréquences éloignées de la fréquence de résonance.

<indepth>
La réponse en fréquence en amplitude d'un circuit résonant série composé d'une résistance, d'une bobine et d'un condensateur se calcule selon la formule suivante :
  
$Z = \sqrt{R^2+\left(X_\text{L} - X_\text{C}\right)^2}$
  
À la résonance, lorsque $X_\text{C}$ = $X_\text{L}$, seule la résistance $R$ subsiste. Dans le cas idéal, si $R=\qty{0}{\ohm}$, la résistance totale est même nulle. Si nous substituons les valeurs de $X_\text{L}$ et $X_\text{C}$, nous obtenons :
  
$Z = \sqrt{R^2+\left(2\pi f \cdot L~-~\frac{1}{2\pi f \cdot C} \right)^2}$
  
Dans la formule, on peut très bien voir la réponse en fréquence de la figure [ref:e_rsk_frequenzgang] : si on laisse la fréquence tendre vers $\qty{0}{\hertz}$, la contribution de la bobine disparaît et seul le condensateur agit. Si, en revanche, on laisse la fréquence tendre vers l'infini, seule la bobine agit et la contribution du condensateur disparaît.
  
On peut même calculer la fréquence de résonance. Si $X_\text{L} = X_\text{C}$, on peut résoudre la formule pour $f$ :
  
$2\pi f \cdot L = \frac{1}{2\pi f \cdot C}$
  
On obtient ainsi la formule : 
  
$f_0 = \frac{1}{2\pi \sqrt{L\cdot C}}$
  
La dérivation exacte des formules peut être consultée par exemple sur [Wikipedia](https://de.wikipedia.org/wiki/Schwingkreis). Il convient de mentionner ici que toutes les réponses en fréquence sont tracées qualitativement et peuvent apparaître légèrement différentes en réalité.
</indepth>

[question:ED205]

---

Si l'on assemble un condensateur et une bobine en un *circuit résonant parallèle*, comme dans la figure [ref:e_rp_schwingkreis]b, le comportement est exactement inverse : l'impédance *$Z$* est très élevée à la fréquence de résonance, cf. figure [ref:e_psk_frequenzgang]. Pour les fréquences supérieures à la fréquence de résonance, le condensateur présente cependant une faible résistance, de sorte que l'impédance de ce circuit résonant diminue. Pour les fréquences inférieures à la fréquence de résonance, c'est la bobine qui présente une faible résistance, de sorte que l'impédance du circuit résonant diminue également à basse fréquence.
Dans les circuits résonants parallèles, l'impédance est donc maximale à la fréquence de résonance. Pour les fréquences éloignées de la fréquence de résonance, c'est le composant présentant la plus faible résistance qui détermine l'impédance du circuit résonant parallèle.

<margin>
[picture:1036:e_psk_frequenzgang:Réponse en fréquence qualitative d'un circuit résonant parallèle]
</margin>

[question:ED206] 
[question:ED207]

% TODO ////

Selon la manière dont les circuits résonants parallèles et série sont placés dans la chaîne de traitement du signal, il est possible soit d'atténuer, soit de filtrer des plages de fréquences. Pour cela, nous voulons à nouveau utiliser notre approche du diviseur de tension.

---

Commençons d'abord par les circuits pour les *filtres coupe-bande*. Il existe deux possibilités de les construire en tant que diviseur de tension : premièrement le *circuit réjecteur* (cf. figure [ref:e_saugkreis]) et deuxièmement le *circuit bouchon* (cf. figure [ref:e_sperrkreis]). Les figures montrent respectivement la résistance dépendante de la fréquence ainsi que la tension de sortie. À l'aide de nos règles connues pour le diviseur de tension, ces relations peuvent être dérivées et comprises de manière tout à fait analogue aux circuits RC traités précédemment. Parce que les circuits résonants parallèles ont une résistance élevée à la résonance, ils peuvent être bien utilisés comme circuit bouchon en série dans le trajet du signal. Ou bien on utilise la faible résistance de résonance d'un circuit résonant série en parallèle avec le trajet du signal comme circuit réjecteur. Mais ici aussi, les deux sont souvent utilisés en combinaison. Une application pour les filtres coupe-bande est par exemple la suppression de plages de fréquences individuelles, par exemple lorsqu'un émetteur radio FM proche perturbe la réception.

[question:ED204]
[question:ED214] 
[question:ED215]

<margin>
[picture:1038:e_saugkreis:Réponses en fréquence qualitatives d'un circuit réjecteur]
[picture:1040:e_sperrkreis:Réponses en fréquence qualitatives d'un circuit bouchon]
</margin>

---

La deuxième catégorie de circuits que l'on peut développer à partir de circuits oscillants sont les *passe-bandes*. Là encore, il existe deux possibilités pour les construire comme diviseurs de tension : premièrement le *circuit passe-bande série* (cf. figure [ref:e_leitkreis]) et deuxièmement le *passe-bande* (cf. figure [ref:e_bandpass]). Ici aussi, la dérivation s'effectue comme d'habitude via le comportement d'un diviseur de tension. Pour un passe-bande, on place des circuits oscillants parallèles en parallèle avec le trajet du signal, car ceux-ci présentent une faible résistance pour les fréquences éloignées de la résonance et les « court-circuitent » pour ainsi dire. Un circuit oscillant série placé en série dans le trajet du signal provoque une atténuation supplémentaire en dehors de la résonance, tandis qu'il présente une faible résistance à la fréquence souhaitée.

[question:ED203]

<margin>
[picture:1039:e_leitkreis:Réponses en fréquence qualitatives d'un circuit passe-bande série]
[picture:1041:e_bandpass:Réponses en fréquence qualitatives d'un filtre passe-bande]
</margin>

Un exemple d'application évident pour les passe-bandes est leur utilisation dans les récepteurs, lorsqu'un préfiltrage de certaines bandes de fréquences est nécessaire. Dans ce cas, on utilise un filtre qui ne laisse passer qu'une bande de fréquences souhaitée, tandis que toutes les autres fréquences sont atténuées. De tels passe-bandes se trouvent donc dans presque tous les récepteurs, souvent même séparément pour chaque bande d'ondes courtes. Conçus pour des puissances correspondantes élevées, les passe-bandes sont également utilisés en fonctionnement en émission, par exemple lors de concours communs ou de journées sur le terrain, afin de minimiser les interférences mutuelles entre stations voisines.

Pour construire des passe-bandes et des coupe-bande, on peut donc utiliser à la fois des circuits oscillants série et parallèle. Il est crucial de prendre en compte le comportement des circuits oscillants respectifs en cas de résonance. En fonction de leur comportement, ils peuvent être placés en série dans le chemin du signal ou en parallèle sur celui-ci – éventuellement même combinés plusieurs fois entre eux.

Dans les filtres, seuls certains types de condensateurs appropriés peuvent être utilisés.
Les condensateurs électrolytiques ne conviennent pas aux circuits RF, par exemple, car d'une part leur capacité dépend fortement de la fréquence, et d'autre part parce qu'ils présentent une résistance interne élevée à haute fréquence. Les condensateurs à film, en revanche, ne conviennent pas car, en raison de leurs enroulements (inductance propre), ils sont particulièrement dépendants de la fréquence à partir des ondes courtes et ont un faible facteur de qualité.
Les condensateurs céramiques, quant à eux, ont de faibles pertes et leur capacité dépend peu de la fréquence et de la température. De plus, ils sont facilement disponibles pour des tensions élevées.
Les condensateurs constitués de plaques et d'air comme isolant sont également appropriés, que l'on rencontre le plus souvent sous forme de condensateurs variables. Pour les hautes tensions, des condensateurs variables sont également utilisés dans les coupleurs d'antenne.

[question:ED216]
