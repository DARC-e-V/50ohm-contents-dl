
[index:Oberwellen] [index:Harmonische] [index:Nebenaussendungen]

Dans les sections [sec:unerwuenschte_aussendungen_1] et [sec:unerwuenschte_aussendungen_2], nous avons déjà rencontré les émissions indésirables sous forme d'*harmoniques* et de *produits secondaires*. Les harmoniques d'un signal apparaissent toujours lorsque des écarts par rapport à la courbe sinusoïdale idéale se forment et sont toujours des multiples entiers de la fréquence fondamentale, comme illustré dans la figure [ref:a_harmonische].

Une question d'examen en donne un exemple : Si un amplificateur est surmodulé, les pics de l'amplitude du signal sinusoïdal sont limités – ce qui génère des harmoniques.

[question:AJ207]

<margin>
[picture:868:a_harmonische: Harmoniques (Harm.) et produits secondaires (PS)]
</margin>

---

Lorsqu'on considère les multiples de la fréquence fondamentale d'un signal, nous distinguons les termes *harmonique et harmonique supérieure* du signal. Ces deux termes ne diffèrent que par leur définition et leur mode de numérotation. La 1ère harmonique d'un signal est sa fréquence fondamentale elle-même. La 2ème harmonique correspond à la 1ère harmonique supérieure d'un signal, la 3ème harmonique à la 2ème harmonique supérieure d'un signal, et ainsi de suite. Le tableau adjacent [ref:a_harmonische_tabelle] montre la relation.

<margin>
| l: Multiple de la fréquence fondamentale | l: Harmonique | l: Harmonique supérieure |
| $f_0$ | 1 | ~ |
| $2 \cdot f_0$ | 2 | 1 |
| $3 \cdot f_0$ | 3 | 2 |
| $4 \cdot f_0$ | 4 | 3 |
[table:a_harmonische_tabelle:Harmoniques et harmoniques supérieures]
</margin>

---
  
[question:AJ203]
[question:AJ204]

<tip>
La radio FM est la radio analogique classique en ondes ultracourtes (FM). La diffusion des programmes radio s'effectue dans la bande de fréquences de 87,5 à 108 MHz.

En Suisse, la diffusion FM devait initialement être arrêtée fin 2026 ; la SSR a déjà coupé ses émetteurs FM fin 2024. En décembre 2025, le Parlement a cependant décidé de continuer à permettre la diffusion FM. L'OFCOM attribue pour cela de nouvelles concessions de radio FM pour les années 2027 à 2034.
</tip>

Si certaines harmoniques supérieures ou harmoniques d'un signal doivent être supprimées individuellement, cela peut être réalisé, en plus du filtre d'harmoniques classique (passe-bas), par des *circuits bouchons*. Un circuit bouchon supprime au maximum une fréquence précise et laisse passer toutes les autres presque sans entrave.

[question:AJ210]

---

L'OFCOM se réfère aux **Radio Interface Regulations**
**RIR** pour les données techniques à respecter. Le RIR1101 contient les exigences pour les installations de radioamateur. La Suisse s'aligne ici étroitement sur le Règlement des radiocommunications de l'UIT (Annexe 3) et les normes européennes harmonisées (ETSI EN 301 783).
L'atténuation des produits secondaires (*Spurious Emissions*) par rapport à la puissance de la fréquence principale doit respecter les valeurs minimales suivantes.

| **Fréquences**   | **Valeur limite pour les produits secondaires**                     |
| **Jusqu'à 30 MHz**   | Valeur la plus élevée entre −(43 + 10 · log₁₀(PEP)) dBc et −50 dBc |
| **Au-dessus de 30 MHz**  | Valeur la plus élevée entre −(43 + 10 · log₁₀(PEP)) dBc et −70 dBc |

La figure [ref:a_uagw3] représente les valeurs limites autorisées pour deux puissances d'émission différentes.

<margin>
[picture:1139:a_uagw3:Atténuation des harmoniques selon ETSI EN 301 783 pour différentes fréquences et puissances]
</margin>

<indepth>
Le succès des télécommunications modernes repose également sur des normes internationales bien disponibles. Les principales organisations de normalisation sont :

- **I**nternational **T**elecommunication **U**nion (**UIT**)

- **C**onférence **E**uropéenne des Administrations des **P**ostes et des **T**élécommunications (**CEPT**)

- **E**uropean **T**elecommunications **S**tandards **I**nstitute (**ETSI**)

</indepth>

<margin>
**Exemple numérique pour les ondes courtes**

Prenons un émetteur ondes courtes avec une puissance de crête à la modulation (PEP) de **100 W**.
Selon la formule ETSI mentionnée précédemment, on obtient :

$43 + 10 \cdot \log_{10}(100) = 43 + 20 = \qty{63}{\dB}$

La valeur limite est la moins stricte des deux valeurs −63 dBc et −50 dBc, soit **−50 dBc**.
Cela signifie : Le produit secondaire doit être au moins 50 dB en dessous de la puissance de référence.

Converti en puissance absolue :

$P_{\text{secondaire}} = \qty{100}{\watt} \cdot 10^{-50/10} = \qty{1}{\milli\watt}$

