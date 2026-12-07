Dans le chapitre [sec:antennengewinn], nous avons déjà fait connaissance avec le radiateur isotrope (cf. figure [ref:e_Kugelstrahler]). Le radiateur isotrope n'est pas une antenne réelle, c'est un modèle physique pour un radiateur qui rayonne l'énergie uniformément dans toutes les directions de l'espace.

La puissance isotrope rayonnée équivalente (EIRP) d'une antenne réelle se réfère au radiateur isotrope. En d'autres termes, la puissance rayonnée d'une antenne réelle est comparée à la puissance rayonnée du radiateur isotrope. Pour la puissance rayonnée, seule l'énergie qui arrive effectivement à l'antenne est pertinente. En raison de l'atténuation des câbles, etc., la puissance de l'émetteur dans le monde réel ne peut pas être entièrement fournie à l'antenne. Cette puissance perdue ne doit pas entrer dans le calcul de la puissance rayonnée. Le gain d'antenne dans la direction privilégiée fait bien sûr partie du calcul. En formules, cela signifie :

$P_\mathrm{EIRP} = (P_\mathrm{Sender} - P_\mathrm{Verluste}) \cdot G_\mathrm{Antenne}$

Où $G_\mathrm{Antenne}$ représente ici le gain d'antenne. L'EIRP est donc le produit de la puissance fournie directement à l'antenne et de son gain dans une direction, par rapport au radiateur isotrope.

<margin>
[picture:751:e_Kugelstrahler:Radiateur isotrope au centre d'une sphère, produisant la même puissance rayonnée en tous points de la surface sphérique]
</margin>

<tip>
Avant l'examen, il faut bien se familiariser avec sa calculatrice. Les calculs et les formules des différentes questions doivent être pratiqués régulièrement pour maîtriser l'appareil et les étapes de calcul en toute sécurité lors de l'examen.
</tip>

[question:EG501]

Pour la question suivante, il faut absolument faire attention aux signes opératoires. Les pertes sont *soustraites* de la puissance d'émission et ensuite *multipliées* par le facteur de gain ($G_\mathrm{Antenne}$). Puisqu'il s'agit de calculer l'EIRP, la référence doit être le radiateur isotrope.

[question:EG502]

---

Dans le chapitre sur les décibels [sec:dezibel_1], nous avons appris qu'il est judicieux de calculer avec des valeurs en dB, car cela simplifie considérablement de nombreux calculs. Les gains et les atténuations peuvent simplement être additionnés ou soustraits en décibels. La figure [ref:e_verstaerkung_daempfung] montre un système radio avec plusieurs éléments d'amplification et d'atténuation. Le gain total de ce système est obtenu en additionnant les contributions individuelles : $\qty{-2}{\dB} + \qty{6}{\dB} - \qty{3}{\dB} + \qty{2}{\dB} = \qty{3}{\dB}$, ce qui correspond à un facteur de puissance de $\num{2}$.

<margin>
[picture:439:e_verstaerkung_daempfung:Gains et atténuations dans un système radio]
</margin>

---

Les questions suivantes nécessitent le calcul de la PIRE. Pour cela, on peut soit utiliser directement une formule, soit résoudre les exercices – avec un peu d’entraînement – entièrement de tête. Nous allons donc présenter ici le plus souvent les deux approches.

La formule pour calculer la PIRE provient du recueil de formules et s’écrit :

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_i-a}{\qty{10}{\dB}}}$

Ici, $g_i$ est le gain d’antenne par rapport au radiateur isotrope, tandis que $a$ représente l’atténuation due aux câbles et aux dispositifs d’adaptation.

<indepth>
On obtient la formule pour $P_\mathrm{EIRP}$ en réarrangeant la formule du gain du recueil de formules :
  
$g = 10 \cdot \log_{10}\left(\frac{P_2}{P_1}\right) \unit{\dB}$
  
Comme une atténuation $a$ supplémentaire doit être prise en compte, elle est soustraite du gain d'antenne. Pour $P_1$, nous utilisons la puissance de l'émetteur $P_\mathrm{Sender}$, car elle représente la puissance d'entrée, et pour $P_2$ correspondant $P_\mathrm{EIRP}$, car c'est la puissance de sortie résultante.

