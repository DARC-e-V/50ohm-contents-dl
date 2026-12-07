Dans un récepteur, à l'entrée duquel deux signaux HF puissants sont appliqués, des interférences peuvent être causées par l'intermodulation ou la modulation croisée.
Dans le cas de l'intermodulation, cet effet se manifeste par le fait que, en raison d'un comportement non linéaire de l'étage du récepteur (fonctionnement dans la zone limite non linéaire), similairement à ce qui se passe dans un mélangeur, des fréquences supplémentaires indésirables sont générées. Celles-ci peuvent se superposer aux signaux reçus souhaités et les perturber.
Dans le cas de la modulation croisée, cet effet se manifeste par le fait que le signal reçu souhaité est influencé par la modulation d'un fort signal AM voisin en fréquence. De ce fait, la modulation de l'émetteur voisin devient audible dans le signal reçu et le perturbe.

[question:AF217]
[question:AF219]
[question:AF222]
[question:AF218]

Pour supprimer un fort signal indésirable déjà avant l'entrée du récepteur, on peut par exemple utiliser un circuit bouchon, accordé sur la fréquence exacte du signal perturbateur, placé avant l'entrée du récepteur pour remédier au problème.

[question:AF223]

La robustesse aux grands signaux d'un récepteur peut être décrite par le point d'interception du troisième ordre (IP3). C'est une mesure du point où les produits de mélange indésirables du troisième ordre atteignent l'amplitude du signal d'entrée. Plus l'IP3 d'un récepteur est élevé, plus celui-ci peut traiter des signaux importants sans interférence.

<indepth>
Nous examinons dans cette section approfondie l'IP3 comme paramètre caractéristique de la robustesse aux grands signaux d'un récepteur. En général, les produits de mélange sont générés par des non-linéarités dans les amplificateurs, les mélangeurs ou d'autres étages du récepteur. Avec deux signaux d'entrée $f_1$ et $f_2$, des produits d'intermodulation de la forme

$f_\text{mix} = \left| m \cdot f_1 \pm n \cdot f_2 \right|$

peuvent apparaître, où $m,n \in \mathbb{N}_0$ et les deux coefficients ne peuvent pas être nuls simultanément. L'ordre d'un tel produit de mélange est donné par la somme des coefficients :

$\text{Ordre} = m+n$

Les produits d'intermodulation du troisième ordre sont particulièrement critiques, car ils se trouvent souvent à proximité des signaux d'entrée d'origine. De ce fait, ils peuvent tomber dans la bande de réception souhaitée et sont alors difficiles, voire impossibles, à éliminer par des filtres ultérieurs.

Dans la figure suivante [ref:a_intermodulation], l'intermodulation de deux signaux $f_1$ et $f_2$ est représentée. Les produits d'intermodulation du troisième ordre y sont particulièrement mis en évidence :

[picture:1095:a_intermodulation:Intermodulation de deux signaux $f_1$ et $f_2$]

Il est important de noter que ces produits d'intermodulation ne sont pas reçus de l'extérieur, mais sont générés dans le récepteur par un comportement non linéaire. Un test à deux tons permet d'étudier la linéarité d'un récepteur. Pour cela, deux signaux d'entrée définis sont injectés. Si, en plus de ces deux signaux fondamentaux, des produits d'intermodulation du troisième ordre apparaissent dans le spectre, par exemple dans le diagramme en cascade, cela indique un comportement non linéaire.

La figure [ref:a_zweitontest] montre un test à deux tons avec un balayage de puissance, où les produits d'intermodulation du troisième ordre deviennent clairement visibles.

[picture:1096:a_zweitontest:Test à deux tons avec balayage de puissance]

Si l'on trace la puissance de sortie en fonction de la puissance d'entrée, les signaux fondamentaux augmentent dans la zone linéaire avec une pente de $1{:}1$. Les produits d'intermodulation du troisième ordre augmentent quant à eux avec une pente de $3{:}1$. En prolongeant les zones linéaires de ces deux courbes, on obtient un point d'intersection théorique. Ce point est appelé IP3, c'est-à-dire point d'interception du troisième ordre.

