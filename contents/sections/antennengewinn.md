%TODO éventuellement déplacer le chapitre ailleurs

[index:Isotropstrahler] [index:Isotroper Strahler]

Dans le sous-chapitre *Décibel* du bloc sur « Courant, tension, résistance, puissance, énergie », il a déjà été indiqué que les suffixes $\unit{\dBd}$ et $\unit{\dBi}$, utilisés pour indiquer les gains d’antenne, désignent la référence sous-jacente. Dans ce cas, la valeur en décibels ne se rapporte pas à une puissance ou une tension, mais à un radiateur de référence spécifique. Les références courantes sont $\unit{\dBi}$, par rapport au radiateur sphérique isotrope, et $\unit{\dBd}$, par rapport au dipôle demi-onde.

Le *radiateur isotrope* (cf. figure [ref:e_Kugelstrahler]) est une antenne hypothétique, imaginaire, qui rayonne avec la même intensité dans toutes les directions. Si une antenne réelle présente une directivité, le rayonnement est plus fort dans certaines directions et plus faible dans d’autres que ne le ferait le radiateur isotrope hypothétique.

<margin>
[picture:751:e_Kugelstrahler:Radiateur isotrope au centre d’une sphère, produisant la même puissance rayonnée en tout point de la surface de la sphère]
</margin>

Le gain dans une direction (par exemple la direction du lobe principal, qui est la direction du gain d’antenne maximal) par rapport à un radiateur isotrope peut être exprimé en décibels $\unit{\dB}$. Au lieu de $\unit{\dB}$, on écrit $\unit{\dBi}$ pour indiquer que la référence est le radiateur isotrope.

[question:EG220]

Un simple dipôle demi-onde possède également un gain, car il rayonne perpendiculairement au conducteur avec une intensité supérieure de $\qty{2,15}{\dB}$ à celle d’un radiateur isotrope. Ainsi, un dipôle demi-onde a un gain de $\qty{2,15}{\dBi}$.

Occasionnellement, on s’intéresse au gain excédant celui d’un dipôle demi-onde, c’est-à-dire le gain par rapport à un dipôle demi-onde. Celui-ci est exprimé en $\unit{\dBd}$, où le $\text{d}$ signifie dipôle. Un dipôle demi-onde a donc un gain de $\qty{0}{\dBd}$. Les antennes ayant un gain supérieur à celui d’un dipôle demi-onde ont un gain supérieur à $\qty{0}{\dBd}$, et les antennes ayant un gain inférieur à celui d’un dipôle demi-onde ont un gain inférieur à $\qty{0}{\dBd}$.

Comparons à nouveau le gain d’un dipôle demi-onde exprimé en $\unit{\dBi}$ et en $\unit{\dBd}$ : le dipôle demi-onde a un gain de $\qty{2,15}{\dBi}$ dans la direction du lobe principal, car il rayonne $\qty{2,15}{\dB}$ plus fort que le radiateur isotrope. Exprimé en $\unit{\dBd}$, il est de $\qty{0}{\dBd}$. La valeur en $\unit{\dBi}$ est toujours supérieure de $\qty{2,15}{\dB}$ à la valeur en $\unit{\dBd}$.

Cela est également indiqué dans le recueil de formules :

$g_i = g_d + \qty{2,15}{\dB}$

[question:EG221]
