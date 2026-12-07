Un oscilloscope est un voltmètre qui peut visualiser l'évolution temporelle des tensions. Tout comme les autres voltmètres, les oscilloscopes possèdent une résistance interne élevée. Il est généralement possible de mesurer deux tensions ou plus simultanément. L'appareil de la figure [ref:e_oszilloskop_digital] est par exemple réglé de manière à ce que deux signaux partagent l'écran.

<margin>
[photo:212:e_oszilloskop_digital: Oscilloscope avec de nombreuses fonctions supplémentaires]
</margin>

Examinons maintenant plus en détail l'affichage de l'oscilloscope de la figure [ref:e_oszilloskop_bildschirmfoto_sinus]. Avec un oscilloscope, on peut par exemple déterminer les caractéristiques d'une tension alternative sinusoïdale ($T$, $\hat{U}$, $U_\text{SS}$ et $U_\text{eff}$). En plus de la forme du signal, une indication de temps et de tension est affichée – dans l'exemple $\qty{50,0}{\nano\second}$ et $\qty{500}{\milli\volt}$. Cela signifie qu'un carreau dans la direction horizontale correspond à 50 nanosecondes et dans la direction verticale à 500 millivolts. Ces carreaux sont souvent appelés divisions ou parties d'échelle, d'où la notation $\qty{500}{\milli\volt\per\oszidiv}$.

<margin>
[photo:214:e_oszilloskop_bildschirmfoto_sinus:une tension sinusoïdale, affichée sur un oscilloscope numérique]
</margin>

---

Nous pouvons nous le représenter comme un système de coordonnées et lire la durée d’une période ($T$) et l'amplitude ($\hat{U}$). Dans l'exemple, une période mesure 5 carreaux ou parties d'échelle. Multiplié par $\qty{50,0}{\nano\second}$ par partie d'échelle, cela donne la durée d’une période de $\qty{250,0}{\nano\second}$. L'amplitude, c'est-à-dire la plus grande déviation par rapport à la position zéro, est de $\qty{1500}{\milli\volt}$ ou $\qty{1,5}{\volt}$, car elle mesure 3 parties d'échelle de haut et chaque partie correspond à $\qty{500}{\milli\volt}$.

[question:EI301]

<tip>
Pour des mesures simples, de nombreux oscilloscopes numériques possèdent une touche AUTO. Lorsqu'on l'appuie, certains réglages sont effectués automatiquement et une image stable des signaux appliqués apparaît généralement. L'affichage peut être déplacé horizontalement. Un bouton rotatif avec cette fonction est souvent marqué X-Position. Pour lire la durée d’une période, on déplace un point marquant comme un passage par zéro sur une ligne verticale de la grille et on compte combien de parties d'échelle correspondent à une période.
</tip>

---

Dès que la durée d’une période d'une oscillation est connue, on peut en déduire sa fréquence. Dans la section [sec:amplitude_periode], nous avons déjà appris la relation qualitative : la fréquence indique le nombre d'oscillations par seconde. Si la durée d’une période est d'une seconde, la fréquence est de $\qty{1}{\hertz}$. Si on réduit de moitié la durée d’une période pour obtenir une demi-seconde, deux oscillations tiennent dans une seconde – la fréquence est alors de $\qty{2}{\hertz}$.

Nous considérons maintenant cette relation sous forme de formule :

$f=\dfrac{1}{T} \qquad \text{ou} \qquad T=\dfrac{1}{f}$

La fréquence en hertz est l'inverse de la durée d’une période en secondes.

Le signal de la figure [ref:e_oszilloskop_bildschirmfoto_sinus] a donc la fréquence

$f = \dfrac{1}{\qty{250}{\nano\second}} = \qty{4}{\mega\hertz}$

[question:EB408]
[question:EB409]
[question:EB411]
[question:EB410]
[question:EI302]

---

Parfois, les signaux sont déformés involontairement. Cela se produit par exemple lorsqu'une tension d'entrée trop élevée est injectée dans un amplificateur. On dit alors que l'amplificateur est surmodulé et son signal de sortie est distordu. Des distorsions importantes comme dans la figure [ref:e_oszilloskop_verzerrt] peuvent être détectées avec un oscilloscope. Pour l'évaluation des signaux audio en radioamateurisme, cela suffit généralement.

<margin>
[photo:215:e_oszilloskop_verzerrt:signal d'entrée sinusoïdal (en haut) et signal de sortie distordu d'un amplificateur surmodulé]
</margin>

<indepth>
On ne peut pas évaluer suffisamment bien avec un oscilloscope si un signal haute fréquence est exempt de distorsions qui affectent d'autres plages de fréquences. Pour cela, un analyseur de spectre est l'appareil de mesure approprié.
</indepth>

% EI304 NF-Verzerrungen
[question:EI304]
