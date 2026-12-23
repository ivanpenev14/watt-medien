# Faktencheck Video 21 «Der Transformator: Warum brummt der Trafo?»

Stand: 23.12.2026. Alle Zahlen im Sprechtext stehen hier mit Quelle oder Rechnung. Quellen am 23.12.2026 abgerufen.

## Formeln (idealer Transformator)

- Übersetzung: U1 / U2 = N1 / N2. Jede Windung um denselben Kern bekommt dieselbe Spannung (Volt pro Windung).
- Leistung: P1 = P2 (ohne Verluste), mit P = U · I folgt I1 / I2 = N2 / N1.
- Induktion (Video 18): Nur ein Magnetfeld, das sich ändert, erzeugt in einer Spule eine Spannung. Darum Wechselspannung.

## Quellenwerte

| Aussage im Film | Wert im Film | Quelle | Wert in der Quelle |
|---|---|---|---|
| Brummen kommt von der Magnetostriktion im Eisenkern | «Der Eisenkern ändert im Magnetfeld ein winziges bisschen seine Form» | Wikipedia «Netzbrummen», «Magnetostriktion»; Uni Stuttgart (Beltle, ETG 2014) | Magnetostriktion in den Kernblechen und Lorentzkräfte als Hauptursachen der Schwingung |
| Brummton hat die doppelte Netzfrequenz | 50 Hz im Netz, 100 Hz Ton | Wikipedia «Netzbrummen»; Uni Stuttgart | «tritt mit der doppelten Netzfrequenz auf, da die mechanischen Kräfte bei jeder Halbschwingung in dieselbe Richtung wirken»; Grundfrequenz 100 Hz, dazu Vielfache |
| Mittelspannung an der Trafostation | «zum Beispiel zwanzigtausend Volt» | Wikipedia «Mittelspannungsnetz», «Transformatorenstation»; Swissgrid Netzebenen; ElWG § 106 (AT) | DE: üblich 10 kV oder 20 kV, seltener 30 kV. CH: Netzebene 5 = 1 kV bis 36 kV (z. B. 16 kV bei Axpo). AT: Netzebene 5 über 1 kV bis 36 kV. 20 kV ist ein Beispielwert, im Bild als «zum Beispiel» markiert |
| Niederspannung der Trafostation | 400 V, daraus 230 V an der Steckdose | Wikipedia «Transformatorenstation» | «auf die in Niederspannungsnetzen verwendeten 400/230 V» |
| Klingeltrafo | 230 V auf 12 V, 2 A | ABB (Klingeltrafos für die Hutschiene); Schneider Electric A9A15215; Wikipedia «Klingeltransformator» | ABB: 230 V auf 8 V, 12 V oder 24 V (SELV). Schneider: bis 25 VA / 2 A, 230 V auf 12 V / 24 V. Bemessungs-Ausgangsspannung laut Norm höchstens 24 V |
| Schaltfrequenz im Ladegerät | «zehntausende bis hunderttausende Male pro Sekunde» | Wikipedia «Netzteil», «Schaltnetzteil» | «einige 10 kHz bis einige 100 kHz»; Arbeitsfrequenz «typisch 15…300 kHz» |
| Höhere Frequenz, kleinerer Kern | «Je höher die Frequenz, desto kleiner darf der Kern sein» | Wikipedia «Schaltnetzteil», «Transformator» | Masse des Trafos kann bei höherer Frequenz für gleiche Leistung deutlich verringert werden (Beispiel dort: 4000 W, 50 Hz etwa 25 kg, 125 kHz nur 0,47 kg) |
| Alte Steckernetzteile mit 50-Hz-Trafo groß und schwer | ohne Zahl | Wikipedia «Netzteil» | Trafonetzteile «deutlich schwerer»; Bild: 20-W-Schaltnetzteil neben konventionellem 3,6-W-Steckernetzteil. «Heute werden alle Steckernetzteile als Schaltnetzteile ausgeführt» |
| Ladegerät mit 20 W | Beispielgröße | Wikipedia «Netzteil» (Bild), übliche USB-C-Ladegeräte | 20 W |
| Trafo trennt Gerät und Netz | «keine leitende Verbindung» | Wikipedia «Schaltnetzteil» | Ferritkerntransformator für «Spannungstransformation und galvanische Trennung von Ausgangs- und Eingangsseite» |
| Wirkungsgrad großer Transformatoren | «über neunundneunzig Prozent» | Wikipedia «Transformator»; Verordnung (EU) Nr. 548/2014, Tabelle I.1 | «Transformatoren hoher Nennleistung haben Wirkungsgrade von mehr als 99 %». Rechnung mit den Höchstverlusten der EU-Verordnung, Stufe 2, 630 kVA: 4600 W + 540 W = 5140 W, also 630 / 635,14 = 99,2 % bei Nennlast |
| Kleine Trafos haben spürbare Verluste | «etwas Energie verloren, als Wärme im Kupfer und im Eisen» | Wikipedia «Transformator» | Kleintransformatoren (100 VA) um 80 % |
| Trafo an Gleichspannung | keine Spannung am Ausgang, Strom nur vom Drahtwiderstand begrenzt, Wicklung wird heiß | Induktionsgesetz (Video 18); Wikibooks «Physikalische Grundlagen von Transformatoren»; TU Dresden Praktikum «Transformator» | Bei Gleichspannung gibt es nach dem Einschalten keine Flussänderung, also keine induzierte Spannung; der Strom ist dann U / R der Wicklung. Gemeint ist eine Gleichspannung in der Höhe der Nennspannung, darum im Text «Bei gleicher Spannung» |
| Hohe Spannung für weite Strecken | kleiner Strom, weniger Wärmeverlust in der Leitung | Rechnung: Verlust in der Leitung = I² · R | folgt aus P = U · I |
| Ventile einer Gartenbewässerung mit 24 V | Aufgabe, 230 V / 24 V | Gardena Bewässerungsventil 24 V (Art. 1278-20) | Ventile für 24 V; Windungszahlen der Aufgabe sind erfunden |

