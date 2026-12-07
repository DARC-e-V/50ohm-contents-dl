% ARK : Helvétisation de base effectuée, questions vérifiées

* Ne prendre en compte que l'énergie qui arrive à l'antenne lors du calcul
* Soustraire les pertes $a$ dues aux câbles, connecteurs ou autres composants
* Multiplier ensuite par le facteur de gain
* Suivent diverses formules générales pour l'ERP et l'EIRP

---
### ERP

Du cours HB3, on sait que :

$P_{\mathrm{ERP}} = (P_{\mathrm{Sender}} - P_{\mathrm{Verluste}}) \cdot G_{\mathrm{Antenne}}$

<fragment>
Pour le calcul avec $\unit{\dB}$ à utiliser :

$P_{\mathrm{ERP}} = P_{\mathrm{Sender}} - a + g_d$
</fragment>

<fragment>
D'après le recueil de formules avec conversion de $\unit{\dB}$ en facteur de puissance :

$P_{\mathrm{ERP}} = P_{\mathrm{Sender}} \cdot 10^{\frac{g_d - a}{\qty{10}{\dB}}}$
</fragment>

---
### EIRP

Conversion ERP en EIRP :

$P_{\mathrm{EIRP}} = P_{\mathrm{ERP}} + \qty{2,15}{\dB}$

<fragment>
D'après le recueil de formules avec conversion de $\unit{\dB}$ en facteur de puissance :

$P_{\mathrm{EIRP}} = P_{\mathrm{Sender}} \cdot 10^{\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}$
</fragment>

<fragment>
Lorsque le gain est indiqué en $\unit{\dBi}$ :

$P_{\mathrm{EIRP}} = P_{\mathrm{Sender}} \cdot 10^{\frac{g_i - a}{\qty{10}{\dB}}}$
</fragment>

---
[question:EG501]

---
[question:EG502]

---
[question:EG503]
--- style="font-size: smaller;"
### Démarche de résolution

* donné : $P_{\mathrm{Sender}} = \qty{250}{\milli\watt}$
* donné : $g_i = \qty{26}{\dBi}$
* donné : $a = \qty{0}{\dB}$
* recherché : $P_{\mathrm{EIRP}}$

<fragment>
$\begin{split} P_{\mathrm{EIRP}} &= P_{\mathrm{Sender}} \cdot 10^{\frac{g_i - a}{\qty{10}{\dB}}}\\ &= \qty{250}{\milli\watt} \cdot 10^{\frac{\qty{26}{\dBi}}{\qty{10}{\dB}}}\\ &= \qty{250}{\milli\watt} \cdot 398\\ &\approx \qty{100}{\watt} \end{split}$
</fragment>

---
[question:EG504]

<note>
* Démarche identique à la précédente
</note>
---
[question:EG511]
--- style="font-size: smaller;"
### Démarche de résolution

* donné : $P_{\mathrm{EIRP}} = \qty{10}{\watt}$
* donné : $g_i = \qty{5,15}{\dBi}$
* donné : $a = \qty{0}{\dB}$
* recherché : $P_{\mathrm{Sender}}$

<fragment>
$\begin{split} P_{\mathrm{EIRP}} &= P_{\mathrm{Sender}} \cdot 10^{\frac{g_i - a}{\qty{10}{\dB}}}\\ \Rightarrow P_{\mathrm{Sender}} &= \dfrac{P_{\mathrm{EIRP}}}{10^{\frac{g_i - a}{\qty{10}{\dB}}}}\\ &= \dfrac{\qty{10}{\watt}}{10^{\frac{\qty{5,15}{\dBi}}{\qty{10}{\dB}}}}\\ &\approx \frac{\qty{10}{\watt}}{3,27} \approx \qty{3}{\watt} \end{split}$
</fragment>

<note>
Plusieurs chemins mènent au but. On peut aussi calculer directement avec les logarithmes.
</note>
---
[question:EG505]

<note>
Gain : $\qty{10}{\dB}$, donc aussi facteur $\num{10}$
</note>
---

<note>
* $\qty{10}{\dB}$ de perte correspond au facteur $\num{10}$, donc il arrive $\qty{10}{\watt}$ ERP à l'antenne
* Facteur ERP vers EIRP est $\num{1,64}$
</note>
---
[question:EG506]

<note>
* Le gain du dipôle de $\qty{2,15}{\dBi}$ compense exactement les pertes de câble
</note>
---

* Si le gain d'antenne est indiqué par rapport au dipôle, nous devons encore prendre en compte le gain du dipôle lorsque l'on demande l'EIRP.

---
[question:EG507]

---
[question:EG508]

---
### Démarche de résolution

* donné : $P_{\mathrm{Sender}} = \qty{5}{\watt}$
* donné : $g_d = \qty{5}{\dBd}$
* donné : $a = \qty{2}{\dB}$
* recherché : $P_{\mathrm{EIRP}}$

<fragment>
$\begin{split} P_{\mathrm{EIRP}} &= P_{\mathrm{Sender}} \cdot 10^{\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{5}{\watt} \cdot 10^{\frac{\qty{5}{\dBd} - \qty{2}{\dB} + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{5}{\watt} \cdot 3,27\\ &\approx \qty{16,4}{\watt} \end{split}$
</fragment>

---
[question:EG509]

<note>
Démarche identique à la précédente
</note>
---
[question:EG510]

<note>
Démarche identique à la précédente
</note>
