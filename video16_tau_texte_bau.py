"""video16_texte.json, Fassung Kamerablitz mit zeitgemäßen Beispielen (Ivan 13.12.). Aufruf: python3 texte_bau.py "0:00,0:20,..." ziel.json"""
import json, sys
S = "/tmp/claude-0/-home-user-watt-medien/afb97dcc-89c7-5106-910d-2d2893b62b8d/scratchpad"
alt = json.load(open(S + "/v16/neu/video16_alt.json"))
k = sys.argv[1].split(",")
namen = ["Wie macht ein Blitz aus 3 Volt einen Lichtblitz", "Was ein Kondensator ist und wo er steckt",
         "Kapazität, der Luftkessel", "Laden: Zeitkonstante τ = R · C, warum 5 τ", "Entladen, Energie, Entladen vor Arbeiten",
         "Netzteil, Fotoblitz, Rollladenmotor, Reihe und parallel", "Prüfungsaufgabe: τ, Entladezeit, Energie",
         "Typischer Fehler, Auflösung: der Elko im Blitzgerät, Blitz heute, Zusammenfassung"]
kapitel = "\n".join(f"{a} {b}" for a, b in zip(k, namen))
L = alt["lang"]
L["datum"] = "2026-12-11 16:00"
L["thumbnail_b"] = "video16_thumbnail_b.png"
L["titel"] = "3 Volt Batterie, aber ein Blitz mit über 300 Volt? Der Kondensator einfach erklärt | Watt?!"
L["beschreibung"] = "\n\n".join([
 "Klick, und für eine tausendstel Sekunde ist das ganze Zimmer taghell.",
 "Im Blitzgerät stecken nur zwei kleine Batterien mit zusammen 3 Volt. Die Blitzröhre braucht aber über 300 Volt und für diesen Moment mehr Leistung als drei Wasserkocher. Woher kommt diese Kraft?",
 "In diesem Video lernst du den Kondensator: einen Speicher für elektrische Ladung, den man langsam füllt und der alles auf einmal wieder abgeben kann. Du findest ihn im Kamerablitz, im Netzteil und im Rollladenmotor.",
 "Du siehst, was Kapazität bedeutet, wie Laden und Entladen mit der Zeitkonstante τ = R · C ablaufen, wie viel Energie in einem Kondensator steckt, und wie aus 3 Volt ein Blitz wird.",
 "Passt zu: Elektroniker/in Lernfeld 1 und 3 (DE) · Elektroinstallateur/in EFZ (CH) · Elektrotechnik (AT) · Grundlagen der Elektrotechnik (Studium)",
 "Kapitel\n" + kapitel,
 "Merke: Ein Kondensator speichert Ladung. Die Kapazität C (Farad) sagt, wie viel Ladung bei welcher Spannung hineinpasst.",
 "Laden und Entladen: τ = R · C. Nach 1 τ sind 63 % erreicht, in jedem weiteren τ wieder 63 % vom Rest: 86 %, 95 %, 98 %, über 99 %. Deshalb die Faustregel: nach 5 τ ist der Kondensator voll bzw. leer.",
 "Energie: W = ½ · C · U². Beispiel Netzteil: 470 µF an 325 V sind fast 25 J. Beispiel Blitzgerät: 120 µF an 330 V sind rund 6,5 J, in einer tausendstel Sekunde abgegeben über 6 kW.",
 "Und heute? Kamerablitze und Studioblitze arbeiten weiter mit Blitzröhre und Kondensator. Im Handy blitzt eine LED: ohne Hochspannung, aber viel schwächer.",
 "Vor jeder Arbeit an Geräten mit Kondensatoren: ausschalten und sichern, warten, mit dem Voltmeter am Kondensator nachmessen, erst dann anfassen. Entladen immer über einen Widerstand, nie mit dem Schraubenzieher.",
 "Rechenbeispiel: 2200 µF über 1,2 kΩ entladen: τ = 2,64 s, praktisch leer nach rund 13 s; Energie bei 12 V: 0,16 J.",
 "Vorheriges Video: Brückenschaltung\nNächstes Video: Wechselstrom 50 Hz (ab 15.12.)",
 "Hinweis: Werte im Video sind typische Beispielwerte. Blitzgeräte nicht öffnen, der Elko kann noch lange geladen sein.",
 "#elektrotechnik #kondensator #azubi"])
