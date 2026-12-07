<margin>
[picture:735:aufbau_sender:Diagramme en blocs d'un émetteur simple]
</margin>

La figure [ref:aufbau_sender] montre les composants nécessaires pour construire un émetteur AM. Certains de ces blocs nous sont déjà familiers depuis le récepteur, d'autres sont nouveaux :
1. Microphone : Le microphone convertit les ondes sonores de la voix en oscillations électriques basse fréquence. On peut également utiliser, par exemple pour les modes de transmission numériques, le signal basse fréquence provenant de la sortie audio d'un ordinateur.
2. Amplificateur basse fréquence : Le signal du microphone ou de l'ordinateur est d'abord amplifié.
3. Mélangeur : Le mélangeur combine la porteuse haute fréquence générée par l'oscillateur (4) avec l'oscillation basse fréquence du microphone ou de l'ordinateur. Cela a pour effet de moduler en amplitude la porteuse haute fréquence avec le signal vocal ou de données.
4. Oscillateur : L'oscillateur génère l'oscillation haute fréquence à la fréquence sur laquelle on souhaite émettre, par exemple $\qty{29,5}{\mega\hertz}$.
5. Filtre passe-bande : Comme le mélangeur, en raison de son fonctionnement, génère en plus des fréquences souhaitées d'autres fréquences indésirables, celles-ci doivent être bloquées par un filtre de bande.
6. Amplificateur haute fréquence : Le signal haute fréquence est maintenant amplifié afin d'obtenir la puissance d'émission souhaitée.
7. Filtre passe-bas : Comme l'amplification peut également générer des fréquences indésirables, un filtrage supplémentaire est nécessaire.
8. Antenne : Le signal haute fréquence est maintenant envoyé à l'antenne et rayonné par celle-ci sous forme d'onde radio.

<indepth>
Lorsqu'un mélangeur combine deux signaux, cela correspond mathématiquement à une multiplication des deux signaux. C'est pourquoi le symbole de bloc pour le mélangeur comporte également une croix de multiplication. Le fonctionnement précis d'un mélangeur est traité dans la section [sec:mischer].
</indepth>

[question:NF401]
[question:NF403]

Pour la question suivante, il est important de se rappeler qu'un émetteur nécessite un oscillateur et un mélangeur.

[question:NF402]

Une installation de radioamateur doit être construite et exploitée selon les règles de l'art généralement reconnues. Cela s'applique bien sûr tout particulièrement aux émetteurs.

[question:VD106]

