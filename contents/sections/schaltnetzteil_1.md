%ARK: Helvétisation de base effectuée, questions vérifiées

Une alimentation à découpage (en anglais switched-mode power supply) convertit une tension alternative en une tension continue stabilisée. Pour ce faire, elle redresse d'abord la tension d'entrée, puis la commute très rapidement (allumage/extinction), la transforme ainsi efficacement en la tension souhaitée et enfin la lisse. Nous examinerons en détail le fonctionnement précis dans le chapitre [sec:schaltnetzteil_2] du cours HB9.

<margin>
[photo:308:e_Ferritkerntrafo im Schaltnetzteils:Vue intérieure d'une alimentation à découpage pour $\qty{13,8}{\volt}$ et $\qty{35}{\ampere}$ avec un petit transformateur à noyau en ferrite entre les deux radiateurs, poids $\qty{2}{\kilo\gram}$]
</margin>

L'alimentation à découpage présente plusieurs avantages par rapport à une alimentation linéaire régulée :

* Rendement élevé même pour des tensions nominales faibles et des charges variables
* Faible poids et volume, car les hautes fréquences permettent d'utiliser des transformateurs et des condensateurs de filtrage secondaires plus petits
* Bonne capacité de régulation
* Poids réduit, radiateurs plus petits et donc encombrement moindre par rapport à une alimentation linéaire régulée (voir section : Stabilisation de tension)

[question:ED302]

Mais les hautes fréquences entraînent également des inconvénients :

* Perturbations haute fréquence, le fonctionnement par commutation à haute fréquence nécessite des mesures pour améliorer la CEM
* Circuit complexe, plus de composants nécessaires, probabilité de panne plus élevée

[question:ED303]
