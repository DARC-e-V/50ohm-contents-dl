%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, Bewertungsverfahren nach BEMFV entfernt

## Champ proche et sa subdivision

* Le champ proche se subdivise en champ proche réactif et champ proche rayonnant
* Dans la plupart des cas, le champ proche rayonnant peut être traité comme le champ lointain

---
### Champ proche réactif

* Dans le champ proche réactif, il n’y a pas de relation de phase constante entre l’intensité du champ électrique et l’intensité du champ magnétique

---
[question:AK101]

---
## Champ lointain et relation de phase constante

* Une relation de phase constante entre l’intensité du champ électrique et l’intensité du champ magnétique ne s’établit que dans le champ lointain
* Le véritable champ lointain ne commence qu’à partir de $4\cdot\lambda$
* Si la formule d’approximation du champ lointain est utilisée dans le champ proche rayonnant, on obtient une intensité de champ plus élevée et conservatrice
* Ceci ne s’applique pas aux antennes magnétiques et très courtes

---
### Transition du champ proche réactif au champ proche rayonnant

* La transition dépend de la longueur d’onde
* Condition remplie : $d > \frac{\lambda}{2\pi}$
* Exemple : Pour $\lambda = \qty{20}{\meter}$, la transition se situe à environ $d \approx \qty{3,18}{\meter}$

---
### Distances de protection des personnes dans le champ lointain

* Dans le champ lointain, une formule d’approximation peut être utilisée pour calculer les distances de protection des personnes
* Formule : $d = \dfrac{\sqrt{\qty{30}{\ohm}\cdot P_{\textrm{EIRP}}}}{E}$
* Valable pour la plupart des formes d’antennes, si la condition $d > \frac{\lambda}{2\pi}$ est remplie
* Pour les petites antennes ou les distances de sécurité dans le champ proche, la formule n’est pas applicable

---
[question:AK103]

## Définition du champ lointain

* Dans le champ lointain, les vecteurs de l’intensité du champ électrique (E), de l’intensité du champ magnétique (H) et de la direction de propagation sont perpendiculaires entre eux
* Il n’y a pas de différence de phase entre E et H
* L’impédance d’onde correspond à celle de l’espace libre

---
### Limite entre champ proche et champ lointain

* La limite dépend principalement de la longueur d’onde
* Pour les antennes filaires (par ex. dipôles), le champ lointain se forme typiquement à partir d’une distance d’environ $4\cdot\lambda$
* Condition de transition dans le champ proche : $d > \frac{\lambda}{2\pi}$ ; pour $\lambda = \qty{20}{\meter}$ environ $d \approx \qty{3,18}{\meter}$

---
### Application de la formule d’approximation du champ lointain

* La formule d’approximation $d = \dfrac{\sqrt{\qty{30}{\ohm} \cdot P_{\textrm{EIRP}}}}{E}$ est valable pour la plupart des formes d’antennes
* Elle est appliquée lorsque la distance de sécurité calculée se situe dans le champ proche rayonnant ou dans le champ lointain
* La formule évite des mesures ou simulations complexes pour déterminer les distances de protection des personnes

%---
%### Bewertungsverfahren nach BEMFV
%
%<left>
%[photo:80:n_Bewertungsverfahren:In diesem Dokument sind die Bewertungsverfahren beschrieben.]
%</left>
%<right>
%In den [Erläuterungen der Bewertungsverfahren nach BEMFV](https://50ohm.de/bemfv) hat die BNetzA die Begriffe und Verfahren für die Ermittlung der Sicherheitsabstände beschrieben.  
%</right>