L'IP3 décrit donc le point extrapolé où les produits d'intermodulation du troisième ordre atteindraient théoriquement la même puissance de sortie que les signaux fondamentaux. En pratique, ce point n'est généralement pas atteint, car le récepteur entre auparavant en compression ou en saturation.

Plus l'IP3 d'un récepteur est élevé, meilleure est sa robustesse aux grands signaux. Un IP3 élevé signifie que même des signaux voisins puissants peuvent être traités sans que des produits d'intermodulation perturbateurs n'apparaissent dans la bande de réception souhaitée.
</indepth>

<indepth>

**Exemple de calcul**

Lorsque les signaux $f_1$ et $f_2$ sont mélangés par une non-linéarité, de nouveaux produits de fréquence sont générés par des combinaisons mathématiques (sommes et différences des multiples des fréquences d'origine selon la formule ci-dessus $n \cdot f_1 \pm m \cdot f_2$) :

*Interprétation de la formule générale*

- **2e ordre :** Produits comme $f_1 + f_2$, $f_2 - f_1$, $2f_1$ ou $2f_2$ (ceux-ci se situent généralement loin des signaux fondamentaux et peuvent être facilement filtrés).

- **3e ordre (IM3) :** Produits comme $2f_1 - f_2$ et $2f_2 - f_1$. Ils se situent très près des fréquences originales, peuvent difficilement être filtrés et sont la principale cause d'interférences dans les systèmes radio et de communication.

- **Ordres supérieurs :** 5e ordre, etc. (perdent typiquement rapidement en puissance).

**Exemple numérique pour IM3**
  
Quelles fréquences d'émission provoqueraient un signal produit d'intermodulation dans un récepteur accordé sur 146,7 MHz, si une station voisine (« émetteur perturbateur ») émet sur 146,52 MHz ?

**Méthode de résolution :**
On cherche les deux fréquences qui, avec la fréquence de l'émetteur perturbateur, donnent un produit de mélange du troisième ordre qui correspond à la fréquence de réception.

1. Combinaison
$f_{\mathrm{IM3}} = 2f_1 - f_2$

$146{,}700=2\cdot146{,}520-f_2$
$f_2=146{,}340\mathrm{MHz}$

2. Combinaison
$f_{\mathrm{IM3}} = 2f_2 - f_1$

$146{,}700=2f_2-146{,}520$
$f_2=146{,}610\mathrm{MHz}$

Le produit d'intermodulation indésirable généré doit tomber sur la fréquence de réception,
sinon il ne causerait pas d'interférence. Ou dit autrement : Quelles sont les (deux) fréquences qui, avec le signal de l'émetteur perturbateur, donnent un produit d'intermodulation du troisième ordre qui se situe exactement sur la fréquence de réception.
</indepth>

<unit>
Abréviations
  
- IM3 désigne les produits d'intermodulation du troisième ordre

- IP3 désigne le point d'interception, lorsque l'on extrapole la courbe dans la figure [ref:a_zweitontest]. L'IP3 est une mesure de la robustesse aux grands signaux d'un récepteur.
</unit>

[question:AF221]

Pour réduire la génération de produits de mélange indésirables à l'entrée du récepteur par des signaux puissants, un atténuateur commutable peut être placé en amont de l'entrée du récepteur. Cela réduit les produits d'intermodulation ainsi que la modulation croisée dans le récepteur. Le signal utile est seulement réduit du facteur de l'atténuateur - les produits de mélange perturbateurs sont cependant atténués, en raison des relations mathématiques du processus de mélange, d'un facteur de $\num{3}$ (3e ordre) en $\unit{\dB}$. Par exemple, un atténuateur de $\qty{10}{\dB}$ réduit le signal utile seulement de $\qty{10}{\dB}$ tandis que les produits de mélange indésirables sont déjà atténués de $\qty{30}{\dB}$.

[question:AF220]
