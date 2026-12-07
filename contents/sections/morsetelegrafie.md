Dans le radioamateurisme également, de nombreux procédés de transmission numériques sont utilisés. Nous en avons déjà discuté un très simple. En télégraphie Morse avec onde entretenue (CW), une porteuse est activée et désactivée selon un certain rythme. Il n'y a donc que deux niveaux, $\qty{0}{\percent}$ et $\qty{100}{\percent}$ de l'amplitude maximale. La transmission est donc digitale.

La télégraphie Morse est le plus ancien procédé de transmission utilisé en radio. Les premiers émetteurs radio ne connaissaient aucune autre méthode. La seule possibilité de transmettre des informations était d'activer et de désactiver brièvement l'émetteur à l'aide d'une touche. Au récepteur, cela s'entend alors comme un son qui s'allume et s'éteint selon le rythme donné.

Pour transmettre différents caractères, c'est-à-dire des lettres, des chiffres et des signes de ponctuation, on utilise le code Morse. Pour chaque caractère, une séquence spécifique de sons courts et longs est définie. Les tableaux [ref:n_morsetelegrafie_morsecode_buchstaben], [ref:n_morsetelegrafie_morsecode_ziffern_satzzeichen] et [ref:n_morsetelegrafie_morsecode_spezial] présentent une partie du code Morse. Un point ([morse:e]) (prononcé : « dit ») représente un son court et un trait ([morse:t]) (prononcé : « dah ») un son long. Le décodage, c'est-à-dire la traduction des sons en caractères au récepteur, se fait avec les oreilles et le cerveau – ou de nos jours aussi avec l'ordinateur.

**Le Morse est une manipulation temporellement définie d'une porteuse. L'information ne naît pas seulement du point et du trait, mais aussi des pauses exactement définies.**

Les rapports temporels du point, du trait et des pauses sont définis comme suit :

* Point = 1 unité de temps
* Trait = 3 unités de temps
* Pause entre les éléments d'un caractère = 1 unité de temps
* Pause entre deux caractères = 3 unités de temps
* Pause entre les mots = 7 unités de temps

La « vitesse » est indiquée en mots par minute [WPM] (Words Per Minute), la référence internationale usuelle étant le mot PARIS.

<webmargin>
En cliquant, le caractère Morse correspondant est émis.

| c: | l: | c: | l: | c: | l: |
|  |  |  |  |  |  |
| A | [morse:a] | K | [morse:k] | U | [morse:u] |
| B | [morse:b] | L | [morse:l] | V | [morse:v] |
| C | [morse:c] | M | [morse:m] | W | [morse:w] |
| D | [morse:d] | N | [morse:n] | X | [morse:x] |
| E | [morse:e] | O | [morse:o] | Y | [morse:y] |
| F | [morse:f] | P | [morse:p] | Z | [morse:z] |
| G | [morse:g] | Q | [morse:q] | Ä | [morse:ä] |
| H | [morse:h] | R | [morse:r] | Ö | [morse:ö] |
| I | [morse:i] | S | [morse:s] | Ü | [morse:ü] |
| J | [morse:j] | T | [morse:t] |  |  |
[table:n_morsetelegrafie_morsecode_buchstaben:Code Morse (lettres)]
</webmargin>

<webmargin>
| c: | l: | c: | l: | c: | l: |
|  |  |  |  |  |  | 
| 0 | [morse:0] | 5 | [morse:5] | / | [morse:/] |
| 1 | [morse:1] | 6 | [morse:6] | . | [morse:.] |
| 2 | [morse:2] | 7 | [morse:7] | , | [morse:,] |
| 3 | [morse:3] | 8 | [morse:8] | ? | [morse:?] |
| 4 | [morse:4] | 9 | [morse:9] | - | [morse:-] |
|  |  |  |  | @ | [morse:@] |
[table:n_morsetelegrafie_morsecode_ziffern_satzzeichen:Code Morse (chiffres et signes de ponctuation)]
</webmargin>

% TODO ARK: Les prosignes bk, sk et irrung ne fonctionnent pas encore sans l'espace gênant. Le programme morse.py dans le générateur doit être remplacé
% par celui indiqué dans l'issue xxx.

<webmargin>
| l: | l: |
|  |  |
| Interruption (BK) | [morse:bk] |
| Séparation à l'intérieur d'un passage (BT,=) | [morse:=] |
| Fin du passage (AR)  | [morse:ar] |
| Fin de l'émission (SK) | [morse:sk] |
| Erreur, confusion | [morse:correction] |
[table:n_morsetelegrafie_morsecode_spezial:Code Morse (caractères spéciaux, sélection)]
</webmargin>

Pendant longtemps, il était obligatoire dans le monde entier que chaque radioamateur passe un examen de Morse avant de pouvoir émettre sur les ondes courtes. Depuis les années 1990, chaque pays peut décider lui-même s'il exige un examen de Morse. Dans la plupart des pays, y compris la Suisse, aucun examen de Morse n'est requis. Bien que des procédés de transmission pour la parole, les images et même la vidéo aient été inventés, la télégraphie Morse est encore pratiquée aujourd'hui en radioamateurisme. Elle a son charme particulier de permettre de communiquer dans le monde entier avec des moyens très simples.

[question:VA304]

Il y a une particularité à prendre en compte dans la conduite des opérations en télégraphie Morse : le choix d'une vitesse appropriée. Les caractères Morse peuvent être émis à des vitesses différentes. Cependant, il faut beaucoup d'entraînement pour pouvoir recevoir des caractères Morse émis rapidement. Il est donc important de veiller à ne pas dépasser les capacités de la station correspondante avec la vitesse. Une bonne règle empirique est de ne pas émettre plus vite que l'autre station et pas plus vite que l'on peut soi-même recevoir. Ainsi, on s'assure que tout le monde peut suivre.

<indepth>
Ce n'est pas un hasard si des caractères Morse courts sont attribués aux lettres fréquentes (n, t, i, ...) et des caractères Morse longs aux lettres rares (x, y, ...).
Cela permet d'économiser du temps lors de la transmission d'un message. On appelle cela aussi la compression de données à la source.
</indepth>

[question:BE117]
[question:BE118]
