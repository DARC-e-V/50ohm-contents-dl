À l'aide d'un mélangeur, une fréquence spécifique (ou une bande de fréquences avec une bande passante définie) peut être convertie en une fréquence plus élevée ou plus basse. Pour cela, les signaux sont multipliés entre eux.

% #21 noter formule manquante dans le recueil de formules
%ARK: Pour répondre aux questions d'examen, la formule du recueil de formules suffit

<indepth>
Une multiplication de signaux dans le domaine temporel conduit à une addition (ou soustraction) dans le domaine fréquentiel. Cette relation peut être illustrée par l'identité trigonométrique suivante (simplifiée, les facteurs $2\pi\cdot t$ ont été omis pour plus de clarté) :

$\sin(f_1)\cdot\sin(f_2) = \frac{1}{2}\left(\cos(f_1-f_2)-\cos(f_1+f_2)\right)$

Si deux signaux sinusoïdaux sont multipliés – l'un avec la fréquence $f_1$ et l'autre avec la fréquence $f_2$ – deux nouveaux signaux cosinus (ce qui n'est rien d'autre qu'un sinus déphasé) apparaissent dans le domaine fréquentiel. Ils se situent aux fréquences $f_1 - f_2$ et $f_1 + f_2$. On peut imaginer qu'une composante fréquentielle est décalée vers le bas et une autre vers le haut. C'est exactement ce principe qu'utilise le mélangeur.

Pour répondre aux questions d'examen, la conclusion de l'identité trigonométrique ci-dessus suffit, à savoir la formule du recueil de formules :

$f_\text{z}=|f_\text{e}\pm f_\text{o}|$

Dans le traitement numérique du signal, nous apprendrons ensuite que le mélange correspond à une multiplication de deux signaux.

Deux composantes fréquentielles sont toujours générées. En pratique, cependant, une seule est généralement souhaitée, c'est pourquoi des filtres appropriés sont utilisés après le mélangeur pour sélectionner le produit de mélange souhaité. Plus précisément, des fréquences négatives peuvent apparaître lors de la formation de la différence, c'est pourquoi on considère généralement la valeur absolue $| f_1 \pm f_2 |$.
</indepth>

---

Un mélangeur utilise des composants non linéaires, par exemple des diodes, pour multiplier des signaux entre eux. Cela génère des produits de mélange dont les fréquences correspondent mathématiquement à la somme et à la différence des fréquences des signaux d'entrée.

En raison de cette propriété, les mélangeurs sont utilisés spécifiquement pour convertir des signaux dans d'autres bandes de fréquences souhaitées – par exemple pour la transposition vers le haut ou vers le bas dans les émetteurs et récepteurs. Dans les schémas fonctionnels, un mélangeur, comme illustré dans la figure [ref:e_mischer], est symbolisé par un cercle avec un signe de multiplication, indiquant l'effet multiplicatif de ce module.

<margin>
[picture:903:e_mischer:Mélangeur]
</margin>

---

Les fréquences générées à une sortie d'un mélangeur consistent principalement en les deux produits de mélange des signaux appliqués $f_\text{e}$, le signal d'entrée, et $f_\text{o}$ le signal provenant d'un oscillateur. Cela donne deux produits de mélange souhaités comme somme et valeur absolue de la différence des signaux appliqués :

$f_\text{z}=|f_\text{e}\pm f_\text{o}|$

En raison du $\pm$, une distinction de cas doit être faite : on obtient ainsi $f_\text{z1} = f_\text{e}+f_\text{o}$ ainsi que $f_\text{z2}=|f_\text{e}-f_\text{o}|$.

Les barres de valeur absolue $|x|$ signifient que seule la valeur numérique sans signe est considérée. Si $x$ est négatif, il devient positif. Si $x$ est déjà positif, il reste inchangé.

Normalement, un seul des produits de mélange souhaités est utilisé pour le traitement ultérieur du signal. L'autre produit de mélange (ainsi que d'autres produits de mélange indésirables éventuels – voir approfondissement) doit ensuite être éliminé du mélange de signaux par filtrage.

<indepth>
Un mélangeur réel génère, outre les produits de mélange souhaités, également des produits de mélange d'ordre supérieur, par exemple $2 * f_\text{in1} + f_\text{in2}$, etc. Les produits de mélange d'ordre supérieur seront repris dans la section [sec:intermodulation_kreuzmodulation]. Ces produits de mélange indésirables doivent également être éliminés ensuite par des filtres appropriés. Les deux fréquences d'entrée ne sont pas non plus complètement supprimées dans le signal de sortie des mélangeurs réels et doivent être prises en compte dans le traitement ultérieur du signal. En utilisant un mélangeur en anneau équilibré (balance-mixer), les deux signaux d'entrée peuvent être très fortement supprimés dans le signal de sortie, c'est pourquoi ce type de mélangeur est souvent utilisé.
</indepth>

[question:EF201]

Pour cette question, nous devons simplement ajouter et soustraire la fréquence de l'oscillateur une fois, en tenant compte de la valeur absolue.

$f_\text{z1} = f_\text{e}+f_\text{o} = \qty{21}{\mega\hertz} + \qty{31,7}{\mega\hertz} = \qty{52,7}{\mega\hertz}$

$f_\text{z2}=|f_\text{e}-f_\text{o}| =|\qty{21}{\mega\hertz} - \qty{31,7}{\mega\hertz}| = |\qty{-10,7}{\mega\hertz}| = \qty{10,7}{\mega\hertz}$

Les questions suivantes fonctionnent selon le même principe.

[question:EF202]
[question:EF203]
[question:EF204]
[question:EF205]

Comme des fréquences très diverses sont générées par le processus de mélange dans les mélangeurs, *les étages de mélange doivent toujours être très bien blindés*, afin qu'aucun rayonnement ne puisse se propager de ceux-ci vers d'autres étages ou appareils et en particulier pour ne pas perturber d'autres services de radiocommunication !

[question:EF206]
