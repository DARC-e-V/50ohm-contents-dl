Une « balise radio » (anglais : beacon) est une installation d'émission de radioamateurisme fonctionnant automatiquement, qui émet des signaux définis de manière continue ou à intervalles réguliers. Elle sert notamment à l'observation des conditions de propagation, à l'évaluation de la possibilité de réception et pour des mesures techniques. Il existe également des balises radio à bord des satellites de radioamateurisme. Pour les satellites de radioamateurisme, les balises ont souvent en plus une fonction importante pour l'identification et la surveillance du [sec:satelliten] et pour la transmission de télémétrie.

Les balises radio émettent généralement sur une fréquence fixée et peuvent être exploitées à des emplacements fixes ou sur des plateformes mobiles, par exemple des satellites. Comme leur possibilité de réception dépend fortement des conditions de propagation changeantes de la bande de fréquences respective, une balise peut servir d'indicateur pour les conditions de propagation actuelles sur le trajet de propagation entre la balise et le lieu de réception.

Si l'on peut, par exemple, bien recevoir une balise d'Amérique du Sud sur ondes courtes, cela indique que les conditions de propagation pour des liaisons radio dans cette direction peuvent être favorables.

Les balises Aurora dans la bande VHF peuvent donner des indications sur la présence actuelle d'une propagation par aurore et donc sur la possibilité de liaisons DX en direction de la Scandinavie. Avec des balises connues sur les bandes VHF, UHF et SHF, on peut par exemple vérifier l'installation de réception et déterminer si une antenne directionnelle est correctement orientée. Les balises servent aussi à vérifier la sensibilité du récepteur, le niveau du signal et la précision en fréquence.

<indepth>
Autres possibilités d'observation des conditions de propagation

Outre les balises radio, il existe aujourd'hui d'autres systèmes permettant d'observer les conditions de propagation actuelles. Ceux-ci incluent par exemple 

- [PSK Reporter](https://pskreporter.info/pskmap.html) et le 

- [Reverse Beacon Network](https://www.reversebeacon.net/).

Ces systèmes ne sont pas des balises radio. Ils collectent automatiquement des rapports de réception ou des informations sur les émissions détectées de stations de radioamateurisme et les affichent pratiquement en temps réel sur une carte.

[WSPR](https://www.wsprnet.org/) est également souvent utilisé pour étudier les conditions de propagation. Dans ce cas, des signaux très faibles et standardisés sont émis, qui sont reçus et analysés par de nombreuses stations de réception fonctionnant automatiquement.

Une description détaillée de ces systèmes dépasserait le cadre de ce chapitre. Ils constituent cependant des compléments utiles dans la pratique radio pour observer les conditions de propagation actuelles.
</indepth>

<tip>
Où trouver les *balises VHF, UHF et SHF* ? 
  
Pour la Suisse, l'USKA propose un [aperçu des fréquences de balises](https://uska.ch/de/download/baken-schweiz-liechtenstein-hb9mdp-stand-16-11-2025/).
</tip>

[question:BE409]

---

Le projet international de balises [IBP](https://www.ncdxf.org/beacon/) consiste en un plus grand nombre de balises réparties dans plusieurs pays sur tous les continents. Les balises individuelles émettent successivement selon un déroulement temporel fixé sur les cinq fréquences de balises IBP, chaque fréquence étant utilisée pendant environ 10 secondes. Cela permet d'évaluer rapidement la qualité des conditions de propagation actuelles sur la bande respective.

Dans les plans de bande IARU, des bandes de fréquences spéciales sont prévues pour les balises. Ces bandes de fréquences de balises ne devraient pas être utilisées pour le trafic radio normal. Le tableau [ref:n_baken_frequenzbereiche] répertorie les bandes de balises prévues dans le plan de bande IARU Région 1 pour les bandes ondes courtes.

<margin>
 *Bandes de fréquences de balises pour les bandes ondes courtes*

| l: Bande | X: Bande de fréquences | Fréquence IBP  |
| $\qty{10}{\meter}$ | $\qtyrange{28190}{28225}{\kilo\hertz}$ | $\qty{28.200}{\mega\hertz}$ |
| $\qty{12}{\meter}$ | $\qtyrange{24929}{24931}{\kilo\hertz}$ | $\qty{24.930}{\mega\hertz}$ |
| $\qty{15}{\meter}$ | $\qtyrange{21149}{21151}{\kilo\hertz}$ | $\qty{21.150}{\mega\hertz}$ |
| $\qty{17}{\meter}$ | $\qtyrange{18109}{18111}{\kilo\hertz}$ | $\qty{18.110}{\mega\hertz}$ |
| $\qty{20}{\meter}$ | $\qtyrange{14099}{14101}{\kilo\hertz}$ | $\qty{14.100}{\mega\hertz}$ |
[table:n_baken_frequenzbereiche:Bandes de fréquences de balises selon le plan de bande IARU et fréquences IBP]
</margin>

% [question:BE410]
% [question:VD119]

% Modifications lors de la relecture
% Corrections d'erreurs et précisions 
% Approfondissement Reverse Beacon Network, pskreporter et WSPR
