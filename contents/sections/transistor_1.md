Un vieux dicton de radioamateur dit que le meilleur amplificateur haute fréquence est l'antenne. Dans les premières années de la technique radio, c'était le seul « amplificateur », il n'y avait pas d'électronique amplificatrice. En 1907 arriva le tube électronique – un composant très réussi, mais assez volumineux et peu efficace. Dès les années vingt, la science rêvait de composants de fonction similaire, mais où tout se déroule à l'intérieur d'un solide (un semi-conducteur), et non dans le vide. Le premier composant où cela a été réalisé en pratique fut en 1947/1948 le *transistor bipolaire*, qui est également le sujet des questions d'examen.

[question:EC602]

<indepth>
Le *transistor bipolaire* est appelé en anglais BJT : Bipolar Junction Transistor, en français transistor bipolaire à jonction.
</indepth>

La fonction idéale de tous les types de transistors, et aussi du tube électronique, est celle d'une *source de courant commandée en tension* : avec une variation de tension aussi petite que possible à l'entrée, on doit provoquer une variation de courant aussi grande que possible à la sortie.

Le transistor bipolaire a trois connexions, appelées émetteur, base et collecteur. L'émetteur envoie des porteurs de charge dans la base – dans le transistor bipolaire NPN ce sont des *électrons*, dans le transistor bipolaire PNP ce sont des trous d'électrons, aussi appelés *lacunes*. La physique derrière ces termes sera discutée seulement dans la section [sec:transistor_2]. Ces porteurs de charge traversent la base et sont collectés à nouveau par le collecteur.

---

La figure [ref:e_npn_pnp_symbol] montre les symboles de circuit des transistors NPN et PNP. On reconnaît l'électrode d'émetteur à une flèche, qui pointe vers la base pour le transistor PNP et s'éloigne de la base pour le transistor NPN.

<margin>
[picture:864:e_npn_pnp_symbol:Symboles des transistors NPN et PNP]
</margin>

[question:EC605]
[question:EC606]
[question:EC607]
[question:EC608]
[question:EC609]

---

Les transistors bipolaires sont composés de deux diodes – la diode émetteur-base et la diode base-collecteur.
En fonctionnement actif, la diode émetteur-base est toujours polarisée en sens direct. Pour le transistor NPN, le potentiel de la base doit alors être plus positif que celui de l'émetteur, pour le transistor PNP il doit être plus négatif. La diode base-collecteur est polarisée en polarisation inverse. Pour cela, le potentiel du collecteur doit être choisi plus positif que celui de la base pour le transistor NPN, plus négatif pour le transistor PNP.

<tip>
La fonction de transistor ne s'établit cependant que si la zone de base entre l'émetteur et le collecteur a au maximum quelques micromètres de large. On ne peut donc pas créer un transistor en soudant deux diodes séparées l'une à l'autre.
</tip>

La tension minimale à la jonction émetteur-base dépend du semi-conducteur utilisé. Pour un transistor NPN en silicium, la base doit être environ $\qty{0,6}{\volt}$ plus positive que l'émetteur, pour un transistor PNP en silicium environ $\qty{0,6}{\volt}$ plus négative. Cette tension est appelée tension base-émetteur $U_\mathrm{BE}$.

[question:EC610]
[question:EC612]
[question:EC613]
[question:EC614]
[question:EC615]

---

<margin>
[picture:863:e_npn_i_u:Courants et tensions sur un transistor NPN]
</margin>

---

Les courants et tensions sur un transistor NPN sont représentés dans la figure [ref:e_npn_i_u]. Nous connaissons déjà la tension base-émetteur $U_\mathrm{BE}$. De même, il y a aussi la tension collecteur-base $U_\mathrm{CB}$ et la tension collecteur-émetteur $U_\mathrm{CE}$. Le courant de collecteur $I_\mathrm{C}$ dépend exponentiellement de la tension base-émetteur :

$I_\mathrm{C} = I_\mathrm{S}\ e^{\frac{U_\mathrm{BE}}{U_\mathrm{T}}}$

$U_\mathrm{T}$ est à température ambiante d'environ $\qty{26}{\milli\volt}$.

<indepth>
$I_\mathrm{S}$ désigne le courant de saturation inverse dit d'un transistor bipolaire. C'est un paramètre caractéristique du composant et il est étroitement lié à la diode émetteur-base. Il s'agit d'un très faible courant de fuite qui circule également à travers le transistor lorsque le trajet base-émetteur n'est pas conducteur.
</indepth>

Le courant de base $I_\mathrm{B}$ a, dans de larges plages de fonctionnement, la même dépendance en tension que le courant de collecteur, de sorte que le rapport entre le courant de collecteur et le courant de base est constant :

$\frac{I_\mathrm{C}}{I_\mathrm{B}} = B$

*$B$* est le gain en courant (plus précisément le gain en courant en montage à émetteur commun). Il est souvent plus pratique de considérer le transistor comme un composant commandé en courant, même si physiquement ce n'est pas le cas. Le gain en courant est dans les transistors pratiques de $50 \dots 350$.

<tip>
Pour la commande en courant du transistor bipolaire, il existe une analogie très ancienne, où un grand et un petit canal d'eau, un barrage dans le grand canal et une vanne de commande jouent un rôle. Les plus âgés d'entre nous la connaissent peut-être encore du « Petit Homme Radio » des éditions Kosmos ...
  
[picture:835:e_transistor_wehr_geschlossen:Canal de commande ferme complètement le barrage]
  
Au début, il n'y a pas d'eau qui coule dans le petit canal. Le barrage dans le grand canal est fermé, donc là non plus il n'y a pas d'eau qui coule.
  
[picture:837:e_transistor_wehr_halb_offen:Canal de commande ouvre le barrage à moitié]

Puis l'eau commence à couler dans le petit canal, le canal de commande. L'eau soulève la vanne, qui actionne à son tour le barrage – dans le canal principal aussi, l'eau commence à couler.
  
[picture:836:e_transistor_wehr_geoeffnet:Canal de commande ouvre complètement le barrage]

Maintenant, plus d'eau coule dans le canal de commande, la vanne est soulevée davantage, le barrage dans le canal principal s'ouvre complètement.
</tip>

[question:EC603]

Le courant d'émetteur $I_E$ est la somme du courant de collecteur et du courant de base :

$I_\mathrm{E} = I_\mathrm{C} + I_\mathrm{B}$

[question:EC611]

Le point de fonctionnement en tension des transistors est généralement donné par la tension collecteur-émetteur :

$U_\mathrm{CE} = U_\mathrm{CB} + U_\mathrm{BE}$

Outre les transistors bipolaires traités principalement ici, il existe surtout aussi les *transistors à effet de champ*, qui fonctionnent physiquement différemment, mais ont vers l'extérieur la même fonction de base (source de courant commandée en tension). Sous la forme des MOSFET, ils dominent notre électronique, car ils sont présents par millions à milliards dans les circuits intégrés de l'électronique numérique.

<indepth>
MOSFET signifie *metal-oxide-semiconductor field effect transistor*, en français transistor à effet de champ métal-oxyde-semi-conducteur.
</indepth>

[question:EC604]

Les transistors peuvent être utilisés non seulement comme amplificateurs, mais aussi comme interrupteurs (courant allumé/éteint) ou encore, pour de petites tensions à la sortie, comme résistance commandable. Cette dernière fonction est surtout mise en œuvre avec des transistors à effet de champ.

[question:EC601]
