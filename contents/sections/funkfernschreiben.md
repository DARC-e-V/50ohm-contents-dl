Pour la communication par radiotélétype entre stations de radioamateurisme, il existe diverses procédures. Pour qu’une liaison s’établisse, les deux partenaires de communication doivent utiliser la même méthode de transmission et les mêmes paramètres. Cela est d’autant plus vrai que des plages de fréquences spécifiques ne sont pas attribuées de manière unique à chaque procédé.

%[photo:0:n_funkfernschreiben_telegraphie_20m:Télégraphie Morse, FT8 et FT4 dans la bande des $\qty{20}{\meter}$]
%[photo:0:n_funkfernschreiben_digimodes:Digimodes fréquemment utilisés de K1JT agrandis dans le diagramme waterfall]
%[photo:0:n_funkfernschreiben_olivia:Extrait d’une émission Olivia dans le diagramme waterfall]
%[photo:0:n_funkfernschreiben_fm:Image type FM]
%[photo:0:n_funkfernschreiben_am:Image type AM]
%[photo:0:n_funkfernschreiben_ft8:Un signal FT8 à $\qty{1500}{\hertz}$ au-dessus de la fréquence réglée]
%[photo:0:n_funkfernschreiben_ft8_20m:Plusieurs signaux FT8 dans un canal SSB dans la bande des $\qty{20}{\meter}$]

Sur le côté est représenté un déroulement typique d’une courte liaison télégraphique. Le tableau [ref:n_funkfernschreiben_abkuerzungen] permet de décoder la signification qui s’y cache.

<qso>
CQ CQ CQ DE HB4CY HB4CY HB4CY PSE K
> HB4CY DE HB9ARK K
HB9ARK DE HB4CY = UR RST 599 599 = HB9ARK DE HB4CY K
> HB4CY DE HB9ARK = TNX RPRT, UR 479 479 BK
BK QSL = VY 73 DE HB4CY SK
> R 73 DE HB9ARK SK
</qso>

<webmargin>
| l: | X: |
| Abréviation | Signification |
| CQ | Appel général (de l’anglais « Seek You ») |
| QSL | Je confirme la réception |
| R | Received (accusé de réception) |
| K | Invitation à transmettre |
| BK | Interruption de l’émission ; transmission informelle (de l’anglais « Break ») |
| RPRT | Rapport (de l’anglais « Report ») |
| RST | Rapport RST |
| UR | tu es (au sens de « ton signal est », de l’anglais « you are ») |
| DE | de |
| PSE | S’il vous plaît (de l’anglais « Please ») |
| TNX | Merci (de l’anglais « Thanks ») |
| SK | Fin de la liaison (indicatif d’exploitation ; ne pas confondre avec « Silent Key » pour un radioamateur décédé) |
| VY | très (de l’anglais « very ») |
| 73 | meilleures salutations |
| = | Séparateur |
[table:n_funkfernschreiben_abkuerzungen:Abréviations opérationnelles en télégraphie]
</webmargin>

<tip>
Une liste complète se trouve dans [sec:betriebliche_abkuerzungen].
</tip>

<indepth>
*Radiotélétype (Radio Teletype, RTTY)*

**Signification historique**

Le radiotélétype a eu historiquement une grande importance dans la transmission de messages. Il a été utilisé notamment dans le commerce international, pour les réservations d’hôtels et de vols, chez les agences de presse ainsi que dans les télécommunications militaires.

Avec le radiotélétype, des messages écrits pouvaient être échangés via des liaisons radio entre des participants géographiquement éloignés. Il représentait ainsi une forme précoce de transmission numérique de données par radio.

Dans l’usage anglophone, le radiotélétype classique est désigné par *Radio Teletype (RTTY)*.

**Principe de fonctionnement et modulation**

Le RTTY utilise le procédé de modulation par déplacement de fréquence (Frequency Shift Keying, FSK). Deux fréquences différentes sont utilisées pour transmettre des informations numériques.

Les deux fréquences sont associées aux états binaires 0 et 1 :

-   **Mark :** fréquence pour l’état binaire 1.
-   **Space :** fréquence pour l’état binaire 0.

La différence entre les deux fréquences est appelée **Shift**.

Les bits individuels d’un message sont transmis les uns après les autres dans le temps. Pendant la transmission, le signal d’émission alterne entre les deux fréquences en fonction de la séquence de bits à transmettre.

On distingue deux réalisations techniques :

-   **FSK direct :** l’émetteur modifie immédiatement sa fréquence d’émission entre Mark et Space.
-   **AFSK (Audio Frequency Shift Keying) :** deux fréquences audio différentes sont générées et transmises via un émetteur SSB. Grâce à la modulation à bande latérale unique, cela produit le décalage de fréquence correspondant du signal HF.

**Codage des caractères**

Le RTTY classique utilise le code à 5 bits ITA2 (International Telegraph Alphabet No. 2), également connu sous le nom de code Baudot.

Avec cinq bits, 32 combinaisons de codes différentes peuvent être représentées. Cela ne suffit pas pour représenter simultanément des majuscules, des chiffres et des caractères spéciaux.

C’est pourquoi ITA2 utilise deux jeux de caractères :