$g-a = 10 \cdot \log_{10}\left(\frac{P_\mathrm{EIRP}}{P_\mathrm{Sender}}\right) \unit{\dB} \quad\quad\quad | : \qty{10}{\dB}$
  
Nous divisons des deux côtés par $\qty{10}{\dB}$:
  
$\frac{g-a}{\qty{10}{\dB}} = \log_{10}\left(\frac{P_\mathrm{EIRP}}{P_\mathrm{Sender}}\right) \quad\quad\quad | 10^x$
  
Ensuite, nous appliquons $10^x$ des deux côtés pour résoudre le logarithme :
  
$10^{\frac{g-a}{\qty{10}{\dB}}} = \frac{P_\mathrm{EIRP}}{P_\mathrm{Sender}} \quad\quad\quad | \cdot P_\mathrm{Sender}$
  
En multipliant par $P_\mathrm{Sender}$, on obtient la formule recherchée :
  
$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_i-a}{\qty{10}{\dB}}}$
</indepth>


[question:EG503]

La première méthode de calcul utilise la formule mentionnée ci-dessus. Comme il n'y a pas de pertes de puissance, l'atténuation $a=0$ et la formule se simplifie en :

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_i-a}{\qty{10}{\dB}}}= \qty{250}{\milli\watt} \cdot 10^{\frac{\qty{26}{\dBi}}{\qty{10}{\dB}}}= \qty{250}{\milli\watt} \cdot 398 \approx \qty{100}{\watt}$

---

La deuxième méthode de calcul possible utilise le fait que l'on peut « décomposer » les valeurs en dB. Dans la question, le gain d'antenne est $g = \qty{26}{\dBi}$. Dans le recueil de formules, le tableau [ref:e_dezibel_leistungsfaktoren] donne un aperçu des facteurs de puissance pour les valeurs dB importantes. Pour $\qty{26}{\dB}$, il n'y a pas d'entrée directe. Cependant, comme les niveaux en décibels peuvent être additionnés, on peut décomposer la valeur de manière judicieuse :

$\qty{26}{\dBi} = \qty{20}{\dBi} + \qty{6}{\dB}$

Pour $\qty{20}{\dB}$, la table indique un facteur de puissance de $\num{100}$, pour $\qty{6}{\dB}$ un facteur de $\num{4}$. Ainsi, la puissance isotrope rayonnée équivalente peut être calculée très simplement :

$P_\mathrm{EIRP} = \qty{250}{\milli\watt} \cdot 100 \cdot 4 = \qty{100}{\watt}$

La réponse correcte est donc $\qty{100}{\watt}$ EIRP.

<margin>
| c:dB | c:≈ Facteur de puissance |
| $\num{0}$ | $\num{1}$ |
| $\num{1,5}$ | $\sqrt{2} = 1,41$ |
| $\num{2,15}$ | $\num{1,64}$ |
| $\num{3}$ | $\num{2}$ |
| $\num{5}$ | $\sqrt{10} = 3,16$ |
| $\num{6}$ | $\num{4}$ |
| $\num{10}$ | $\num{10}$ |
| $\num{20}$ | $\num{100}$ |
[table:e_dezibel_leistungsfaktoren:Facteurs de puissance importants en dB]
</margin>

<tip>
D’autres valeurs en décibels souvent utiles se trouvent dans le chapitre [sec:dezibel_1].
</tip>



Pour la question suivante, nous pouvons procéder de la même manière que pour la question précédente.

[question:EG504]

---

Pour de nombreux radioamateurs, il est difficile de respecter la distance de sécurité nécessaire avec une puissance d'émission de, par exemple, $\qty{100}{\watt}$. L'exploitation QRP est une solution dans ces cas. Même avec un appareil non-QRP, on peut réduire la puissance de sortie à une valeur spécifique, comme illustré dans la figure [ref:e_ausgangsleistung_ic].

