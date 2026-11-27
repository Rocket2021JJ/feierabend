# ÜBERGABE: «BEAMTLI» (Arbeitstitel, früher «FEIERABEND»)

Dieses Dokument ist für einen neuen Claude-Chat. Lies es ganz, bevor du etwas änderst.
Auftraggeber: **Jayson Herzog**, Studio **Duchy Games** (Signatur «Herz & Zog»), GitHub-Konto **Rocket2021JJ**.
Sprache im Chat: Deutsch (Schweiz), locker. Jayson schreibt schnell und mit Tippfehlern, das ist normal.

---

## 1. Was das Spiel ist

Ein eigenes 3D-Browserspiel, Gratis-Webspiel (später itch.io / CrazyGames, nicht Steam).
Figuren: die **Beamtli** (Bohnenkörper, Amtsmütze, Punktaugen, Krawatte) aus Jaysons anderem Spiel HOCHDRUCK.
Das Spiel soll aber **eigenständig** sein und nicht mit HOCHDRUCK verknüpft wirken.

**Der Kern, der Jaysons Kollege so lustig findet und der unbedingt bleiben muss:**
- Wackelige, lustige Figuren mit Feder-Animation (js/beamtli.js)
- **Stolpern**: über Türschwellen, Randsteine, Bänke, Zäune, Stolpersteine (60 % Chance bei Sprint);
  im Sprint gegen eine niedrige Kante (Brunnenrand) → drüberfallen. Auch über Bälle, Hühner, Kegel am Boden.
- Aufheben und Werfen von allem (auch Dorfleute und Mitspieler), Fahrzeuge, Kanonen, Trampoline, Rampen

## 2. Was Jayson als Nächstes will (seine Wünsche, bestätigt)

Spielprinzip «ein wenig wie Wobbly Life», aber **nicht geklaut wirkend**. Eigenes Konzept, von Jayson mit «genau so» bestätigt:

- **Schweizer Bürokratie-Satire**: Aufträge holt man am **Schalter im Gemeindehaus**, als Formular. Jeder Job braucht zuerst einen Stempel.
- **Währung: Stempelmarken.** Damit freischalten: Hüte, Farben, Fahrzeuge, Möbel, eigene **Amtswohnung** zum Einrichten.
- **Beförderungen statt Levels**: Praktikant → Sachbearbeiter → Abteilungsleiter → Gemeindeschreiber → Gemeindepräsident (je Land andere Titel, siehe js/region.js). Jede Stufe öffnet Jobs und Gebiete.
- **Jobs als Minispiele**: Pöstler (Pakete werfen, zerbrechliche vorsichtig), Kehrichtabfuhr (Säcke in den Wagen, Glas ins Altglas), Feuerwehr (Schlauch, Leiter), Parkbussen verteilen (Leute rennen weg), Hühnerfänger, Glacé-Verkäufer, Schneeräumung im Bergdorf, Dorfbus nach Fahrplan, Bauamt mit Kran, Zügelhilfe (Möbel aus dem 2. Stock).
- **Karte etwa 10× grösser** mit Gebieten, die nach und nach aufgehen: Dorf, Hafenstadt mit Fähre, Bergdorf mit Seilbahn und Schnee, Bauernland, Industriegebiet mit Recyclinghof, Leuchtturm-Insel, Wald mit Höhle. Braucht ein **Chunk-System** (nur nahe Stücke laden).
- **Mehr Details, mehr Inhalt, Easter Eggs**: geheimer Bunker unter dem Gemeindehaus, 50 versteckte Gummienten, Duchy-Games-Büro, ein Formular, das man nie fertig ausfüllen kann, usw. (Jayson will keinen starken Bezug zu HOCHDRUCK; kleine Anspielungen gehen.)
- **Online bis 8 Spieler** (jetzt 3).
- **Länderwahl beim Start: Schweiz, Deutschland, Österreich** – ändert Sprache/Begrüssung, Behörde, Regeln (Bewilligungspflicht, Normen, Pickerl). In CH wird «ß» zu «ss». **Noten**: CH 6 = beste, DE/AT 1 = beste.
- **Zwei Prüfer als wiederkehrende Figuren**, die bei Jobs kleinlich alles prüfen. **Frei erfundene Organisationen, bewusst ohne Ähnlichkeit zu TÜV oder DIN** (Jayson will keine rechtlichen Probleme; auch «TÜF»/«DUN» wurden deshalb verworfen):
  - **RUK – Rüttel- und Klopfgesellschaft**: *Herr Klopfer* (CH: *Herr Chlopfer*). Klopft mit einem Hämmerchen auf alles, klebt «Klopfmarken» (statt Plakette/Pickerl).
  - **AFL – Anstalt für Lineal und Ordnung**: *Frau Lineal*. Misst alles mit dem Lineal nach der «Lineal-Norm LN 0815».
  - Beide sprechen **Dialekt je nach Land**: Schweizerdeutsch, Wienerisch, und für **Deutschland zwei Dialekte zur Wahl: Berlinerisch oder Schwäbisch** (mit Kehrwoche-Gags). Im Menü muss man deshalb Land und, bei Deutschland, den Dialekt wählen können (`setLand`, `setDialekt`, `VK()` liefert CH / DE / DE_S / AT). Die Sprüche stehen in `js/region.js` (`PRUEFER`, `prueferLine`, `prueferName`).
  - Vor dem Veröffentlichen die Namen kurz in den Markenregistern prüfen (gratis: Swissreg, DPMA, EUIPO).