-   **Letters :** majuscules
-   **Figures :** chiffres et caractères spéciaux

Le passage entre ces deux jeux de caractères s’effectue à l’aide de caractères de contrôle spéciaux (LTRS et FIGS).

Le RTTY transmet les caractères de manière asynchrone. Chaque caractère est introduit par un bit de start et terminé par des bits de stop. Une trame de transmission typique se compose de :

-   1 bit de start (Space)
-   5 bits de données
-   1,5 bits de stop (Mark)

La transmission ne s’effectue donc pas sous forme d’un flux de données continu et synchronisé, mais chaque caractère possède son propre cadrage temporel. La figure [ref:Baudotzeichen] montre la conversion de la séquence de bits exemple `1 0 1 0 1` en deux fréquences différentes.

[picture:10103:Baudotzeichen:Transmission série des bits]

**Vitesse de transmission**

La vitesse de transmission est indiquée en bauds. Un baud correspond à un symbole transmis par seconde.

En radioamateurisme, les réglages suivants sont particulièrement courants :

-   45,45 bauds
-   170 Hz de shift

Il est important de distinguer entre le baud [sec:symbole_symbolrate] et les caractères par minute. À 45,45 bauds et avec la trame de caractères RTTY habituelle (7,5 temps de bit par caractère), on obtient un débit de transmission d’environ 6 caractères par seconde. Cela correspond à environ 60 mots par minute et convient bien à la communication directe entre humains via un clavier.

**Sensibilité aux erreurs**

Le RTTY classique ne possède pas de correction d’erreurs intégrée (Forward Error Correction, FEC). Une détection d’erreurs n’est pas non plus prévue dans le protocole de transmission proprement dit.

Si un bit est mal détecté en raison de perturbations, cela peut immédiatement produire un caractère erroné. La perte d’un caractère de commutation (LTRS ou FIGS) est particulièrement problématique, car elle peut entraîner une mauvaise interprétation des caractères suivants.

La fiabilité de la transmission dépend donc essentiellement de la qualité de la liaison radio et du réglage correct du récepteur ou du décodeur.
</indepth>

[question:NE401]

Le déroulement d’une liaison télégraphique se fait aussi bien en télégraphie Morse qu’avec l’ordinateur de manière similaire à la radiotéléphonie, mais avec certaines abréviations. Ces abréviations simplifient le déroulement et raccourcissent la durée de transmission. Il existe aussi les groupes Q. Ce sont des abréviations mondialement uniformes de trois lettres, qui commencent toujours par la lettre Q. Nous y reviendrons plus en détail dans le chapitre Groupes Q et Locator.

[question:BB101]

---

%Créer une boîte d’approfondissement avec la 2e signification de SK (décédé). Elle existe déjà dans une autre section. Copier depuis là. ARK : un seul endroit suffit.

Il existe aussi des procédés de transmission numériques où le déroulement est différent. FT8 ou FT4 fonctionnent par exemple même dans des conditions de propagation difficiles, c’est-à-dire lorsque seule une faible intensité du signal peut être atteinte au niveau du récepteur par rapport au bruit de fond. En revanche, avec les procédés mentionnés, seuls très peu de caractères peuvent être transmis par émission. Le déroulement est donc encore plus compact. D’autres procédés numériques ne transmettent aucun texte, mais par exemple des images ou de la vidéo, avec un déroulement opérationnel adapté à ces circonstances. Cela n’est cependant pas abordé à l’examen.

[question:BE112]
[question:BB109]
[question:BB110]
[question:BB108]

---

## Modes de fonctionnement numériques modernes

Le RTTY est un procédé de transmission numérique relativement simple, où les informations sont transmises par la commutation entre deux fréquences. Il possède une faible bande passante et est techniquement assez simple à réaliser.

En radioamateurisme, outre le RTTY classique, divers modes de fonctionnement numériques modernes sont utilisés aujourd’hui. Ils utilisent des procédés de modulation plus complexes et des mécanismes de correction d’erreurs ou de répétition des transmissions de données erronées. Cela leur permet d’assurer une communication plus fiable même dans des conditions de propagation difficiles.

---

Deux exemples sont :

**JS8Call**

JS8Call est une application de communication numérique basée sur FT8. Comme FT8, elle utilise une modulation FSK multitonal (8-GFSK) et une correction d’erreurs performante.

Contrairement à FT8, qui a été développé principalement pour des liaisons radio courtes standardisées et l’échange d’informations de station, JS8Call permet l’échange de messages texte librement formulés. Une communication clavier-à-clavier est ainsi également possible.

---

**VARA HF / VARAC**

VARA HF est un modem logiciel pour la transmission numérique de données en ondes courtes. Il utilise des procédés de modulation adaptatifs et ajuste les paramètres de transmission aux caractéristiques actuelles du canal radio.

Une caractéristique essentielle est la procédure ARQ (Automatic Repeat reQuest) : si des blocs de données ne sont pas correctement reçus, la station correspondante en demande la retransmission.

VARAC est une application de chat qui utilise le modem VARA pour la communication entre stations radio. De petits fichiers peuvent ainsi également être transmis.
