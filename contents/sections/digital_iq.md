%TODO Vérifier les références de section. Peut-être en faut-il deux.
%TODO Corriger la coquille existante sur Mega. Sample.
%
Dans la section [sec:iq_verfahren], nous avons découvert la représentation I/Q et le modulateur I/Q. Dans un système digital, les deux composantes I et Q sont traitées comme deux flux de données digitaux distincts. Ceux-ci peuvent être générés, modifiés et évalués par traitement numérique du signal.

Côté récepteur, le signal d'entrée est mélangé pour cela avec deux signaux de même fréquence, déphasés de $\qty{90}{\degree}$ l'un par rapport à l'autre. Il en résulte un signal I et un signal Q. Les deux signaux sont ensuite numérisés chacun par un convertisseur A/N et peuvent ensuite être traités numériquement. Côté émetteur, le processus fonctionne à l'inverse : des flux de données I et Q digitaux sont convertis en signaux analogiques par deux convertisseurs N/A puis envoyés à un modulateur I/Q.

Un flux de données I/Q digital peut représenter une bande de fréquences autour d'une fréquence centrale donnée. Les fréquences inférieures à la fréquence centrale sont décrites par des écarts de fréquence négatifs et les fréquences supérieures par des écarts positifs.

Par exemple, si un signal d'entrée est mélangé avec deux signaux de $\qty{435}{\mega\hertz}$ chacun, déphasés de $\qty{90}{\degree}$ l'un par rapport à l'autre, le flux de données I/Q qui en résulte représente une bande de fréquences autour de la fréquence centrale de $\qty{435}{\mega\hertz}$.

La largeur de cette bande de fréquences dépend de la fréquence d'échantillonnage. Si I et Q sont échantillonnés à une fréquence d'échantillonnage de $f_\mathrm{S}$, on peut idéalement représenter une bande de fréquences de

$-\frac{f_\mathrm{S}}{2}\text{ à }+\frac{f_\mathrm{S}}{2}$

autour de la fréquence centrale. La bande passante totale représentable correspond ainsi à la fréquence d'échantillonnage $f_\mathrm{S}$.

Par exemple, si I et Q sont échantillonnés chacun à $10\ \mathrm{MS/s}$, le flux de données I/Q peut représenter une bande de fréquences de $\qty{-5}{\mega\hertz}$ à $\qty{+5}{\mega\hertz}$ autour de la fréquence centrale. Pour une fréquence centrale de $\qty{435}{\mega\hertz}$, cela correspond à une bande de fréquences de $\qty{430}{\mega\hertz}$ à $\qty{440}{\mega\hertz}$.

[question:AF634]
[question:AF635]
[question:AF636]
