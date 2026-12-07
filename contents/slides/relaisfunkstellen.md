%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, alte Fragen gelöscht, neue Fragen eingefügt 

<left>
[picture:648:n_relaisfunkstellen_aufbau:Schéma d'une station relais avec des utilisateurs]
</left>
<right>
* Permet une portée plus grande qu'avec une liaison directe
* Souvent situées à des endroits exposés, par exemple des sommets de montagnes, des gratte-ciel, des tours (d'église)
* Ou dans des satellites
</right>

<note>
* On ne peut pas émettre à travers la montagne
* Grâce au relais, les deux radioamateurs peuvent établir une liaison
* Plus d'informations sur les satellites plus tard
</note>

---

## Définition du relais
une station de radioamateur télécommandée (également dans des satellites) qui, déclenchée à distance, émet des émissions de radioamateur reçues, des parties de celles-ci ou d'autres signaux injectés ou stockés, et sert ainsi à augmenter la portée des stations de radioamateur

---
<left>
* Aussi appelé brièvement : relais ou répéteur
* Émettent régulièrement leur indicatif d’appel
</left>
<fragment>
<right>
* Les relais ne sont pas exploités avec des indicatifs d’appel personnels.
* Les relais ne sont généralement pas occupés en permanence.
* Les relais ne doivent pas nécessairement être exploités à des endroits géographiquement exposés.
* Les endroits géographiquement exposés augmentent considérablement la portée
</right>
</fragment>

---
[question:VN007]
---

## Fonctionnement
<left>
* Reçoit sur la fréquence d'entrée le signal d'une station de radioamateur
* Le réémet simultanément sur la fréquence de sortie
* Pour que l'émetteur ne perturbe pas, les fréquences sont différentes
</left>
<right>
<fragment>
L'écart est appelé *décalage de fréquence* ou simplement *décalage*

| r: Bande | r: Décalage |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Décalage de fréquence]
</fragment>
</right>

---
Exemple d'un relais $\qty{70}{\centi\meter}$ :
* Fréquence d'entrée : $\qty{431,275}{\mega\hertz}$
* Décalage : $\qty{+7,600}{\mega\hertz}$
* Fréquence de sortie : $\qty{438,875}{\mega\hertz}$

---
[question:BE401]
---
[question:BE402]
---
[question:BE403]

---

## Fonctionnement crossband
* Émet et reçoit simultanément sur deux bandes différentes, par exemple $\qty{10}{\meter}$ et $\qty{70}{\centi\meter}$
* Conversion du mode d'émission également possible, par exemple SSB en FM

---

## Digipeater
* Transmet des données au lieu de la parole
* Reçoit et émet des paquets de données
* L'émission peut n'être que partielle ou différée
* Les paquets de données peuvent être répétés
* Des champs de données individuels peuvent être modifiés

<note>
* Pour le Packet Radio, populaire dans les années 90 avant Internet
* Sera abordé un peu plus en détail plus tard
</note>

---
[question:NF118]
---

## Réglages particuliers
* Des réglages supplémentaires (par exemple sous-ton avec CTCSS) peuvent être nécessaires pour la liaison avec le relais
* Ces informations sont disponibles dans les répertoires de relais, sur des sites web ou auprès du responsable du relais
* Outre les répéteurs FM, il en existe pour la parole numérique comme DMR ou D-Star

<note>
Un exemple de réglage supplémentaire est un sous-ton avec CTCSS
</note>

---
[question:NE309]
---
[question:NE308]
---

## Largeur de canal
* L'espace requis dans le spectre des fréquences
* Wide-FM : $\qty{25}{\kilo\hertz}$
* Narrow-FM : $\qty{12,5}{\kilo\hertz}$
* Les répéteurs préfèrent le Narrow-FM, sinon les signaux sont déformés et les fréquences voisines perturbées

---
[question:BE407]
---

## Fonctionnement sans perturbation
* En principe, tous les radioamateurs peuvent utiliser les relais avec leur indicatif d’appel attribué
%* L'exploitant peut exclure des radioamateurs pour garantir un fonctionnement sans perturbation
%* L'OFCOM doit en être informé

---
[question:BE417]
---

## Trafic sur les répéteurs
* Brèves transmissions
* pas d'appels CQ, seulement donner son propre indicatif d’appel
* lors de l'appui sur la touche d'émission pour tester, toujours donner son propre indicatif d’appel
* Les stations mobiles et portables ne sont souvent que temporairement à portée de réception
* Pause entre les transmissions pour permettre à d'autres stations de s'annoncer

---
[question:BE406]
---
[question:BE404]
---

## Doublage
* Lors d'une entrée vocale simultanée, l'émission est perturbée jusqu'à devenir illisible
* Éviter le « doublage » par une passation correcte
* Ne commencer à émettre que lorsque la station précédente a terminé

---
[question:NE310]
---
[question:BE405]

%## Puissance d'émission
%* Selon l'annexe 1 de l'AFuV
%* Pour une station automatique au-dessus de $\qty{30}{\mega\hertz}$ avec $\qty{50}{\watt}$ PIRE

---
[question:BE408]
---

## Rapport
* L'intensité du signal (S) reçue est celle du relais
* On y renonce
* Seule la lisibilité (R) est évaluée dans le rapport
* Il n'est pas habituel de confirmer les QSO via des relais par une QSL
