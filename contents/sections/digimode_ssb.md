Contrairement à la transmission vocale, de nombreux procédés de transmission numérique (modes numériques) ne nécessitent qu'une bande passante très réduite. Alors que les signaux vocaux en SSB occupent typiquement une bande passante d'environ $\qty{2,4}{\kilo\hertz}$, les modes numériques se contentent de bandes de fréquences nettement plus étroites. Par exemple, le BPSK31 ne nécessite qu'environ $\qty{31,25}{\hertz}$ de bande passante, tandis que le FT8 se contente d'environ $\qty{50}{\hertz}$. Les signaux générés par les modes numériques sont également modulés en SSB sur les ondes courtes. La bande passante HF du signal émis correspond alors exactement à la bande passante BF du mode numérique.

[question:EE402]
[question:EE403]

Dans la bande passante de réception SSB habituelle d'environ $\qty{2,4}{\kilo\hertz}$, plusieurs de ces signaux de modes numériques à bande étroite peuvent être reçus simultanément.

<margin>
[picture:718:e_digimode_ssb_empfang_mehrerer_digimodes:Diagramme en cascade de la réception de plusieurs signaux de modes numériques dans la largeur de bande SSB de 2,4 kHz. Chaque colonne représente la transmission d'un signal différent]
</margin>

[question:EE404]

En théorie pure, jusqu'à 48 signaux FT8 ($\frac{\qty{2400}{\hertz}}{\qty{50}{\hertz}}$) ou même jusqu'à 76 signaux BPSK31 ($\frac{\qty{2400}{\hertz}}{\qty{31,25}{\hertz}}$) peuvent tenir dans une largeur de bande SSB de $\qty{2,4}{\kilo\hertz}$. Sur l'ordinateur, on peut ensuite soit sélectionner spécifiquement un seul signal de mode numérique, soit – selon le logiciel – décoder simultanément une multitude de ces signaux. C'est précisément cette haute efficacité spectrale qui rend les modes numériques à bande étroite particulièrement attractifs pour l'activité radioamateur.

---

La télévision à balayage lent (SSTV) désigne la transmission d'images fixes à l'aide de données d'image numérisées. Les images sont transmises ligne par ligne, ce qui permet une vitesse de transmission relativement faible. Il existe différentes méthodes SSTV, qui diffèrent notamment par la résolution, la profondeur de couleur et la durée de transmission. Un avantage majeur de la SSTV est la faible bande passante requise : elle est typiquement inférieure à $\qty{3}{\kilo\hertz}$, ce qui correspond à peu près à la bande passante d'un signal vocal SSB. Ainsi, la SSTV peut également être utilisée dans les bandes d'ondes courtes et est particulièrement adaptée aux transmissions d'images mondiales en radioamateurisme. La figure [ref:e_digimode_ssb_sstv] montre une image SSTV typique.

À l'opposé se trouve la télévision amateur (ATV), où des images animées – c'est-à-dire de la véritable télévision – sont transmises. En raison du volume d'information nettement plus élevé, l'ATV nécessite une bande passante beaucoup plus large, typiquement plusieurs mégahertz, souvent $\qty{6}{\mega\hertz}$ ou plus. Pour cette raison, l'ATV n'est pas réalisable sur les bandes d'ondes courtes et n'est utilisée qu'à partir de bandes de fréquences plus élevées, généralement à partir de la bande des $\qty{70}{\centi\meter}$ ou par exemple dans la gamme des $\unit{\giga\hertz}$ via QO-100. Là, des bandes de fréquences suffisamment larges sont disponibles pour fournir la bande passante nécessaire aux transmissions d'images animées.

<law>
La télévision (ATV/SSTV) n'est autorisée que pour les HB9-er selon l'[art. 45 de l'ONV](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_45).
</law>

[question:EE415]

<margin>
[photo:84:e_digimode_ssb_sstv:Confirmation d'une liaison SSTV de F1BIB par ON1GA avec le RST 575 et en plus l'image d'origine reçue]
</margin>

<indepth>
Pour l'ATV, le DVB-T est utilisé aujourd'hui.
Une association de radioamateurs qui s'intéresse intensivement à l'ATV est, outre un petit groupe de HB9-er autour de HB9ATV et HB9TV, le British Amateur Television Club [BATC](https://batc.org.uk/)
</indepth>