- **Name**: vorläufig **«BEAMTLI»**. Weitere Ideen, die Jayson bekommen hat: Dienstweg (Favorit), Stempelstadt, Amtshausen, Antrag abgelehnt!, Feierabendland, Paragrafenhausen, Aktenberg, Bitte warten!, Bürokratia, Formular & Freunde.

### Neu dazugekommen (Jayson, am Ende des alten Chats)
- **Ladebildschirm mit Duchy Games**: ✅ erledigt (Krone mit Herz, «DUCHY GAMES», «Herz & Zog», Ladebalken, aus HOCHDRUCK übernommen). Titel im Menü heisst jetzt «BEAMTLI».
- **Deutschland mit 2 Dialekten** (Berlinerisch, Schwäbisch): ✅ Texte in `js/region.js`, ✅ Auswahl im Menü (Land-Knöpfe mit Fähnchen, Dialekt-Zeile nur bei Deutschland; Wechsel lädt die Seite neu).
- **Normen in der Welt umsetzen («Häuser und so»)**: ✅ erledigt (siehe «Stand 20.11.» unten). Ursprüngliche Ideen: Häuser, Strassen und Dorf sollen je nach Land anders aussehen und den Regeln folgen. Ideen:
  - CH: Schweizer Fahnen, Briefkästen an der Wand, Gebührensäcke, Holzbeigen, Geranien, Chalets
  - DE: Mülltonnen-Reihe (grau, braun, gelb, blau), «Ruhezeiten»- und Kehrwoche-Schild (Schwaben), Jägerzaun, schnurgerade Hecken, blaue Hausnummern-Schilder, Gartenzwerge
  - AT: rot-weiss-rote Fahne, Gemeindebau in Ocker («Schönbrunner Gelb»), Marterl am Wegrand, Trafik statt Kiosk
  - Norm-Gag: Neben jeder Tür ein Schildchen «LN 0815 geprüft». Ein Haus ist «nicht normgerecht» (schiefes Fenster), und Frau Lineal regt sich darüber auf.
- **Häuser begehbar machen**: ✅ erledigt (siehe «Stand 20.11.» unten). Ursprünglicher Vorschlag:
  - In `chalet()` statt einer vollen Wand-Kiste 4 dünne Wände (0,25 m) mit einer Türlücke vorne bauen. Die Tür steht offen (gedreht).
  - Boden, Innenwände, Möbel (Tisch, Stühle, Bett, Schrank, Ofen). Kleine Möbel als werfbare Requisiten.
  - Dach, Giebel und Kamin pro Haus **nicht** mit `bake()` zusammenführen (`userData.keep`). Wenn der Spieler drin ist, werden sie ausgeblendet.
  - Drinnen die Kamera steiler stellen (Pitch ≈ 1.0), damit man von oben hineinschaut.
  - Türschwellen innen und aussen bleiben Stolperfallen.
  - Später ein Obergeschoss über eine Treppe (Rampe).

