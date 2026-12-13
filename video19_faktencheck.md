# Faktencheck Video 19 – Schutzleiter (11.12.2026, Websuche)

| Aussage im Skript | Befund | Quelle |
|---|---|---|
| Gerätekabel: braun = Außenleiter, blau = Neutralleiter, grün-gelb = Schutzleiter | bestätigt (harmonisierte Aderfarben HD 308 S2; in festen Leitungen L auch schwarz/grau, darum „Gerätekabel“) | allgemeiner Normstand, baunetzwissen.de Schutzmaßnahmen |
| Schutzleiter im Gerät nur am Metallgehäuse (Körper) angeschlossen; im Betrieb stromlos | bestätigt (Schutzklasse I) | baunetzwissen.de Schutzklassen |
| PE mit Erde verbunden, „in den meisten Hausinstallationen auch mit dem Neutralleiter des Netzes“ | bestätigt für TN-Systeme (CH, DE, AT überwiegend TN); im TT-System nur über Erder → Formulierung „in den meisten“ | vde-verlag.de Leseproben DIN VDE 0100-410 |
| CH: dritter Stift in der Mitte (Typ 12/13, leicht versetzt); DE/AT: seitliche Schutzkontakte (Bügel/Federn) am Schukostecker; Schuko = Schutzkontakt | bestätigt | esti.admin.ch Info SN 441011; wikipedia.org Schuko; wandernundmehr.at |
| Ohne Schutzleiter: Körperschluss bleibt unbemerkt, Gerät läuft weiter, Gehäuse 230 V gegen Erde | bestätigt (kein Fehlerstromweg ohne PE und ohne Berührung) | baunetzwissen.de Schutzmaßnahmen |
| Körperwiderstand als Rechenwert rund 1000 Ω → 230 V / 1000 Ω = 230 mA | bestätigt als Rechenwert (BGN leitet genau 230 mA ab; real 1000–2500 Ω je nach Übergang) → „Als Rechenwert … rund tausend Ohm“ | vorschriften.bgn-branchenwissen.de ASI 3.10; dguv.de Stromunfall |
| „Schon ab etwa fünfzig Milliampere besteht Lebensgefahr“ | bestätigt (Suva: ab 50 mA lebensgefährlich, hohes Risiko für Kammerflimmern; abhängig von Dauer und Stromweg) | suva.ch Stromschlag; vde-verlag.de Leseprobe |
| Sicherung 13 A (CH üblich) oder 16 A (DE/AT üblich) bemerkt 230 mA nicht; 230 mA ≈ 53 W, „nicht mehr als ein Laptop-Ladegerät“ (Netzteile typ. 45–65 W; seit 13.12. statt Glühlampe, Ivan: zeitgemäße Beispiele) | nachgerechnet (230 V · 0,23 A = 53 W) | – |
| Mit Schutzleiter: Fehlerschleife aus Kupfer, rund 1 Ω oder weniger → 100 A und mehr → Kurzschlussauslösung des LS | plausibel und üblich (Schleifenimpedanzen an Steckdosen typ. 0,3–1,5 Ω); „meist rund ein Ohm oder weniger“ | abb.com Auslösecharakteristiken; hager.com LS-Schalter |
| Abschaltung „nach wenigen Hundertstelsekunden“ (magnetische Schnellauslösung) | bestätigt (unverzögerte Auslösung < 0,1 s, typ. um 10–20 ms) | abb.com Auslösecharakteristiken |
| Norm: höchstens 0,4 s für Steckdosenstromkreise | bestätigt für TN-System 230 V, Endstromkreise bis 32 A (DIN VDE 0100-410 Tab. 41.1; NIN und OVE E 8101 übernehmen HD 60364-4-41); TT: 0,2 s → im Bild „≤ 0,4 s (TN-System)“ | vde-verlag.de Leseproben; viox.com Abschaltzeiten; elektro.net |
| FI vergleicht Außenleiter- und Neutralleiterstrom, löst bei 30 mA Differenz aus | bestätigt (Bemessungsdifferenzstrom 30 mA, Personenschutz) | baunetzwissen.de Schutzmaßnahmen; V9 Faktencheck |
| Schutzklasse II: doppelte oder verstärkte Isolierung, Zeichen Doppelquadrat, flacher Eurostecker ohne Schutzkontakt; Beispiele Föhn, Ladegerät | bestätigt | baunetzwissen.de Schutzklassen; wohnglueck.de |
| Schutzklasse I: Metallgehäuse mit Schutzleiter; Waschmaschine, Kühlschrank, Backofen | bestätigt | baunetzwissen.de Schutzklassen |
| Schutzklasse III: Kleinspannung, höchstens 50 V Wechselspannung (120 V Gleichspannung); Beispiel Modelleisenbahn | bestätigt (SELV/PELV-Grenzen; Spielzeugtrafo als Beispiel genannt) | forum-verlag.com SELV/PELV; baunetzwissen.de |
| Prüfungsaufgabe: 230 V / 1,15 Ω = 200 A; LS B16 löst spätestens bei 5 · 16 A = 80 A unverzögert aus → Abschaltbedingung erfüllt | nachgerechnet; B = 3–5 · In bestätigt | abb.com; viox.com MCB-Typen |
| Typischer Fehler: N und PE verwechseln; beide geerdet, nur N führt Betriebsstrom; PE nie unterbrechen/schalten | bestätigt (Grundsatz DIN VDE 0100-540 / NIN: Schutzleiter nicht schaltbar) | vde-verlag.de |
| Hund: Gehäuse steht bis zur Abschaltung kurz unter Berührungsspannung (im TN etwa halbe Netzspannung), nach ≤ 0,4 s (praktisch ~0,02 s) spannungsfrei | Skript sagt nur „nach einem Wimpernschlag war die Maschine vom Netz“, keine Behauptung „keine Spannung am Hund“ | – |
| Föhn (19-C): Schutzklasse II schützt nicht vor Wasser → „gehört nie an die Badewanne“ | bestätigt (Sicherheitshinweis, vgl. V9) | – |
