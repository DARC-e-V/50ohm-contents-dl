## Émissions indésirables par produits d'intermodulation

<left>
[picture:243:a_unerwuenschte_aussendungen_bandpassfilter:Réponse en fréquence d'un filtre passe-bande]
</left>
<right>
* Se forment dans la préparation de fréquence des émetteurs  
* Les produits d'intermodulation se forment dans les mélangeurs  
* Les filtres passe-bande suppriment les signaux indésirables  
</right>

---

[question:AJ208]

---

[question:AJ211]

---

[question:AJ209]

--- style="font-size: smaller;"

### Harmoniques et harmoniques supérieures

<left>
[picture:868:a_harmonische: Harmoniques supérieures (OW), Harmoniques (Harm.) et émissions secondaires (NA)]
</left>
<right>
* Multiples de la fréquence fondamentale d'un signal  
* Différence dans la définition et la numérotation  
* 1ère harmonique = fréquence fondamentale  
* 2ème harmonique = 1ère harmonique supérieure  
* 3ème harmonique = 2ème harmonique supérieure  
</right>
  
---

[question:AJ204]

---
#### Méthode de résolution
* donné : $f = \qty{29,5}{\mega\hertz}$
* donné : $n = 3$
* donné : Plage radio : $\qtyrange{87,5}{108,0}{\mega\hertz}$

<fragment>
$f \cdot n = \qty{29,5}{\mega\hertz} \cdot 3 = \qty{88,5}{\mega\hertz}$
</fragment>

---

[question:AJ203]

---
#### Méthode de résolution
* donné : $f = \qty{7,20}{\mega\hertz}$
* donné : $n = 4$
* recherché : 3ème harmonique supérieure

<fragment>
$f \cdot n = \qty{7,20}{\mega\hertz} \cdot 4 = \qty{28,80}{\mega\hertz}$
</fragment>

---

### Formation des harmoniques supérieures

<left>
[picture:106:a_unerwuenschte_aussendungen_uebersteuerung:Signal surmodulé]
</left>
<right>
* Cause : Surmodulation des étages amplificateurs  
* La limitation des crêtes d'amplitude entraîne des distorsions  
* Les harmoniques supérieures apparaissent lorsque la forme sinusoïdale n'est pas idéale  
</right>

<note>
Les harmoniques supérieures et les harmoniques se forment toujours lorsque des écarts par rapport à la courbe sinusoïdale idéale apparaissent.
</note>

---

[question:AJ207]

---

## Circuits bouchons pour la suppression

* Suppression d'harmoniques supérieures ou d'harmoniques individuelles  
* Circuit bouchon : Atténue au maximum exactement une fréquence  
* Les autres fréquences passent presque sans entrave  

---

[question:AJ210]

---

## Émissions secondaires

* Apparaît à proximité immédiate du signal d'émission  
* Difficile à supprimer par des filtres  
* Formation due à une amplification excessive du microphone  
* Élargit involontairement le signal d'émission (émission secondaire, produits secondaires, « splatter »)  

---

[question:AJ219]

---

## Perturbations par une tension d'alimentation instable

* Les mauvaises alimentations génèrent une tension de ronflement  
* Peut conduire à des émissions AM  
* Les infiltrations BF influencent l'émetteur  
* Particulièrement problématique avec les émetteurs plus anciens  

---

[question:AJ222]

---

[question:AJ223]

---

## Limites pour les harmoniques supérieures et les émissions secondaires

* Les radioamateurs doivent respecter des limites
* L'OFCOM renvoie à la RIR1101, basée sur la norme ETSI EN 301 783
* Deux plages de fréquences avec des exigences différentes

---

### En dessous de $\qty{30}{\mega\hertz}$

* Atténuation d'au moins $\qty{50}{\dB}$ par rapport à la PEP
* Dès que l'émission indésirable dépasse $\qty{50}{\micro\watt}$

---
[question:AJ224]
---

### $\qtyrange{30}{1000}{\mega\hertz}$

* Atténuation d'au moins $\qty{70}{\dB}$ par rapport à la PEP
* Dès que l'émission indésirable dépasse $\qty{50}{\micro\watt}$

---
[question:AJ225]
