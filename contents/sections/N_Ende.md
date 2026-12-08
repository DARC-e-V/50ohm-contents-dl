test Cette page est provisoirement détournée par les éditeurs comme bac à sable lorsqu’il faut simuler quelque chose (par exemple quand quelque chose ne fonctionne pas) et sert aussi de « conteneur de modèles » pour pouvoir récupérer par copier-coller dans le Markdown des éléments récurrents (comme par exemple les boîtes colorées dans la colonne de droite).
Le contenu original est toujours ici, car on ne sait pas encore s’il sera utilisé.

**Si vous êtes un participant au cours, veuillez ignorer ces informations internes et faire défiler vers le bas jusqu’à l’endroit « À PARTIR D’ICI TEXTE ORIGINAL ».**


**Modèles**
<margin>
ici se trouvent toutes les différentes boîtes comme modèles
</margin>

<indepth>
Ceci est un texte modèle avec la commande (indepth). Cela génère la boîte grise « Approfondissement ».
</indepth>

<tip>
Ceci est un texte modèle avec la commande (tip). Cela génère la boîte rouge « Astuce ».
</tip>

<attention>
Ceci est un texte modèle avec la commande (attention). Cela génère la boîte jaune « Attention ».
</attention>

<danger>
Ceci est un texte modèle avec la commande (danger). Cela génère la boîte rouge « Danger ».
</danger>

<unit>
Ceci est un texte modèle avec la commande (unit). Cela génère la boîte verte « Nouvelle unité ».
</unit>

<law>
Ceci est un texte modèle avec la commande (law). Cela génère la boîte bleue « Base légale ».
Elle est utilisée pour des explications ou des liens vers des lois, des ordonnances, le RR, le CEPT, la notice de l'OFCOM, etc.
[texte affiché](Direktlink zur Zielseite)

[Fiche d’information sur le radioamateurisme](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk)
</law>


<margin>
Lien externe
Voici comment créer un lien direct vers une page externe [texte affiché](Direktlink zur Zielseite)
</margin>



**Lien interne**

Ceci est un test pour un lien interne vers une autre section au sein du site web 50Ohm. - C’est comme cela que cela doit être - 
Cela doit être utilisé lorsque, par exemple, le texte indique « Nous avons déjà traité cela dans la section [sec:rufzeichen] ».

Ce test concerne les liens erronés. - C’est correct ainsi. L’éditeur/le réviseur doit déjà le remarquer et le corriger. - 
Si l’on écrit le nom de la section en majuscules [sec:Rufzeichen] ou avec l’ajout NE_ [sec:NE_rufzeichen] ou avec l’extension .md [sec:rufzeichen.md] ou .html [sec:rufzeichen.html] ou de toute autre manière incorrecte.

Ce test est pour les liens inter-cours. - 

Par exemple si l'on veut écrire « dans la section [sec:kondensator_2], on y abordera le sujet plus en profondeur. » (référence à une section HB9 dans l'édition HB3.)

