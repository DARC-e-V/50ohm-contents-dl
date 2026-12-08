%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, Reihenfolge belassen

## De la diode au transistor
<left>
La fonction peut être imaginée ainsi :
* Au moyen d'un canal de commande, le débit d'un barrage est réglé
* S'il n'y a pas d'eau dans le canal de commande, le barrage est fermé
</left>
<right>
[picture:835:e_transistor_wehr_geschlossen:Canal de commande ferme complètement le barrage]
</right>

--- data-transition="none"

## De la diode au transistor
<left>
La fonction peut être imaginée ainsi :
* S'il y a un peu d'eau dans le canal de commande, le barrage s'ouvre à moitié
</left>
<right>
[picture:837:e_transistor_wehr_halb_offen:Canal de commande ouvre le barrage à moitié]
</right>

--- data-transition="none"

## De la diode au transistor
<left>
La fonction peut être imaginée ainsi :
* S'il y a plus d'eau dans le canal de commande, le barrage est complètement ouvert
</left>
<right>
[picture:836:e_transistor_wehr_geoeffnet:Canal de commande ouvre complètement le barrage]
</right>

---

[question:EC602]

---

[question:EC608]

---

### Transistor bipolaire et symbole

<left>
Mnémonique pour PNP $\rightarrow$ Pointe vers la Plaque
</left>
<right>
[picture:374:e_schaltbild_npn_transistor:Symbole de transistor NPN]
[picture:375:e_schaltbild_pnp_transistor:Symbole de transistor PNP]
</right>

---

[question:EC607]

---

[question:EC606]

---

[question:EC605]

---

[question:EC609]

---

### Interrupteur ou amplificateur ?
* La commande peut être réglée de sorte que le transistor bloque ou soit complètement saturé, on parle alors d'un transistor de commutation.
* La commande peut être réglée de sorte que le transistor soit commandé de manière continue, on parle alors d'un amplificateur.

---

[question:EC601]

---
[question:EC603]

---

## Tension de commande et sa polarité
Selon le type de transistor bipolaire, différentes polarités s'appliquent.

* Pour un transistor NPN, une tension de commande positive est nécessaire pour la saturation.
* Pour un transistor PNP, une tension de commande négative est nécessaire pour la saturation.

La tension de commande est d'environ $\qty{0,6}{\volt}$, comme pour une diode au silicium.

---

[question:EC610]

---

Comme, outre le courant de collecteur, le courant de base circule également à travers le transistor, c'est par la borne d'émetteur que circule le courant le plus important.

---

[question:EC611]

--- style="font-size: smaller;"

###  Quand un transistor NPN conduit-il ?
La tension base-émetteur est-elle suffisante et présente-t-elle un potentiel positif ?
Il faut ici faire attention aux signes et réfléchir différemment en cas de signes négatifs, exemples :

* Base $\qty{+2}{\volt}$ et Émetteur $\qty{+1,4}{\volt} \rightarrow$ La tension base-émetteur est positive et vaut $\qty{+0,6}{\volt}$
* Base $\qty{-5,6}{\volt}$ et Émetteur $\qty{-6,2}{\volt} \rightarrow$ La tension base-émetteur est positive et vaut $\qty{+0,6}{\volt}$

---

Soit on le reconnaît intuitivement, soit on le calcule (en tenant compte des signes).

$U_{ BE } = U_{ B } - U_{ E }$

---

[question:EC612]

---

[question:EC613]

--- style="font-size: smaller;"

### Quand un transistor PNP conduit-il ?
La tension base-émetteur est-elle suffisante et présente-t-elle un potentiel négatif ?
Il faut ici faire attention aux signes et réfléchir différemment en cas de signes négatifs, exemples :

* Base $\qty{+5,6}{\volt}$ et Émetteur $\qty{+6,2}{\volt} \rightarrow$ La tension base-émetteur est négative et vaut $\qty{-0,6}{\volt}$
* Base $\qty{-2}{\volt}$ et Émetteur $\qty{-1,4}{\volt} \rightarrow$ La tension base-émetteur est négative et vaut $\qty{-0,6}{\volt}$

---

Soit on le reconnaît intuitivement, soit on le calcule (en tenant compte des signes).

$U_{ BE } = U_{ B } - U_{ E }$

---

[question:EC614]

---

[question:EC615]

---

## Types de transistors
Les transistors traités jusqu'à présent sont appelés *transistors bipolaires*. Ils sont le type de transistors qui, dans les années 50, ont déclenché une révolution technique et ont remplacé le tube électronique. Contrairement aux transistors bipolaires commandés en courant, les *transistors à effet de champ (FET)* sont commandés en tension, donc aucun courant de commande n'y pénètre. Nous les étudierons plus en détail dans le cours HB9 dans la section *Transistor II*.

---

[question:EC604]