<margin>
[photo:229:e_ausgangsleistung_ic:Sur de nombreux émetteurs-récepteurs, la puissance de sortie peut être réglée de manière continue, ou comme ici sur l'IC-705, par petits pas.]
</margin>

[question:EG511]

L'antenne verticale mentionnée dans cette question a un gain de $g=\qty{5,15}{\dBi}$, les pertes de câble sont négligées, c'est-à-dire $a = 0$. Si l'antenne n'avait aucun gain ($\qty{0}{\dBi}$), la puissance d'émission devrait simplement être limitée à un maximum de $\qty{10}{\watt}$. La puissance rayonnée ne serait alors que de $\qty{10}{\watt}$ EIRP. Mais comme il y a un gain d'antenne de $\qty{5,15}{\dBi}$, la puissance d'émission doit être réduite en conséquence. La puissance d'émission doit être au moins $\qty{5,15}{\dB}$ inférieure à $\qty{10}{\watt}$.

Là encore, il existe deux méthodes de calcul possibles. Commençons par la méthode utilisant la formule connue. Dans cet exercice, ce n'est pas la puissance rayonnée $P_\mathrm{EIRP}$ qui est recherchée, mais la puissance d'émission $P_\mathrm{Sender}$. Nous devons donc réarranger la formule en conséquence :

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_i-a}{\qty{10}{\dB}}} \quad\quad\quad | : 10^{\frac{g_i-a}{\qty{10}{\dB}}}$

On obtient ainsi :

$ P_\mathrm{Sender} = \frac{P_\mathrm{EIRP}}{10^{\frac{g_i-a}{\qty{10}{\dB}}}} $

Nous substituons les valeurs :

$ P_\mathrm{Sender} = \frac{\qty{10}{\watt}}{10^{\frac{\qty{5,15}{\dBi}}{\qty{10}{\dB}}}} = \frac{\qty{10}{\watt}}{3,27} \approx \qty{3,05}{\watt} $

Le calcul avec la calculatrice donne $\qty{3,05}{\watt}$. Avec une limitation à $\qty{3}{\watt}$, on respecte la valeur limite de moins de $\qty{10}{\watt}$ EIRP.

La deuxième méthode de calcul passe à nouveau par la décomposition des valeurs en dB. Si l'on regarde la valeur $g=\qty{5,15}{\dBi}$, on constate qu'on peut la décomposer en 

$\qty{5,15}{\dBi} = \qty{3}{\dBi} + \qty{2,15}{\dB}$

peut être décomposé. Dans le tableau [ref:e_dezibel_leistungsfaktoren], on trouve le facteur pour $\qty{2,15}{\dB}$ qui est $\num{1,64}$. Ainsi, la puissance d'émission maximale est :

$P_\mathrm{Sender} = \frac{\qty{10}{\watt}}{2\cdot 1,64} = \frac{\qty{10}{\watt}}{3,28} \approx \qty{3}{\watt}$

Comme on pouvait s'y attendre, nous obtenons ici le même résultat. Avec $\qty{3}{\watt}$, on est en sécurité.

La question suivante pourrait à nouveau être résolue avec le recueil de formules, en substituant $a=\qty{1}{\dB}$, mais on peut le faire très simplement de tête.

[question:EG505]

Comme décrit tout au début de la section, pour la puissance rayonnée EIRP, on prend en compte le gain d'antenne ($\qty{11}{\dBi}$) et la puissance qui arrive effectivement à l'antenne. La puissance d'émission est atténuée de $\qty{1}{\dB}$ par le câble, l'ensemble du système d'antenne a en réalité un gain de $\qty{10}{\dBi}$. Dans notre tableau [ref:e_dezibel_leistungsfaktoren] du recueil de formules, le facteur pour $\qty{10}{\dB}$ est indiqué comme $\num{10}$. À partir de la puissance d'émission de $\qty{100}{\watt}$, on obtient une puissance rayonnée de $\qty{1000}{\watt}$.

Pour la question suivante, il faut faire attention à ce qu'une antenne dipôle est utilisée. Elle aussi peut être calculée très simplement de tête.

[question:EG506]

