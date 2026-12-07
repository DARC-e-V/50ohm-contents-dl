Dans la section [sec:naeherungsformel_1], nous avons déjà rencontré une formule approchée permettant de calculer la distance de sécurité par rapport à une antenne :

$d = \frac{\sqrt{\qty{30}{\ohm}\cdot P_{\textrm{EIRP}}}}{E}$

Cette formule peut être appliquée à de nombreuses formes d’antenne, à condition que

$d > \frac{\lambda}{2\pi}$

soit satisfaite, c’est-à-dire que nous nous trouvions en dehors du champ proche réactif. Dans ce qui suit, nous examinons l’origine de cette restriction et de la valeur de $\qty{30}{\ohm}$ qui apparaît dans la formule.

Sous sa forme générale, la formule approchée s’écrit :

$d = \frac{\sqrt{\frac{Z_0}{4\pi}\cdot P_{\textrm{EIRP}}}}{E}$

Ici, $Z_0$ désigne l’impédance d’onde de l’espace libre. Comme nous l’avons vu dans le chapitre précédent, celle-ci se rapproche, avec l’augmentation de la distance à l’antenne, de la valeur en champ lointain

$Z_0 \approx \qty{120\pi}{\ohm} \approx \qty{377}{\ohm}$

(cf. figure [ref:a_feldwellenwiderstand]). En substituant cette valeur dans l’expression $\frac{Z_0}{4\pi}$, nous obtenons :

$\frac{Z_0}{4\pi} \approx \frac{\qty{120\pi}{\ohm}}{4\pi} = \qty{30}{\ohm}$

C’est ainsi que l’on retrouve la formule approchée connue de [sec:naeherungsformel_1]. En même temps, il devient clair pourquoi elle ne peut pas être utilisée dans le champ proche réactif : là, l’impédance d’onde n’est pas constante, mais dépend fortement de la distance, de la forme de l’antenne et de la direction considérée. Pour les calculs dans le champ proche réactif, c’est-à-dire pour des distances $d \le \frac{\lambda}{2\pi}$, des calculs plus détaillés, des simulations numériques ou des mesures sont donc généralement nécessaires.

<margin>
[picture:1116:a_feldwellenwiderstand:Évolution de l’impédance d’onde à travers les zones du champ proche et du champ lointain (échelle logarithmique).]
</margin>

Si la formule approchée du champ lointain est appliquée à une antenne dipôle déjà dans le champ proche rayonnant, on obtient généralement une distance de sécurité plus grande que réellement nécessaire. L’impédance d’onde y est inférieure à $\qty{377}{\ohm}$, tandis que la formule approchée utilise la valeur plus élevée du champ lointain. Le résultat est donc conservateur et du côté de la sécurité. Cette approche est acceptée par l’Agence fédérale des réseaux.

Cela ne s’applique cependant pas aux antennes magnétiques et aux antennes électriquement très courtes. La figure [ref:a_feldwellenwiderstand] montre par exemple que l’impédance d’onde d’une antenne magnétique en boucle dans le champ proche rayonnant peut nettement dépasser $\qty{377}{\ohm}$. La formule approchée du champ lointain donnerait dans ce cas une distance de sécurité trop faible. C’est pourquoi pour de telles antennes, d’autres méthodes doivent être employées, par exemple des programmes spéciaux pour le calcul du champ proche (simulations) ou des mesures.

[question:AK103]

Pour le calcul des distances de protection des personnes dans le champ lointain, la formule approchée connue peut être utilisée. Cela permet souvent d’éviter des mesures ou simulations fastidieuses. En particulier en fonctionnement portable, elle permet une estimation rapide et approximative de la distance de sécurité requise.
