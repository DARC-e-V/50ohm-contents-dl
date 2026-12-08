## Aperçu
* Non pertinent pour l'examen
* Approfondissement de la section Satellites
* Orbites, visibilité, effet Doppler, budget de liaison, antennes, charges utiles, suivi

<note>
* Les bases (transpondeur, liaison montante/descendante, azimut/élévation) sont connues de la section Satellites
</note>

---

## Lois de Kepler
<left>
* *1ère loi des ellipses :* L'orbite est une ellipse, la terre se trouve à l'un des foyers
* *2ème loi des aires :* Plus rapide au périgée, plus lent à l'apogée
* *3ème loi des périodes :* $T^2/a^3$ est constant
</left>
<right>
[picture:10100:a_kepler_ellipse:Ellipse de Kepler avec satellite en orbite]
</right>

<note>
* L'orbite circulaire est un cas particulier de l'ellipse (les deux foyers coïncident)
* Périgée : point le plus proche de la terre, apogée : point le plus éloigné de la terre
* $T$ : période orbitale, $a$ : demi-grand axe
* Loi des aires : la vitesse relative par rapport à la station radio change pendant un survol
</note>

---

## Période orbitale
* Dépend du demi-grand axe de l'orbite
* Orbite circulaire : hauteur de l'orbite plus rayon terrestre
* Orbites basses (LEO) : révolution rapide
* Orbites hautes : révolution lente, zone couverte plus grande

<note>
* Diagramme « Périodes orbitales en fonction de la hauteur de l'orbite » dans l'approfondissement sur le site web
</note>

---

## Visibilité d'un satellite
* Le satellite doit être au-dessus de l'horizon local
* *AOS* (Acquisition of Signal) : début du survol
* *LOS* (Loss of Signal) : fin du survol
* L'azimut et l'élévation changent continuellement
* *Footprint :* zone de réception du satellite

<note>
* Plus le satellite est haut, plus le footprint est grand
</note>

---

## Effet Doppler
* Le satellite se déplace par rapport à la station radio
* Le satellite se rapproche : la fréquence de réception augmente
* Le satellite s'éloigne : la fréquence de réception diminue

$\Delta f \approx f_0 \cdot \dfrac{v_r}{c}$

<fragment>
* La fréquence doit être suivie pendant le survol
</fragment>

<note>
* $f_0$ : fréquence d’émission, $v_r$ : vitesse relative radiale, $c$ : vitesse de la lumière
* C'est la vitesse radiale qui compte, pas la vitesse orbitale totale
* Particulièrement pour les satellites LEO, les fréquences plus élevées et les modes de fonctionnement à bande étroite
* Les stations satellites modernes compensent automatiquement l'effet Doppler
</note>

---

[include:doppler_visualisierung]

<note>
* Régler la vitesse relative avec le curseur
* La source se déplace vers le récepteur : plus de fronts d'onde par unité de temps, fréquence plus élevée
* Les réglages dans la vue Présentateur ne sont pas répercutés
</note>

---

## Affaiblissement en espace libre
* Augmente avec la distance et la fréquence
* Formule de Friis pour l'espace libre :

$L_{FS}=20\log_{10}\left(\dfrac{4\pi d}{\lambda}\right)$

* *Budget de liaison :* considérer ensemble tous les gains et pertes de la liaison

<note>
* $d$ : distance entre l'émetteur et le récepteur, $\lambda$ : longueur d’onde
* Budget de liaison : puissance d'émission, gains d'antenne, pertes de câble, affaiblissement en espace libre et sensibilité du récepteur
* dB et dBm sont traités dans la section Décibel
</note>

---

## Budget de liaison : côté émission

| l: Grandeur | r: Valeur |
| Puissance d'émission $\qty{1}{\watt}$ | $\qty{30}{\dBm}$ |
| Câble et connecteurs TX | $\qty{-1}{\dB}$ |
| Gain de l'antenne d'émission | $\qty{+3}{\dBi}$ |
| PIRE | $\qty{+32}{\dBm}$ |
| Affaiblissement en espace libre ($\qty{2000}{\kilo\meter}$) | $\qty{-141,7}{\dB}$ |

<note>
* Exemple : liaison descendante d'un CubeSat LEO dans la bande 2 m, fréquence $\qty{145,9}{\mega\hertz}$
* Très simplifié : en pratique s'ajoutent le type de modulation, le débit binaire, le bruit du récepteur et le bruit de fond
</note>

---

## Budget de liaison : côté réception

| l: Grandeur | r: Valeur |
| Gain de l'antenne de réception | $\qty{+8}{\dBi}$ |
| Préamplificateur et câble RX | $\qty{+13}{\dB}$ |
| Puissance à l'entrée du récepteur | $\qty{-88,7}{\dBm}$ |
| Sensibilité du récepteur | $\qty{-104}{\dBm}$ |
| *Marge de liaison* | $\qty{+15,3}{\dB}$ |

<note>
* $\qty{32}{\dBm} - \qty{141,7}{\dB} + \qty{8}{\dB} + \qty{15}{\dB} - \qty{2}{\dB} = \qty{-88,7}{\dBm}$
* Préamplificateur $\qty{+15}{\dB}$, câble et connecteurs RX $\qty{-2}{\dB}$
* Marge de liaison : réserve entre la puissance reçue et la sensibilité du récepteur
</note>

---

## Antennes et polarisation
* La direction vers le satellite change continuellement
* Antennes avec un gain et une directivité appropriés
* Antennes fortement directives à suivre
* La polarisation peut tourner pendant le survol
* Polarisation linéaire ou circulaire

<note>
* La polarisation tourne en raison du mouvement et de l'orientation du satellite
* Selon l'application, polarisation linéaire ou circulaire
</note>

---

## Charges utiles radio
* *Transpondeur linéaire :* convertit toute une bande de fréquences
  * Plusieurs signaux simultanément, p. ex. BLU et CW
* *Transpondeur FM :* une seule conversation FM
* *Digipeater :* reçoit des données numériques et les retransmet
* *Balise :* émet régulièrement des signaux définis

<note>
* Le digipeater traite des paquets de données, le transpondeur linéaire convertit seulement le spectre
* La balise montre : le satellite est-il au-dessus de l'horizon ? Décalage Doppler ? État de la charge utile ?
</note>

---

## Suivi de satellites
* Éléments orbitaux, p. ex. *TLE* (Two-Line Elements)
* Les programmes de suivi calculent à partir de ceux-ci :
  * Azimut et élévation
  * AOS et LOS
  * Effet Doppler attendu
* Planifier les survols, suivre automatiquement l'appareil radio et les antennes

<note>
* En Suisse, [AMSAT-HB](https://amsat-hb.org/) s'occupe du radioamateurisme par satellite
</note>
