Dans la modulation d'amplitude (AM) ainsi qu'en BLU, l'information à transmettre est portée par une variation de l'amplitude de la porteuse haute fréquence. Nous avons déjà appris dans le chapitre [sec:fm] qu'en modulation de fréquence (FM), l'amplitude de la porteuse reste constante – l'information est ici transmise par une variation de la fréquence instantanée de la porteuse.

La figure [ref:e_frequenzmodulation_t] montre l'évolution temporelle d'un signal FM à amplitude constante. Un signal FM se reconnaît donc au fait que l'amplitude de la porteuse reste (idéalement) constante, tandis que sa fréquence instantanée varie continuellement en fonction du signal modulant.

<margin>
[picture:906:e_frequenzmodulation_t:Évolution temporelle d'un signal FM]
</margin>

[question:EE301]

---

La figure [ref:e_frequenzmodulation_frequenzhub] montre à titre d'exemple un signal BF sinusoïdal, qui provoque une déviation de fréquence correspondante (excursion de fréquence porteuse) dans le spectre d'une porteuse haute fréquence. Cela signifie que dans un signal FM, l'information de volume est transmise par *l'excursion de fréquence de la porteuse (excursion de fréquence porteuse)*. Un signal BF plus fort entraînerait une plus grande excursion de fréquence de la porteuse et donc une bande passante plus large du signal FM.

<margin>
[picture:827:e_frequenzmodulation_frequenzhub:Excursion de la porteuse en modulation de fréquence]
</margin>

<indepth>
La bande passante occupée d'une émission FM est déterminée par l'excursion et la fréquence de modulation maximale. En première approximation, pour une faible excursion et une basse fréquence de modulation, on peut appliquer la *formule de Carson*. Elle indique dans quelle bande passante se trouve $\qty{99}{\percent}$ de la puissance d'émission.

$B\approx2 \cdot \left(\Delta f_{\textrm{T}} + f_{\textrm{mod max}} \right)$

Ce sujet est abordé plus en détail dans [sec:fm_3].
</indepth>

[question:EE306]
[question:EE304]

Pour respecter les prescriptions légales concernant la bande passante occupée d'un signal FM, le signal du microphone est d'abord limité en amplitude (par un amplificateur limiteur) dans les émetteurs FM, puis modulé sur la porteuse par FM. Ici, l'excursion de fréquence du modulateur à la pleine amplitude du signal audio est soit fixée, soit réglable à l'aide d'un potentiomètre d'excursion.

[question:EE305]

Les signaux FM, du fait que l'information modulée n'est pas contenue dans l'amplitude mais uniquement dans la fréquence, sont relativement insensibles aux perturbations d'amplitude (par exemple dues aux éclairs, aux systèmes d'allumage, aux moteurs) par rapport à l'AM ou la BLU. Cela présente des avantages en termes de sensibilité aux interférences, notamment lors d'opérations dans des véhicules à moteur et dans des environnements perturbés.

[question:EE302]
[question:EE303]