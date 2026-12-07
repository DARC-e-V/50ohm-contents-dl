Dans le chapitre [sec:unerwuenschte_aussendungen_1], nous avons déjà découvert les *émissions* non désirées. De telles *émissions* doivent absolument être évitées, ce qui peut être réalisé par différentes mesures techniques – nous allons les examiner de plus près dans cette leçon. Les *émissions* non désirées se produisent souvent dans les *émetteurs* radio à cause des *harmoniques supérieures*, c'est-à-dire des multiples entiers de la *fréquence* fondamentale, ainsi que des *émissions* dites secondaires, comme le montre la figure [ref:e_unerwuenschte_aussendungen_uebersicht]. Nous nous intéressons d'abord aux *harmoniques supérieures*, car elles peuvent affecter ou perturber d'autres *services de radiocommunication*. On parle de *perturbation* lorsque des *émissions* non désirées affectent la *réception* d'un autre système radio, par exemple par une qualité de transmission dégradée ou une perte d'informations. Un exemple typique est l'*émission* d'une *harmonique supérieure* d'un émetteur-récepteur dans la bande de télévision UHF, comme illustré dans la figure [ref:e_unerwuenschte_aussendungen_oberwelle]. Ici, la *fréquence* quadruple ($\qty{145,9}{\mega\hertz}\cdot 4 = \qty{583,6}{\mega\hertz}$) de la *fréquence* fondamentale provoque une *perturbation*. Nous examinerons les *émissions* secondaires à la fin de cette leçon.

<law>
[VNF Art. 2](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_2)
</law>

<margin>
[picture:1008:e_unerwuenschte_aussendungen_uebersicht:*Émissions* non désirées dues aux *harmoniques supérieures* (HS) et aux *émissions* secondaires (ES)]
</margin>

