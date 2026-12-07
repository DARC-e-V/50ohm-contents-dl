Dans les sections [sec:swr] et [sec:swr_2], nous avons appris le ROS et les formules correspondantes pour la puissance incidente et la puissance réfléchie. Dans de nombreux cas, on peut simplement indiquer le rapport d’ondes stationnaires si l’impédance d’alimentation d’une antenne est connue. Pour autant qu’une antenne (ou une charge fictive) ne se comporte ni de manière inductive ni capacitive, c’est-à-dire qu’elle représente une résistance active pure ($R_a$), le rapport d’ondes stationnaires résulte du rapport entre la résistance de charge et l’impédance caractéristique de la ligne, le numérateur et le dénominateur étant choisis de manière à obtenir un ROS supérieur ou égal à un.

La figure [ref:a_swr] montre la distribution de tension d’une onde stationnaire sur une ligne. À certains endroits, la tension atteint un maximum $U_\mathrm{max}$, à d’autres un minimum $U_\mathrm{min}$. La distance entre deux maxima de tension adjacents ou deux minima de tension adjacents est dans chaque cas de $\frac{\lambda}{2}$. À partir du rapport entre la tension maximale et la tension minimale, on peut également déterminer le rapport d’ondes stationnaires :

Exprimé mathématiquement, cela signifie :

$s = \frac{U_\mathrm{max}}{U_\mathrm{min}} = \begin{cases} \dfrac{R_a}{Z}, & \text{pour } R_a > Z, \\[6pt] 1, & \text{pour } R_a = Z, \\[6pt] \dfrac{Z}{R_a}, & \text{pour } R_a < Z. \end{cases}$

<margin>
[picture:978:a_swr:Onde stationnaire]
</margin>

Une antenne avec une impédance d’alimentation de $\qty{100}{\ohm}$ provoque, lorsqu’elle est alimentée par un câble de $\qty{50}{\ohm}$, un rapport d’ondes stationnaires de $\num{2}$, car l’impédance d’alimentation est deux fois plus grande. Une antenne avec une impédance d’alimentation de $\qty{10}{\ohm}$ aurait un rapport d’ondes stationnaires de $\num{5}$, car l’impédance caractéristique de la ligne est cinq fois plus grande.

Pour répondre à la question suivante, nous devons également nous rappeler que la résistance d’un dipôle replié est d’environ $\qtyrange{240}{300}{\ohm}$.

[question:AG405]
[question:AI403]

Un effet trompeur est l’impact de l’atténuation de la ligne sur le rapport d’ondes stationnaires. Plus une ligne présente de pertes, plus le rapport d’ondes stationnaires sur cette ligne peut être faible (donc « meilleur »). Cela est dû au fait qu’une ligne avec pertes réduit à la fois la puissance incidente et la puissance réfléchie. Même si aucune antenne n’est connectée à l’extrémité d’une ligne (circuit ouvert ou court-circuit), et que $\qty{100}{\percent}$ de l’énergie y est réfléchie, donc le rapport d’ondes stationnaires y est $\infty$, on peut mesurer un rapport d’ondes stationnaires nettement meilleur à l’autre extrémité. Si, par exemple, la moitié de la puissance est perdue dans le sens aller et à nouveau la moitié dans le sens retour, l’énergie est réduite à un quart ($\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$). En conséquence, un ROS-mètre du côté émetteur du câble affiche un rapport d’ondes stationnaires de $\num{3}$, ce qui correspond à $\qty{25}{\percent}$ de puissance réfléchie, bien qu’à l’extrémité $\qty{100}{\percent}$ soit réfléchie – mais seulement $\qty{25}{\percent}$ parviennent au ROS-mètre.

[question:AG402]
[question:AG403]

Avec une atténuation de ligne de $\qty{5}{\dB}$ et une réflexion totale à l’extrémité du câble, par exemple à cause d’une antenne débranchée, nous mesurons même un ROS étonnamment bon, bien qu’aucune antenne ne soit connectée ! Nous pouvons le calculer comme suit :

$s = \frac{\sqrt{P_\mathrm{v}}+\sqrt{P_\mathrm{r}}}{\sqrt{P_\mathrm{v}}-\sqrt{P_\mathrm{r}}}$

Cela permet de calculer la question suivante, pour autant que nous tenions compte du fait que l’onde réfléchie mesurée ne représente qu’un dixième de l’énergie de l’onde incidente : $\qty{5}{\dB}$ d’atténuation dans le sens aller et $\qty{5}{\dB}$ d’atténuation dans le sens retour, soit $\qty{10}{\dB}$ d’atténuation au total. $P_\mathrm{r}$ n’est donc dans ce cas qu’un dixième de $P_\mathrm{v}$.

[question:AG404]