L["tiktok_text"] = "\n\n".join([
 "Im Blitzgerät stecken nur zwei Batterien mit 3 Volt. Die Blitzröhre braucht aber über 300 Volt. Woher kommt diese Kraft?",
 "Die Antwort ist ein Kondensator: Er wird langsam gefüllt und gibt alles auf einmal ab.",
 "Was Kapazität bedeutet, wie Laden und Entladen mit τ = R · C ablaufen, und wie viel Energie im Blitz steckt.",
 "Mit Prüfungsaufgabe zum Mitrechnen.",
 "Jeden Dienstag und Freitag ein neues Video auf YouTube: Watt?! (Link im Profil)",
 "#elektrotechnik #kondensator #elektroniker #azubi #wattkanal"])
L["tiktok_titel"] = "3 Volt Batterie, aber ein Blitz mit 300 Volt?!"
L["story"]["text_tiktok_push"] = "\n\n".join([
 "Neues Video: Der Kondensator.",
 "Im Blitzgerät stecken nur zwei Batterien mit 3 Volt, die Blitzröhre braucht aber über 300 Volt. Woher kommt diese Kraft?",
 "Ganzes Video auf YouTube: Watt?! (Link im Profil)"])
L["story"]["instagram"] = "video16_story_instagram.mp4"
L["story"]["tiktok_ankuendigung"] = "video16_tiktok_ankuendigung.mp4"
a, b = alt["shorts"]
a.update({
 "datei": "video16_short16-a_blitz.mp4", "datei_instagram": "video16_short16-a_blitz_instagram.mp4",
 "datei_tiktok": "video16_short16-a_blitz_tiktok.mp4", "cover": "video16_short16-a_blitz_cover.jpg",
 "datum": "2026-12-11 19:00",
 "titel": "3 Volt Batterie, aber ein Blitz mit über 300 Volt: Woher kommt die Kraft? #shorts",
 "beschreibung": "\n\n".join([
  "Im Blitzgerät stecken nur zwei Batterien mit 3 Volt, die Blitzröhre braucht aber über 300 Volt.",
  "Eine kleine Schaltung lädt einen Elko auf rund 330 V, und der gibt seine Energie in einer tausendstel Sekunde ab.",
  "Ganze Erklärung: Video \"Kondensator\" auf dem Kanal Watt?!",
  "#elektrotechnik #kondensator #shorts"]),
 "reel_text": "\n\n".join([
  "Klick, und für eine tausendstel Sekunde ist das Zimmer taghell. Dabei stecken im Blitzgerät nur zwei Batterien mit 3 Volt.",
  "Eine kleine Schaltung lädt einen Elko auf rund 330 V. Drückst du ab, gibt er nur etwa 6,5 J ab, aber auf einmal: über 6 kW.",
  "Wo steckt bei dir zu Hause noch ein Kondensator?",
  "Ganzes Video: Link im Profil.",
  "#elektrotechnik #kondensator #elektroniker #azubi #wattkanal"])})
a["tags"] = ["Kamerablitz", "Kondensator", "Elko", "Blitzgerät", "Elektrotechnik", "shorts"]
b.update({
 "datei": "video16_short16-b_pruefungsfrage-zeitkonstante.mp4",
 "datei_instagram": "video16_short16-b_pruefungsfrage-zeitkonstante_instagram.mp4",
 "datei_tiktok": "video16_short16-b_pruefungsfrage-zeitkonstante_tiktok.mp4",
 "cover": "video16_short16-b_pruefungsfrage-zeitkonstante_cover.jpg", "datum": "2026-12-11 20:00"})
K = alt["karussell"]
K["ordner"] = "video16_karussell"
K["datum"] = "2026-12-11 21:00"
K["text"] = "\n\n".join([
 "3 Volt aus zwei Batterien, und trotzdem ein Blitz mit über 300 Volt. Der Grund ist ein Kondensator.",
 "In 10 Folien: was Kapazität bedeutet, der Luftkessel am Kompressor, Laden und Entladen mit τ = R · C, die Energie im Kondensator und die vier Schritte vor jeder Arbeit.",
 "Dazu eine Aufgabe zum Selberrechnen, die Lösung steht auf Folie 8.",
 "Ganzes Video: Link im Profil.",
 "#elektrotechnik #kondensator #elektroniker #azubi #wattkanal"])
json.dump(alt, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print("ok", sys.argv[2])
