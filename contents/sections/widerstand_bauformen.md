In den bisherigen Kapiteln haben wir Widerstände immer als perfekte Bauelemente betrachtet. Je nach Bauform, können Widerstände zusätzliche Eigenschaften haben, die für den Einsatz nicht gewünscht sind. Wenn zum Beispiel der Widerstandswert durch Aufwickeln eines Drahts erreicht wird, haben wir eine Spule mit einem Widerstand kombiniert. Für niedere Frequenzen ist das kein Problem, da, wie wir später noch lernen, der Einfluss der Spule von der Frequenz abhängt. Für höhere Frequenzen müssen wir aber andere, ungewendelte, Widerstandsbauformen verwenden, wie zum Beispiel Metall(oxid)schichtwiderstände.

Wenn wir also eine künstliche Antenne oder Dummyload aufbauen möchten, die wir bereits in der Klasse N kennengelernt haben, empfiehlt es sich, ungewendelte Metalloxidschichtwiderstände zu verwenden. Für niedrigere Frequenzen (z. B. $\qty{50}{\mega\hertz}$ oder $\qty{28}{\mega\hertz}$) können jedoch auch Kohleschichtwiderstände verwendet werden. Entscheidend ist vor allem, dass der Widerstand keine Windungen hat, also eine geringe Eigeninduktivität besitzt, und daher nicht als parasitäre Spule wirkt, denn eine solche Induktivität würde den Widerstandswert stark frequenzabhängig machen – genau das ist bei einer Dummyload unerwünscht. Der Widerstand soll unabhängig von der Frequenz stets etwa $\qty{50}{\ohm}$ betragen. Deshalb sollten _keine_ Drahtwiderstände verwendet werden. Auch die Eigenkapazität sollte aus diesem Grund möglichst gering sein. Zudem müssen die eingesetzten Widerstände ausreichend temperaturbeständig sein, da sie die aufgenommene Leistung in Wärme umsetzen.

%EC107 DL
[question:EC107]
%EC104 DL
[question:EC104]

Für die Lösung der folgenden Fragen muss man wissen, dass zehn parallel geschaltete Widerstände mit jeweils $\qty{500}{\ohm}$ zusammen einen Gesamtwiderstand von $\qty{50}{\ohm}$ ergeben. Auf diesen Zusammenhang gehen wir in einem späteren Kapitel noch genauer ein, wenn wir über Reihen- und Parallelschaltungen von Widerständen sprechen.

%EC106
[question:EC106]
%EC105 DL
[question:EC105]
