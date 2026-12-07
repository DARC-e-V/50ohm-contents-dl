Comme déjà montré dans la section [sec:gleichrichter_1], une seule diode ne laisse passer que la demi-onde positive. Pour obtenir une tension continue utilisable, il faut au moins un condensateur supplémentaire qui lisse la tension de sortie pulsée (voir le circuit [ref:a_einweggleichrichtung_c]).

<margin>
[picture:795:a_einweggleichrichtung_c:Redressement mono-alternance avec condensateur]
</margin>

---

Pendant la demi-onde positive, la diode $D$ conduit et laisse passer le courant. Pendant ce temps, le condensateur $C_L$ se charge jusqu'à la valeur de crête de la tension alternative. Au moment de la demi-onde négative, la diode $D$ bloque le courant et le condensateur $C_L$ se décharge à travers la résistance de charge $R_L$.

Ainsi, une tension continue légèrement pulsée $U_L$ s'établit aux bornes de la résistance de charge $R_L$ (cf. fig.[ref:a_Restwelligkeit]). Plus la capacité du condensateur est grande, plus la tension continue aux bornes de la résistance de charge est lissée.

<margin>
[picture:75:a_Restwelligkeit:Ondulation de la tension continue de sortie $U_L$]
</margin>

Pour le dimensionnement de la diode et du condensateur, nous devons cependant savoir que les tensions du transformateur sont indiquées en valeurs efficaces $U_{\mathrm{eff}}$. Nous devons donc d'abord déterminer la tension de crête $\hat{U}$.

$\hat{U} = \sqrt{2} \cdot U_{\mathrm{eff}}$

Si, par exemple, la tension $U_a = \qty{15}{\volt}$ est indiquée sur un transformateur, nous calculons :

$\hat{U} = \sqrt{2} \cdot U_{\mathrm{eff}} = \sqrt{2} \cdot \qty{15}{\volt} = \qty{21,21}{\volt}$

Ainsi, sans charge, une tension de crête à vide d'environ $\qty{21}{\volt}$ s'établira.

[question:AD302]

Pour la question suivante, nous devons appliquer le rapport de transformation du transformateur pour déterminer notre tension de sortie. Nous substituons donc pour la tension d'entrée efficace $U_{\mathrm{eff}}$ un vingtième de la tension d'entrée du transformateur de $\qty{230}{\volt}$. À partir de la tension de crête, nous pouvons ensuite ajouter la moitié de la tension à nouveau pour tenir compte de la marge de sécurité.

[question:AD303]

Pour résoudre l'exercice suivant, nous devons reconnaître que la valeur de crête de la demi-onde négative et la tension du condensateur s'additionnent et sollicitent la diode en polarisation inverse. C'est la tension la plus élevée qui peut apparaître aux bornes de la diode en polarisation inverse.

Nous calculons : $U_{\mathrm{sperr}} = 2 \cdot \hat{u}$
Il faut ensuite tenir compte du rapport de transformation $5 : 1$ du transformateur secteur et de la marge de sécurité de $\qty{20}{\percent}$.

[question:AD304]

<indepth>
%TODO Simulation einbauen: https://tinyurl.com/22m65xlw
%ARK:tinyurl-Link aufgelöst, um direkt - ohne Werbung und Delay - auf die falstad-Simulation zu kommen. 
%ARK:Der Parameter running=true bewirkt einen sofortigen Start der Simulation.
%ARK:Der Parameter ctz bezeichnet die simulierte Schaltung. 

Avec la [simulation suivante d'un redressement mono-alternance](https://www.falstad.com/circuit/circuitjs.html?ctz=CQAgjCAMB0l3BWcMBMcUHYMGZIA4UA2ATmIxAUgoqoQFMBaMMAKADcQU89OFDPuIACzYUUcDRCikVWdAQsAKgJ4o+wvFRFitUaGIYwhxSpCGRCfQnjD5s4aBjAjLkYmpTZsJYo3IxSYhYAEw0qNX5CFCFefjFgugAzAEMAVwAbABcWAGMQKJiI-OjhUXEYeHso6CFjUS4iShRibz04VgB3MNKxAp6oFgAnEBw49VH+qls4Fi6+oomiyFnimO0R1vXlgAcQTXD1ff77WRWJ9aOts9aio6WWXaFNWO71k4HdsAwx-i-+N-KKz+Ly4qnUyy6wPWoMmD26YHcq3AiPeEKRCN6JXuXSeU0RuJeywA9uBejEtNgEDFCOY9BApiwScx8uTSlTwIQ5BBuYzwEgaeIROywJy6ZxwLyeAKKeznjAIPZWEA&running=true), on peut suivre de manière illustrative le comportement du redresseur mono-alternance du circuit [ref:a_einweggleichrichtung_c]. L'ondulation résiduelle, comme montrée dans la figure [ref:a_Restwelligkeit], peut également être observée. 
</indepth>
