Dans de nombreux domaines de la technique des hautes fréquences, les rapports de puissance jouent un rôle important, par exemple pour le gain d’une antenne ou d’un amplificateur, ou pour l’atténuation d’un câble. Jusqu’à présent, nous avons décrit ces relations sous forme de facteurs simples, par exemple : « L’antenne a un gain d’un facteur $2$ ».

Ces rapports peuvent prendre des valeurs numériques très grandes ou très petites. Par exemple, un récepteur d’ondes courtes possède un facteur de gain total de $\num{1000000000000}$, c’est-à-dire un 1 suivi de douze zéros. Avec de tels nombres, les calculs deviennent rapidement confus, et on se met inévitablement à compter les zéros.

Pour simplifier, il existe cependant un outil mathématique pour ce « comptage de zéros » : les logarithmes. Avec leur aide, on peut aussi transformer des multiplications en additions et des divisions en soustractions. Cela rend les calculs avec de grands nombres très simples.

---

Il est donc devenu courant d’exprimer les rapports de puissance sur une échelle logarithmique.
Le logarithme est l’opération inverse de l’élévation à une puissance. En radioamateurisme, nous utilisons généralement le logarithme décimal (« logarithme en base dix ») de base $10$ :

---

$a =\log_{10} (b) \qquad \text{si} \qquad b=10^{a}$

Le logarithme de $100$ vaut $\log_{10}(100)=2$, car $10^2 = 100$. Autrement dit : le nombre $100$ possède deux zéros.

<attention>
Une valeur en dB exprime un rapport de puissance ou de tension.

- Une valeur en dB positive signifie un gain, une amplification.  
  Exemples : amplificateur, antenne à directivité.

- Une valeur en dB négative signifie une perte, une atténuation.
  Exemples : câble coaxial, liaison radio vers un satellite.
</attention>

<warning>
Une calculatrice scientifique propose, outre le logarithme décimal (marqué $\lg$ ou $\log$), aussi le logarithme naturel *$\ln$*, qui a pour base le nombre d’Euler *$e=\num{2,7182818}\dots$*. Ne pas les confondre !
</warning>

<margin>
| c:dB | c:≈ Rapport de puissance |
| $0$ | $1$ |
| $1,5$ | $\sqrt{2} = 1,41$ |
| $2,15$ | $1,64$ |
| $3$ | $2$ |
| $5$ | $\sqrt{10} = 3,16$ |
| $6$ | $4$ |
| $10$ | $10$ |
| $20$ | $100$ |
[table:e_dezibel_leistungsverhältnisse:Rapports de puissance importants en $\unit{\dB}$]
</margin>

Le *bel* ($\unit{\bel}$) est dérivé du logarithme décimal. Le nom honore l’enseignant américain pour sourds et pionnier du téléphone, *Alexander Graham Bell*. Dans l’exemple ci-dessus, nous aurions aussi pu écrire :

$\log_{10}(b)=\qty{a}{\bel}$

En général, on utilise plutôt le *décibel* (symbole d’unité $\unit{\dB}$), c’est-à-dire le dixième d’un bel :

$10 \cdot \log_{10}(b) = \qty{a}{\dB}$

---

Le recueil de formules donne la formule suivante pour convertir un rapport de puissance :

$g = 10\cdot \log_{10}\left(\frac{P_2}{P_1}\right)\unit{\dB}$

Où $P_1$ correspond à la puissance d’entrée et $P_2$ à la puissance de sortie. Supposons maintenant que nous ayons un amplificateur qui amplifie la puissance d’entrée $P_1=\qty{50}{\watt}$ en $P_2=\qty{100}{\watt}$, c’est-à-dire le double. Selon notre formule, on obtient le facteur de gain suivant en $\unit{\dB}$ :

$g = 10\cdot \log_{10}\left(\frac{\qty{100}{\watt}}{\qty{50}{\watt}}\right)\unit{\dB} = 10\cdot \log_{10}\left(2\right)\unit{\dB} = 10\cdot \qty{0.301}{\dB} \approx \qty{3}{\dB}$

Pour HB3, il suffit dans un premier temps de connaître la valeur en décibels pour le rapport de puissance $2$. Le recueil de formules contient à cet effet un tableau, également présenté dans le tableau [ref:e_dezibel_leistungsverhältnisse]. On peut y lire qu’un rapport de puissance de $2$ correspond à une valeur en décibels de $\qty{3}{\dB}$. Le calcul détaillé avec les valeurs en décibels ne sera traité que dans la section [sec:dezibel_2].

<tip>
Sans calculatrice, on peut estimer les valeurs en décibels qui se terminent par « $0$ » : il suffit de cacher le dernier zéro, le chiffre indique alors le nombre de zéros du facteur de rapport. Exemple : $\qty{30}{\dB} \rightarrow 3 \rightarrow 3~\text{zéros} \rightarrow \text{facteur de rapport}~1000$ !
</tip>

<indepth>
Quelques autres valeurs en décibels peuvent être estimées sans calculatrice à l’aide du tableau suivant :
  
| c:dB | l:Facteur | c:dB | l:Rapport |
| -3 | 0.5 | +3 | 2 |
| -6 | 0.25 | +6 | 4 |
| -10 | 1/10 | +10 | 10 |
| -20 | 1/100 | +20 | 100 |
| -30 | 1/1000 | +30 | 1000 |
[table:n_db_leistungsangaben:Valeurs en décibels (de puissance) fréquemment utilisées]
</indepth>

<tip>
En combinant les valeurs ci-dessus, on peut estimer d’autres valeurs sans calculatrice.
  
| c:Facteur | c:dB | l:Dérivation |
| ×8 | 9 | 3+3+3 |
| ×20 | 13 | 10+3 |
| ×1/8 | -9 | -3-3-3 |
| ×50 | 17 | 20-3 |
| ×3 | 5 | approximativement |
| ×1.25 | 1 | 10-9 |
| ×1.5 | 2 | approximativement |
[table:n_db_beispiele:Exemples en dB]
</tip>

[question:EA107]

Outre l’unité $\unit{dB}$, on rencontre souvent en pratique des indications comme $\unit{\dBi}$, $\unit{\dBm}$, $\unit{\dBW}$ ou $\unit{\dBu}$. Ces suffixes indiquent la grandeur de référence à laquelle se rapporte la valeur en décibels. En particulier pour les antennes, nous rencontrerons les indications $\unit{\dBi}$ et $\unit{\dBd}$ dans le chapitre [sec:antennengewinn]. Les autres grandeurs comme $\unit{\dBm}$ et $\unit{\dBW}$ ne seront nécessaires que dans le chapitre [sec:dezibel_2].