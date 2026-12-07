Il est également possible de répartir un flux de données sur plusieurs porteuses situées à des fréquences différentes mais proches. Cependant, les porteuses ne peuvent pas être placées arbitrairement près les unes des autres, car elles présentent une certaine largeur en raison des bandes latérales qui se forment inévitablement.

Dans le procédé de multiplexage en fréquence orthogonal (Orthogonal Frequency-Division Multiplexing, OFDM), les porteuses individuelles sont placées précisément à la distance où les interférences mutuelles (une « diaphonie ») sont évitées autant que possible.

Plus le débit de symboles par porteuse est élevé, plus l'espacement des porteuses doit être grand. Pour cette raison, on choisit souvent un débit de symboles plus faible pour chaque porteuse individuelle, afin de pouvoir placer davantage de porteuses côte à côte. La quantité d'information transmise reste ici la même, car bien que moins d'information puisse être transmise par porteuse, plus de porteuses peuvent être utilisées simultanément. Un espacement plus grand entre les porteuses est par exemple utile pour rendre le signal plus tolérant aux erreurs de fréquence, qu'elles soient dues à des écarts de fréquence entre l'émetteur et le récepteur, ou à l'effet Doppler avec des émetteurs ou récepteurs en mouvement.

Un avantage de cette approche réside dans le fait que les perturbations à bande étroite n'affectent qu'une ou quelques porteuses. En combinaison avec des procédures de correction d'erreur à transmission redondante de données, que nous avons vues quelques chapitres plus tôt, il est ainsi possible d'atteindre une transmission sans erreur malgré des perturbations à bande étroite.

<margin>
[picture:704:ofdm:Spectre fréquentiel d'un signal OFDM simple]
</margin>

<indepth>
La méthode OFDM est utilisée par exemple aussi dans la radio DAB+ employée en Suisse.
</indepth>

[question:AE421]

Un autre avantage découle du débit de symboles plus faible de chaque porteuse individuelle. En raison du débit de symboles plus faible, la durée de chaque symbole est plus longue. En cas de décalages temporels dus à la propagation par trajets multiples, la proportion de superposition entre les signaux (appelée interférence intersymbole ou diaphonie entre symboles) est alors d'autant plus faible. Il peut aussi arriver que certaines fréquences soient annulées ou du moins fortement atténuées par la propagation par trajets multiples (on parle d'évanouissement sélectif en fréquence). Cela peut être compensé par les mêmes mécanismes que les perturbations à bande étroite mentionnées plus haut. Dans le cas de la propagation par trajets multiples, l'OFDM est donc particulièrement avantageux.

[question:AE422]