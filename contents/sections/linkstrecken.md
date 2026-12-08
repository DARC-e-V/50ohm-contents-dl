Ce chapitre traite des bases concernant les liaisons fixes et les règlements associés pour leur exploitation. Un traitement approfondi des aspects techniques est effectué dans le chapitre [sec:paketvermittelte_netzwerke].

Une liaison fixe est une liaison radio établie de manière permanente, servant à interconnecter des stations de radioamateur, par exemple des relais, des digipeaters ou des nœuds HAMNET. Les liaisons fixes peuvent faire partie d'installations de radioamateur non surveillées. L'exploitation de telles installations doit être déclarée à l'OFCOM conformément aux [règlements](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk) en vigueur. Pour une installation de radioamateur non surveillée, un indicatif d’appel de radioamateur de la catégorie HB9 est requis. Le responsable technique doit être joignable en permanence pendant l'exploitation. L'image [ref:n_linkstrecken_HB9AK-14] montre une installation d'antennes sur le Titlis à 2992 mètres d'altitude. Dans de tels emplacements comme sur l'image [ref:n_linkstrecken_HB9AK], les conditions météorologiques sont exigeantes. Un alignement précis et stable sur la station correspondante à atteindre est préparé sur l'image [ref:n_linkstrecken_HB9].

<margin>
%[photo:127:n_linkstrecken_db0fc:Travaux de maintenance sur le nœud HAMNET DB0FC, au premier plan l'antenne directionnelle %pour la liaison fixe vers DB0BWL]
%
[photo:1001:n_linkstrecken_HB9AK-14:Emplacement Titlis installation de la SWISS-ARTG, essais avec antennes 10 m ; en haut Peter HB9PAE, en bas Martin HB9AUR]

[photo:1002:n_linkstrecken_HB9AK:Les installations en haute montagne doivent résister à des conditions environnementales rudes]

[photo:1003:n_linkstrecken_HB9:Emplacement Titlis installation de la SWISS-ARTG, Dieter HB9CJD en train de configurer la liaison HAMNET vers HB9BA (Weissenstein), un réflecteur de 85 cm pour 5 GHz]
</margin>

%TODO ARK: im Text auf die Bilder bezugnehmen!
%TODO ARK: Beim Titlisbild, 1001, den linken, schwarzen Rand abschneiden!
%TODO ARK: Eines der Bilder in den Abschnitt 16.11 Paketvermittelte Netzwerke verschieben!

<law>
- Des « Explications détaillées concernant le service d'amateur » se trouvent dans la [Notice sur le radioamateurisme](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk) de l'OFCOM.

- Lien direct pour la déclaration des « Utilisations spéciales de fréquences » à l'OFCOM dans [eGov](https://www.egov.swiss/de/amateurfunk/spezielle-frequenznutzung-detail)

</law>

Les liaisons fixes peuvent transmettre des données numériques ou servir de pont analogique entre des relais. Les liaisons fixes fonctionnent fréquemment dans la gamme des $\unit{\giga\hertz}$ du spectre du radioamateurisme. Plusieurs liaisons fixes interconnectées peuvent par exemple constituer le HAMNET (Highspeed Amateurradio Multimedia NETwork), un réseau IP de données exploité par des radioamateurs.

[question:NE405]

<indepth>
*Calcul de liaison*

Avec un [outil de calcul de liaison](http://ham.remote-area.net/linktool/index.php), il est possible d'évaluer si une liaison hertzienne entre deux emplacements est techniquement réalisable. Il prend en compte, entre autres, la fréquence, la distance, la puissance d'émission, les gains d'antenne, les pertes de câble et le *profil du terrain* entre les emplacements. L'outil calcule, entre autres, l'atténuation en espace libre, la puissance de réception et la marge de liaison, et soutient ainsi la planification des liaisons hertziennes et HAMNET.

Pour une liaison hertzienne fiable, une zone de Fresnel aussi dégagée que possible est importante, en plus de la visibilité directe. La zone de Fresnel désigne une zone spatiale autour de la ligne de connexion directe, dans laquelle des obstacles peuvent affecter la transmission radio par diffraction et atténuation supplémentaire.
</indepth>

% Änderungen
% Echolink entfernt, es gehört zu Relais.
% Beschreibungen zu den Links erstellt bzw. ergänzt
% Linkberechnungstool beschrieben, wozu es dient.
