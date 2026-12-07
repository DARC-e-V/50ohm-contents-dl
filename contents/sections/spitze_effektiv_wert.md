Les *tensions alternatives* sinusoïdales changent continuellement de valeur. Pour mieux les décrire, nous allons examiner ci-dessous trois grandeurs caractéristiques importantes :

1. $\hat{U}$ : la *valeur de crête* d'une tension alternative
2. $U_\text{SS}$ : la valeur crête à crête
3. $U_\text{eff}$ : la valeur efficace

<margin>
[picture:834:e_wechselspannung_kenngroessen:Les trois grandeurs caractéristiques d'une tension alternative]
</margin>

---

La *valeur de crête* d'une tension alternative $\hat{U}$ correspond à l'*amplitude* que nous avons déjà rencontrée dans la section [sec:sinusschwingung] (cf. figure [ref:e_wechselspannung_kenngroessen]). Elle est importante entre autres pour la *tenue en tension* des *condensateurs*. La figure [ref:e_spannungsfestigkeit_elkos] montre deux condensateurs électrolytiques à broches, sur lesquels la *tenue en tension* admissible est imprimée. La valeur de crête de la tension appliquée ne doit pas dépasser cette limite, sous peine de destruction du condensateur. On choisit souvent des composants avec une *tenue en tension* supérieure à celle requise – soit pour des raisons de sécurité, soit pour prolonger la durée de vie.

<margin>
[photo:198:e_spannungsfestigkeit_elkos:Condensateurs électrolytiques avec les tenues en tension 16 volt et 25 volt]
</margin>

Une autre grandeur caractéristique est la *valeur crête à crête*. C'est la différence entre l'excursion la plus haute et la plus basse. Pour les *tensions alternatives* sinusoïdales, on a :

$U_\text{SS} = 2\cdot \hat{U}$
 
[question:EB406]
[question:EB407]

Lorsque ce n'est pas la *tension*, mais la *puissance* des appareils ou l'échauffement des composants et des conducteurs qui est au premier plan, la valeur de crête n'est pas utile. Pour ce cas, on a défini la *valeur efficace*. La valeur efficace d'une *tension alternative* correspond à la valeur d'une *tension continue* qui chaufferait une *résistance* ohmique de la même manière.

---

Pour les tensions sinusoïdales, la valeur de crête ou valeur maximale est environ 1,4 fois plus grande que la valeur efficace (voir figure [ref:e_wechselspannung_kenngroessen]). Le calcul exact conduit à une formule simple :

$U_{eff} = \frac{\hat{U}}{\sqrt{2}}$

ou

$\hat{U} = U_{eff} \cdot \sqrt{2}$

Si une *tension alternative* est indiquée uniquement par la lettre $U$ sans ajout, il s'agit généralement de la valeur efficace. L'exemple le plus connu est notre tension secteur de $\qty{230}{\volt}$ – il s'agit ici aussi de la valeur efficace. La tension de crête est nettement plus élevée, à savoir :

$ \hat{U} = \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{325}{\volt}$

<indepth>
La dérivation exacte de cette formule se fait à l'aide du calcul intégral et dépasse les connaissances requises pour l'examen de radioamateur. Ceux qui sont familiers avec le calcul intégral et s'y intéressent peuvent lire la dérivation ici : [Wikipedia](https://de.wikipedia.org/wiki/Effektivwert)
</indepth>

[question:EB401]

La valeur pour $U_\text{SS}$ donne alors pour la tension secteur le double de la valeur de crête :

$ U_\text{SS} = 2 \cdot \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{651}{\volt}$

[question:EB402]

Le même principe s'applique également aux deux questions suivantes :

[question:EB403]
[question:EB404]

---

%DARC TODO referenz auf das Leistungskapitel einfügen:

Dans la question suivante, on demande indirectement la valeur efficace de la *tension*. Si l'on sait que $\frac{1}{\sqrt{2}} \approx 0,7$, on peut lire directement les deux résultats.

<indepth>
Il est important de noter que la *tension continue* $\qty{0,7}{\volt}$ et la *tension continue* $\qty{-0,7}{\volt}$ conduisent au même résultat. Cela vient du fait qu'avec une *tension* négative, le signe du *courant* change également, ce qui conduit néanmoins à la même *puissance* – car on a
 
 $P = U \cdot I$
 
</indepth>

[question:EB405]

Au fait : tout ce qui est écrit ici sur les *tensions alternatives* s'applique de manière *analogue* aux *courants alternatifs*.