### Stand 20.11.2026 (zweiter Chat)
- **Land/Dialekt eingebunden**: Menü (`landMenu()` in main.js), Dorfleute reden je nach Land (`npcLines()`, Sprechblase zeigt echten Dialekt, Stimme bleibt Kauderwelsch), Begrüssung beim Start (`w('hallo')`), Schilder über `w()` (Haltestelle, Kiosk/Trafik).
- **Online und Länder**: `hello` schickt den Länderschlüssel (CH, DE_B, DE_S, AT). Passt er nicht zum Host, antwortet der Host `land`; der Gast übernimmt Land/Dialekt und lädt mit `?join=CODE` neu (Code steht dann schon im Feld). Grund: Requisiten-IDs hängen vom Land ab (Tonnen, Zwerge).
- **Begehbare Häuser** (`chalet()` in village.js, neu geschrieben): hohle Wände (0,25 m) mit Türlücke, Tür offen nach innen, Boden bei 0,65 m, Decke bei 3,4 m. Obergeschoss, Dach, Giebel, Kamin, Balkon, Fahnen hängen in `up`, werden pro Haus mit `bake()` zusammengeführt und in `HOUSES` abgelegt. main.js `stepInside()` blendet `up` aus, wenn man drin ist; Kamera wird steiler (Pitch ≥ 1.05) und ignoriert die Wände dieses Hauses (`o.house`). Stufe aussen und Schwelle in der Tür sind Stolperfallen. Erlebnis «Ein Haus betreten».
- **Einrichtung**: Bett (Stolperfalle), Kachelofen (CH grün, AT rotbraun, DE weiss) mit Vase drauf, Schrank, Teppich, Bild, Lampe. Werfbar: Tisch, 3 Stühle, Vase (zerbricht, Erlebnis). Scheune (`inner: 'stall'`): Heu, Kiste, Fass, Futtertrog. Möbel-Requisiten über `SPOTS.furniture` → `populate()`. Neue Arten in props.js mit `merge: 1` (Teile werden zusammengeführt, spart Zeichenaufrufe).
- **Normen je Land**: überall «LN 0815 · GEPRÜFT»-Schildchen neben der Tür und eine Fahne auf dem Dorfplatz. CH: Briefkasten an der Wand, Holzbeige an Holzhäusern, Schweizer Fahnen, Schild «NUR GEBÜHRENSÄCKE». DE: 4 Mülltonnen pro Haus (werfbar, Erlebnis), blaue Hausnummer, Jägerzaun (Stolperfalle), Hecke, Gartenzwerge; Berlin: Schild «RUHEZEIT 13–15 UHR»; Schwaben: «KEHRWOCHE»-Schild über jeder Tür und «KEHRWOCHE BEACHTEN». AT: zwei ocker Gemeindebauten mit «ERBAUT VON DER GEMEINDE · 1928», rot-weiss-rote Fahnen, 3 Marterl, Kiosk heisst TRAFIK.
- **Schiefes Haus** bei (-8, 22): leicht gekippt, ein Fenster schief, Schild «NICHT NORMGERECHT». **Frau Lineal** steht als zusätzliche Dorfperson (letzter Eintrag in `npcs`, `c.lineal`) davor, hält ein gelbes Lineal und schimpft im Dialekt (`prueferLine('schief')`), sobald man näher als 6 m kommt.
- Tests: `tools/seq.py` (alle 3 Länder, rein-/rauslaufen), `tools/online_test.py` läuft. Hinweis: Im Test liegt der geworfene Gast danach noch am Boden, darum schlägt «cgrab» manchmal fehl, das ist nur Timing.
- Leistung: Zeichenaufrufe ca. 250 → 460 (DE, Dorfplatz). Falls es ruckelt: Möbel-Schatten aus, oder Häuser weit weg ohne Einrichtung.
- **Noch offen aus Schritt 1**: Stempelmarken, Schalter im Gemeindehaus, die 3 Jobs mit Prüfern, 8 Spieler, grössere Welt in Stücken. Herr Klopfer (RUK) ist noch nicht in der Welt.

### Stand 21.11.2026 (zweiter Chat, Teil 2): Schritt 1 fertig, dazu Karte und alle 10 Jobs
- **8 Spieler** (`MAXP` in net.js, 8 Farben in palette.js, 8 Startpunkte).
- **Stempelmarken** (`save.marken`, `marken()`, Anzeige oben links mit Rang). +5 pro Stempel, +3 pro Erlebnis, +2 pro Gummiente, Lohn aus Jobs.
- **Gemeindehaus** (Haus bei (8,-24), `inner: 'amt'`): Nummernautomat (E, Nummer wird hochgezählt), Schalter 1 mit Beamtem hinter Glas. Ohne Nummer schickt er einen weg. Formular A-38 mit Pflicht-Häkchen und Stempel «BEWILLIGT».
- **Grosse Karte** (world.js): 1300 × 1300 m (vorher 400 × 400), Gelände in 64-m-Stücken, Bäume in 128-m-Kacheln, Sichtweite (`CHUNKS`, `updateChunks`). Land aus `BLOBS`, Berge aus `PEAKS` bis ca. 110 m mit Schnee, ebene Plätze `FLATS`, Strassen-Raster für schnelle Abfragen. Nebel 160–680 m.
- **Gebiete** (regions.js, je eine Gruppe mit Sichtweite): Seilbahn Talstation (-30,-172) → Bergstation (-30,-318) mit Stützen, Bergdorf (-30,-350) mit Schnee-Chalets, Kapelle, Schneemännern, Gipfelkreuz auf dem höchsten Berg; Hafenstadt (400,-30) mit Kai, Lagerhäusern, Container-Stapeln, drehendem Hafenkran, Frachtschiff «MS Amtsschimmel» (Deck begehbar), Fischstand, bunten Häusern; Fähre zur Leuchtturm-Insel (600,250) mit rot-weissem Leuchtturm, Aussentreppe, drehendem Lichtstrahl; Industrie (300,260) mit Stempelfabrik, Kehrichtverbrennung mit Rauch, Silos, Recyclinghof mit 5 Containern, Baustelle mit Kran und Rohbau; Wald (-300,330) mit Höhle (Graben im Gelände + Felsdach, `HOUSES`-Eintrag 'cave' → Dach blendet aus), Hütte, Hochsitz, Feuerstelle, Pilzen; Bauernland (-390,20) mit Feldern, Höfen, Silos, Vogelscheuche; Hühnergehege (-74,72).
- **Seilbahn und Fähre** (`RIDES`): fahren nach der Uhr (`Date.now()`), darum bei allen Spielern gleich. E zum Einsteigen/Aussteigen, mitten in der Fahrt = abspringen.
- **Gummienten** (20) und **33 Stempel**, neue Erlebnisse (Gipfel, Leuchtturm, Höhle, Seilbahn, Fähre, Enten, erster Job, perfekter Bericht).
- **Alle 10 Jobs** (jobs.js) als Minispiele mit Zeitlimit, Prüfer läuft mit und kommentiert im Dialekt, am Ende Prüfbericht mit Note (`note()`), Lohn in Stempelmarken und Beförderung (nach 2/5/9/14 guten Berichten). Jobs sind nach Rang gesperrt (siehe `JOBS` in main.js).
  Pöstler (Post = Haus bei (22,-9)), Kehricht (Kehrichtwagen + Altglas auf dem Dorfplatz), Hühnerfänger (Gehege), Parkbussen (5 Falschparker-Autos `v.falsch`, Dorfleute flüchten, E klebt Busse), Glacé (Sorten am Kiosk, Kunde mit Markierung, schmilzt nach 30 s), Dorfbus (4 Halte mit Fahrplan), Zügelhilfe (Haus (-22,-6) hat jetzt Aussentreppe auf den Balkon, Zügelwagen davor), Feuerwehr (gleiches Haus, Hydrant, Maus halten = spritzen, Schlauch 30 m), Schneeräumung (Bergdorf, mit Fahrzeug durch 14 Haufen), Bauamt (Kran an der Baustelle, E am Steuerstand).