Le gain d'une antenne dipôle par rapport au radiateur sphérique est de $\qty{2,15}{\dB}$. Cela correspond au facteur $\num{1,64}$. Ceci est également indiqué dans le recueil de formules :

$P_\mathrm{EIRP} = P_\mathrm{ERP} + \qty{2,15}{\dB}$

ou en facteur :

$P_\mathrm{EIRP} = P_\mathrm{ERP} \cdot 1,64$

Où $P_\mathrm{ERP}$ représente la puissance rayonnée par rapport au dipôle.

Le gain du dipôle est de $\qty{2,15}{\dBi}$, ce qui correspond exactement ici à l'affaiblissement du câble dans la question. Les deux s'annulent donc. L'antenne dipôle rayonne $\qty{75}{\watt}$ EIRP.

Dans la question suivante, un dipôle est également spécifié comme antenne.

[question:EG507]

On cherche la puissance isotrope rayonnée équivalente $P_\mathrm{EIRP}$. Il faut d'abord prendre en compte l'atténuation du câble. Une atténuation de $\qty{10}{\dB}$ correspond à un rapport de puissance de $\num{0,1}$. Avec ce facteur d'atténuation ainsi que le facteur de gain de l'antenne dipôle de $\num{1,64}$, on peut ensuite calculer la puissance rayonnée.

$P_\mathrm{EIRP} = \qty{100}{\watt} \cdot 0,1 \cdot 1,64 = \qty{16,4}{\watt}$


Pour la question suivante, on trouve également une formule directement applicable dans le recueil de formules. Comme nous avons une antenne directionnelle dont le gain est donné par rapport au dipôle (ERP), il faut encore ajouter $\qty{2,15}{\dB}$ pour le calcul de $P_\mathrm{EIRP}$ :

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_d-a+\qty{2,15}{\dB}}{\qty{10}{\dB}}}$

[question:EG508]

---

En insérant les valeurs dans la formule, on peut résoudre la question rapidement. Mais on peut aussi le faire de tête. Calculons le gain total du système et décomposons-le à nouveau en conséquence :

$\qty{-2}{\dB} + \qty{5}{\dB} + \qty{2,15}{\dB} = \qty{3}{\dB} + \qty{2,15}{\dB}$ 

Nous pouvons maintenant relire les facteurs dans le tableau :

$P_\mathrm{EIRP} = \qty{5}{\watt} \cdot 2 \cdot 1,64 = \qty{16,4}{\watt}$

La question suivante peut également être résolue de la même manière. Il faut simplement veiller à ce que le gain soit donné par rapport au dipôle.

[question:EG509]

Nous calculons à nouveau le gain total et le décomposons :

$\qty{-1}{\dB} + \qty{11}{\dB} + \qty{2,15}{\dB} = \qty{10}{\dB} + \qty{2,15}{\dB}$ 

Nous pouvons maintenant relire les facteurs dans le tableau :

$P_\mathrm{EIRP} = \qty{0,6}{\watt} \cdot 10 \cdot 1,64 = \qty{9,8}{\watt}$

Dans la question suivante, une antenne avec un gain de $\qty{0}{\dB}$ est indiquée par rapport au dipôle. Cela ne signifie rien d'autre que cette antenne est un dipôle. 

[question:EG510]

Ici, on peut à nouveau utiliser la formule du recueil de formules :

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_d-a+\qty{2,15}{\dB}}{\qty{10}{\dB}}} = \qty{8,5}{\watt} \cdot 10^{\frac{\qty{0}{\dB}-\qty{1,5}{\dB}+\qty{2,15}{\dB}}{\qty{10}{\dB}}} = \qty{9,9}{\watt}$

On peut aussi faire une estimation de tête : si on recalcule le gain total du système, il n’est que de $\qty{0,65}{\dB}$, donc même pas $\qty{1}{\dB}$. Selon notre tableau [ref:e_dezibel_leistungsfaktoren], $\qty{1}{\dB}$ correspond à un facteur de $\num{1,26}$. La valeur recherchée doit donc se situer entre $\qty{8,5}{\watt}$ et $\qty{10,71}{\watt}$. Seuls les $\qty{9,9}{\watt}$ sont donc possibles.