Links:
- Netzbrummen: https://de.wikipedia.org/wiki/Netzbrummen
- Magnetostriktion: https://de.wikipedia.org/wiki/Magnetostriktion
- Uni Stuttgart, Schwingungsmessungen an Leistungstransformatoren: https://www.ieh.uni-stuttgart.de/dokumente/publikationen/2014_Beltle_ETG_Berlin_Schwingungsmessungen_an_Leistungstransformatoren.pdf
- wissenschaft.de, «Was Trafos brummen lässt»: https://wissenschaft.de/artikel/was-trafos-brummen-laesst
- Mittelspannungsnetz: https://de.wikipedia.org/wiki/Mittelspannungsnetz
- Transformatorenstation: https://de.wikipedia.org/wiki/Transformatorenstation
- Swissgrid, Netzebenen: https://www.swissgrid.ch/de/home/operation/power-grid/grid-levels.html
- Axpo, Technische Anschlussbedingungen (16 kV): https://www-prod.axpo.com/content/dam/axpo19/ch/files-ch/business/grid-solutions/20240701_TAB_Axpo_V1.3.1_inkl_Anhang.pdf
- Österreich, ElWG § 106 (Netzebenen): https://www.jusline.at/gesetz/elwg/paragraf/106.pdf
- ABB Klingeltrafos: https://new.abb.com/low-voltage/de/produkte/installationsgeraete/befehls-und-meldegeraete/klingeltrafos
- Schneider Electric Klingeltrafo 12 V / 24 V, 2 A: https://www.bueromarkt-ag.de/klingeltrafo_schneider-electric_ac_hutschienenmontage,p-a9a15215.html
- Klingeltransformator: https://de.wikipedia.org/wiki/Klingeltransformator
- Netzteil: https://de.wikipedia.org/wiki/Netzteil
- Schaltnetzteil: https://de.wikipedia.org/wiki/Schaltnetzteil
- Transformator: https://de.wikipedia.org/wiki/Transformator
- Verordnung (EU) Nr. 548/2014, Tabelle I.1: https://www.legislation.gov.uk/eur/2014/548/adopted/data.html
- Wikibooks: https://de.wikibooks.org/wiki/Physikalische_Grundlagen_von_Transformatoren
- TU Dresden, Praktikum Transformator: https://redundancy.webcms.tu-dresden.de/mn/physik/ressourcen/dateien/studium/lehrveranstaltungen/praktika/pdf/TR.pdf
- Gardena Bewässerungsventil 24 V: https://www.bauhaus.info/sprinklersysteme/gardena-bewaesserungsventil-24-v/p/16183581

## Rechnungen

1. Klingeltrafo: 230 V / 1150 Windungen = 0,2 V pro Windung. 12 V / 0,2 V = 60 Windungen. Probe: 1150 / 60 = 19,17 = 230 / 12.
2. Trafostation: 20 000 V / 400 V = 50, also «ein Fünfzigstel». Der Film nennt hier nur das Verhältnis der Spannungen, kein Windungsverhältnis (bei Drehstromtransformatoren hängt es von der Schaltgruppe ab).
3. Leistung Klingeltrafo: 12 V · 2 A = 24 W. Primär: 24 W / 230 V = 0,104 A, also «rund null Komma eins Ampere». Probe: 2 A · 60 / 1150 = 0,104 A.
4. Aufgabe: N2 = N1 · U2 / U1 = 920 · 24 / 230 = 96 Windungen. Probe: 920 / 96 = 9,58 = 230 / 24.
5. Typischer Fehler: 920 · 230 / 24 = 8817 Windungen («über achttausend»). Damit wäre U2 = 230 V · 8817 / 920 = 2204 V («über zweitausend Volt»).
6. Brummen: 50 Schwingungen pro Sekunde, zwei Verformungen je Schwingung, also 100 pro Sekunde = 100 Hz.
7. Netzfrequenz: 50 Hz heißt 50 volle Schwingungen pro Sekunde («schwingt fünfzigmal pro Sekunde hin und her»), die Richtung wechselt dabei hundertmal.

## Was der Film nicht behauptet

- Keine feste Mittelspannung für ein Land: 20 000 V ist ein Beispiel, im Bild markiert.
- Keine Gewichtsangabe für alte Netzteile oder Ladegeräte (keine belastbare Quelle für ein einzelnes Gerät), nur «groß und schwer» gegen «passt in jede Hosentasche».
- Keine Zahl zur Größe der Magnetostriktion und keine Aussage, ob der Kern länger oder kürzer wird (hängt vom Werkstoff ab), darum «ändert seine Form».
- Der Klingeltrafo wird als idealer Transformator gerechnet; ein echter kleiner Trafo hat spürbare Verluste, und seine Leerlaufspannung liegt über der Nennspannung.
- Das Brummen hat neben 100 Hz auch Obertöne (200 Hz, 300 Hz); der Film nennt nur den Grundton. Der Ton unter Szene 1 und 8 ist synthetisch (100 Hz mit Obertönen).
- «Solange der Kasten brummt, steht er unter Spannung»: Der Kern wird von der anliegenden Spannung magnetisiert, auch ohne Last. Umgekehrt heißt Stille nicht, dass die Anlage spannungsfrei ist; das sagt der Film nicht.