- **Job-Sachen** kommen aus einem Vorrat (`POOL` in props.js, versteckt bei (640,-40,640)). Host aktiviert (`hostSpawn`), Gast schickt `jspawn`/`jfree`. Der Prüfer ist nur beim Spieler mit dem Job sichtbar. Kran nur für den Raum-Eröffner.
- **Behoben**: Nach dem Laden stand die Spielzeit ein paar Sekunden still (negatives dt). **Leistung**: alle Gegenstände zu 2 Netzen zusammengeführt, ferne Gegenstände/Fahrzeuge/Obergeschosse ausgeblendet, «Schnelle Grafik» schaltet auch die Schatten aus. Im Dorf ca. 750 Zeichenaufrufe.
- **Offen / Ideen**: Kleider-Laden und Amtswohnung (Stempelmarken ausgeben), Tag/Nacht, Musik je Gebiet, mehr Easter Eggs (Bunker, Duchy-Games-Büro, das unendliche Formular), Prüfer für andere Spieler sichtbar machen, Kran auch für Gäste, Jobs mehrerer Spieler gleichzeitig (heute räumt das Ende eines Jobs alle Job-Sachen weg).

### Stand 21.11.2026 (zweiter Chat, Teil 3): alle offenen Punkte umgesetzt
- **Kleider-Laden** (Haus (-20,12), `inner: 'laden'`, E an der Theke): Hüte (Amtsmütze, ohne, Filzhut, Zipfelmütze, Kopftuch, Dienstmütze, Bauhelm, Kochmütze, Propellermütze, Feuerwehrhelm, Zylinder, Duchy-Krone), Hutfarbe gratis, 12 Körperfarben je 20 Marken, Möbel. Manche Sachen erst ab einem Rang. `save.look`, `save.own`; `Beamtli.setLook()`. Online: Nachricht `look` (alle 6 s neu).
- **Amtswohnung** (Haus (10,22), `inner: 'wohnung'`): drinnen F = Einrichten (Möbel aus dem Lager wählen, Klick hinstellen, R drehen, Esc abbrechen, Rechtsklick nahe einem Möbel = einpacken). 13 Möbel (Sofa, Bett, Tisch, Stuhl, Pflanze, Stehlampe, Teppich, Aktenregal, Fernseher, Aquarium, Riesen-Gummiente, Duchy-Poster, Goldener Stempel). `save.home` in Hauskoordinaten. Nur für einen selbst sichtbar.
- **Gebiete nach Rang** (`LOCKS` in world.js): Hafenstadt + Leuchtturm-Insel ab Sachbearbeiter, Bergdorf ab Abteilungsleiter, Industrie ab Gemeindeschreiber. Schlagbäume mit Häuschen an den Strassen, man wird zurückgeschoben. Seilbahn ab Rang 2, Fähre ab Rang 1.
- **Easter Eggs**: Luke im Gemeindehaus (hinter dem Aktenregal, E) führt in den **geheimen Bunker** (-200,-230; aussen ein Felsen): Archiv der unerledigten Anträge, Ur-Stempel, Lagekarte mit rotem Telefon, Leiter zurück. Dort das **Formular Z-∞** («Seite n von n+1», Pflichtfelder, ein Feld muss leer bleiben, sonst von vorn; Erlebnis bei Seite 10). **Duchy-Games-Büro** am Hafen (340,36) mit Krone-Schild, Pulten, Whiteboard «BEAMTLI · TODO: ALLES», Pokal. **56 Gummienten** insgesamt.
- **Tag und Nacht**: 24 Minuten pro Tag, nach `Date.now()` (alle gleich). Licht, Nebel, Himmel, Sterne, Laternen und Fenster leuchten nachts.
- **Musik je Gebiet** (alle eigen komponiert in audio.js): Gipfelruf (Bergdorf), Hafenwalzer, Inselwind, Schichtwechsel (Industrie), Waldweg, Nachtschicht; drinnen Amtsstube, Jobs Feierabend-Polka, Prüfbericht Abendbericht.
- **Online**: Prüfer jetzt auch bei den anderen sichtbar (Nachricht `pr`, Puppe). Kran für Gäste (Nachricht `kran`) eingebaut, aber im Zwei-Tab-Test nicht bestätigt.
- **Behoben**: Strassen waren seit der grossen Karte von oben unsichtbar (falsche Flächenrichtung). Kran reichte nur 18 m, der Rohbau liegt 23 m weg (jetzt 24 m). Dorfbus: zu früh an der Haltestelle → warten. Glacé: Sorten am Stand zählten nicht mehr als falsch. Bunker löste «Höhle entdeckt» aus.
- **Getestet**: alle 10 Jobs bis zum Prüfbericht (automatisch durchgespielt), Laden, Wohnung, Bunker, Formular, Nacht, Schlagbaum, Online-Grundtest.

