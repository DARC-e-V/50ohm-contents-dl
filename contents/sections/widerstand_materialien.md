% TODO: Quand le catalogue de questions 4 arrivera, certaines questions ici disparaîtront !

Nous avons déjà rencontré la résistance électrique dans le contexte de la loi d'Ohm. Les résistances peuvent être réalisées à partir de différents matériaux résistifs. C'est pourquoi on distingue différents matériaux de résistance, par exemple :

- Résistances bobinées
- Résistances à couche de carbone
- Résistances à couche métallique
- Résistances à couche d'oxyde métallique
- ...

<margin>
| l: Résistance | X: Propriété |
| Résistances bobinées | Résistances de forte puissance pour les basses fréquences |
| Résistances à couche métallique | Faibles tolérances de fabrication et dépendance à la température, résistances de précision |
| Résistances à couche d'oxyde métallique | Pour les fréquences au-dessus de $\qty{30}{\mega\hertz}$ |
[table:e_eigenschaften_widerstaende:Aperçu des propriétés]
</margin>

Dans ce qui suit, nous examinons ces matériaux plus en détail – un résumé se trouve dans le tableau [ref:e_eigenschaften_widerstaende].

Les *résistances bobinées* comptent parmi les formes les plus anciennes de résistances électriques. En raison de leurs propriétés avantageuses – comme une haute capacité de surcharge et un faible coefficient de température – elles sont encore utilisées aujourd'hui. Elles sont souvent aussi appelées résistances enroulées, car un fil résistif isolé par vernis, par exemple en manganine ou constantan, est enroulé sur un support en céramique. Cependant, une résistance bobinée simple agit toujours aussi comme une bobine et possède donc une inductance relativement élevée. Nous aborderons les bobines plus en détail dans un chapitre ultérieur ; mentionnons d'ores et déjà que cela rend l'impédance de la résistance dépendante de la fréquence. En technique radio, ce comportement est généralement indésirable. C'est pourquoi les résistances bobinées conviennent surtout comme résistances de forte puissance pour le courant continu ou pour des applications à basses fréquences.

%EC101 Forte puissance basse fréquence -> Résistance bobinée
[question:EC101]

Pour les résistances à couche de carbone, une fine couche de carbone est déposée par évaporation sur un support. Les résistances à couche de carbone sont peu coûteuses, mais présentent une tolérance de fabrication relativement grande.

Pour les *résistances à couche d'oxyde métallique*, le matériau résistif est appliqué sous forme d'une fine couche sur un matériau support. Ce type de résistance est à faible inductance et présente une bonne stabilité thermique, ce qui le rend particulièrement adapté à une utilisation à des fréquences plus élevées au-dessus de $\qty{30}{\mega\hertz}$.

%EC103 exempt d'inductance 30 MHz -> Oxyde métallique
[question:EC103]

Les résistances à *couche métallique* peuvent être fabriquées avec une grande précision, c'est-à-dire avec une faible tolérance de fabrication. Elles conviennent comme résistances de précision. Elles sont indépendantes de la température, mais présentent toutefois une inductance plus élevée.

%EC102 Résistance de précision > Résistance à couche métallique
[question:EC102]


Nous ferons connaissance avec les antennes artificielles, c'est-à-dire les charges fictives, dans la section [sec:dummy_load_1]. Pour les hautes fréquences (par exemple VHF), il est recommandé de construire une charge fictive de préférence avec des résistances à couche d'oxyde métallique non enroulées. Pour des fréquences plus basses (par exemple $\qty{50}{\mega\hertz}$ ou $\qty{28}{\mega\hertz}$), des résistances à couche de carbone peuvent cependant aussi être utilisées. Il est surtout crucial que la résistance n'ait pas de spires, donc pas d'inductance propre, et n'agisse donc pas comme une bobine parasite, car une telle inductance rendrait la valeur de la résistance dépendante de la fréquence – c'est précisément ce qui est indésirable pour une charge fictive. La résistance doit toujours être d'environ $\qty{50}{\ohm}$, indépendamment de la fréquence. C'est pourquoi il ne faut *pas* utiliser de résistances bobinées. La capacité propre devrait également être aussi faible que possible pour cette raison. De plus, les résistances utilisées doivent être suffisamment résistantes aux températures élevées, car elles convertissent la puissance absorbée en chaleur.

%EC107 DL
[question:EC107]
%EC104 DL
[question:EC104]

Pour résoudre les questions suivantes, il faut savoir que dix résistances connectées en parallèle de $\qty{500}{\ohm}$ chacune donnent ensemble une résistance totale de $\qty{50}{\ohm}$. Nous aborderons cette relation plus en détail dans un chapitre ultérieur, lorsque nous parlerons des circuits en série et en parallèle de résistances.

%EC106
[question:EC106]
%EC105 DL
[question:EC105]
