<margin>
[picture:542:n_digital_voice_repeaternetwork:Réseau de relais pour la voix numérique : Relais DB0FZ avec connexion Internet, hotspot DN9YI et relais DB0HOB avec liaison hertzienne vers DB0FZ]
</margin>

La parole peut également être transmise numériquement, par exemple avec les procédés de transmission DMR, D-Star, C4FM et M17. Selon le procédé, cela peut se faire avec un ordinateur ou avec un appareil radio adapté. Cela permet de communiquer avec des radioamateurs du monde entier via des relais VHF ou UHF interconnectés. Si deux relais ou plus sont interconnectés, les émissions reçues par l’un des relais peuvent être relayées via un réseau, par exemple le HAMNET ou Internet, et réémises sur d’autres stations connectées. Pour accéder à un tel réseau de relais, on peut également faire fonctionner chez soi un soi-disant hotspot. Tant qu’aucune autorisation correspondante pour une station télécommandée n’est obtenue, l’exploitation d’un hotspot ne peut se faire qu’en tant que station avec opérateur présent, c’est-à-dire qu’il faut éteindre l’émetteur lorsqu’il n’est pas surveillé sur place. Sur les ondes courtes, les liaisons vocales numériques sont principalement établies directement, par exemple avec FreeDV.

<webmargin>
| l: Abréviation | X: Procédé de transmission |
| D-STAR | Digital Smart Technologies for Amateur Radio |
| C4FM | Continuous 4-level frequency modulation |
| DMR | Digital Mobile Radio |
| M17 | Procédé de transmission open source |
[table:n_dv_uebertragungsverfahren:Procédés de transmission couramment utilisés pour la radiotéléphonie numérique]
</webmargin>

[question:NE404]

---

Dans la transmission vocale numérique, les signaux vocaux sont convertis en un flux de données avant la transmission. Plusieurs de ces flux de données peuvent également être transmis en succession périodique et rapide. On appelle cela TDMA (Time Division Multiple Access) ou multiplexage temporel. Ainsi, deux liaisons vocales ou plus utilisent quasiment simultanément la même fréquence. Pour un appareil radio, cela signifie qu’il doit constamment basculer rapidement entre l’émission et la réception lorsque la touche PTT est enfoncée, afin de ne pas perdre le rythme.

<margin>
[picture:474:n_digital_voice_tdma:TDMA avec trois liaisons sur une fréquence]
</margin>

<tip>
La plupart des amplificateurs de puissance externes ne peuvent pas basculer aussi rapidement entre l’émission et la réception que nécessaire pour le TDMA. Par conséquent, pour le DMR et d’autres procédés utilisant des créneaux temporels, seuls des amplificateurs de puissance adaptés peuvent être utilisés. Sinon, la fréquence risque d’être occupée non seulement pendant son propre créneau temporel. Cela peut perturber les émissions d’autres stations sur la même fréquence.
</tip>

[question:NE403]

---

Contrairement aux émissions analogiques, où seules la fréquence et le type de modulation doivent généralement être connus pour établir une liaison avec un autre participant, la parole numérique nécessite souvent plus de réglages, par exemple le groupe de conversation, la salle ou le réflecteur pour interconnecter des stations relais, ou le créneau temporel TDMA à utiliser.

<indepth>
Selon le procédé, il peut également y avoir une multitude d’autres réglages, par exemple avec le DMR le code des couleurs, qui permet à plusieurs groupes d’utilisateurs de partager une fréquence sans s’entendre mutuellement. De tels paramètres doivent être correctement réglés sur l’appareil avant le début d’une liaison pour qu’elle puisse s’établir.
</indepth>

[question:NE402]

Outre la radiotéléphonie FM, les procédés numériques DMR, D-Star ou C4FM sont souvent utilisés sur les émetteurs-récepteurs portatifs VHF/UHF et via les stations relais.

[question:NE307]

% TODO: Auf die Tabelle wird nicht eingegangen und sie ist nicht komplett ... 
%<webmargin>
%| l: Verfahren | l: Eigene Kennung | l: Gruppenruf | l: Direktruf | X: Sonstige |
%| M17 | Rufzeichen | - | Rufzeichen | Channel Access Number (CAN), Übertragungsrate (1600 oder 3200 Bit/s) |
%| FreeDV | - | - | - | Mode (1600, 700C, 700D, 700E, 2020) |
%| DMR | DMR-ID | Talkgroup | DMR-ID | Color-Code (1 bis 4, im Amateurfunk meist 1), Zeitschlitz (TS 1 oder TS 2) |
%| C4FM | Rufzeichen | Reflektor | - | |
%| D-Star | Rufzeichen | ? | ? | |
%[table:n_digital_voice_verfahren:Verfahren für Digital Voice und mögliche Einstellungen]
%</webmargin>

<latexonly>
\newpage
</latexonly>
