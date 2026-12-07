# Solution 1 :

Un dipôle demi-onde pour cette fréquence aurait une longueur d’environ $\qty{315}{\meter}$ et est donc difficilement réalisable pour la plupart des radioamateurs. En pratique, on utilise donc généralement des antennes fortement raccourcies, dont le rendement est nettement inférieur à celui d’un dipôle demi-onde non raccourci. Un gain d'antenne de $\qty{-20}{\dBd}$ est donc tout à fait plausible. Comme le câble coaxial utilisé n’a qu’une faible longueur, son atténuation dans cette bande de fréquences peut être négligée.

Un indice pour la bonne solution de la question suivante est déjà donné par la [table d’aide OFCOM des bandes de fréquences](https://www.bakom.admin.ch/dam/de/sd-web/NMOiPhk4y4w5/hilfstabellen_frequenzbaender.pdf). La puissance maximale pour la bande des $\qty{630}{\meter}$ y est fixée à $\qty{5}{\watt}$ EIRP. Par conséquent, seule la réponse $\qty{0,5}{\watt}$ peut être correcte.

# Solution 2 :

Pour résoudre la question, on peut se référer au tableau des rapports de puissance dans le recueil de formules. Le facteur indiqué pour $\qty{-20}{\dB}$ y est $\num{0,01}$.

$\qty{50}{\watt}\cdot 0,01 = \qty{0,5}{\watt}$

L’EIRP se réfère à un radiateur isotrope. Par rapport à un radiateur isotrope, un dipôle a un gain de 2,15 dB (facteur 1,64).

**Question supplémentaire : Calcule l’EIRP et évalue la conformité !**

$P_\mathrm{EIRP}=0{,}5\cdot 1{,}64$

${P_\mathrm{EIRP}=0{,}82\mathrm{W}}$

Comparaison avec les limites légales

| Pays | Limite légale | Valeur calculée | Résultat |
| Allemagne | 5 W ERP | 0,5 W ERP | respectée |
| Suisse | 5 W EIRP | 0,82 W EIRP | respectée |

%ARK : Comparaison des deux pays introduite intentionnellement pour aborder la PIRE.
