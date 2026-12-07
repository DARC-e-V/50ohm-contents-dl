%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen

* *Classe A de l'amplificateur* : Peut amplifier le signal entier
* *Classe B de l'amplificateur* : La moitié du signal est bien amplifiée
* *Classe A/B de l'amplificateur* : Combinaison de A et B avec amplification d'un peu plus que la moitié du signal
* *Classe C de l'amplificateur* : Moins que la moitié du signal est bien amplifiée

<fragment>
Les classes d'amplificateurs sont déterminées par le choix du point de fonctionnement
</fragment>

<note>
Les désignations par lettres remontent à une classification systématique précoce des amplificateurs à tubes et à transistors
</note>
---
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caractéristique d'un transistor avec points de fonctionnement]
</left>
<right>
* La caractéristique d'un transistor montre la relation entre le signal d'entrée et le signal de sortie
* Tension base-émetteur ou tension grille-source et courant de collecteur ou de drain
* Dans les zones linéaires, la variation est proportionnelle
* D'autres zones sont non linéaires
</right>
---
### Point de fonctionnement

* Fonctionnement optimal avec un choix optimal du point de fonctionnement sur la caractéristique
* Le point de fonctionnement est fixé par la polarisation sur la base ou la grille
* Le gain agit alors autour du point de fonctionnement souhaité

---
### Courant de repos

* Le courant de repos résulte du choix du point de fonctionnement
* Il circule même sans signal d'entrée
* Il influence l'efficacité d'un amplificateur
* Augmente la puissance thermique dissipée
* Diminue le rendement

--- style="font-size: smaller;"
### AP1
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caractéristique d'un transistor avec points de fonctionnement]  
</left>
<right>
* Fonctionnement en classe C de l'amplificateur
* sans polarisation
* courant de repos nul
* rendement environ $\qtyrange{80}{87}{\percent}$
* forte proportion d'harmoniques
</right>
--- style="font-size: smaller;"
### AP2
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caractéristique d'un transistor avec points de fonctionnement]  
</left>
<right>
* Fonctionnement en classe B de l'amplificateur
* Faible polarisation jusqu'au déclenchement du courant de collecteur
* Courant de repos presque nul (faible)
* Rendement jusqu'à $\qty{80}{\percent}$
* faible proportion d'harmoniques
</right>
--- style="font-size: smaller;"
### AP3
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caractéristique d'un transistor avec points de fonctionnement]  
</left>
<right>
* Fonctionnement en classe A/B de l'amplificateur
* Polarisation plus élevée qu'en classe B, mais inférieure à celle de la classe A
* Courant de repos supérieur à celui de la classe B, mais nettement inférieur à celui de la classe A
* Rendement entre $\qty{50}{\percent}$ et $\qty{80}{\percent}$
* faible proportion d'harmoniques
</right>
--- style="font-size: smaller;"
### AP4
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caractéristique d'un transistor avec points de fonctionnement]  
</left>
<right>
* Fonctionnement en classe A de l'amplificateur
* Hauteur de la polarisation choisie de sorte que le courant de repos atteigne environ $\qty{50}{\percent}$ de la valeur maximale admissible
* Rendement environ $\qty{40}{\percent}$
* proportion d'harmoniques très faible
</right>
---
[question:AD416]
---
[question:AD419]
---
[question:AD420]
---
[question:AD421]
---
### Puissance de sortie

* Lorsque le point de fonctionnement est connu, le rendement est connu
* Calculer la puissance en courant continu
* La puissance de sortie est le produit de la puissance en courant continu et du rendement

---
[question:AD424]
---
#### Démarche de résolution
* donné : $U=\qty{50}{\volt}$
* donné : $I = \qty{2}{\ampere}$
* donné : $\eta_\text{A} \approx \qty{40}{\percent}$
* recherché : $P_\text{ab}$

<fragment>
$P_\text{zu} = U \cdot I = \qty{50}{\volt} \cdot \qty{2}{\ampere} = \qty{100}{\watt}$
</fragment>
<fragment>
$\eta_\text{A} = \frac{P_\text{ab}}{P_\text{zu}} \Rightarrow P_\text{ab} = \eta_\text{A} \cdot P_\text{zu} = 0,4 \cdot \qty{100}{\watt} = \qty{40}{\watt}$
</fragment>
---
[question:AD425]
---
#### Démarche de résolution
* donné : $U=\qty{50}{\volt}$
* donné : $I = \qty{2}{\ampere}$
* donné : $\eta_\text{C} \approx \qty{85}{\percent}$
* recherché : $P_\text{ab}$

<fragment>
$P_\text{zu} = U \cdot I = \qty{50}{\volt} \cdot \qty{2}{\ampere} = \qty{100}{\watt}$
</fragment>
<fragment>
$\eta_\text{C} = \frac{P_\text{ab}}{P_\text{zu}} \Rightarrow P_\text{ab} = \eta_\text{C} \cdot P_\text{zu} = 0,85 \cdot \qty{100}{\watt} = \qty{85}{\watt}$
</fragment>
---
[question:AD418]
---
[question:AD417]
---
### Fonctionnement SSB

* Un gain linéaire est nécessaire
* Gain en classe A, A/B ou B
* En cas de surmodulation, des distorsions du signal se produisent $\rightarrow$ splatter sur les fréquences adjacentes

---
[question:AD422]
---
[question:AJ218]
---
[question:AD423]
---
### Classe C

* Le point de fonctionnement non linéaire génère des harmoniques
* Elles doivent ensuite être supprimées par filtrage
* Blindage par un boîtier métallique

---
[question:AF402]
---
[question:AF403]
