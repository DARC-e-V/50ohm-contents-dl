%ARK: Grundhelvetisierung überprüft, Fragen abgeglichen

## Exploitation à distance de stations radio

* Se compose de plusieurs blocs fonctionnels  
* Les appareils modernes intègrent parfois plusieurs blocs  
* Séparation entre l’opérateur et le site distant  

---

### Schéma bloc d’une station à distance

<left>
[picture:501:a_remotebetrieb:Schéma bloc exploitation à distance]
</left>
<right>
* Représentation logique des blocs fonctionnels  
* Commande, connexion réseau, interface distante  
* Émetteur-récepteur et appareils connectés  
</right>

---

#### Ordinateur et partie de commande de l’opérateur (bloc 1)

<left>
[picture:501:a_remotebetrieb:Schéma bloc exploitation à distance]
</left>
<right>
* Convertit les signaux audio et de commande en paquets réseau  
* Les signaux reçus sont rendus audibles et visibles  
</right>

---

#### Réseau

<left>
[picture:501:a_remotebetrieb:Schéma bloc exploitation à distance]
</left>
<right>
* Relie l’opérateur au site distant  
* Utilisation d’Internet possible  
</right>

---

#### Interface distante sur le site distant (bloc 2)

<left>
[picture:501:a_remotebetrieb:Schéma bloc exploitation à distance]
</left>
<right>
* Transforme les paquets réseau en signaux de commande et audio  
* Retransmet les signaux audio reçus vers l’opérateur  
</right>

---

#### Émetteur-récepteur/amplificateur/tuner/rotor d’antenne (bloc 3)

<left>
[picture:501:a_remotebetrieb:Schéma bloc exploitation à distance]
</left>
<right>
* Sont commandés via l’interface distante  
* La rétroaction des commandes s’effectue via le réseau  
</right>

---

[question:AF701]

---

[question:AF702]

---

[question:AF704]

---

[question:AF703]

---

[question:AF705]

---

### Retards dans l’exploitation à distance

* Les temps de réseau et de traitement entraînent des latences  
* Le codage et le décodage des signaux audio provoquent des retards  
* Doit être pris en compte lors de l’exploitation radio  

---

[question:AF709]

---

[question:AF710]

---

### Watchdog pour la surveillance de la station à distance

* Empêche un état non contrôlé en cas de rupture de connexion  
* Échange régulier de paquets de données entre la station et l’opérateur  
* En l’absence de réponse, l’émetteur-récepteur passe dans un état sûr  

---

[question:AF708]

---

### Déconnexion à distance de l’alimentation électrique

* L’émetteur-récepteur peut entrer dans un état indéfini  
* La tension d’alimentation devrait pouvoir être coupée à distance  
* Solution : prise IP pour la commande via le réseau  

---

[question:AF707]

---

### Perturbations dues à l’émetteur-récepteur

* La station à distance peut être perturbée par ses propres signaux  
* Mesures appropriées de suppression des perturbations nécessaires  

---

[question:AF706]