Par exemple si l'on veut écrire « comme nous l'avons déjà appris dans la section [sec:kondensator_2]. » (référence à une section HB3 dans l'édition de mise à niveau HB9.)



**Guillemets**
Ceci est un « Test » pour l'utilisation des guillemets. Ces guillemets ont été créés avec CTRL+2.
Ceci est une tentative de créer des <<Guilements>> (Guilements). Cela avec l'utilisation double des signes supérieur/inférieur sur le clavier.



**Série de tests pour les formules**
Il s'agit ici de tests pour comprendre pourquoi certaines formules ne sont PAS centrées en Serif mais alignées à gauche en SansSerif.

*Tests ARK*

Original de la page de problème https://50ohm.uska.ch/50ohm_review_de/NEA_spitze_effektiv_wert.html (6.13)

$U_{eff} = \frac{\hat{U}}{\sqrt{2}}$ ou $\hat{U} = U_{eff} \cdot \sqrt{2}$

$ \hat{U} = \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{325}{\volt}$

$ U_\text{SS} = 2 \cdot \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{651}{\volt}$


Test avec une troisième formule intégrée dans une phrase :

La tension crête à crête est $U_\text{SS} = 2 \cdot \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{651}{\volt}$ pour une tension secteur sinusoïdale.


Encore un test :
Chaque formule sur sa propre ligne

$U_\text{SS} = 2 \cdot 230 \cdot \sqrt{2} \approx 651$

$A = 2 \cdot 230 \cdot \sqrt{2} \approx 651$

$U_{eff} = \frac{\hat{U}}{\sqrt{2}}$

---

Test avec formule modifiée
$$ au lieu de $ avec formule sur sa propre ligne (ce qui serait en fait du vrai LaTeX selon FRV). De plus avec qquad comme espacement et \text pour le « ou »

$$
U_\text{eff} = \frac{\hat{U}}{\sqrt{2}}
\qquad \text{ou} \qquad
\hat{U} = U_\text{eff} \cdot \sqrt{2}
$$

---

$$
\hat{U} = \qty{230}{\volt} \cdot \sqrt{2}
\approx \qty{325}{\volt}
$$

---

et on continue 

$$
U_\text{SS} = 2 \cdot \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{651}{\volt}
$$

$$ ne fonctionne apparemment pas, donc nouvelle tentative YPA avec $ et tout sur une ligne.

Lignes 108-112 dans une ligne autonome avec $$

$$ U_\text{eff} = \frac{\hat{U}}{\sqrt{2}}\qquad \text{ou} \qquad\hat{U} = U_\text{eff} \cdot \sqrt{2}$$

Lignes 108-112 dans une ligne avec $ mais sans ligne vide
$U_\text{eff} = \frac{\hat{U}}{\sqrt{2}}\qquad \text{ou} \qquad\hat{U} = U_\text{eff} \cdot \sqrt{2}$

Simulation pour les formules dans le texte courant :

Pour les tensions sinusoïdales, la valeur de crête ou valeur maximale est environ 1,4 fois plus grande que la valeur efficace (voir figure [ref:e_wechselspannung_kenngroessen]). Le calcul exact conduit à une formule simple : $U_{eff} = \frac{\hat{U}}{\sqrt{2}}$ ou $\hat{U} = U_{eff} \cdot \sqrt{2}$

Lorsqu'une tension alternative est indiquée uniquement par la lettre $U$ sans ajout, il s'agit généralement de la valeur efficace. L'exemple le plus connu est notre tension secteur de $\qty{230}{\volt}$ – il s'agit également ici de la valeur efficace. La tension de crête est nettement plus élevée, à savoir : $ \hat{U} = \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{325}{\volt}$.


---
<unit>
Les formules ne doivent pas être affichées en sans-serif. Il est intéressant de constater que celle-ci, malgré un mauvais formatage avec $$ au lieu de $, est centrée. (bien que centrée, elle ne l'est pas vraiment, c'est plutôt un retrait d'environ 1/3 que d'un vrai 1/2)
  
$$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$$
  
</unit>

<unit>
ici, avec $ au lieu de $$. Alors, elle devient serif, mais le retrait reste d'environ 1/3
  
$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$
  
</unit>

<margin>
voici le test pour voir si les formules dans la colonne de droite qui ne sont pas dans une boîte sont correctement centrées (1/2)
en haut avec 1 dollar, en bas avec 2 dollars

Ajout : apparemment, ce n’est pas dû à la boîte. 
  
$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$

$$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$$

</margin>

Ceci est le test pour vérifier si $$ est correctement affiché à gauche

$$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$$

Ceci est le test pour vérifier si $ est correctement affiché à gauche

$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$

Nouveau test où quelque chose est affiché sur la ligne ($ \...) vs ($\...) une formule au-dessus

$ \qty{1}{\hertz} = \frac{1}{\unit{\second}}$


---

**Constatations :**

1.

Les formules doivent être **seules**, c'est-à-dire **individuellement** sur une ligne.
Aucun autre caractère ne doit figurer sur la même ligne. Pas de « et », « ou », signes de ponctuation, etc.
De plus, il doit y avoir une ligne vide avant et après la formule.

Donc
Si deux formules doivent être reliées par exemple par « et », elles doivent figurer sur deux lignes distinctes, chacune avec une ligne vide avant et après.
Si elles doivent être sur une même ligne avec un mot entre elles, cela doit être résolu avec $formule1 \quad \text{ou} \quad formule2£ (pour rendre la notation visible, le dollar a été remplacé par £. Remplacer £ par un dollar, alors la formule sera affichée comme formule.)

2. un ou deux dollars
Deux dollars correspondrait à du vrai LaTeX pour des formules détachées (avec empattements et centrées). Un dollar pour les formules en ligne.
Mais deux dollars ne fonctionne pas du tout ici.
$formule$ donne le résultat souhaité (avec empattements et centré)

**Fin provisoire des constatations**



**Original de 6.28/132**
C'est une formule qui est affichée sur 3 lignes mais qui est très compressée. C'est une formule de « transposition de formule »

$\begin{split} g &= 10 \cdot \log_{10}\left(\left(\frac{U_1}{U_2}\right)^2\right)\\ g &= 10 \cdot 2 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \\ g &= 20 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \end{split}$

Approche de solution pour plus d'espace entre les formules : résolution en 3 formules mais sur une ligne (avec $ avant et après les sous-formules) – ne devrait pas fonctionner

$g &= 10 \cdot \log_{10}\left(\left(\frac{U_1}{U_2}\right)^2\right)\\$ $g &= 10 \cdot 2 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \\$   g &= 20 \cdot \log_{10}\left(\frac{U_1}{U_2}\right)$

Résolution en 3 formules comme d'habitude les unes sous les autres – sans ligne vide (ne devrait pas fonctionner)

$g &= 10 \cdot \log_{10}\left(\left(\frac{U_1}{U_2}\right)^2\right)\\$ 
$g &= 10 \cdot 2 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \\$   
$g &= 20 \cdot \log_{10}\left(\frac{U_1}{U_2}\right)$


Résolution en 3 formules comme d'habitude l'une sous l'autre – avec une ligne vide (devrait fonctionner, mais ne fonctionne pas)

$g &= 10 \cdot \log_{10}\left(\left(\frac{U_1}{U_2}\right)^2\right)\\$ 

$g &= 10 \cdot 2 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \\$   

$g &= 20 \cdot \log_{10}\left(\frac{U_1}{U_2}\right)$



<margin>
Test pour une longue formule en marge

$W = P \cdot t = \frac{U^2}{R} \cdot t = \qty{1}{\watt} \cdot \qty{1}{\hour}= \qty{1}{\watt\hour}$

$E = \frac{\qty{300}{\volt}}{\qty{0,15}{\milli\meter}} = \frac{\qty{300}{\volt}}{\qty{0,00015}{\meter}} = \qty{2000000}{\volt\per\meter} = \qty{2000}{\kilo\volt\per\meter}$

$R_{\mathrm{ges}} = R_1 + R_2 + R_3 + R_4 + \dots$

$R_{\mathrm{ges}} = R_1 + R_2 + R_3 + R_4 + = R_1 + R_2 + R_3 + R_4 +\dots$

$R_{\mathrm{ges}} = R_1 + R_2 + R_3 + R_4 + = R_1 + R_2 + R_3 + R_4 + = R_1 + R_2 + R_3 + R_4 +\dots$

</margin>

---
.
.
.
.
AB

ICI

TEXTE ORIGINAL
% ARK: TODO: Créer et insérer une photo de l'équipe suisse 50Ohm

---

<margin>
[photo:329:n_team:50ohm.de-Team]
[photo:1009:n_team:Symbolbild als Platzhalter für das 50ohm.ch-Team]
</margin>
   
**AB HIER ORIGINALTEXT - BITTE STEHEN LASSEN**

Félicitations ! Tu as maintenant terminé le cours avec succès. Si ce n’est pas encore fait, tu devrais maintenant te préparer spécifiquement à l’examen de radioamateurisme avec une application d’apprentissage ou un entraîneur d’examen. Pour cela, convient par exemple le [Hamradiotrainer](http://www.hamradiotrainer.de/)), où l’on peut charger les questions adaptées à la Suisse. Tu devrais aussi t’inscrire à l’examen le plus rapidement possible, car les dates disponibles sont souvent limitées. Toutes les informations importantes sur l’inscription et le déroulement de l’examen se trouvent sur le [site web de l’OFCOM](https://www.bakom.admin.ch/de/amateurfunk). Après avoir réussi l’examen auprès de l’OFCOM, tu peux ensuite demander ton indicatif d’appel personnel et participer officiellement à l’activité radioamateur.

Ce cours t’a été mis gratuitement à disposition par l’USKA et a été élaboré par de nombreux [collaborateurs et collaboratrices bénévoles du DARC](https://50ohm.de/infos.html#contributors) et adapté aux conditions suisses par des [collaborateurs et collaboratrices bénévoles de l’USKA et de l’IGAFuA](https://50ohm.uska.ch/infos.html#contributors) et rendu disponible dans trois langues nationales. L’USKA est l’organisation suisse de radioamateurisme et représente les intérêts des radioamateurs et radioamatrices auprès des autorités, de la politique et d’autres services de radiocommunication. Une [adhésion à l’USKA](https://uska.ch/de/uska-beitreten/) signifie porter activement ce travail : de la formation et de la promotion de la relève au développement technique, en passant par la sécurisation de nos fréquences et modes de fonctionnement. Celui qui souhaite préserver et développer le radioamateurisme à long terme trouve dans l’USKA la base organisationnelle commune pour cela. Nous serions heureux que tu t’engages à l’avenir dans notre association et que tu fasses avancer la communauté avec nous.

Le moyen le plus simple de prendre contact avec d'autres radioamateurs près de chez toi est de chercher une section USKA. Sur cette [page](https://uska.ch/de/funkamateure/die-uska/sektionen/), tu peux trouver la section USKA (groupe local) la plus proche. Les membres sur place peuvent faciliter tes débuts dans ce loisir et répondre à de nombreuses questions pratiques. Vas donc simplement à un Stamm ou à un Höck d'une section USKA proche !

Dès que tu auras réussi ton examen, une multitude de terrains de jeu passionnants s'ouvriront à toi pour t'épanouir. Des concours (contests) à la construction maison, en passant par la radio d'urgence ou la radio portable et en extérieur – pour n'en citer que quelques-uns – il existe de nombreuses activités avec lesquelles tu pourras t'occuper en tant que radioamateur ou radioamatrice fraîchement diplômé(e). La devise est souvent : *Après l'examen, c'est avant l'examen*, car il reste encore beaucoup à découvrir et à apprendre, bien au-delà de la simple matière d'examen. L'USKA et les sections USKA te soutiennent également à travers différents formats de formation continue et d'échange, comme par exemple des conférences, des cours et l'organisation de concours. De plus, des événements comme la *HAM RADIO* à Friedrichshafen sur le lac de Constance avec plus de 13 000 (en 2026) visiteurs partageant les mêmes intérêts, ou la Surplus Party à Zofingen offrent d'excellentes opportunités d'échange personnel et de découverte de la communauté du radioamateurisme. Une autre belle occasion de rencontrer de nombreux radioamateurs est le USKA HAMFEST.

Nous te souhaitons beaucoup de plaisir avec ton nouveau loisir, au nom de l'*équipe de 50ohm.ch*  

Sandy, HB3YPA et Mathias, HB9FRV