### Stand 21.11.2026 (zweiter Chat, Teil 4): Teamspiel und Story
- **Team-Jobs**: Im Online-Raum ist jeder Job ein Team-Auftrag. Die anderen sehen oben «Team-Auftrag von …» mit Stand und Zeit und hellblaue Markierungen (Nachricht `pr` trägt jetzt auch `teamState()`). Pöstler, Kehricht und Hühner skalieren mit der Spielerzahl (bis 4). Am Ende schickt der Auftraggeber `jobdone`, alle anderen bekommen 80 % vom Lohn und Beförderungsfortschritt.
- **Jobs getrennt**: Job-Sachen haben einen Besitzer (`b.owner`, beim Host gesetzt). Ein Job räumt nur seine eigenen Sachen weg (`jfreeall`). Vorrat vergrössert. Bekannte Lücke: Zwei gleichzeitige Jobs derselben Art zählen die Sachen des anderen mit.
- **Team-Freischaltung**: Der Rang wird mit `look` mitgeschickt. Für Schlagbäume, Seilbahn und Fähre zählt der höchste Rang im Raum.
- **Story «Der grosse Stempelraub»** (story.js), 8 Kapitel, Start am Schalter als «Sonderauftrag»: 1 Bunker (Ur-Stempel weg, Sockel leer) → 2 Fischhändler am Hafen → 3 drei Kisten auf der MS Amtsschimmel (Team kann sich aufteilen) → 4 Gipfelbuch («R. U. K.») → 5 Truhe in der Höhle (Hammer und Lineal, beide Prüfer verdächtig) → 6 Zettel oben am Leuchtturm → 7 Stempelfabrik: Herr Zwölf (der Schalterbeamte, der immer nur «Nummer 12» aufrufen darf) → 8 Herrn Zwölf fangen. Belohnung: Sonderbeförderung (mindestens Rang 2), 100 Marken, Erlebnis «Held der Verwaltung», Ur-Stempel wieder im Bunker.
  Gespräche unten (E = weiter), lila Markierungen, Kapitel-Anzeige links. Während der Story gibt es einen Sonder-Passierschein für das Gebiet des aktuellen Kapitels. Host führt den Stand (`story`, `storyReq`, alle 4 s neu verschickt), gespeichert in `save.story`. Herr Zwölf ist ein zusätzlicher NPC (`thief`), wartet unsichtbar bei (300,300) und flieht im Finale vor dem nächsten Spieler.
- **Getestet**: ganze Story automatisch durchgespielt, online: Gast startet Story, Host zieht mit; Team-Auftrag beim Gast sichtbar, Pakete skaliert, Aufräumen nur eigene Sachen.

### Stand 21.11.2026: Tutorial
- **Tutorial** (tutorial.js) beim ersten Start (wenn `save.tut` fehlt), rechts in einer grünen Box mit grüner Markierung und Meter-Anzeige: 1 Laufen, 2 Springen, 3 Aufheben/Werfen (Markierung auf dem nächsten Ball/Kiste), 4 zum Gemeindehaus, 5 Nummer ziehen, 6 Schalter und Job wählen, 7 der Job läuft (Erklärung HUD/Prüfer/Bericht), 8 wie es weitergeht (Beförderung, Laden, Story, Stempel/Enten, Tasten). Überspringen jederzeit; im Menü «Tutorial» startet es neu. Jeder Spieler hat sein eigenes.

