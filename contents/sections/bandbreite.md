Le spectre des ondes électromagnétiques constitue une ressource précieuse et non renouvelable. Pour une coexistence ordonnée, des bandes de fréquences sont donc attribuées à différents utilisateurs au niveau international et national.

<law>
- L’[ordonnance sur l'utilisation du spectre des fréquences de radiocommunication (OUS)](https://www.fedlex.admin.ch/eli/cc/2020/1024/de) contient des prescriptions contraignantes pour le radioamateurisme.

- Les autorisations basées sur les certificats de capacité sont définies dans
[OUS art. 44–46](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_44).

- Les bandes de fréquences autorisées pour HB3 et HB9 sont définies dans
[OOUS art. 6 et annexe 4](https://www.fedlex.admin.ch/eli/cc/2020/914/de#annex_4).
Il convient de noter que des restrictions supplémentaires sont données dans les notes de bas de page.
</law>

Les conditions pour participer au service d'amateur sont décrites dans [OUS article 44](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_44). On y distingue le *certificat de capacité pour le service radioamateur* (HB9, CEPT) et la *licence d’initiation pour les radioamateurs et radioamatrices* (HB3, Novice). [OUS article 45](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_45) détermine quels modes de fonctionnement sont autorisés avec quel certificat de capacité, et [OUS article 46](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_46) stipule que l'OFCOM définit quelles bandes de fréquences sont mises à disposition du radioamateurisme et comment.

Les bandes de fréquences autorisées pour le radioamateurisme sont ensuite définies dans [OOUS annexe 4](https://www.fedlex.admin.ch/eli/cc/2020/914/de#annex_4) de l’[ordonnance de l'OFCOM sur l'utilisation du spectre des fréquences de radiocommunication (OOUS)](https://www.fedlex.admin.ch/eli/cc/2020/914/de), séparément pour la licence HB9 et la licence HB3 (voir [sec:frequenzzuteilung]).

Les émissions ne doivent occuper que la bande passante nécessaire à une transmission correcte. Ce principe provient du Règlement des radiocommunications (RR) de l'UIT, sur lequel repose également le plan national d'attribution des fréquences (NaFZ) (art. 3 OUS).

Il convient de veiller aux points suivants :

* Le mode de fonctionnement choisi détermine la bande passante occupée : la CW nécessite moins que la SSB, la SSB moins que l'AM ou la FM.
* L'émission entière doit se situer dans les bandes de fréquences attribuées, donc également à proximité des limites de bande.
* Les recommandations du plan de bande de l'IARU [sec:iaru_bandplan] concernant les modes de fonctionnement et les bandes passantes doivent être respectées. Les figures [ref:n_bandplan_80m] et [ref:n_bandplan_20m] montrent la répartition des modes de fonctionnement au sein d'une bande radioamateur, à titre d'exemple pour la bande des 80 m et la bande des 20 m (uniquement HB9).
* Les émissions indésirables telles que les émissions parasites et les harmoniques doivent être évitées (voir [sec:unerwuenschte_aussendungen_1]).

<indepth>
La bande passante nécessaire pour un type de modulation donné est la largeur de la bande de fréquences qui est juste suffisante pour assurer la transmission des informations à la vitesse et avec la qualité requises dans des conditions déterminées.

**Formules de calcul selon le type de modulation (UIT-R SM.1138)**
La bande passante nécessaire ($B_n$) est calculée selon le type de modulation à l'aide de formules spécifiques. Voici les principaux exemples standards :

* *Modulation d'amplitude (AM – à deux bandes latérales, par exemple radio en ondes moyennes et courtes) :*
  La formule est $B_n = 2 \cdot M$. Ici, $M$ représente la fréquence de modulation la plus élevée en hertz (avec une fréquence audio maximale de 4,5 kHz, $B_n$ est donc de 9 kHz).
  
* *Modulation à bande latérale unique (SSB, par exemple radioamateurisme) :*
  La formule est $B_n = M$. Une seule bande latérale sans porteuse est transmise, ce qui réduit de moitié la bande passante (avec une fréquence audio de 3 kHz, $B_n$ est exactement de 3 kHz).
  
* *Modulation de fréquence (FM, par exemple radio FM ou radiotéléphonie) :*
  La formule est $B_n = 2 \cdot M + 2 \cdot D \cdot K$. Ici, $M$ est la fréquence de modulation la plus élevée, $D$ l'excursion de fréquence porteuse maximale et $K$ un facteur de correction (généralement $K = 1$).
  
* *Télégraphie Morse (CW – porteuse interrompue sans modulation) :*
  La formule est $B_n = B \cdot K$. Ici, $B$ est la vitesse télégraphique en bauds et $K$ un facteur de mise en forme du signal (typiquement $K = 3$ à $5$).

Alors que la **bande passante nécessaire** est une valeur théorique de planification, la **bande passante occupée** décrit la distribution de puissance réelle et mesurable d'un émetteur réel dans le spectre des fréquences.
</indepth>


<tip>
Au sein des bandes de fréquences attribuées, il est d'usage d'organiser les modes de fonctionnement selon la bande passante occupée.
Ce n'est pas une prescription officielle, mais une recommandation du plan de bande de l'IARU (voir [sec:iaru_bandplan]). Cependant, quiconque transgresse cet usage se rend extrêmement impopulaire sur les bandes. La figure [ref:n_bandplan_80m] montre l'exemple de la bande des 80 m, la figure [ref:n_bandplan_20m] celle de la bande des 20 m.
</tip>

Comme nous l'avons appris, la bande passante d'émission occupée dépend du type de modulation et, dans le cas de la FM, également de l'excursion. Contrairement à certains autres pays, la Suisse ne fixe pas de bandes passantes maximales autorisées pour les bandes radioamateurs dans l'annexe 4 de l'OOUS, mais uniquement les bandes de fréquences, leur statut et la puissance maximale de l'émetteur. Le principe de la bande passante nécessaire et les recommandations de bande passante du plan de bande de l'IARU sont d'autant plus importants. Tous les radioamateurs et radioamatrices sont eux-mêmes responsables du respect de ces prescriptions par leurs émissions.

---

Il faut être particulièrement attentif lors des émissions à proximité des limites des bandes radioamateurs. Un exemple : supposons qu'un signal FM occupe une bande passante de $\qty{15}{\kilo\hertz}$, et que nous réglions l'émetteur sur la limite inférieure de la bande des $\qty{70}{\centi\meter}$, soit $\qty{430}{\mega\hertz}$. Le signal d'émission se situe autour de la fréquence porteuse, donc $\qty{7,5}{\kilo\hertz}$ en dessous et au-dessus. Il s'étendrait donc de $\qty{429,9925}{\mega\hertz}$ à $\qty{430,0075}{\mega\hertz}$. Le signal étant ainsi à moitié en dehors de la bande, nous ne devons pas appuyer sur PTT ! Nous devons donc, avec la FM, mais aussi avec l'AM, toujours maintenir une distance d'au moins la moitié de la bande passante occupée par rapport à la limite de bande.

<attention>
[picture:908:n_bandbreite_falsch:Faux – Émission en dehors des limites de bande]
[picture:909:n_bandbreite_richtig:Correct – Émission à l'intérieur des limites de bande]
</attention>

<indepth>
Avec la SSB, la situation est un peu différente à la limite de bande. Ici, le signal ne se trouve que d'un seul côté de la fréquence porteuse (supprimée). Avec la LSB, le signal est entièrement en dessous de la fréquence porteuse, avec l'USB, il est entièrement au-dessus. Si, par exemple, on règle la fréquence d'émission sur la limite supérieure de la bande, on pourrait tout à fait émettre en LSB, car le signal entier reste dans la bande. En revanche, on ne pourrait pas émettre en USB à cet endroit, car le signal entier serait en dehors de la bande.
</indepth>

[picture:10105:n_bandplan_80m:Bande des 80 m selon le plan de bande IARU Région 1 avec bandes passantes maximales]

[picture:10104:n_bandplan_20m:Bande des 20 m selon le plan de bande IARU Région 1 avec bandes passantes maximales (non autorisée pour HB3)]

[question:NE305]
[question:BC225]
