Dans la section [sec:detektorempfänger], nous avons découvert le récepteur le plus simple. Il s’agit d’un récepteur dit à amplification directe. Dans le récepteur à amplification directe, comme illustré dans la figure [ref:e_geradeausempfänger], le signal après réception et éventuellement amplification est seulement démodulé. Ce concept de récepteur présente cependant l’inconvénient d’une mauvaise sélectivité (tranchant). Pour l’améliorer, on pourrait combiner le bloc filtre d’entrée (2) avec plusieurs filtres pour augmenter la sélectivité. Mais alors, lors d’un changement de fréquence de réception, tous ces filtres devraient être accordés, ce qui est très laborieux. C’est pourquoi le *récepteur superhétérodyne* (voir figure [ref:ueberlagerungsempfaenger_einfachsuper]) a été développé, appelé aussi en langage technique *superhétérodyne* ou *superhét*.

<margin>
[picture:736:e_geradeausempfänger:Récepteur à amplification directe]
</margin>

<margin>
[picture:803:ueberlagerungsempfaenger_einfachsuper:Récepteur superhétérodyne avec amplificateurs]
</margin>

---

L’idée du récepteur superhétérodyne est aussi simple que géniale. Au lieu de filtres accordables, on utilise un oscillateur variable (VFO, de l’anglais Variable Frequency Oscillator), avec l’aide duquel le signal reçu est d’abord converti vers une fréquence fixe, dite fréquence intermédiaire $f_z$ (souvent appelée FI). Pour cette fréquence intermédiaire fixe, on peut réaliser des filtres très sélectifs et de haute qualité. La figure [ref:ueberlagerungsempfaenger_einfachsuper_filter] illustre ce principe.

<margin>
[picture:913:ueberlagerungsempfaenger_einfachsuper_filter:Récepteur superhétérodyne avec filtres]
</margin>

Le filtre d’entrée ne laisse d’abord passer que la bande de fréquences souhaitée, par exemple la bande des ondes courtes. Ensuite, un mélangeur convertit le signal d’entrée avec la fréquence du VFO vers la fréquence intermédiaire constante, par exemple $\qty{455}{\kilo\hertz}$. Dans l’exemple concret, le VFO peut être réglé entre $\qty{3,455}{\mega\hertz}$ et $\qty{30,455}{\mega\hertz}$ pour pouvoir descendre en fréquence sur toute la gamme des ondes courtes. L’avantage décisif du récepteur superhétérodyne par rapport au récepteur à amplification directe réside précisément dans cette fréquence intermédiaire constante : le filtrage du signal peut être optimisé pour une fréquence fixe, ce qui permet d’atteindre une sélectivité, c’est-à-dire un tranchant, très élevé.

---

Comme les filtres n’ont pas besoin d’être accordables, ils peuvent être optimisés spécifiquement en termes de bande passante et de pente du front, par exemple en utilisant des filtres à quartz, céramique ou numériques. Ainsi, on peut par exemple utiliser pour la transmission de parole (SSB) des filtres avec une bande passante d’environ $\qty{2,4}{\kilo\hertz}$ et pour la télégraphie (CW) des filtres étroits d’environ $\qty{300}{\hertz}$. Pour d’autres modes de transmission comme AM, FM ou les modes numériques, des filtres adaptés peuvent également être utilisés.

Grâce à ce concept, le récepteur superhétérodyne atteint une sélectivité nettement plus élevée que le récepteur à amplification directe. Un autre avantage est que tous les modules suivants fonctionnent toujours avec la même fréquence intermédiaire et ne doivent donc pas non plus être accordables, ce qui simplifie la structure et améliore la qualité de réception.

[question:EF102]

Les récepteurs superhétérodynes peuvent fonctionner avec une ou plusieurs fréquences intermédiaires. Dans le cas le plus simple, il s’agit d’un récepteur à conversion directe, où la fréquence intermédiaire est la fréquence BF souhaitée. Pour cela, la fréquence de l’oscillateur doit être très proche de la fréquence de réception.

[question:EF208]

Un récepteur superhétérodyne présente cependant aussi quelques inconvénients, notamment l’apparition de fréquences dites images. Cette problématique ainsi que les concepts de récepteurs avancés comme le superhétérodyne multiple avec plusieurs fréquences intermédiaires seront abordés plus en détail dans la section [sec:doppelueberlagerungsempfaenger_doppelsuper].

<indepth>
L’inventeur du récepteur superhétérodyne ne peut être désigné avec certitude. Cela tient entre autres au fait que son développement a eu lieu pendant la Première Guerre mondiale, période durant laquelle toutes les parties belligérantes ont travaillé intensivement à l’amélioration de la technique radio et de la radiodiffusion. Autour de l’année 1918, plusieurs chercheurs se sont penchés indépendamment sur ce principe de fonctionnement, notamment Edwin Armstrong aux États-Unis, Lucien Lévy en France ainsi que Walter Schottky en Allemagne.
  
Le terme hétérodyne ou superhétérodyne est un néologisme. Il est composé du latin super (« sur ») et des mots grecs hetero (« différent ») et dynamis (« force » ou « effet »). Le nom décrit le principe de fonctionnement fondamental du récepteur superhétérodyne : le mélange de deux signaux de fréquences différentes pour générer une nouvelle fréquence.
</indepth>