### Stand 21.11.2026: Leere Flächen belebt
- **Kleinkram** (`buildDecor` in world.js): Grasbüschel, Blumen, Büsche, Felsen auf allen Wiesen, instanziert in 128-m-Kacheln mit Sichtweite (Gras 120 m, Blumen 180 m, Rest 280 m).
- **Weiler** (regions.js, automatisch entlang der Strassen, 8 Stück mit Namen wie Hinterwil, Stempelried, Unterbüro, Akten-Au …): Haus (begehbar), oft Scheune, Weide mit Schafen/Kühen/Hühnern, Garten, Bank, Ortsschild, manchmal Ente. `SPOTS.hamlets`.
- **Aussichtspunkte** auf allen Hügeln ab 8 m (Bank, Fernrohr, Steinmann, Höhenschild, bei hohen Hügeln ein Stempel), **Wegweiser** mit Distanzen an 8 Kreuzungen, **Strommasten** mit Leitungen entlang der Strassen nach Osten, Südosten und Westen, **8 Picknickplätze**, **Schafherden** an den Berghängen (neue Tierart `schaf`).
- **Dorfleute überall**: 16 feste Leute in den Gebieten (Kapitän Brändli, Bergführer Toni, Förster Grün, Leuchtturmwärter Jens …) und je eine Person pro Weiler, mit eigenen Sprüchen (`c.lines`) und Laufbereich (`c.roam`). Weit entfernte Leute pausieren und werden nicht gezeichnet.
- Zeichenaufrufe im Dorf ca. 890.

### Vereinbarte Reihenfolge
1. **Grundgerüst**: Länderwahl, Stempelmarken + Speichern, Schalter im Gemeindehaus, erste 3 Jobs (Pöstler, Kehricht, Hühnerfänger) mit Prüfern, 8 Spieler, grössere Welt in Stücken
2. Mehr Jobs, Beförderungen, Kleider-Laden, Amtswohnung
3. Neue Gebiete und Easter Eggs
4. Feinschliff: Grafik, Musik, Tag und Nacht

**Stand: Schritte 1 bis 4 sind umgesetzt** (Jobs, Beförderung, Laden, Wohnung, Gebiete, Easter Eggs, Tag/Nacht, Musik). Weiter: Feinschliff, Spieltests mit echten Leuten.

### Ideen zur Umsetzung von Schritt 1 (nur Vorschlag)
- Land in localStorage; Wechsel im Menü → Seite neu laden (Schilder werden beim Start gebaut). `w('amt')` für Begriffe, `tx()` für ß→ss.
- Gemeindehaus statt Haus bei (8,-24); Schalter als Fenster mit E → HTML-Panel mit Jobs. Post statt Haus bei (22,-9).
- Job-Requisiten müssen auf dem Host entstehen (er rechnet die Physik). Dafür eine Spawn-/Despawn-Nachricht im Netz ergänzen (Clients kennen heute nur die festen Körper-IDs).
- Prüfer als `Char` mit Hut, läuft dem Spieler mit Abstand nach und kommentiert (A.speak + Sprechblase). Am Ende ein «Prüfbericht» mit Note und Stempelmarken.
- Stempelmarken lokal pro Spieler speichern (localStorage).
- 8 Spieler: `net.js` Grenze von 3 auf 8, Slots 0–7, 8 Farben statt `PLAYER_COLS` (3), mehr Startpunkte.

---

## 3. Feste Regeln von Jayson

- **Alles eigen und gratis**: «ich will da die Rechte haben». Keine fremden Assets, Sounds, Musik, Schriften. Alles wird im Code erzeugt (Modelle, Klänge, Stimmen, Musik).
- Wenn ein Programm oder eine Website mit Konto nötig wäre: **vorher fragen**.
- Handy ist egal (nur PC mit Maus und Tastatur).
- Sicherheitshinweise (z. B. Passwörter) sind erwünscht: «Sicherheit schadet nie».
- Er schreibt «Umsetzten» = sofort bauen. Kurze Zwischenberichte, am Ende Link und Screenshots.

---

## 4. Wo der Code liegt, wie man hochlädt

- **Eigenes Repo**: `Rocket2021JJ/feierabend` (leer, öffentlich). Hochladen wurde abgelehnt, weil die **Claude-GitHub-App** keinen Zugriff hat.
  Jayson muss: GitHub → Settings → Applications → Installed GitHub Apps → Claude → Configure → Repository access → `feierabend` hinzufügen → Save.
  Danach: GitHub Pages einschalten (Settings → Pages → Branch `main`, `/ (root)`). Adresse dann `https://rocket2021jj.github.io/feierabend/`.
  Eventuell das Repo später in `beamtli` umbenennen.
- **Vorläufig live** als Unterordner im HOCHDRUCK-Repo: `Rocket2021JJ/wolkenamt`, Ordner `feierabend/`,
  Link: https://rocket2021jj.github.io/wolkenamt/feierabend/ – sobald das eigene Repo geht, Unterordner dort wieder löschen.
- Commits mit: `git -c user.name="Jayson Herzog" -c user.email="noreply@duchy.games" commit`, Push mit `git -c push.negotiate=true push`.
  Commit-Nachrichten enden mit der Attributionszeile, die die Umgebung vorgibt.
