% Le texte explicatif des questions fait constamment référence aux bandes radioamateurs. Premièrement, il s’agit ici de l’application de $f = \frac{c_0}{\lambda}$ et non de « deviner » des fréquences ou des bandes, et deuxièmement, les bandes n’ont pas encore été abordées. Cela vient 4 sections plus tard. Soit on avance la section 2.13 Bande radioamateur, alors on peut laisser ainsi, soit on reformule ici.

Dans la section [sec:formeln_umstellen], nous avons déjà vu comment nous pouvons manipuler la relation entre la fréquence $f$, la longueur d’onde $\lambda$ et la vitesse de la lumière dans l’espace libre $c_0$ 

$f = \frac{c_0}{\lambda}$

ou sous forme d’équation aux grandeurs adaptée

$f[\unit{\mega\hertz}] = \frac{300}{\lambda[\unit{\meter}]}$

pour l’exprimer soit en fonction de la fréquence, soit de la longueur d’onde.

Dans cette section, nous examinons des applications pratiques. Essayez d’abord toujours de trouver la solution par vous-même. C’est pourquoi, contrairement à la présentation habituelle, l’information est placée *après* la question.

[question:EB314]

Pour les premières questions, il s’agit de déterminer la fréquence pour une longueur d’onde donnée. La longueur d’onde est indiquée comme $\qty{80}{\meter}$. La bande radioamateur des $\qty{80}{\meter}$ va de $\qtyrange{3,5}{3,8}{\mega\hertz}$. Les choix de réponse se situent tous dans cette plage, nous devons donc recourir à la calculatrice :

$f[\unit{\mega\hertz}] = \frac{300}{80} = 3,75$

---

[question:EB315]

Dans cette question, la longueur d’onde est donnée en millimètres. Mais la formule nécessite des mètres. $\qty{30}{\milli\meter} = \qty{3}{\centi\meter} = \qty{0,03}{\meter}$. Le résultat peut être calculé avec la calculatrice – ou même de tête.

<attention>
Lorsque vous insérez des valeurs dans une formule, veillez toujours à utiliser les unités de base. Cela signifie que les valeurs doivent éventuellement être converties – par exemple des millimètres en mètres.
Faites bien attention à ne pas perdre de zéros ou à déplacer correctement la virgule.
</attention>

$f[\unit{\mega\hertz}] = \frac{300}{0,03} = \frac{300 \cdot 100}{3} = \num{10000}$

Donc $f=\qty{10}{\giga\hertz}$ est la bonne réponse, car $\qty{1}{\giga\hertz} = 1000 {\mega\hertz}$.

[question:EB316]

C’est encore plus simple de trouver la fréquence correspondant à une longueur d’onde de $\qty{10}{\centi\meter}$. $\qty{10}{\centi\meter} = \qty{0,1}{\meter}$. Donc :

$f[\unit{\mega\hertz}]=\frac{300}{0,1}=3000$

Puisque $\qty{1}{\giga\hertz} = \qty{1000}{\mega\hertz}$, la réponse est : $\qty{3}{\giga\hertz}$.

Pour les questions suivantes, nous exprimons l’équation en fonction de $\lambda$ :

$\lambda[\unit{\meter}] = \frac{300}{f[\unit{\mega\hertz}]}$

[question:EB311]

Cette question peut à nouveau être résolue sans calcul, si l’on connaît les attributions de fréquences pour le radioamateurisme. La bande des $\qty{160}{\meter}$ va en effet de $\qtyrange{1,8}{2}{\mega\hertz}$, $\qty{1,84}{\mega\hertz}$ s’y trouve – donc la réponse ne peut être que $\qty{163}{\meter}$.

[question:EB312]

On cherche maintenant la longueur d’onde correspondant à une fréquence de $\qty{21}{\mega\hertz}$. La bande des $\qty{15}{\meter}$ s’étend de $\qtyrange{21}{21,45}{\mega\hertz}$ – la réponse « $\qty{14,29}{\meter}$ » s’impose comme la bonne, tout en reconnaissant que la bande des $\qty{15}{\meter}$ est en réalité mal nommée. Bande des $\qty{14}{\meter}$ serait en fait plus correcte…

Nous pouvons vérifier par calcul (avec l’équation aux grandeurs adaptée) :

$\lambda[\unit{\meter}] = \frac{300}{21}=14,29$

[question:EB313]

C’est à nouveau très simple pour la dernière question. Quelle longueur d’onde correspond à une fréquence de $\qty{28,5}{\mega\hertz}$ ? Eh bien, la bande des $\qty{10}{\meter}$ s’étend de $\qtyrange{28}{29,5}{\mega\hertz}$, par conséquent la réponse « $\qty{10,5}{\meter}$ » est correcte. La (fausse) réponse $\qty{9,49}{\meter}$ est aussi proche, mais la fréquence correspondante devrait se situer au-dessus de $\qty{30}{\mega\hertz}$.
