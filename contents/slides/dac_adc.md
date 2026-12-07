## Conversion A/N et N/A

* Les *convertisseurs A/N* transforment des signaux analogiques en valeurs digitales
* Les *convertisseurs N/A* transforment des valeurs digitales en signaux analogiques
* Les deux ne possèdent qu'un nombre fini de valeurs possibles
* Une propriété importante est donc leur *résolution*

<note>
Les convertisseurs A/N et N/A forment l'interface entre le monde analogique et le monde digital.

Le convertisseur A/N génère des échantillons digitaux à partir d'un signal d'entrée analogique. Le convertisseur N/A effectue l'opération inverse et génère des valeurs de tension analogiques à partir de valeurs digitales.
</note>

---
## Quantification dans le convertisseur A/N

* Le convertisseur A/N ne peut générer qu'un nombre limité de valeurs digitales
* Les valeurs d'entrée analogiques sont donc assignées à des paliers fixes
* Les valeurs intermédiaires ne peuvent pas être représentées exactement
* Il en résulte une *erreur de quantification*

<note>
Nous avons déjà fait connaissance avec la quantification.

Une valeur analogique réellement mesurée se situe souvent entre deux paliers digitaux possibles. Le convertisseur A/N doit l'assigner à l'un de ces paliers.

L'écart qui en résulte entre la valeur réelle et la valeur représentée est appelé erreur de quantification.
</note>

---

[question:AF607]

---
## Résolution d'un convertisseur A/N

* La résolution indique le nombre de valeurs digitales distinctes
* Elle est généralement indiquée en *bit*
* $\qty{8}{\bit}$ → $\num{256}$ valeurs possibles
* $\qty{16}{\bit}$ → $\num{65536}$ valeurs possibles
* Plus de bits permettent une représentation plus fine de l'amplitude du signal

---
## Influence de la résolution

<left>
[picture:300:a_adc_4bit:Signal sinusoïdal numérisé par un convertisseur A/N 4 bits et conversion N/A subséquente]
</left>
<right>
[picture:299:a_adc_12bit:Signal sinusoïdal numérisé par un convertisseur A/N 12 bits et conversion N/A subséquente]
</right>

* $\qty{4}{\bit}$ → $\num{16}$ valeurs possibles
* $\qty{12}{\bit}$ → $\num{4096}$ valeurs possibles
* Résolution plus élevée → paliers de quantification plus petits

<note>
Ici, on peut comparer directement l'influence de la résolution.

Avec 4 bits, seules 16 valeurs possibles sont disponibles. Le palier est clairement visible dans le signal reconstruit.

Avec 12 bits, 4096 valeurs possibles sont déjà disponibles. Le signal reconstruit se rapproche donc beaucoup plus du signal sinusoïdal original.

Grâce aux 8 bits supplémentaires, le nombre de paliers possibles augmente d'un facteur 256.
</note>

---

[question:AF608]

---
## Jitter

* Les échantillons devraient être prélevés à des instants exactement définis
* En pratique, les instants d'échantillonnage réels peuvent légèrement fluctuer
* Ces écarts temporels sont appelés *jitter*
* Le jitter peut causer un bruit supplémentaire dans le signal numérisé

<note>
Non seulement la précision de l'amplitude mesurée est importante, mais aussi la précision de l'instant d'échantillonnage.

Pour cela, le convertisseur A/N a besoin d'une horloge la plus stable possible. De petites fluctuations temporelles de cette horloge font que les échantillons ne sont pas prélevés exactement aux instants prévus.

Ces fluctuations sont appelées jitter.
</note>

---

[question:AF621]

---
## Convertisseur N/A

* Le convertisseur N/A est le pendant du convertisseur A/N
* Il génère des valeurs de tension analogiques à partir d'échantillons digitaux
* Un convertisseur N/A possède également un nombre fini de valeurs de sortie possibles
* Sa résolution est également indiquée en bit

<note>
Avec le convertisseur N/A, le processus se déroule en sens inverse.

Une valeur numérique digitale est assignée à une valeur analogique de sortie spécifique. Ici aussi, la résolution détermine combien de valeurs différentes peuvent être générées.
</note>

---

[question:AF609]

---
## Plage de tension et résolution

* Un convertisseur N/A possède une plage de tension définie
* Exemple : $\qty{0}{\volt}$ à $\qty{1}{\volt}$
* Avec $\qty{4}{\bit}$, $\num{2^4}=\num{16}$ paliers possibles sont disponibles
* Avec un convertisseur N/A linéaire, ceux-ci sont répartis uniformément sur la plage de tension

---
## Pas

Avec $\num{16}$ paliers, il y a $\num{15}$ écarts entre les paliers.

Pour une plage de tension de $\qty{0}{\volt}$ à $\qty{1}{\volt}$, on obtient :

$\frac{\qty{1}{\volt}}{16-1}\approx\qty{67}{\milli\volt}$

<fragment>
Le pas est donc d'environ $\qty{67}{\milli\volt}$.
</fragment>

<note>
Il faut noter ici qu'entre 16 valeurs de tension possibles, il n'y a que 15 écarts.

Cela correspond au problème bien connu des piquets de clôture : entre 10 piquets de clôture, il n'y a que 9 intervalles.

C'est pourquoi dans cet exemple, la plage de tension est divisée par 15 et non par 16.
</note>

---

[question:AF611]

---

[question:AF610]

---
## Convertisseurs A/N et N/A dans le SDR

* Les convertisseurs A/N numérisent les signaux d'entrée analogiques
* Les échantillons peuvent ensuite être traités digitalement
* Les convertisseurs N/A en génèrent à nouveau des signaux analogiques si nécessaire
* Ce principe est utilisé à de nombreux endroits dans les récepteurs et émetteurs-récepteurs SDR

<note>
Une SDR est un exemple typique de l'interaction entre la conversion A/N, le traitement digital du signal et la conversion N/A.

Le signal analogique est d'abord numérisé. Ensuite, par exemple, le filtrage, la démodulation ou la modulation peuvent être effectués digitalement. Si un signal analogique doit ensuite être généré à nouveau, un convertisseur N/A est utilisé.
</note>

---
## Utilisation de la plage de valeurs

* Un petit signal d'entrée n'utilise qu'une partie des paliers disponibles
* Un signal d'entrée trop grand dépasse la plage de valeurs représentable
* Les valeurs au-dessus du maximum ne peuvent plus être représentées correctement
* Le signal est tronqué à cet endroit

<fragment>
Cet effet est appelé *écrêtage*.
</fragment>

<note>
Pour une numérisation aussi bonne que possible, la plage de valeurs disponible devrait être utilisée de manière judicieuse.

Si le signal est très petit, seuls quelques-uns des paliers disponibles sont utilisés.

Si le signal est au contraire trop grand, le convertisseur A/N atteint sa valeur maximale représentable. Des valeurs d'entrée encore plus grandes ne peuvent plus être distinguées. Les pics du signal apparaissent ainsi tronqués.

Un convertisseur N/A ne peut pas non plus générer une tension de sortie en dehors de sa plage de valeurs prévue.
</note>

---
## Influence de la résolution

* Résolution élevée → nombreuses valeurs d'amplitude possibles
* Résolution faible → peu de valeurs d'amplitude possibles
* Plus de paliers permettent une numérisation et une reconstruction plus précises
* La plage de valeurs disponible devrait être utilisée le mieux possible

---

[question:AF613]

---

[question:AF612]

---

[question:AF614]
