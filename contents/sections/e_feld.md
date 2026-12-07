[index:Elektrisches Feld]

Le phénomène physique qui rend possible les signaux radio est le champ électromagnétique. Le fait que ce champ puisse se propager dans le vide, sans support matériel, a été l'une des découvertes les plus importantes du XIXe siècle.

<margin>
Pendant longtemps, la physique a cru à l'existence d'un « éther », présent partout, dans lequel les ondes électromagnétiques se propagent comme le son dans l'air. Cette conception était fausse, mais le terme est resté dans le langage courant, par exemple, nous sommes au *récepteur* et nous *écoutons dans l'éther*.
</margin>

---

Comme son nom l'indique, le champ électromagnétique est composé de deux éléments, le *champ électrique* et le champ magnétique. Lorsque le *champ électrique* et le champ magnétique varient dans le temps, les deux composantes du champ sont toujours présentes ensemble.

Commençons cependant par le *champ électrique* constant dans le temps, également appelé champ statique. Le *champ électrique* est généralement désigné par la lettre $E$.

<margin>
[picture:881:e_plattenkondensator: Un *condensateur à plaques* avec une *tension* appliquée et un *champ électrique* homogène]
</margin>

---

La figure [ref:e_plattenkondensator] montre schématiquement un *condensateur à plaques*, aux bornes duquel est appliquée une *tension* $U$. Les plaques sont isolées l'une de l'autre, aucun *courant* ne circule. La *tension* provoque l'accumulation de porteurs de charge positifs sur la plaque de gauche et négatifs sur celle de droite. Entre les deux plaques se forme un *champ électrique* statique $E$. Supposons que l'étendue des plaques en *longueur* et en largeur soit beaucoup plus grande que la *distance entre les plaques*, alors l'*intensité de champ* est indépendante de la *position* — nous parlons d'un champ *homogène*. L'*intensité du champ électrique* peut alors être calculée très simplement :

$E = \frac{U}{d}$

où $d$ est la *distance entre les plaques*.

<unit>
De l'équation $E = \frac{U}{d}$ découle également l'*unité* de l'*intensité du champ électrique* : $\unit{\volt\per\meter}$
</unit>

[question:EB101]
[question:EA103]

---

Pour calculer l'*intensité du champ électrique* dans un *condensateur à plaques*, nous devons connaître la *tension* appliquée et la *distance entre les plaques*. Les *condensateurs à plaques* sont fréquemment utilisés dans les coupleurs d'*antenne*.

<danger>
Pour ces questions, il faut absolument faire attention à la bonne *unité* !
</danger>

[question:EB102]

Ici, on peut à nouveau simplement calculer avec la formule ci-dessus :

$E = \frac{\qty{9}{\volt}}{\qty{0,6}{\centi\meter}} = \frac{\qty{9}{\volt}}{\qty{0,006}{\meter}} = \qty{1500}{\volt\per\meter}$

Un *condensateur bobiné* peut être imaginé comme un *condensateur à plaques* avec des plaques très larges qui ont été enroulées. Cependant, entre les plaques se trouve une couche isolante, le *diélectrique / matériau isolant*. Il augmente la *capacité* du *condensateur* — la capacité à stocker des charges. Cependant, le *diélectrique / matériau isolant* n'a aucune influence sur le calcul de l'*intensité de champ* à l'intérieur.

[question:EB103]

Pour cette question également, nous utilisons à nouveau notre formule :

$E = \frac{\qty{300}{\volt}}{\qty{0,15}{\milli\meter}} = \frac{\qty{300}{\volt}}{\qty{0,00015}{\meter}} = \qty{2000000}{\volt\per\meter} = \qty{2000}{\kilo\volt\per\meter}$

Les *diélectriques / matériaux isolants* ne peuvent supporter qu'une *intensité du champ électrique* limitée avant de perdre leur capacité d'isolation. L'*intensité de champ* limite à laquelle cela se produit est également appelée *intensité de champ de claquage*. Si nous connaissons l'*intensité de champ de claquage* et l'épaisseur du *diélectrique / matériau isolant*, nous pouvons calculer la *tension* maximale que le *condensateur* peut supporter.

Si l'*intensité de champ de claquage* est $E_d$ et l'épaisseur du *diélectrique / matériau isolant* est *d*, alors la *tension* de claquage est :

$U_d =E_d \cdot d$

[question:EB104]

Ici, nous calculons avec la formule ci-dessus (attention aux *unités* !) :

$\begin{split} U_d &= \qty{400}{\kilo\volt\per\centi\meter} \cdot \qty{0,15}{\milli\meter} \\ &= \qty{40000000}{\volt\per\meter} \cdot \qty{0,00015}{m} \\ &= \qty{6000}{\volt} \\ &= \qty{6}{\kilo\volt} \end{split}$

---

Une autre compétence importante est de distinguer, dans les schémas, les lignes de *champ électrique* des lignes de champ magnétique qui seront traitées plus tard.

Avec une règle simple, c'est assez facile : les lignes de *champ électrique* ont un début et une fin, les lignes de champ magnétique non ! La *direction* du *champ électrique* va toujours du potentiel plus positif vers le plus négatif.

[question:EB105]

<margin>
[picture:884:e_feldlinien_vertikalantenne:Lignes de champ sur une antenne verticale]
</margin>