<margin>
[picture:745:e_unerwuenschte_aussendungen_oberwelle:*Perturbation* de la *réception* DVB-T2 d'un téléviseur par l'*harmonique supérieure* d'une *émission* radioamateur]
</margin>

<tip>
En Suisse, la télévision terrestre n'est plus diffusée depuis 2019. Cependant, dans les régions frontalières, la réception DVB-T2 des pays voisins est possible – et c'est précisément cette *réception* qui peut être perturbée par des *harmoniques supérieures*.
</tip>

---

La mesure des *émissions* non désirées d'un *émetteur* s'effectue – contrairement à la mesure PEP – toujours à la sortie de l'*émetteur* en incluant l'éventuel ROS-mètre, les dispositifs d'adaptation supplémentaires et les *filtres passe-bas* éventuellement utilisés (cf. figure [ref:e_unerwuenschte_aussendungen_trx]).
Cela garantit que seules les *émissions* non désirées qui peuvent atteindre l'*antenne* sont mesurées. Un analyseur de spectre est l'appareil de mesure le plus adapté pour cela. Nous examinerons plus en détail comment un tel contrôle est effectué, à quoi ressemble le spectre de *fréquence* des *harmoniques supérieures* et quelles prescriptions légales et normatives s'appliquent dans la section [sec:unerwuenschte_aussendungen_3].

<margin>
[picture:917:e_unerwuenschte_aussendungen_trx:Mesure des *émissions* non désirées]
</margin>

[question:EJ209]

Un signal d'*émission* idéal, qui n'émet que sur une *fréquence* souhaitée, devrait être un sinus idéal. Celui-ci ne contient aucun autre composant de *fréquence* en dehors de la *fréquence* fondamentale.

[question:EJ201]

<indepth>
Les formes de signal qui ne sont pas sinusoïdales et qui contiennent en particulier des « coins et arêtes » nets sont composées de nombreux composants sinusoïdaux de *fréquence* différents et contiennent de nombreux composants d'*harmoniques supérieures*. En particulier, lorsque les *émetteurs* sont *surmodulés*, les signaux auparavant sinusoïdaux sont souvent déformés ou leur *amplitude* est écrêtée. Cela génère également des composants d'*harmoniques supérieures* massifs. Toute déviation de la forme sinusoïdale idéale doit donc être évitée pour les signaux d'*émission* idéaux. Nous aborderons ce sujet plus en détail dans la section [sec:unerwuenschte_aussendungen_3]. Cependant, vous pouvez déjà expérimenter ce principe avec cette applet.

[include:fourier]

</indepth>

---

Pour la *suppression* des *harmoniques supérieures*, des *filtres d’harmoniques* sont généralement utilisés dans les bandes HF. Leur caractéristique est conçue de sorte que les *fréquences* en dessous d'une certaine *fréquence de coupure* traversent le *filtre* presque sans atténuation, tandis que les *fréquences* au-dessus de cette limite ne sont pas transmises ou sont fortement atténuées. Un *filtre d’harmoniques* est donc un *filtre passe-bas*, comme nous l'avons déjà vu dans la section [sec:schwingkreis_1]. La *réponse en fréquence* d'un tel *passe-bas* est représentée dans la figure [ref:e_ua_tiefpass]. La figure [ref:e_ua_tiefpass_selbstbau] montre un *filtre passe-bas* auto-construit composé de *condensateurs* et de bobines enroulées sur des noyaux toroïdaux. Lorsqu'on change de *bande* sur un *émetteur* multibandes, un *filtre d’harmoniques* approprié est généralement sélectionné. On entend alors souvent le clic d'un *relais* qui effectue cette commutation.

L'importance de ce sujet est démontrée par le grand nombre de questions d'examen à ce sujet. Cependant, avec les connaissances sur les *harmoniques supérieures* et les *passe-bas*, elles peuvent être répondues très facilement.

<margin>
[picture:591:e_ua_tiefpass:*Réponse en fréquence* d'un *filtre passe-bas*]
</margin>

<margin>
[photo:320:e_ua_tiefpass_selbstbau:*Filtre passe-bas* auto-construit]
</margin>

---

[question:EJ202]
[question:EJ204]
[question:EJ205]
[question:EJ206]
[question:EJ207]
[question:EJ208]
[question:EJ203]

<indepth>
[picture:593:bandpass:*Réponse en fréquence* d'un *filtre passe-bande*]
  
Une autre possibilité pour *supprimer* les *harmoniques supérieures* est l'utilisation d'un *filtre passe-bande*. Les *filtres passe-bande* sont souvent utilisés dans les *émetteurs* monobandes ainsi que dans les *émetteurs* pour les bandes VHF/UHF/SHF. Ici, il faut souvent aussi *supprimer* les composants de signal qui se produisent lors du traitement du signal d'*émission* et qui peuvent également se trouver en dessous de la *fréquence d’émission*.
</indepth>

Comme mentionné précédemment, les signaux sinusoïdaux sont essentiels pour éviter les composants d'*harmoniques supérieures*. Cela est réalisé entre autres en faisant fonctionner les étages de l'*émetteur*, en particulier les *étages finals* de puissance d'un *émetteur*, sans distorsion. Si le point de fonctionnement d'un *étage final* d'*émetteur* est réglé à nouveau, sa linéarité et la pauvreté en *harmoniques supérieures* de l'*émission* doivent absolument être vérifiées par la suite.

[question:EF404]

Les *émissions* non désirées peuvent également apparaître à proximité immédiate du signal d'*émission* proprement dit (cf. figure [ref:e_unerwuenschte_aussendungen_uebersicht]) et affectent ainsi souvent d'autres radioamateurs sur la même *bande*. De telles *perturbations* ne peuvent être *supprimées* que difficilement ou pas du tout avec des *filtres* et doivent donc être évitées dès le début du traitement du signal par des mesures appropriées. Ces *émissions* secondaires – également appelées *produits secondaires* et communément appelées « *splatter* » – se produisent souvent à cause d'un réglage trop élevé de l'amplificateur de microphone dans l'*émetteur*, ce qui élargit involontairement le signal d'*émission*.

[question:EJ213]
[question:EJ214]

Il en va de même pour les procédés de transmission numériques, comme par exemple Packet Radio. Pour éviter les *émissions* secondaires et les dépassements de la *bande passante* autorisée, en particulier pour les *émetteurs* FM modulés en AFSK, soit l'*excursion* peut être limitée, soit la modulation BF peut être réduite.

[question:EJ212]

La stabilité de l'oscillateur utilisé dans l'*émetteur* peut également entraîner des *émissions* en dehors des limites de la *bande* ou des *perturbations* des stations voisines. C'est particulièrement possible avec les anciens appareils auto-construits sans oscillateurs stabilisés au quartz. Les émetteurs-récepteurs HF modernes, mais aussi les appareils auto-construits et les kits actuels, disposent généralement d'oscillateurs de référence très stables.

[question:EJ216]
