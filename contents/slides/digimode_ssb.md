%ARK: Grundhelvetisierung durchgeführt 

## Bande passante des modes numériques

* Contrairement à la parole, de nombreux modes numériques nécessitent moins de bande passante
* Par exemple, BPSK31 avec $\qty{31,25}{\hertz}$ ou FT8 avec $\qty{50}{\hertz}$
* Les tons générés sont modulés en BLU
* La bande passante du signal émis reste ainsi la même

---
[question:EE403]
---
[question:EE402]
--- style="font-size: smaller;"

## Réception des modes numériques

<left>
* Lors de la réception en BLU, plusieurs modes numériques à bande étroite peuvent être reçus dans la bande passante habituelle de $\qty{2,4}{\kilo\hertz}$
* FT8 : $\frac{\qty{2400}{\hertz}}{\qty{50}{\hertz}}$ = max. $\num{48}$ signaux
* BPSK31 : $\frac{\qty{2400}{\hertz}}{\qty{31,25}{\hertz}}$ = max. $\num{76}$ signaux
* Sur l'ordinateur, le signal du mode numérique souhaité est ensuite sélectionné
</left>
<right>
[picture:718:e_digimode_ssb_ft8_wasserfall:Diagramme en cascade de la réception de plusieurs signaux de modes numériques dans la largeur de bande SSB de $\qty{2,4}{\kilo\hertz}$. Chaque colonne est la transmission d'un signal différent]
</right>

---
[question:EE404]

---
## SSTV

<left>
* La *Slow-Scan Television* est la transmission d'images fixes par modes numériques
* Transmission d'images ligne par ligne
* Différentes méthodes avec différentes résolutions et vitesses de transmission
* Bande passante inférieure à $\qty{3}{\kilo\hertz}$ et utilisable dans les bandes des ondes courtes
</left>
<right>
[photo:84:e_digimode_ssb_sstv:Confirmation d'une connexion SSTV de F1BIB par ON1GA avec le RST 575 et en plus l'image initialement reçue]
</right>

---
## ATV
* La *Amateur Television* est la transmission d'images animées
* Nécessite plusieurs MHz de bande passante ($\qty{6}{\mega\hertz}$ et plus)
* C'est pourquoi elle n'est utilisable qu'à partir de la bande des $\qty{70}{\centi\meter}$ et au-dessus

---
[question:EE415]
