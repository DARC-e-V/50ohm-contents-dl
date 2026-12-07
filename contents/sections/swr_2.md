%  #20 à noter. Formule non incluse dans le recueil de formules.

Nous avons appris : si une antenne est parfaitement adaptée à la ligne de transmission (par exemple, un câble coaxial), le ROS-mètre affiche la valeur 1. C'est le cas optimal, car toute la puissance d'émission est absorbée par l'antenne et aucune puissance n'est réfléchie vers l'émetteur. En revanche, si aucune antenne n'est connectée ou si la ligne de transmission est interrompue ou court-circuitée, la valeur du ROS tend vers l'infini ($\infty$). Dans ces cas, la puissance d'émission est réfléchie presque intégralement. Une telle réflexion totale peut, dans le pire des cas, endommager l'étage final de l'émetteur. Ici, nous approfondissons le sujet et découvrons également des valeurs comprises entre $\num{1}$ et $\infty$.

Le rapport d’ondes stationnaires (ROS), noté $s$, peut être calculé à partir de la puissance incidente $P_\text{V}$ et de la puissance réfléchie $P_\text{R}$. La relation correspondante est :

$s = \frac{\sqrt{P_\text{V}}+\sqrt{P_\text{R}}} { \sqrt{P_\text{V}}-\sqrt{P_\text{R}}}$

Si, par exemple, l'émetteur émet une puissance de $P_\text{V}=\qty{100}{\watt}$ et que $P_\text{R}=\qty{25}{\watt}$ sont réfléchis par l'antenne vers l'émetteur, on obtient :

$s = \frac{\sqrt{100}+\sqrt{25}}{\sqrt{100}-\sqrt{25}} = \frac{10+5}{10-5} = \frac{15}{5} = 3$

Cela signifie qu'un ROS de $\num{3}$ correspond à une réflexion de $\frac{\qty{25}{\watt}}{\qty{100}{\watt}}=\qty{25}{\percent}$. D'autres correspondances sont présentées dans le tableau [ref:e_swr_werte].

<margin>
| l: ROS | l: Puissance réfléchie |
| $\num{1}$ | $\qty{0}{\percent}$ |
| $\num{1,5}$ | $\qty{4}{\percent}$ |
| $\num{2}$ | $\qty{11,1}{\percent}$ |
| $\num{2,5}$ | $\qty{18,4}{\percent}$ |
| *$\num{3}$* | *$\qty{25}{\percent}$* |
| $\num{4}$ | $\qty{36}{\percent}$ |
| $\num{6}$ | $\qty{51}{\percent}$ |
| $\num{10}$ | $\qty{66,9}{\percent}$ |
| $\num{20}$ | $\qty{81,9}{\percent}$ |
| $\infty$ | $\qty{100}{\percent}$ |
[table:e_swr_werte:Valeurs du ROS en fonction de la puissance réfléchie]
</margin>

---

<tip>
Pour répondre aux questions suivantes, il suffit de savoir qu'un rapport d’ondes stationnaires de $\num{3}$ correspond à une réflexion de $\qty{25}{\percent}$ de l'énergie, c'est-à-dire que l'onde réfléchie transporte un quart de l'énergie de l'onde incidente. Par conséquent, seulement $\qty{75}{\percent}$ de l'énergie sont émis à l'extrémité de la ligne, par exemple vers une antenne ou une résistance de perte (c'est-à-dire non réfléchis).
</tip>


<indepth>
Dérivation de la formule de puissance du ROS utilisée ici à partir du recueil de formules de l'OFCOM.
On peut aussi simplement utiliser la formule ci-dessus. La compréhension de la dérivation n'est pas nécessaire ! 😉

1. Base de départ (recueil de formules de l'OFCOM)

Le recueil de formules de l'OFCOM définit le rapport d’ondes stationnaires ($s$) et le coefficient de réflexion ($|r|$) par les deux équations suivantes :

$s = \frac{1 + |r|}{1 - |r|}$

$|r| = \frac{\sqrt{P_\text{r}}}{\sqrt{P_\text{d}}}$

---

2. Dérivation

Pour simplifier la fraction pour $s$ et remplacer $|r|$, on multiplie mentalement chaque terme du numérateur et du dénominateur directement par $\sqrt{P_\text{d}}$. Ainsi, le dénominateur de $|r|$ s'annule immédiatement :

1. Le $1$ devient :

$1 \cdot \sqrt{P_\text{d}} = \sqrt{P_\text{d}}$
   
2. Le $|r|$ devient :

$\frac{\sqrt{P_\text{r}}}{\sqrt{P_\text{d}}} \cdot \sqrt{P_\text{d}} = \sqrt{P_\text{r}}$

En insérant ces termes directement dans l'équation du ROS, on obtient immédiatement :

$s = \frac{\sqrt{P_\text{d}} + \sqrt{P_\text{r}}}{\sqrt{P_\text{d}} - \sqrt{P_\text{r}}}$

---

3. Adaptation à la notation utilisée ici

En remplaçant les noms des variables ($s \rightarrow \text{ROS}$ et $P_\text{d} \rightarrow P_\text{v}$ pour la puissance incidente), on obtient exactement la formule cible :

$\text{ROS} = \frac{\sqrt{P_\text{v}} + \sqrt{P_\text{r}}}{\sqrt{P_\text{v}} - \sqrt{P_\text{r}}}$
</indepth>

[question:EG401]
[question:EG402]
[question:EG403]

