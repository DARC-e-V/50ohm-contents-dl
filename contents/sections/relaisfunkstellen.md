Ein Relais ermöglicht eine größere Reichweite als dies bei direkter Verbindung zwischen zwei Amateurfunkstationen oftmals möglich ist. Relais werden meist an exponierten Standorten, z. B. auf Berggipfeln, Hochhäusern, Kirch- und sonstigen Türmen, errichtet. Es gibt auch Relais in Satelliten, die um die Erde kreisen. 

Aufbau und Funktion eines terrestrischen Relais sind im Bild [ref:n_relaisfunkstellen_aufbau] schematisch dargestellt. Senden und Empfangen erfolgt auf unterschiedlichen Frequenzen. Das Zahlenbeispiel stammt vom Relais auf dem Üetliberg.

<margin>
[picture:648:n_relaisfunkstellen_aufbau:Schematische Darstellung einer Relaisfunkstelle mit Nutzern]
</margin>

Ist zum Beispiel ein Berg zwischen zwei Funkstationen, so ist es unmöglich, durch den Berg hindurchzusenden. Ein Relais auf dem Berggipfel ermöglicht es trotzdem, eine Verbindung aufzubauen, da beide Stationen das Relais direkt erreichen können.

Das Bild [ref:nea_linkstrecken_antenne_Pilatus] zeigt die Montage einer Uplink-Antenne auf dem Campus in Windisch für das Relais Pilatus der [UHF-Gruppe](https://hb9uf.ch) der USKA.

</tip>

---

<margin>
[photo:1000:nea_linkstrecken_antenne_Pilatus:Wartungsarbeiten auf dem Campus Windisch,HB9DWW und HB9ZGF bei der Montage der "Echolink" Uplink-Antenne für das Relais Pilatus]
</margin>

---

<law>
Direktlink zur Meldeseite im [eGov](https://www.egov.swiss/de/amateurfunk/spezielle-frequenznutzung-detail)

Merkblatt Amateurfunk des BAKOM: [1.3 Betrieb von unbedienten Stationen](https://www.bakom.admin.ch/dam/de/sd-web/o7l5gAQXyfUB/Merkblatt%20Amateurfunk_DE.pdf#page=4) (Seite 4)
</law>


In der Schweiz dürfen nur Amateurfunkvereine unbediente Stationen, also auch Relais, betreiben.

Amateurfunkvereine, die eine unbediente Station errichten möchten, unterliegen der Meldepflicht an das BAKOM (Registrierung). Diese muss vor der Inbetriebnahme beim BAKOM eingeholt werden.
Um eine störungsfreie Frequenznutzung der unbedienten Anlage sicherzustellen,empfiehlt es sich vorgängig eine Frequenzkoordination durchzuführen. Hierfür können Sie sich an die USKA [Kontakt:](qrg@uska.ch) wenden, die sie auf freiwilliger Basis
%TODO: USKA Link korrigieren 

dabei unterstützt. Danach können Sie die Meldung beim BAKOM über das eGov Portal durchführen.
% Sollte das auf die "einführende Infoseite"?
[question:VN007]



Das Rufzeichen eines Relais beginnt gemäß [Rufzeichenplan](https://50ohm.de/rzp) in der Regel mit DB0, DM0 oder DO0.

%TODO: Rufzeichenplan helvetisieren

Die amtliche Definition von Repeatern liest sich etwas trockener: *"Relaisfunkstelle": eine fernbediente Amateurfunkstelle (auch in Satelliten), die empfangene Amateurfunkaussendungen, Teile davon oder sonstige eingespeiste oder eingespeicherte Signale fern ausgelöst aussendet und dabei zur Erhöhung der Erreichbarkeit von Amateurfunkstellen dient*
Die folgende Frage zu dieser Definition lässt sich aber auch gut im Ausschlussverfahren lösen, wenn man folgendes weiß:
* Relais werden nicht mit persönlichen Rufzeichen betrieben.
* Relais sind üblicherweise nicht ständig besetzt.
* Relais müssen nicht zwingend an geografisch exponierten Standorten betrieben werden.
[question:VD118]
% gibt es dazu eine HB Rechtgrundlage? 

---
% Stimt das mit der "Ablage". Gibt es für die Schweiz eine solche Liste. Stimmen Tabelle NE-4.9.2? 
Relais werden auch als Repeater oder als Relaisfunkstellen bezeichnet. Man kann sie daran erkennen, dass sie regelmäßig ihr Rufzeichen aussenden. 

Ein Relais empfängt auf seiner Eingabefrequenz das Signal einer Amateurfunkstation und sendet es zeitgleich auf seiner Ausgabefrequenz aus. Damit der Sender des Relais den eigenen Empfänger nicht stört, sind Sende- und Empfangsfrequenz in der Regel unterschiedlich. Den Abstand zwischen Sende- und Empfangsfrequenz nennt man Frequenzablage oder auch einfach nur Ablage. Die in Deutschland üblicherweise verwendeten Ablagen findest du in der Tabelle [ref:n_relaisfunkstellen_ablage].

<margin>
| r: Band | X: Ablage |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Frequenzablage]
</margin>

Beispielsweise wird die Frequenz eines $\qty{70}{\centi\meter}$ Relais so angegeben:
* Eingabefrequenz: $\qty{431,275}{\mega\hertz}$
* Ablage: $\qty{+7,600}{\mega\hertz}$
* Ausgabefrequenz: $\qty{438,875}{\mega\hertz}$

[question:BE401]
[question:BE402]
[question:BE403]

<indepth>
Einige Relais arbeiten auch im sogenannten *Crossband-Betrieb*. Das bedeutet: Eine Station sendet und empfängt auf einem Band (z. B. $\qty{70}{\centi\meter}$), eine andere Station auf dem gleichen Relais, aber auf einem anderen Band (z. B. $\qty{2}{\meter}$). Die Relaissteuerung vermittelt die Gespräche auf die beiden Bänder. Es kann auch eine Umsetzung der Sendeart erfolgen, beispielsweise von SSB auf FM.
</indepth>

Ein Relais, das nicht Sprache sondern Daten übermittelt, wird Digipeater genannt. Ein Digipeater ist in der Lage, Datenpakete zu empfangen und wieder auszusenden. Hierbei ist die Besonderheit, dass die Aussendung nur in Teilen oder zeitversetzt geschehen kann. Ebenso können Datenpakete wiederholt oder einzelne Datenfelder geändert werden.

[question:NF118]

---

Bevor man über ein Relais den Funkbetrieb aufnehmen kann, muss man seine technischen Besonderheiten und Parameter kennen. Für bestimmte Relais sind zusätzlich zur Frequenz noch weitere Einstellungen am eigenen Transceiver notwendig, um einen störungsfreien Betrieb zu gewährleisten. Neben analogem FM (Frequenzmodulation) werden noch digitale Verfahren, wie zum Beispiel DMR und D-Star, als Sprachübertragungsverfahren genutzt.

<tip>
Informationen zu Relais sowie den technischen Parametern und Besonderheiten erhält man vom nächstgelegenen DARC-Ortsverband, der relaisverantwortlichen Person oder aus dem Internet.
</tip>
% Wo erhält man die in der Schweiz? USKA? https://uska.ch/bandplan/ (Achtung Umbau USKA Webseite September 26)
[question:NE309]
[question:NE308]

Eine wichtige Einstellung ist die Kanalbandbreite bei FM-Betrieb. Wir erinnern uns: Die Bandbreite gibt an, wieviel "Platz" man im Frequenzspektrum mit der Aussendung belegt. Hier gibt es einerseits das Wide-FM, die Bandbreite beträgt hier $\qty{25}{\kilo\hertz}$ und wird am Display beispielsweise als *FM-W* angezeigt. Andererseits gibt es das Schmalband-FM (Narrow-FM), welches eine Bandbreite von nur $\qty{12,5}{\kilo\hertz}$ belegt und z. B. am Funkgerät als *FM-N* dargestellt wird. Viele Repeater mögen es gar nicht, wenn die Signale zu breit sind. Denn dadurch können verzerrte Signale entstehen und benachbarte Relaisfrequenzen gestört werden.
% Zusätzliche Erklärung für 25kHz nötig. FRV wollte die Frage unbedingt.
[question:BE407]
[question:BE417]

Der Funkbetrieb über fernbediente Amateurfunkstellen ist grundsätzlich allen Funkamateuren mit zugeteiltem Rufzeichen zu gestatten. Zur Sicherstellung eines störungsfreien Betriebs kann der Betreiber allerdings andere Funkamateure von der Nutzung der Amateurfunkstelle ausschließen. 
%Die BNetzA ist hiervon zu unterrichten.
[question:VD504]
% Gibt es eine HB Rechtsgrundlage? Text stehen lassen soweit sinnvoll?

Bei Funkbetrieb über Relaisstationen sollten die Durchgänge möglichst kurz gehalten werden, damit mobile und portable Stationen das Relais leichter nutzen können, insbesondere, wenn sie sich nur kurzzeitig im Empfangsbereich befinden. Zwischen den Durchgängen sollte man eine Pause einhalten, um weiteren Stationen eine Möglichkeit zu geben, sich reinzumelden.

[question:BE406]
[question:BE404]

Bei einer gleichzeitigen Spracheingabe zweier unterschiedlicher Stationen wird die Aussendung des Relais bis zur Unlesbarkeit gestört. Um dieses sogenannte *Doppeln* zu vermeiden, sollte stets eine ordentliche Übergabe zwischen den Repeaternutzern erfolgen. Das bedeutet auch, erst dann mit der Aussendung zu beginnen, wenn die vorherige Station ihre Aussendung beendet hat.

---
<indepth>
Ordentliche Übergabe erklären
</indepth>
%Todo Margin-Box sinnvoll füllen

[question:NE310]
[question:BE405]


Eine Besonderheit gibt es bei der Beurteilung einer Funkverbindung über eine Relaisfunkstation. Da die Signalstärke, mit der man den Funkpartner empfängt, die Signalstärke der Relaisstation ist und nicht die Signalstärke des Funkpartners, verzichtet man auf deren Angabe. Im Rapport wird nur die Lesbarkeit (R) beurteilt.

---
<indepth>
Rapport auf Relais mit Beispiel erklären.
</indepth>
%Todo Margin-Box sinnvoll füllen

[question:BE408]


In der bereits besprochenen Anlage 1 der AFuV finden sich auch Vorgaben für die Sendeleistungen von Relaisstationen. Oberhalb von 30 MHz darf eine automatisch arbeitende Station mit maximal 50 W ERP betrieben werden.
[question:VD503]
% Gibt es eine HB Rechtsgrundlage? 

% Den Titel von Relaisfunkstelle auf Relais geändert.
% Weitere Vorkommen von Relaisfunkstelle auf Relais geändert.
% TODO für Helvetisierung des Rufzeichenplans eingefügt. 