**Résultat pratique :**
Pour un émetteur avec 100 W PEP, la valeur limite pour les produits secondaires est de **$\qty{1}{\milli\watt}$**.

**Exercice de calcul**

Calculez le niveau maximal autorisé pour les produits secondaires d'un émetteur QRP ondes courtes avec $\qty{1}{\watt}$ PEP !
Le résultat correct est : $\qty{50}{\micro\watt}$  (-43 dBc)
</margin>

Les émissions indésirables doivent être limitées au minimum possible et ne doivent en aucun cas dépasser la valeur limite pour les produits secondaires. Ces limites s'appliquent tant aux fabricants d'appareils de radioamateur commerciaux qu'aux appareils radio construits soi-même.

Pour la bande des ondes courtes en dessous de $\qty{30}{\mega\hertz}$, les produits secondaires et les harmoniques supérieures doivent être atténués d'au moins $\qty{50}{\dB}$ par rapport au niveau de crête maximal du signal d'émission de l'émetteur (PEP), tant que la puissance des signaux se situe au-dessus d'un niveau de $\qty{50}{\micro\watt}$ (cf. figure [ref:a_uagw1]).

[question:AJ224]

<margin>
[picture:1140:a_uagw1:Atténuation des harmoniques supérieures bande OC]
</margin>

<margin>
[picture:918:a_uagw:Atténuation des harmoniques supérieures bande VHF/UHF/SHF]
</margin>

Pour la bande VHF/UHF/SHF au-dessus de $\qty{30}{\mega\hertz}$, les produits secondaires et les harmoniques supérieures doivent être atténués d'au moins $\qty{70}{\dB}$ par rapport au niveau de crête maximal du signal d'émission de l'émetteur (PEP), tant que la puissance des signaux se situe au-dessus d'un niveau de $\qty{50}{\micro\watt}$ (cf. figure [ref:a_uagw]).

[question:AJ225]

%DARC TODO BILD VON DL1COM EINBAUEN
Avec un analyseur de spectre, une mesure des harmoniques supérieures ou harmoniques (angl. harmonics) peut être effectuée en mode *Spurious Emissions*, comme représenté dans les figures [ref:a_uagw1] et [ref:a_uagw]. L'analyseur de spectre capture automatiquement le niveau de la porteuse ainsi que la suppression des harmoniques et les affiche en plus sur l'écran. Lorsqu'on construit soi-même un appareil, il est crucial de s'assurer par des mesures que les valeurs limites prescrites sont respectées. Un fabricant d'appareils radio commerciaux confirme par la déclaration CE le respect de ces limites, mais il arrive que des appareils individuels ne remplissent pas les exigences – dans de tels cas, l'OFCOM peut interdire leur exploitation, leur importation et leur vente.

Les émissions indésirables ne proviennent pas seulement des harmoniques supérieures, mais peuvent aussi apparaître dans la préparation de fréquence des émetteurs – par exemple par des produits de mélange indésirables, par des fluctuations de la tension d'alimentation ou par une surmodulation du signal BF. Nous allons examiner cela de plus près dans la suite.

Pour supprimer les produits de mélange indésirables – mais aussi les harmoniques supérieures – un filtre passe-bande est souvent utilisé après les mélangeurs. En particulier pour les émetteurs monobande ainsi que pour les appareils destinés aux bandes VHF, UHF et SHF, des filtres passe-bande sont utilisés à la place des filtres passe-bas classiques pour harmoniques. Pour ces appareils radio, des composantes de signal doivent souvent aussi être supprimées, qui apparaissent déjà lors de la préparation du signal d'émission et peuvent même se situer en dessous de la fréquence d'émission proprement dite.

[question:AJ211]
[question:AJ209]
[question:AJ208]

Les émissions indésirables peuvent aussi se trouver à proximité immédiate du signal d'émission. Celles-ci sont difficiles ou impossibles à supprimer par l'utilisation de filtres et devraient donc être efficacement supprimées dès le début de la préparation du signal par des mesures appropriées. De tels *produits secondaires*, ou aussi appelés *produits secondaires* (en langage courant également désignés par « splatter »), qui élargissent involontairement le signal d'émission, sont souvent générés par un réglage trop élevé de l'amplificateur de microphone d'un émetteur. Cela déforme le signal BF, ce qui entraîne des produits secondaires indésirables. La figure [ref:a_harmonische] montre les produits secondaires.

[question:AJ219]

Des émissions indésirables peuvent aussi être générées par une tension d'alimentation insuffisamment stabilisée des étages finals d'émetteur. Par exemple, une alimentation mal filtrée ou stabilisée (avec une tension de ronflement) du côté de la tension d'alimentation peut entraîner des émissions AM de l'étage final. Des couplages de signaux BF sur le côté de l'alimentation secteur d'un émetteur peuvent aussi conduire à des émissions AM correspondantes. Cela est souvent perceptible sur les émissions CW comme une porteuse/tonalité « ronflante », notamment sur les émetteurs plus anciens.

[question:AJ222]
[question:AJ223]
