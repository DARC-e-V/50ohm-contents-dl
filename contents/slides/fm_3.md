### Génération

<left>
[picture:951:a_frequenzmodulation_schaltung:Modulateur pour la génération de FM]
</left>
<right>
* La capacité d'un oscillateur est modifiée par la BF
* Par exemple avec une diode à capacité variable
* La fréquence de modulation détermine la fréquence de variation de la porteuse HF
</right>
<note>
Sera à nouveau examiné plus tard dans le chapitre sur les émetteurs
</note>

---
[question:AE303]
---
[question:AE301]
---
### Sensibilité aux perturbations

* L'information à transmettre est contenue dans la variation de fréquence de la porteuse
* Les fluctuations d'amplitude n'ont aucun effet
* Un amplificateur limiteur est souvent utilisé en interne
* Insensible aux perturbations impulsionnelles dues aux étincelles d'allumage, moteurs électriques, etc. $\rightarrow$ bien adapté pour le fonctionnement mobile

---
[question:AE302]
---
### Excursion

* Détermine de combien la fréquence de l'oscillateur varie en fonction de l'amplitude du signal modulant
* Amplitude plus grande dans le signal BF $\leftrightarrow$ plus grande déviation de la porteuse
* Excursion plus grande $\rightarrow$ volume plus élevé dans le signal démodulé

---
[question:AE305]
--- style="font-size: smaller;"
### Bande passante

<left>
[picture:910:a_bandbreite_fm:Bande passante en FM]
$B \approx 2 \cdot \left(\Delta f_{\textrm{T}} + f_{\textrm{mod max}}\right)$
</left>
<right>
* Bande passante occupée : excursion et fréquence de modulation maximale
* Pour une petite excursion et une basse fréquence de modulation $\rightarrow$ *formule de Carson*
* Fréquence de modulation plus élevée ou excursion plus grande $\rightarrow$ bande passante plus large
* Des interférences sur les canaux adjacents sont possibles
</right>

<note>
Environ $\qty{99}{\percent}$ de la puissance d'émission se trouve dans la bande passante
</note>
---
[question:AE306]
---
[question:AE307]
---
[question:AE304]
---
[question:AE309]
---
#### Méthode de résolution
* donné : $f_{\textrm{mod max}} = \qty{2}{\kilo\hertz}$
* donné : $\Delta f_{\textrm{T}} = \qty{1,8}{\kilo\hertz}$
* cherché : $B$

<fragment>
$\begin{split} B &\approx 2 \cdot (\Delta f_{\textrm{T}} + f_{\textrm{mod max}})\\ &= 2 \cdot (\qty{1,8}{\kilo\hertz} + \qty{2}{\kilo\hertz}) = \qty{7,6}{\kilo\hertz} \end{split}$
</fragment>
---
[question:AE308]
---
#### Méthode de résolution
* donné : $f_{\textrm{mod max}} = \qty{2,7}{\kilo\hertz}$
* donné : $\Delta f_{\textrm{T}} = \qty{2,5}{\kilo\hertz}$
* cherché : $B$

<fragment>
$\begin{split} B &\approx 2 \cdot (\Delta f_{\textrm{T}} + f_{\textrm{mod max}})\\ &= 2 \cdot (\qty{2,5}{\kilo\hertz} + \qty{2,7}{\kilo\hertz}) = \qty{10,4}{\kilo\hertz} \end{split}$
</fragment>
---
[question:AE311]
---
#### Méthode de résolution
* donné : $B = \qty{10}{\kilo\hertz}$
* donné : $\Delta f_{\textrm{T}} = \qty{2,5}{\kilo\hertz}$
* cherché : $f_{\textrm{mod max}}$

<fragment>
$\begin{split} B &\approx 2 \cdot (\Delta f_{\textrm{T}} + f_{\textrm{mod max}})\\ \Rightarrow f_{\textrm{mod max}} &= \frac{B}{2} - \Delta f_{\textrm{T}}\\ &= \frac{\qty{10}{\kilo\hertz}}{2} - \qty{2,5}{\kilo\hertz} = \qty{2,5}{\kilo\hertz} \end{split}$
</fragment>
---
[question:AE312]
---
#### Méthode de résolution
* donné : $B = \qty{10}{\kilo\hertz}$
* donné : $f_{\textrm{mod max}} = \qty{2,7}{\kilo\hertz}$
* cherché : $\Delta f_{\textrm{T}}$

<fragment>
$\begin{split} B &\approx 2 \cdot (\Delta f_{\textrm{T}} + f_{\textrm{mod max}})\\ \Rightarrow \Delta f_{\textrm{T}} &= \frac{B}{2} - f_{\textrm{mod max}}\\ &= \frac{\qty{10}{\kilo\hertz}}{2} - \qty{2,7}{\kilo\hertz} = \qty{2,3}{\kilo\hertz} \end{split}$
</fragment>
---
[question:AE310]
---
[question:AE314]
