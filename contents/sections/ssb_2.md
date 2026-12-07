Nous avons appris que lors de la *modulation d'amplitude*, en plus de la *porteuse*, deux *bandes latérales* sont générées, une inférieure (LSB) et une supérieure (USB), contenant toute l'information du signal de modulation, tandis que la *porteuse* elle-même ne transmet aucune information. Puisque les deux *bandes latérales* contiennent la même information, il suffit d'en émettre une seule et de supprimer la *porteuse* (cf. figure [ref:e_ssb_einzelsignal]). Cette méthode s'appelle la *modulation à bande latérale unique* ou Single Sideband (SSB). L'*avantage* du SSB est qu'aucune *puissance d'émission* n'est gaspillée pour la *porteuse* et la seconde *bande latérale*, ce qui permet d'utiliser toute la *puissance* efficacement pour la *transmission* de l'information et réduit simultanément considérablement la *bande passante* requise par rapport à l'AM.


Avec la *modulation à bande latérale unique* (SSB), le signal émis contient – selon la *bande latérale* sélectionnée sur l'*émetteur-récepteur* – soit la *fréquence porteuse* plus la *fréquence de modulation* BF (en USB), soit la *fréquence porteuse* moins la *fréquence de modulation* BF (en LSB). La figure [ref:e_ssb_einzelsignal] montre deux exemples : si l'on module un *émetteur* avec une *fréquence porteuse* de $\qty{7,100}{\mega\hertz}$ avec un signal BF de $\qty{1}{\kilo\hertz}$ en USB, l'*émetteur* rayonne une *fréquence* de $\qty{7,100}{\mega\hertz} + \qty{1}{\kilo\hertz} = \qty{7,101}{\mega\hertz}$. Si l'on module l'*émetteur* en LSB, l'*émetteur* rayonne une *fréquence* de $\qty{7,100}{\mega\hertz} -\qty{1}{\kilo\hertz} = \qty{7,099}{\mega\hertz}$.

<margin>
[picture:1056:e_ssb_einzelsignal:Bandes latérales en AM et SSB]
</margin>

Les questions suivantes peuvent être résolues selon ce schéma.

[question:EE203]
[question:EE204]

---

Les signaux AM transmettent les deux *bandes latérales* et la *porteuse* et ont donc une *bande passante* légèrement supérieure au double du signal BF modulant (cf. figure [ref:e_ssb_einzelsignal]). La *bande passante* d'un signal SSB correspond approximativement à la *bande passante* du signal BF modulant (après filtrage et *limitation* de la *bande passante* du signal BF). En SSB, les composantes de signal en dessous de $\qty{300}{\hertz}$ et la *porteuse* ($\qty{0}{\hertz}$) ne sont pas transmises et sont supprimées. Par conséquent, le SSB a un peu moins de la moitié de la *bande passante* de l'AM.

<margin>
[picture:743:e_ssb_einzelsignal:Bandes latérales en AM et SSB]
</margin>

[question:EE202]
[question:EE201]

---

Comme nous l'avons déjà appris dans la section [sec:morsetelegrafie] sur la télégraphie Morse avec *Continuous Wave* (CW), une *porteuse* haute fréquence constante est activée et désactivée selon un rythme spécifique. Les signaux CW nécessitent la plus faible *bande passante* comparée aux signaux modulés par la parole comme l'AM et le SSB. Cela s'explique par le fait qu'en CW, une seule *fréquence* est *manipulée*, contrairement aux signaux vocaux où plusieurs composantes de *fréquence* d'un signal BF doivent être transmises simultanément.

<indepth>
La *bande passante* des signaux CW dépend de la vitesse de frappe (vitesse de *manipulation*) et est d'environ $\qty{300}{\hertz}$ pour des vitesses moyennes de 20 mots par minute (100 caractères par minute).
</indepth>

[question:EE207]

Pour éviter les interférences avec les stations voisines dans la bande de *fréquence*, la *bande passante* occupée d'un signal SSB devrait être limitée à environ $\qty{2,7}{\kilo\hertz}$ maximum. Cette *bande passante* est tout à fait suffisante pour une bonne intelligibilité de la parole. C'est pourquoi le signal BF du microphone dans l'*émetteur* est limité en bande : les composantes de *fréquence* en dessous d'environ $\qty{300}{\hertz}$ et au-dessus d'environ $\qty{3}{\kilo\hertz}$ sont supprimées, car elles contribuent peu à l'intelligibilité de la parole.

[question:EJ211]
[question:EJ210]

En pratique, les *filtres* SSB pour la *génération* d'un signal SSB ont souvent une *bande passante* d'environ seulement $\qty{2,4}{\kilo\hertz}$. Cette *bande passante* plus faible est également suffisante dans de nombreux cas pour une bonne intelligibilité de la parole et permet en même temps une utilisation encore plus efficace du spectre de *fréquence* disponible.

[question:EF310]

Les interférences avec les stations voisines peuvent également survenir à cause du *splatter*, qui peut être causé par un gain de microphone réglé trop haut et donc une *surmodulation* des étages BF. Dans le signal émis, cela se traduit par une augmentation de la *bande passante* de la *transmission* SSB, ce qui peut perturber d'autres stations.

[question:EJ215]

Un gain de microphone trop faible (*amplitude* BF) entraîne une modulation plus faible de l'*émetteur* SSB, ce qui réduit la *puissance de sortie*. Il est donc important que le gain du microphone soit réglé de manière optimale pour une bonne communication en SSB (ni trop élevé, ni trop faible). Nous aborderons ce point plus en détail dans le chapitre sur le compresseur de dynamique.

[question:EE206]
[question:EE205]
