Dans la section [sec:transverter_1], nous avons déjà découvert les convertisseurs et transverters, qui sont utilisés en radioamateurisme pour exploiter des bandes de fréquences supplémentaires avec des équipements existants qui ne les couvrent pas à l’origine. Comme le montre la figure [ref:a_konverter_2], cela nécessite un oscillateur, un mélangeur et un filtre de bande.  

[question:AF301]

Un problème que nous souhaitons approfondir maintenant est que les bandes radioamateurs ont des largeurs différentes. Par exemple, la bande des $\qty{70}{\centi\meter}$ de $\qtyrange{430}{440}{\mega\hertz}$, avec une largeur de $\qty{10}{\mega\hertz}$, est nettement plus large que la bande des $\qty{10}{\meter}$ de $\qtyrange{28}{29,7}{\mega\hertz}$, avec une largeur de $\qty{1,7}{\mega\hertz}$. Il en résulte qu’un convertisseur qui transpose la bande de $\qtyrange{430}{440}{\mega\hertz}$ vers la bande de $\qtyrange{28}{30}{\mega\hertz}$ ne peut pas couvrir toute la bande passante de la bande des $\qty{70}{\centi\meter}$.

<margin>
[picture:651:a_konverter_2:Up-convertisseur pour QO-100]
</margin>

---

C’est pourquoi un convertisseur doit parfois être commutable, comme le montre la figure [ref:a_konverter], pour pouvoir convertir des bandes de fréquences plus larges. Par exemple, si l’on veut convertir une bande de $\qtyrange{436}{440}{\mega\hertz}$, soit une bande passante de $\qty{4}{\mega\hertz}$, vers une bande de $\qtyrange{28}{30}{\mega\hertz}$ d’une largeur de $\qty{2}{\mega\hertz}$ (en supposant que la fréquence de l’oscillateur se situe en dessous du signal utile), il faut deux bandes de fréquences commutables : la première de $\qtyrange{436}{438}{\mega\hertz}$ et la seconde de $\qtyrange{438}{440}{\mega\hertz}$. 

<margin>
[picture:85:a_konverter:Convertisseur avec commutation de la fréquence de l’oscillateur]
</margin>

Pour la première sous-plage de $\qtyrange{436}{438}{\mega\hertz}$, on peut calculer la fréquence de l’oscillateur suivante : 

$f_\mathrm{OSZ} = \qty{436}{\mega\hertz} - \qty{28}{\mega\hertz} = \qty{408}{\mega\hertz}$

$f_\mathrm{OSZ} = \qty{438}{\mega\hertz} - \qty{30}{\mega\hertz} = \qty{408}{\mega\hertz}$

Pour les deux limites de la bande, on obtient logiquement une fréquence de l’oscillateur de $\qty{408}{\mega\hertz}$.

Pour la seconde sous-plage de $\qtyrange{438}{440}{\mega\hertz}$, on obtient la fréquence de l’oscillateur suivante :

$f_\mathrm{OSZ} = \qty{440}{\mega\hertz} - \qty{30}{\mega\hertz} = \qty{438}{\mega\hertz} - \qty{28}{\mega\hertz} = \qty{410}{\mega\hertz}$

Si cette fréquence de l’oscillateur est générée par multiplication de fréquence, il faut en tenir compte en divisant lors du calcul inverse pour obtenir la fréquence requise de l’oscillateur à quartz.

Si les $\qty{408}{\mega\hertz}$ ou $\qty{410}{\mega\hertz}$ calculés ci-dessus sont obtenus par multiplication par neuf de la fréquence de l’oscillateur à quartz, les deux fréquences de l’oscillateur à quartz sont : $f_\mathrm{Quarz,1}=\frac{\qty{408}{\mega\hertz}}{9} = \qty{45,333}{\mega\hertz}$ et $f_\mathrm{Quarz,2}=\frac{\qty{410}{\mega\hertz}}{9} = \qty{45,556}{\mega\hertz}$ (arrondies).

Avec ces connaissances, nous pouvons maintenant traiter les exercices suivants.

[question:AF501]
[question:AF502]
