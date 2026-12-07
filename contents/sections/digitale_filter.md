Un avantage essentiel du traitement numérique des signaux réside dans le fait que les informations disponibles sous forme numérique peuvent être traitées de manière quasi arbitraire. Une séquence d'échantillons d'entrée est convertie en une séquence d'échantillons de sortie à l'aide de fonctions mathématiques. Des filtres numériques simples, comme les filtres passe-bas, passe-bande ou passe-haut, peuvent être réalisés de deux manières différentes : en tant que filtres RIF et RII. RIF signifie *Réponse Impulsionnelle Finie* et RII signifie *Réponse Impulsionnelle Infinie*.

La caractéristique principale des filtres RIF, comme l'indique déjà le terme « finie », est que seul un nombre limité d'échantillons d'entrée est utilisé pour calculer un échantillon de sortie. Les filtres RII, en revanche, utilisent également des échantillons de sortie déjà calculés, qui sont réinjectés à l'entrée du calcul. Grâce à cette rétroaction, un seul échantillon d'entrée peut théoriquement influencer indéfiniment les échantillons de sortie suivants.

Les filtres numériques peuvent être implémentés soit en logiciel sur un DSP, soit en matériel programmable sur un FPGA. De plus, il existe des frontends à signaux mixtes, qui intègrent diverses fonctions de traitement du signal, comme des filtres de décimation, avec des convertisseurs AD/DA dans une seule puce, afin de les exécuter de manière aussi économe en énergie que possible et de soulager les étages de traitement du signal suivants.

[question:AF631]

<indepth>
[picture:1133:a_fir:Filtre RIF]

La figure [ref:a_fir] montre schématiquement la structure d'un filtre RIF. Un échantillon d'entrée est écrit dans une mémoire d'entrée. À chaque cycle d'horloge, les valeurs stockées sont décalées d'un emplacement mémoire, comme dans un registre à décalage. Les prises des différents emplacements mémoire sont multipliées par les coefficients de filtre correspondants, puis sommées. Le résultat est fourni en tant qu'échantillon de sortie.

Supposons que les quatre coefficients de filtre aient chacun la valeur $\frac{1}{4}$, alors les quatre derniers échantillons d'entrée sont chacun multipliés par $\frac{1}{4}$ puis sommés. L'échantillon de sortie est donc la moyenne des quatre derniers échantillons d'entrée. Un tel filtre est également appelé *moyenne mobile*.

Une séquence d'entrée $0,0,0,4,0,0,0,0$ produit ainsi la séquence de sortie $0,0,0,1,1,1,1,0$.

Le filtre lisse donc les variations rapides, c'est-à-dire les composantes haute fréquence du signal d'entrée. Les variations lentes, c'est-à-dire les basses fréquences, sont largement transmises, tandis que les variations rapides, c'est-à-dire les composantes haute fréquence, sont atténuées. Une moyenne mobile agit donc comme un filtre passe-bas numérique très simple.

Le filtre effectue une opération dite de convolution, qui est d'ailleurs également la base de nombreux réseaux neuronaux qui alimentent l'intelligence artificielle.
</indepth>

<indepth>
Définition du *FPGA* : Voir approfondissement dans la
section [sec:sende_empfangsketten].
</indepth>
