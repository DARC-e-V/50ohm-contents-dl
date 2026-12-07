Dans la section [sec:vna_1], nous avons déjà fait connaissance avec l’*analyseur de réseaux vectoriel* (VNA) (voir la figure [ref:a_vna_swr]). Dans le cours pour HB9, nous voulons examiner son fonctionnement de manière un peu plus détaillée.

Pour une mesure, le VNA génère d’abord un signal HF avec une fréquence de départ définie et le délivre à l’objet de mesure, par exemple une antenne ou un circuit oscillant. Ensuite, il mesure le signal revenant de l’objet de mesure, c’est-à-dire réfléchi. Il enregistre à la fois son amplitude et sa phase. Pour réduire l’influence des perturbations, plusieurs mesures peuvent être effectuées et moyennées pour un point de fréquence.

Après la mesure, la fréquence est augmentée d’un pas défini et le processus est répété. De cette manière, le VNA parcourt pas à pas toute la plage de la fréquence de départ à la fréquence d’arrêt. On appelle également ce processus un *balayage de fréquence*, ou autrefois parfois un *wobbling*.

À partir des valeurs mesurées pour les différents points de fréquence, le VNA peut déterminer et afficher en fonction de la fréquence diverses grandeurs. Celles-ci comprennent par exemple l’impédance de l’objet de mesure et le rapport d’ondes stationnaires (ROS). On peut ainsi voir immédiatement à quelles fréquences une antenne est bien adaptée ou possède une résonance.

<margin>
[photo:323:a_vna_swr:Mesure du ROS d’une antenne filaire alimentée par l’extrémité. Le ROS est presque $1$ à $\qty{14}{\mega\hertz}$]
[picture:526:a_vna_swr_2:Courbe de ROS possible d’une antenne.]
</margin>

[question:AI201]
[question:AI202]
[question:AI203]

---

Une forme d’affichage possible du VNA est la décomposition de l’impédance en composante active et réactive (résistance active $R$ et réactance $X$). La résistance active est souvent indiquée en $\unit{\ohm}$ et la réactance parfois aussi en $j\unit{\ohm}$. Les affichages des différents appareils ne sont pas uniformes. Le $j$ provient d’une notation de l’électrotechnique, où il représente la dite unité imaginaire ($i$) des mathématiques. Des réactances positives correspondent à un comportement inductif et des réactances négatives à un comportement capacitif.

<indepth>
Les *nombres imaginaires* sont un outil populaire en électrotechnique et en mathématiques. Pour pouvoir résoudre des équations comme $x^2 = -1$, on a inventé un soi-disant nombre imaginaire ($i$) qui, multiplié par lui-même, donne un nombre négatif : $i^2 = -1$. Aucun nombre réel ne satisfait une telle équation, car un nombre négatif multiplié par un nombre négatif donne un nombre positif. C’est pourquoi on qualifie $i$ d’« imaginaire ». Ce nombre « inventé », multiplié par lui-même, donne un nombre négatif, à savoir $-1$. Si on additionne des nombres réels (par ex. $54$) avec un nombre imaginaire (par ex. $-12i$), on obtient un nombre complexe : $54 - 12i$. Un nombre complexe peut par exemple être utilisé pour décrire une composante active et réactive d’une résistance. On peut aussi convertir des nombres complexes en une amplitude et une phase. Au lieu de la lettre $i$, on utilise en électrotechnique la lettre $j$, pour éviter toute confusion avec le symbole $i$ (pour les courants).
</indepth>

[question:AI204]
[question:AI205]
[question:AI206]

---

De nombreux VNA permettent d’afficher graphiquement la courbe du ROS en fonction de la fréquence. Si la fréquence de résonance d’une antenne est trop basse, on sait qu’elle devrait être raccourcie. Si elle est trop haute, alors l’antenne devrait être allongée.

[question:AI207]
[question:AI208]
