<left>
[photo:212:a_oszilloskop:Digitales Oszilloskop]
</left>
<right>
* Zeigt den zeitlichen Verlauf von Spannungen dar
* Misst die Signalform
</right>
---
[question:AI301]
---
[question:AI304]
---
### Pulsbreite

<left>
[picture:1005:a_impulsbreite:Bestimmung der Impulsbreite eines nicht-idealen Rechtecksignals]
</left>
<right>
Definition: Die Pulsbreite liegt bei 50% des Spitzenwerts
</right>
---
[question:AI303]
---
### Trigger

<left>
[photo:219:a_oszilloskop_x-ablenkung:Ohne Eingangsspannung wandert auf dem Bildschirm eines analogen Oszillokops nur ein Punkt von links nach rechts, hier mit einer Geschwindigkeit von einem Skalenteil pro Sekunde.]
</left>
<right>
* Trigger wertet das anliegende Signal aus
* Z.B. die Spannung 0 von negativ nach positiv durchlaufen
* Dadurch kann bei einer Welle ein stehendes Bild gezeigt werden
</right>
---
[question:AI302]
---
### Tastköpfe

<left>
[photo:223:a_oszilloskop_tastkoepfe:Tastköpfe mit verschiedenen Prüfspitzen. Die Krokodilklemmen wurden für diese Aufnahme abgenommen.]
</left>
<right>
* Zur Messung der Spannung
* Spitze als Haken oder Nadel gebaut
* Bezugsmasse meistens über eine separate Krokodilklemme
* 10:1-Tastköpfe teilen die Spannung auf ein Zehntel
</right>
---
### Messung mit einem Oszilloskop

[photo:224:a_oszilloskop_messung:Messung mit einem Tastkopf. Zwischen den Dioden D1 und D2 ist die Prüfspitze zu sehen und weiter links die Krokodilklemme für die Masseverbindung.]
---
[question:AI305]
---
### Lösungsweg
* gegeben: $R=50\Omega$
* gegeben: (aus Darstellung) $\hat{U} = 100V$
* gesucht: $P_{\textrm{PEP}}$

<fragment>
$\begin{split} P_{\textrm{PEP}} &= \frac{U_{\textrm{eff}}^2}{R} = \frac{\left(\frac{\qty{100}{\volt}}{\sqrt{2}}\right)^2}{\qty{50}{\ohm}}\\ &=\frac{\frac{(\qty{100}{\volt})^2}{2}}{\qty{50}{\ohm}} = \frac{\qty{5000}{\volt}^2}{\qty{50}{\ohm}} = \qty{100}{\watt} \end{split}$
</fragment>
---
[question:AI306]
---
### Lösungsweg
* gegeben: $R=\qty{50}{\ohm}$
* gegeben: (aus Darstellung mit 10:1-Tastkopf) $\hat{U} = \qty{6}{\volt}\cdot 10$
* gesucht: $P_{\textrm{PEP}}$

<fragment>
$\begin{split} P_{\textrm{PEP}} &= \frac{U_{\textrm{eff}}^2}{R} = \frac{\left(\frac{\qty{6}{\volt}\cdot 10}{\sqrt{2}}\right)^2}{\qty{50}{\ohm}}\\ &=\frac{\frac{(\qty{60}{\volt})^2}{2}}{\qty{50}{\ohm}} = \qty{36}{\watt} \end{split}$
</fragment>

---
## Impuls

<left>
* Ein Signal springt von einem Wert auf einen höheren und zu einem späteren Zeitpunkt zurück
* Dauer des Impulses wird von Mitte der ansteigenden Flanke bis zur Mitte der abfallenden Flanke gemessen
</left>
<right>
[picture:57:e_impuls:Impuls in einem Oszilloskop] 
</right>
---
[question:AI307]