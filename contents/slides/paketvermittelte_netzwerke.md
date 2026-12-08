* Le HAMNET, le réseau réservé aux radioamateurs, est basé sur le protocole Internet (IP).
* C'est pourquoi on peut utiliser le HAMNET avec le même logiciel que celui utilisé pour Internet.
* Dans le cas le plus simple, il s'agit d'un navigateur web.

---

* Le protocole Internet (IP) attribue des adresses IP aux ordinateurs participants afin qu'ils puissent se joindre mutuellement.
* Les adresses IP s'écrivent sous la forme de quatre nombres décimaux séparés par un point. Exemple : 141.17.5.18
* Chaque nombre décimal a une longueur de 8 bits, c'est pourquoi le nombre maximal possible est 255 (binaire : 11111111).

<note>
Il existe les versions IPv4 et IPv6. Nous nous intéressons ici à la version 4.
</note>

---

* Les adresses IP sont divisées en une partie réseau et une partie hôte.
* Pour tous les ordinateurs situés dans le même réseau, le début des adresses IP est identique ; ce début est appelé partie réseau.
* La partie réseau est de taille variable, selon le nombre d'ordinateurs (hôtes) que l'on souhaite gérer dans le réseau.

---

Exemples :

     *10*.100.234.22 (petite partie réseau, grande partie hôte)
     
     *192.168.1*.252 (grande partie réseau, petite partie hôte)
     

---

[picture:699:netzmaske:Adresse IPv4 et masque de sous-réseau en notation décimale et binaire]

* Un masque de sous-réseau indique la division d'une adresse IP en partie réseau et partie hôte, en représentant tous les bits de la partie réseau par des 1.

---

* Il existe deux façons de l'écrire, exemple pour une partie réseau de 24 :
* 255.255.255.0, ce qui en binaire est 11111111.11111111.11111111.00000000.
* La notation avec la barre oblique, par exemple 192.168.111.90/24

<note>
Le nombre après la barre oblique indique le nombre de bits à 1 dans le masque de sous-réseau.
</note>

---

[picture:706:netzwerk:Extrait d'une infrastructure réseau]

* Les appareils réseau ne peuvent communiquer directement entre eux qu'au sein de leur propre réseau local.

--- data-transition="none"

[picture:706:netzwerk:Extrait d'une infrastructure réseau]

* Ils le reconnaissent car, à partir de leur propre adresse IP et de leur masque de sous-réseau, ils obtiennent la même partie réseau que leur partenaire.

--- data-transition="none"

[picture:706:netzwerk:Extrait d'une infrastructure réseau]

* Dans tous les autres cas, ils envoient les données à un routeur. Il s'agit d'une station intermédiaire qui relie deux réseaux ou plus pour acheminer les paquets de données.

---
[question:EE412]

---
[question:EE414]

---
[question:EE413]
