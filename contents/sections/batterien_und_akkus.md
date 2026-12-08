Comme nous l'avons déjà appris, les batteries fournissent une tension électrique parce que des charges y sont séparées. Ceci est réalisé par des processus électrochimiques. Ceux-ci se produisent dès que le circuit est fermé. Les accumulateurs, appelés accus pour faire court, fonctionnent de manière très similaire. Ils ont cependant la particularité d'être rechargeables. Pour cela, une tension est appliquée à l'accu et la réaction électrochimique se déroule en sens inverse. Ensuite, la décharge peut recommencer. Les batteries, en revanche, ne peuvent pas être rechargées et ne sont utilisables qu'une seule fois.

Dans les émetteurs-récepteurs portatifs, on utilise généralement des accus, mais parfois aussi des batteries. Pour faire fonctionner des stations radio indépendamment du réseau électrique, par exemple lors d'un fieldday, on utilise souvent des accus.

L'inscription sur les batteries (figure [ref:n_Bat_AA]) indique par exemple la borne positive et négative et rappelle l'importance d'une utilisation avec la polarité correcte. Pour les batteries, l'avertissement « Non rechargeable » doit toujours être respecté.

La figure [ref:n_schaltzeichen_batt] montre le symbole de circuit d'une batterie ou d'un accu. Le trait long dans le symbole de circuit indique la borne positive, le trait court la borne négative. Un moyen mnémotechnique est le suivant : un signe plus nécessite 2 traits, un signe moins n'en nécessite qu'un.

[question:NB201]
[question:NB203]

<margin>
[photo:89:n_Bat_AA:Une batterie avec indication des pôles et avertissements]
</margin>

<margin>
[picture:517:n_schaltzeichen_batt:Symbole de circuit d'une batterie]
</margin>

<webindepth>
Il existe une grande variété de batteries et d'accumulateurs avec différentes tensions, capacités et formes :
* Les tensions courantes pour les batteries ou les accus sont par exemple $\qty{1,5}{\volt}$ ou $\qty{9}{\volt}$. Mais il en existe aussi avec d'autres tensions. Les voitures télécommandées utilisent par exemple souvent du $\qty{7,2}{\volt}$. Dans les outils à batterie, on trouve souvent des accus de $\qty{18}{\volt}$, $\qty{20}{\volt}$ ou $\qty{40}{\volt}$.
* La capacité d'une batterie ou d'un accu est indiquée en ampère-heures ($\unit{\ampere\hour}$). Si un accu a une capacité de $\qty{5}{\ampere\hour}$, il peut laisser circuler un courant d'un ampère pendant 5 heures – ou par exemple aussi un courant de 0,5 ampère pendant 10 heures ou un courant de $\qty{5}{\ampere}$ pendant seulement une heure. Pour les batteries, l'indication de la capacité manque souvent. Les batteries courantes pour usage domestique ont souvent une capacité inférieure à $\qty{5}{\ampere\hour}$. Les gros accus peuvent avoir une capacité de $\qty{100}{\ampere\hour}$ ou plus. Contrairement aux batteries, la capacité est pratiquement toujours indiquée pour les accus.
* Parmi les formes, les piles cylindriques AA et AAA sont très connues et sont utilisées dans la plupart des appareils ménagers. Mais il existe toutes sortes de formes, surtout pour les accus. Souvent même des formes qui ne conviennent qu'à un seul appareil.
</webindepth>

<margin>
[photo:209:batterien_und_akkus_sammlung:Différentes batteries et accumulateurs]
</margin>

<attention>
Les accus ne doivent jamais être complètement déchargés. Cette décharge profonde peut endommager l'accu. En pratique, on peut constater la décharge par le fait que la tension de l'accu baisse progressivement et légèrement. Le prélèvement de courant doit être arrêté avant que la tension minimale spécifiée par le fabricant ne soit atteinte.
</attention>

De nombreux appareils nécessitent plusieurs batteries. En règle générale, cela sert à augmenter la tension lorsque la tension d'une seule batterie, par exemple de $\qty{1,5}{\volt}$, n'est pas suffisante pour le fonctionnement. Dans le compartiment à piles de l'appareil, celles-ci sont connectées en série, de sorte que la borne négative de la batterie précédente rencontre la borne positive de la suivante. La tension aux extrémités de cette chaîne se calcule comme suit :

$\text{tension totale} = \text{nombre de batteries} \cdot \text{tension de la batterie}$

[question:NB204]

---

De manière générale, il convient d'éviter un court-circuit avec les batteries et les accus. Surtout avec les accus modernes et performants, il existe un risque de surchauffe. Ceux-ci peuvent prendre feu ou, en raison du courant de court-circuit qui en résulte, provoquer un incendie.

<danger>
Alors que pour les alimentations secteur, un fusible peut arrêter le flux de courant en cas de défaut, ce mécanisme de protection fait généralement défaut pour les batteries ou les accus. L'intensité du courant que les batteries et les accus peuvent fournir dépasse souvent de plusieurs fois le courant maximal des alimentations secteur. Ceci est particulièrement vrai pour les accus à haute capacité comme les batteries de voiture, qui peuvent fournir brièvement $\qty{1000}{\ampere}$ et plus de courant. Lors de l'utilisation d'accus externes à haute capacité, il est impératif de prévoir un fusible supplémentaire, comme celui montré par exemple dans la figure [ref:n_Bat_Sicherung] !
[photo:90:n_Bat_Sicherung:Boîtier de connexion avec fusibles automobiles (fusibles à lame) et sorties protégées contre l'inversion de polarité pour protéger les accus puissants]
</danger>

[question:ND110]

Pour les accus, des technologies très diverses sont utilisées, basées sur différentes réactions électrochimiques : depuis de nombreuses décennies, des batteries au plomb sont utilisées dans les voitures. Les petits appareils portables utilisaient autrefois des accus au nickel et cadmium (NiCd) et plus tard la technologie nickel-hydrure métallique (NiMH). Pour les téléphones mobiles, les appareils photo numériques ou les ordinateurs portables, les accus à technologie lithium-ion dominent aujourd'hui. En radioamateurisme, on utilise de plus en plus aussi des accus au lithium-fer-phosphate (LiFePO$_4$).

Les différences dans les réactions électrochimiques doivent être prises en compte lors de la charge de ces différents types d'accus. Il faut utiliser des chargeurs spécifiquement adaptés à chaque technologie. Des procédures de charge et de décharge inappropriées peuvent entraîner une surchauffe des accus. En cas de contact, cela peut provoquer des brûlures dangereuses. Des explosions des accus et des incendies sont également possibles en raison de la surchauffe. Des liquides libérés peuvent provoquer des brûlures chimiques ou des intoxications.

<attention>
Les batteries et les accus doivent toujours être éliminés de manière appropriée. Ils ne doivent pas être jetés avec les ordures ménagères ! Ceci est indiqué par le symbole de poubelle barrée (voir figure [ref:n_Bat_AA]). En Suisse, tous les points de vente reprennent gratuitement les batteries et les accus.
</attention>

[question:NK306]

<latexonly>
\newpage
</latexonly>
