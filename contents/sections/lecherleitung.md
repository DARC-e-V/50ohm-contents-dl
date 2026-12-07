Une *ligne de Lecher* est constituée de deux conducteurs parallèles sur lesquels, par la superposition d’une onde aller et d’une onde réfléchie, se forment des ondes HF stationnaires. Elle peut être soit ouverte à son extrémité (voir la figure [ref:a_lecherleitung_offen]), soit court-circuitée (voir la figure [ref:a_lecherleitung_kurzgeschlossen]). Dans les deux cas, des distributions caractéristiques de courant et de tension apparaissent, qui peuvent par exemple être utilisées pour déterminer la longueur d’onde.

<margin>
[picture:1112:a_lecherleitung_offen:Ligne de Lecher avec extrémité ouverte]
</margin>

Pour une ligne de Lecher *ouverte* à son extrémité, aucun courant ne peut circuler à l’extrémité de la ligne. On y trouve donc un minimum de courant et simultanément un maximum de tension. D’après la loi d’Ohm

$R=\frac{U}{I}$

il s’ensuit que le rapport tension/courant à cet endroit devient idéalisé infiniment grand, donc $R=\infty$. Le courant et la tension sont spatialement décalés l’un par rapport à l’autre de $\frac{\lambda}{4}$ le long de la ligne. À une distance de $\frac{\lambda}{4}$ de l’extrémité ouverte de la ligne se trouve donc un maximum de courant et simultanément un minimum de tension. Comme la tension y tend idéalisée vers zéro, on obtient selon la loi d’Ohm $R=0$. Après chaque nouveau $\frac{\lambda}{4}$, maximum de courant et maximum de tension alternent. Après une distance de $\frac{\lambda}{2}$, la même distribution de courant et de tension se retrouve, comme représenté sur la figure [ref:a_lecherleitung_offen].

---

Pour une ligne de Lecher *court-circuitée* à son extrémité, les deux conducteurs ne peuvent pas avoir de tension différente à l’extrémité de la ligne. On a donc $U=0$. Il s’y trouve un minimum de tension et simultanément un maximum de courant. Avec $R=\frac{U}{I}$, on obtient idéalisé $R=0$. En revanche, à une distance de $\frac{\lambda}{4}$ du court-circuit se trouve un maximum de tension et simultanément un minimum de courant. Comme le courant y tend idéalisé vers zéro, le rapport $\frac{U}{I}$ devient très grand et on a idéalisé $R=\infty$. Même pour la ligne de Lecher court-circuitée, les maxima de courant et de tension alternent après chaque $\frac{\lambda}{4}$. Après une distance de $\frac{\lambda}{2}$, la même distribution de courant et de tension se retrouve, comme représenté sur la figure [ref:a_lecherleitung_kurzgeschlossen].


<margin>
[picture:1111:a_lecherleitung_kurzgeschlossen:Ligne de Lecher avec extrémité court-circuitée]
</margin>

La fréquence qui se forme comme fréquence de résonance sur une ligne de Lecher dépend essentiellement de sa longueur. Si la longueur de la ligne change, la fréquence de résonance change également.

[question:AG320]

Pour une longueur de ligne de $\frac{\lambda}{2}$, la distribution de courant et de tension se répète intégralement. Une impédance de charge à l’extrémité de la ligne apparaît donc à l’entrée de la ligne avec la même valeur.

Un cas particulier particulièrement important se présente lorsque la ligne de Lecher possède, à la fréquence considérée, une longueur électrique exactement égale à $\frac{\lambda}{4}$. Comme nous l’avons vu sur les distributions de courant et de tension, sur une distance de $\frac{\lambda}{4}$, un maximum de courant et un maximum de tension s’échangent. De ce fait, une impédance élevée est transformée en une impédance faible et inversement.

Pour une ligne de $\frac{\lambda}{4}$ *ouverte* à son extrémité, l’impédance à l’extrémité de la ligne est idéalisée infiniment grande. Après une distance de $\frac{\lambda}{4}$, on trouve en revanche à l’entrée de la ligne un minimum de tension et un maximum de courant. L’impédance d’entrée est donc quasiment nulle ($Z_\mathrm{in} \approx \qty{0}{\ohm}$). Une extrémité ouverte est ainsi transformée approximativement en un court-circuit par une ligne de longueur $\frac{\lambda}{4}$.

---

[question:AG411]

Inversement, une ligne *court-circuitée* à son extrémité possède à l’extrémité de la ligne l’impédance $\qty{0}{\ohm}$. Après une distance de $\frac{\lambda}{4}$, on trouve à l’entrée de la ligne un maximum de tension et un minimum de courant. L’impédance d’entrée y devient donc très grande ($Z_\mathrm{in} \rightarrow \infty$). Un court-circuit à l’extrémité de la ligne est ainsi transformé approximativement en un circuit ouvert par une ligne de longueur $\frac{\lambda}{4}$.

<indepth>
Le comportement d’une ligne de $\frac{\lambda}{4}$ peut aussi être comparé à celui de circuits oscillants. Une ligne de $\frac{\lambda}{4}$ ouverte possède à l’entrée une impédance très faible et se comporte là de manière similaire à un *circuit oscillant série en résonance*. Une ligne de $\frac{\lambda}{4}$ court-circuitée possède en revanche à l’entrée une impédance très grande et se comporte de manière similaire à un *circuit oscillant parallèle en résonance*.
</indepth>

Dans la section suivante [sec:impedanztransformation], nous verrons comment réaliser des transformations d’impédance de manière ciblée à l’aide de lignes de $\frac{\lambda}{4}$.
