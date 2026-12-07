Nous avons maintenant appris la notion de résistance et son unité $\unit{\ohm}$ (ohm). En pratique, cependant, la valeur numérique n'est généralement pas imprimée sur les résistances. À la place, des anneaux de couleur sont utilisés. Ces anneaux de couleur codent la valeur de la résistance.

<margin>
[picture:665:n_widerstandsfarbcodes: Une résistance avec 4 anneaux de couleur]
</margin>

La figure [ref:n_widerstandsfarbcodes] montre une résistance avec quatre anneaux de couleur. Chaque couleur correspond à une valeur numérique, comme indiqué dans la colonne *Valeur* du tableau [ref:n_widerstandsfarbcodes_tabelle] :
* Le premier anneau correspond au premier chiffre, dans ce cas *jaune*, donc quatre.
* Le deuxième anneau correspond au deuxième chiffre, dans notre exemple donc *violet*, donc sept.
* Le troisième anneau est le soi-disant multiplicateur (voir tableau [ref:n_widerstandsfarbcodes_tabelle]), dans notre cas *orange*, donc la valeur 1000.

<webmargin>
| X:Couleur | l:Valeur | l:Multiplicateur | l:Tolérance |
| Argent | - | $\num{0,01}$ | $\qty{\pm 10}{\percent}$ |
| Or | - | $\num{0,1}$ | $\qty{\pm 5}{\percent}$ |
| Noir | 0 | $\num{1}$ | - |
| Marron | 1 | $\num{10}$ | $\qty{\pm 1}{\percent}$ |
| Rouge | 2 | $\num{100}$ | $\qty{\pm 2}{\percent}$ |
| Orange| 3 | $\num{1000}$ | - |
| Jaune | 4 | $\num{10000}$ | - |
| Vert | 5 | $\num{100000}$ | - |
| Bleu | 6 | $\num{1000000}$ | $\qty{\pm 0,25}{\percent}$ |
| Violet | 7 | $\num{10000000}$ | $\qty{\pm 0,1}{\percent}$ |
| Gris | 8 | $\num{100000000}$ | - |
| Blanc | 9 | $\num{1000000000}$ | - |
| Aucun | - | - | $\qty{\pm 20}{\percent}$ |
[table:n_widerstandsfarbcodes_tabelle:Tableau des codes couleur des résistances]
</webmargin>

Le premier et le deuxième anneau ensemble donnent le nombre 47. En multipliant ce nombre par le multiplicateur, on peut calculer la valeur de la résistance :

$ 47 \cdot \qty{1000}{\ohm} = \qty{47000}{\ohm} = \qty{47}{\kilo\ohm} $

---

Il reste un quatrième anneau de couleur. Celui-ci représente la soi-disant tolérance, qui indique à quel point la valeur réelle de la résistance peut s'écarter de la valeur imprimée.
Plus de détails à ce sujet se trouvent dans le chapitre [sec:widerstand_toleranz].

<indepth>
Dans notre exemple, le dernier anneau est *argent*, ce qui signifie une tolérance de $\qty{\pm 10}{\percent}$. La valeur réelle de la résistance peut être $\qty{10}{\percent} \cdot \qty{47}{\kilo\ohm} = \qty{4,7}{\kilo\ohm}$ de plus ou de moins que la valeur indiquée. Elle peut donc se situer entre $\qty{42,3}{\kilo\ohm}$ et $\qty{51,7}{\kilo\ohm}$.
</indepth>

---

Il n'est pas nécessaire d'apprendre par cœur le tableau des codes couleur. Il est disponible comme partie du recueil de formules lors de l'examen, comme aide. Cependant, il faut se souvenir de la disposition des anneaux et de leur signification. Pour s'entraîner, les questions suivantes peuvent être résolues à l'aide du code couleur, afin d'acquérir de la routine.

<indepth>
Il existe aussi des résistances avec plus de quatre anneaux de couleur. Celles-ci ne sont cependant pas pertinentes pour l'examen. D'autres composants sont également souvent marqués avec des anneaux de couleur.
</indepth>

[question:NC107]
[question:NC105]
[question:NC106]
[question:NC104]
[question:NC103]
[question:NC102]
[question:NC108]
[question:NC109]
[question:NC110]
