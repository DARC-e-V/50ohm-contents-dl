---
## Dummy-Load en HF

<left>
[picture:47:a_dummy_load:Dummy-Load constitué de plusieurs chaînes de résistances]
</left>
<right>
* Se compose souvent de plusieurs résistances partielles pour un meilleur refroidissement et une plus grande capacité de charge
* Les résistances peuvent être connectées en parallèle, en série ou en combinaison
</right>
---

* Des valeurs de résistance identiques assurent une répartition uniforme de la puissance dissipée
* Le calcul s'effectue selon la loi d'Ohm et les règles des montages en série et en parallèle

---
[question:AI601]

--- style="font-size: smaller;"
#### Démarche de résolution
<left>
* donné : $R = \qty{150}{\ohm}$
* donné : $N_\mathrm{S} = 4$ (en série par branche)
* donné : $P_R = \qty{1}{\watt}$
</left>
<right>
* donné : $R_\mathrm{ges} = \qty{50}{\ohm}$
* recherché : nombre $n$ de résistances, $P$
</right>

<fragment>
Nombre de branches parallèles à partir de $R_\mathrm{ges} = \frac{N_\mathrm{S}}{N_\mathrm{P}} \cdot R$ :
$N_\mathrm{P} = \frac{N_\mathrm{S} \cdot R}{R_\mathrm{ges}} = \frac{4 \cdot \qty{150}{\ohm}}{\qty{50}{\ohm}} = 12$
$n = N_\mathrm{S} \cdot N_\mathrm{P} = 4 \cdot 12 = 48$
</fragment>
<fragment>
$P = n \cdot P_R = 48 \cdot \qty{1}{\watt} = \qty{48}{\watt}$
</fragment>

---
### Dummy-Load avec sortie de mesure

* Peut être utilisé pour mesurer indirectement la puissance de sortie d'un émetteur
* Un redresseur de valeur de crête convertit la tension HF en tension continue

---
[question:AI602]

---
### Mesure de la puissance de sortie HF via un diviseur de tension

* Un Dummy-Load avec prise intermédiaire permet une détermination approximative de la puissance
* La tension partielle HF est calculée via le rapport du diviseur de tension
* La mesure est possible avec une sonde HF et un multimètre

---
[question:AI603]

