--- style="font-size: smaller;"
* Les convertisseurs/transverters mélangent le signal utile avec une fréquence de l’oscillateur ; celle-ci est souvent générée par multiplication de fréquence
* Si la fréquence de l’oscillateur est inférieure au signal utile, il est possible de mélanger directement la fréquence plus élevée du signal utile pour obtenir la fréquence de sortie plus élevée du convertisseur/transverter
* Si la fréquence de l’oscillateur est supérieure au signal utile, un signal BLU est inversé (USB $\rightarrow$ LSB et LSB $\rightarrow$ USB)

---
[question:AF301]
---
[question:AF501]
--- style="font-size: smaller;"
#### Méthode de résolution
* donné : $f_\mathrm{OSZ,o} = \qty{440}{\mega\hertz} - \qty{30}{\mega\hertz} = \qty{410}{\mega\hertz}$
* donné : $f_\mathrm{OSZ,u} = \qty{436}{\mega\hertz} - \qty{28}{\mega\hertz} = \qty{408}{\mega\hertz}$
* donné : $n = 9$
* recherché : $f_\mathrm{Quarz,1}, f_\mathrm{Quarz,2}$

<fragment>
$f_\mathrm{Quarz,1} = \frac{f_\mathrm{OSZ,u}}{n} = \frac{\qty{408}{\mega\hertz}}{9} = \qty{45,333}{\mega\hertz}$
$f_\mathrm{Quarz,2} = \frac{f_\mathrm{OSZ,o}}{n} = \frac{\qty{410}{\mega\hertz}}{9} = \qty{45,556}{\mega\hertz}$
</fragment>
---
[question:AF502]
--- style="font-size: smaller;"
#### Méthode de résolution
* donné : $f_\mathrm{OSZ,o} = \qty{434}{\mega\hertz} - \qty{30}{\mega\hertz} = \qty{404}{\mega\hertz}$
* donné : $f_\mathrm{OSZ,u} = \qty{430}{\mega\hertz} - \qty{28}{\mega\hertz} = \qty{402}{\mega\hertz}$
* donné : $n = 9$
* recherché : $f_\mathrm{Quarz,1}, f_\mathrm{Quarz,2}$

<fragment>
$f_\mathrm{Quarz,1} = \frac{f_\mathrm{OSZ,u}}{n} = \frac{\qty{402}{\mega\hertz}}{9} = \qty{44,667}{\mega\hertz}$
$f_\mathrm{Quarz,2} = \frac{f_\mathrm{OSZ,o}}{n} = \frac{\qty{404}{\mega\hertz}}{9} = \qty{44,889}{\mega\hertz}$
</fragment>