- Im Chat-Container ist das Netz für die Shell gesperrt (kein pip/npm, kein curl nach aussen). Three.js und PeerJS liegen deshalb in `lib/`.

---

## 5. Technik

- **Kein Build-Schritt.** `index.html` + ES-Module, Importmap `three` → `./lib/three.module.min.js` (Three.js r160). PeerJS als Script.
- Lokal starten: `python3 -m http.server 8766` im Projektordner, dann `http://localhost:8766/`.

| Datei | Inhalt |
|---|---|
| js/main.js | Hauptschleife, Eingabe, Kamera (mit Wand-Kollision), Aufheben/Werfen, Fahrzeuge betreten, Kanone, Glocke, Kegel, Stempel, Erlebnisse, Netz-Logik, Menü |
| js/world.js | Insel-Höhenfeld (201×201, 2 m), Hügel, Weiher, Strassen (`ROADS`), Bäume (instanziert, eingefärbt), Himmel, Wolken. Farben in `C` |
| js/village.js | Dorf: Chalets (begehbare Dächer = Rampen, Türschwellen = Stolperfallen), Kirche mit Glocke, Brunnen, Kiosk, Bushaltestelle, Spielplatz mit Trampolinen, Kegelbahn, Steg, Aussichtsturm, Kanonen, Schilder. `SPOTS` sammelt Orte |
| js/solid.js | Kollisionswelt: Höhenfeld + gedrehte Kisten, Rampen (`rise`), Säulen (`circle`) in einem 8-m-Raster. `groundAt`, `pushOut`, `trip`- und `bouncy`-Flags |
| js/props.js | Requisiten mit eigener Kugelphysik (Kiste, Ball, Melone, Zwerg, Pylon, Fass, Heu, Kegel, Kugel, Huhn, Kuh), Schlafen, Wasser, Hühner/Kühe laufen herum. `populate()` verteilt sie |
| js/chars.js | `Char`: Laufen, Springen, Schwimmen, Stolpern, Fliegen (`fling`), Tragen. Benutzt `Beamtli` |
| js/beamtli.js | Figur mit Feder-Animation, `tumble()` (aus HOCHDRUCK übernommen) |
| js/vehicles.js | Arcade-Fahrzeuge: Auto, Traktor, Bus (3 Plätze), Rasenmäher, Seifenkiste (ohne Motor). Rampen |
| js/net.js | PeerJS-Stern: Host rechnet Requisiten, Tiere, Dorfleute, parkierte Fahrzeuge. Jeder rechnet seine Figur und sein gefahrenes Fahrzeug. `?lokaltest` = BroadcastChannel für Tests in zwei Tabs |
| js/audio.js | Eigene Synth-Klänge, Musik («fun» = eigene Polka), Stimmen (Formant-Synthese), `fun()`-Effekte, `engine()` |
| js/lingo.js | «Wolkwilisch»-Kauderwelsch für Sprechblasen und Stimmen |
| js/region.js | Länderwahl CH/DE/AT (+ Dialekt DE), Begriffe, Dorfleute-Sprüche, Prüfer RUK und AFL mit Dialekt, Noten |
| js/toon.js, js/palette.js, js/geo.js | Toon-Material + Umrisse, Farben, Rauschen, `bake()` (statische Meshes nach Material zusammenführen; `userData.keep` = nicht zusammenführen, z. B. Texturen, bewegte Teile) |

**Netz-Nachrichten**:
- Client → Host: `hello`, `s` (eigener Zustand 15 Hz, plus Fahrzeug, wenn Fahrer), `grab`, `throw`, `enter`, `exit`, `free`, `pins`, `fx`
- Host → Clients: `roster`, `w` (Welt 15 Hz: B Körper, N Dorfleute, P Spieler, V Fahrzeuge), `seat`, `carried`, `fling`, `deny`, `lost`, `ach`, `fx`

Wichtig, weil schon passiert: Läuft der Tab des Raum-Eröffners im Hintergrund, stoppt der Browser rAF. Deshalb treibt ein Worker (`setInterval` 50 ms) die Simulation, wenn rAF über 250 ms ausbleibt. Gezeichnet wird dann nicht.

**Tests** (Playwright + Chrome mit SwiftShader):
- `tools/seq.py URL out.png 'js:...|wait:ms|down:KeyW|up:KeyW|shot:name|click:#id'` → Bilderbogen. Achtung: Schritte werden an `|` getrennt, also kein `|` im JS.
- `tools/online_test.py`: zwei Seiten mit `?lokaltest`, Host trägt und wirft den Gast, Gast hebt auf und fährt Auto.
- Testschnittstelle: `window.__fa` (me, npcs, bodies, vehicles, net, setCam, grab, throwHeld, use, keys …), `window.__test = 1` verhindert Pointer-Lock.
- Hintergrund-Seiten in Playwright werden gedrosselt; Chrome-Flags `--disable-background-timer-throttling` usw. stehen im Testskript.

---

## 6. Bekannte offene Punkte

