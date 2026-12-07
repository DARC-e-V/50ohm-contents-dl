Dans la section [sec:swr_meter_1], nous avons déjà découvert le ROS-mètre et son application. Dans le cours HB9, nous voulons maintenant comprendre comment fonctionne un ROS-mètre en interne. Un ROS-mètre est généralement constitué de deux coupleurs directionnels. Nous allons d'abord nous familiariser avec leur fonctionnement.

Un *coupleur directionnel* sert à découpler une petite partie d'un signal HF d'une ligne d’alimentation. Sa particularité est qu'il peut distinguer la direction dans laquelle l'onde se propage sur la ligne. Pour cela, le signal est capté de deux manières différentes. Un couplage capacitif produit une tension $U_C$ qui dépend de la tension sur la ligne d’alimentation. Simultanément, le couplage inductif produit une tension $U_I$ qui dépend du courant sur la ligne d’alimentation. Le coupleur directionnel est dimensionné de sorte que les parties de signal obtenues par voie capacitive et inductive soient de même amplitude à ses sorties. Cependant, à ses deux sorties, ces parties sont combinées avec des signes différents.

Pour une onde se propageant dans une direction donnée sur la ligne, par exemple de gauche à droite comme illustré dans la figure [ref:a_richtkoppler_rechts_links], les tensions obtenues par voie capacitive et inductive s'additionnent à une sortie. À l'autre sortie, elles sont de signes opposés et s'annulent idéalement. Le signal apparaît donc principalement à une seule des deux sorties.

<margin>
[picture:1109:a_richtkoppler_rechts_links:Coupleur directionnel, l'onde se propage de gauche à droite]
</margin>

---

Si la direction de propagation de l'onde s'inverse, par exemple de droite à gauche comme illustré dans la figure [ref:a_richtkoppler_rechts_links], la direction du courant par rapport à la tension s'inverse également. Ainsi, la tension couplée inductivement $U_I$ change de signe, tandis que la tension couplée capacitivement $U_C$ correspond à la tension de la ligne.

<margin>
[picture:1110:a_richtkoppler_rechts_links:Coupleur directionnel, l'onde se propage de droite à gauche]
</margin>

Les deux sorties du coupleur directionnel sont alors inversées : la sortie où les deux parties s'ajoutaient auparavant est maintenant largement annulée, tandis qu'elles s'additionnent à l'autre sortie.

De cette manière, un coupleur directionnel peut distinguer une *onde incidente* vers l'antenne d'une *onde réfléchie* vers l'émetteur.

---

Cette propriété des coupleurs directionnels est utilisée dans un *ROS-mètre* : on mesure pour cela les tensions de sortie de deux coupleurs directionnels insérés en série dans la ligne, fonctionnant en directions opposées. Les tensions HF aux sorties des coupleurs directionnels sont redressées par des diodes et lissées. Il en résulte des tensions continues qui peuvent être affichées avec un instrument de mesure.

[question:AI401]

La figure [ref:a_rswr_meter] montre la structure de principe d'un ROS-mètre avec deux coupleurs directionnels. Nous supposons que l'émetteur est à gauche et l'antenne à droite.

[question:AI402]

Le conducteur supérieur fait partie de la ligne d’alimentation entre l'émetteur et l'antenne. Deux grandeurs y sont captées : par couplage capacitif, une petite partie de la tension HF est découplée. Par couplage inductif, une partie dépendant du courant sur la ligne d’alimentation est simultanément obtenue.

Le côté de la ligne de couplage non utilisé pour la mesure est terminé par une *résistance de terminaison*. Cette résistance correspond approximativement à l'impédance caractéristique $Z_0$ de la ligne de couplage. Ainsi, la puissance HF arrivant là est absorbée et n'est pas réfléchie dans la ligne de couplage. De telles réflexions dégraderaient la séparation entre l'onde incidente et l'onde réfléchie.

Ces deux parties de signal sont combinées dans le coupleur directionnel. Pour une onde allant de l'émetteur vers l'antenne, elles s'additionnent dans l'un des deux coupleurs, tandis qu'elles s'annulent largement dans l'autre. Pour une onde dans la direction opposée, c'est exactement l'inverse.

Les deux parties de circuit construites presque en miroir peuvent ainsi détecter différentes directions de propagation :

* Un coupleur directionnel fournit un signal proportionnel à l'*onde incidente* de l'émetteur vers l'antenne.
* L'autre coupleur directionnel fournit un signal proportionnel à l'*onde réfléchie* de l'antenne vers l'émetteur.

Les signaux découplés sont d'abord des tensions alternatives HF. Les diodes redressent ces tensions, et les condensateurs les lissent. Il en résulte des tensions continues qui peuvent être affichées avec les deux mécanismes de mesure d'un instrument à aiguilles croisées, ou mesurées par un microcontrôleur avec un convertisseur numérique. Les résistances ajustables servent à équilibrer ou à l'étalonnage de l'affichage. Elles sont à distinguer des résistances de terminaison des lignes de couplage, qui assurent une terminaison à faible réflexion avec $Z_0$.

<margin>
[picture:499:a_rswr_meter:ROS-mètre avec deux coupleurs directionnels]
</margin>