- Online nur mit 2 Tabs getestet (BroadcastChannel), nie über das echte Internet. Jayson meldete: «Fahrzeuge einsteigen geht nicht» und «ich sehe meinen Kollegen nicht». Vermutete Ursache: Host-Tab im Hintergrund (behoben, Worker-Takt). Noch nicht bestätigt, ob es jetzt klappt. Die Raum-Anzeige zeigt «(keine Daten)», wenn nichts ankommt.
- Strenge Netze (Schule/Firma) blockieren WebRTC ohne TURN-Server. Gratis-TURN (z. B. Metered) braucht ein Konto → vorher Jayson fragen.
- Fahrer-Figur ragt durch das Autodach (gewollt lustig, kann bleiben).
- Kegel-Strike, Seifenkiste, Bus-Erlebnis sind gebaut, aber kaum getestet.

---

## 7. Prompt für den neuen Chat (zum Einfügen)

> Ich bin Jayson (Duchy Games). Im Anhang ist mein Spielprojekt «BEAMTLI» als ZIP. Lies zuerst `UEBERGABE.md` ganz durch, dort steht alles: Konzept, meine Regeln, Technik und der nächste Schritt. Mach dann mit **Schritt 1** weiter (Länderwahl einbinden, Stempelmarken, Schalter im Gemeindehaus, 3 Jobs mit den Prüfern Herr Klopfer (RUK) und Frau Lineal (AFL), 8 Spieler, grössere Welt in Stücken). Teste mit den Skripten in `tools/`. Wenn du fertig bist, gib mir das Projekt als ZIP zurück, oder lade es auf GitHub hoch, falls du Zugriff auf `Rocket2021JJ/feierabend` hast.

## Nachtrag (alter Chat, 21.11.)
- **Online-Story**: Im Raum spielt das Team eine eigene Runde ab Kapitel 1 («Gemeinsam starten» am Schalter). Der eigene Story-Stand wird online nicht mehr überschrieben und kommt nach dem Verlassen zurück (`teamStoryReset`, `soloStoryRestore` in js/story.js).
- **Verbindung**: `js/config.js` mit mehreren STUN-Servern und einem leeren `TURN`-Feld. Fehlermeldungen beim Beitreten unterscheiden jetzt «Raum nicht gefunden», «Netz blockiert die Verbindung» und «Vermittler antwortet nicht». Für strenge Netze braucht es TURN-Zugangsdaten (z. B. Metered, Konto von Jayson).
- **Minispiele / Spielesaal** (`js/minigames.js`, Taste **G**): Stempeldieb (Murder Mystery, ab 3 Spielern; Dieb stempelt ab mit F, Prüferin prüft einmal mit F, Geister sind für andere unsichtbar), Skirennen (eigene Piste über dem Meer bei x 0 / z 700–1020, Tore, Schanzen), Hindernislauf (bei x −860, Kontrollpunkte, Trampoline), Kegeln (Kegelbahn im Dorf, reihum, 3 Runden). Host führt Ablauf ('mg', 'mgRole', 'mgEv', 'mgOut', 'mgWish'). Belohnung in Stempelmarken.
- **Online keine Story mehr**: am Schalter steht online stattdessen der Hinweis auf den Spielesaal.
- **Neue Minispiele** (27.11.): Amtsgolf (6 Löcher bei x 860, eigene Ballphysik, Geisterbälle der anderen via 'mgB'), Bodenbewilligung (Spleef bei z −900, zwei Plattenebenen, Platten als abschaltbare Kollisionsteile `o.off`, 'mgT'), Amtsinhaber (König vom Hügel auf dem Aussichtsturm), Heisses Formular (Hot Potato auf dem Dorfplatz), Hühnerjagd (Hühner ins Gehege beim Dorf-Bauernhof).
- **Mehr Leben auf der Karte** (`js/life.js`): Dinge am Strassenrand (Bänke, Wegweiser, Heuballen, Picknick, Marterl, Bienenhäuser, Holzbeigen, Marktstände, Baustellen, Zelte, Schaukeln …), Strommasten mit Leitungen, 16 kleine Höfe mit Kühen und Hühnern, 14 Fahrzeuge im Verkehr (Host fährt sie, `driver = 'ai'`, man kann als Mitfahrer einsteigen), 8 Wanderer auf den Landstrassen, Vogelschwärme.
- **Minigolf neu** (27.11.): echter Minigolf-Park mit 12 Bahnen (1,25 m breit, Filz, weisse Banden): Gerade, Pyramiden, Mittelhügel, Seitenhang, Winkel, Brücke, Röhre, Vulkan, Netz, Blitz, Looping, Stempelmühle. Röhre/Looping = Teleport-Zonen (`SPEC`) mit Mindesttempo. Max. 7 Schläge pro Bahn, Ins-Aus = +1.
- **Zwei weitere Spiele**: «Tarnung beantragt» (Versteckis, Tarnung mit T als Requisit, Sucher 30 s blind, Gefundene suchen mit) und «Billettkontrolle» (Fangis/Infektion).
