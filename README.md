# BMW CIC Live Monitor für den E90 mit N54 und MSD80

**Ladedruck, Drehzahl und Temperaturen auf dem originalen iDrive-Display.** Der Live Monitor läuft direkt im CIC Professional. Er liest die Messwerte über den eingebauten Diagnosedienst aus. Für die Anzeige brauchst du weder ein Smartphone noch einen externen OBD-Adapter.

**Neu:** [N54 Boost 0.4.6](#n54-boost-mit-m3-instrumenten) zeigt Drehzahl und Ladedruck in Rundinstrumenten im M3-Stil.

![N54 Boost mit zwei großen Rundinstrumenten, roten Zeigern und Ladedruck in der Mitte](M3.png)

*N54 Boost in der Mac-Vorschau mit simulierten Werten. Geschwindigkeit und Tankfüllstand sind nur in der Vorschau belegt und bleiben im Auto leer.*

[N54 Boost herunterladen](N54-Boost-M3-0.4.6-CIC-USB-Test.zip) · [CFW mit Originalmonitor herunterladen](CIC-MSD80-USB-Installation.zip) · [Installation](#installation) · [Ladedruck verstehen](#ladedruck-verstehen) · [Messwerte auswerten](#messwerte-auswerten)

![Fahransicht mit Drehzahl, relativem Ladedruck, Öltemperatur, Kühlmitteltemperatur, Drehmoment und geschätzter Leistung](Driving.png)

*Originalmonitor 0.5.7: Beispielansicht mit simulierten Werten, erzeugt aus dem Originalcode des Live Monitors. Die Zahlen sind keine Messung aus einem Fahrzeug.*

## Wofür ist das Projekt gedacht?

Du kannst beim Warmlaufen Öl- und Kühlmitteltemperatur getrennt verfolgen, den höchsten Ladedruck einer Sitzung nachsehen und Messwerte für eine spätere Auswertung speichern. Die App zeigt Motordaten an. Sie verändert weder Ladedruckvorgaben noch Motorkennfelder.

Die Grundlage bilden **CFW 0.9.2** und **BMW CIC Live Monitor 0.5.7** von [josemalm32](https://github.com/josemalm32) mit einer deutschen Anleitung und eigenen Prüfwerkzeugen. Dazu kommt **N54 Boost**, eine nichtkommerzielle Abwandlung des Live Monitors 0.5.10 mit M3-Ansicht. Beide Apps lassen sich nebeneinander installieren. Öffne immer nur eine davon. Die native Oberfläche ist je nach CIC-Sprache englisch oder spanisch. Der interne Ordnername `n57-monitor` ist auch beim N54 korrekt.

| Funktion | Wo du sie findest |
|---|---|
| Drehzahl, relativer Ladedruck, Öl- und Kühlmitteltemperatur | **Driving** mit vier umschaltbaren Layouts |
| Motordrehmoment und geschätzte Leistung | **Driving**. Die Leistungsanzeige ist eine Berechnung aus Drehmoment und Drehzahl. |
| Absoluter Ist- und Solldruck, Raildruck, Ansauglufttemperatur und Luftmasse | **Engine** |
| Zündwinkel, Lambda, Drosselklappe und Wastegate-Ansteuerung | **Petrol**, abhängig von den gelieferten Signalen |
| Spitzenwerte und Datenquelle | Gewünschten Wert in der Detailansicht auswählen |
| Zeitverlauf für drei Favoriten | **Charts** über bis zu fünf Minuten |
| Steuergerätekennung und Verbindungsstatus | **Diagnostics** |
| Persönliche Warnschwellen, Spitzenwerte zurücksetzen, CSV-Aufnahme und Export | **Settings** |

## N54 Boost mit M3-Instrumenten

> [!IMPORTANT]
> **Auf dem CIC getestet.** 0.4.6 läuft nach Angabe des Fahrzeughalters sehr gut auf dem CIC Professional eines E90 mit N54. Die App wird weiter getestet, um Fehler zu finden und sie zu verbessern. Maßgeblich bleiben immer die Originalinstrumente.

- **M3-Ansicht:** weiße Skalen, rote Zeiger, Drehzahl bis 9.000 U/min
- **Ladedruck:** Ist, Soll und Spitzenwert relativ zur Umgebung in bar
- **Weitere Werte:** Öl- und Kühlmitteltemperatur, Drehmoment und daraus berechnete Leistung
- **Fünf Ansichten:** auf der Seite FAHREN mit hoch und runter umschalten, die Auswahl bleibt gespeichert
- **Schnellere Anzeige:** überträgt nur geänderte Bildbereiche und sendet neue Messwerte sofort

**Korrigierter Ist-Ladedruck:** Das MSD80-Profil des Originalmonitors liest `0x4205`. Dieser Wert ist nach der [Beschreibung der Diagnosedatei](https://emdzej.github.io/ediabasx-docs-sgbd/sgbd/MSD80_alt) ein Differenzdruck, wird aber wie ein absoluter Druck behandelt. N54 Boost liest stattdessen `0x58DD`, den Druck vor der Drosselklappe. Den Unterdruck im Saugrohr zeigt dieser Wert nicht.

| Merkmal | Stand |
|---|---|
| Ist-Ladedruck | Mit 0.4.5 zeigte ein Steuergerät der Variante 4131 bei stehendem Motor 0,01 bar. Ein Vergleich unter Last steht aus. |
| Geschwindigkeit und Tank | Keine geprüfte Datenquelle, im Auto leer |
| Sprache | M3-Ansicht deutsch, die anderen Ansichten teilweise englisch oder spanisch |
| Bildtempo | Im Auto etwa vier bis fünf Bilder pro Sekunde (0.4.5). Seitenwechsel dauern bis zu einer Sekunde. |

### N54 Boost installieren

Das Paket enthält nur die App. **CFW 0.9.2 muss bereits installiert sein**, siehe [Installation](#installation).

1. Entpacke [N54-Boost-M3-0.4.6-CIC-USB-Test.zip](N54-Boost-M3-0.4.6-CIC-USB-Test.zip) auf einen eigenen leeren FAT32-Stick. Im Hauptordner liegen dann `plugins`, `licenses`, `CFW` und `copie_scr.sh`.
2. Lösche die leere Datei `CFW/logs_only` nicht. Mit ihr kopiert das CIC beim Einstecken nur Protokolle auf den Stick.
3. Stecke den Stick im Stand und bei stabiler Stromversorgung in das hochgefahrene CIC und warte etwa eine Minute.
4. Wähle **Einstellungen → CFW → Install and manage apps → + N54 Boost**. Warte, bis `Working...` verschwindet, und starte das CIC über **Restart CIC (apply changes)** neu.

Zum Entfernen wähle dort **N54 Boost → Remove N54 Boost**. Der Originalmonitor bleibt installiert.

SHA-256 von `N54-Boost-M3-0.4.6-CIC-USB-Test.zip`

```text
db234fc9df45abd8d8ea814bc8b83119c3b1b4c25d72372c15da3fcbd1d3cefa
```

Der Quellcode mit Mac-Vorschau und Tests liegt in [N54-Boost-0.4.6-Quellcode.zip](N54-Boost-0.4.6-Quellcode.zip). Die Änderungen je Version stehen darin unter `monitor/docs/CHANGELOG.md`.

## Bisheriger Teststand

Dieser Abschnitt und die folgenden beschreiben CFW und den Originalmonitor 0.5.7.

| Merkmal | Stand |
|---|---|
| Fahrzeug | BMW E90 mit N54 und MSD80 |
| Headunit | CIC Professional / CIC HIGH, `CIC_L6_1107_RELEASE B1107-501-1123L Build 32` |
| Installation | Der Fahrzeughalter meldet einen funktionierenden Betrieb. Das Installationsprotokoll bestätigt die CFW-Installation und den eingeleiteten Neustart. |
| Messwerte | Das enthaltene MSD80-Profil trägt den Prüfstatus `offline-bench-only`. Ein unabhängiger Vergleich sämtlicher Werte unter Last steht aus. |
| Weitere Konfigurationen | Andere Firmwarestände und der gleichzeitige Betrieb mit CarPlay sind hier nicht separat verifiziert. |

## Installation

> [!WARNING]
> Der Installer startet beim Einstecken am bereits hochgefahrenen CIC. Er schreibt auf die Festplatte und in den Flash-Speicher. Ein Abbruch kann das CIC unbrauchbar machen. Nur im Stand, mit stabiler Spannungsversorgung und geklärter Wiederherstellung installieren. `CFWBACKUP` sichert nur eine zuvor vorhandene CFW-Installation.

### USB-Stick vorbereiten

1. Prüfe, ob du ein **CIC HIGH** mit aktivierter Codierung `REMOTE_HMI=aktiv` hast. CFW setzt diese Codierung nicht selbst.
2. Lade [CIC-MSD80-USB-Installation.zip](CIC-MSD80-USB-Installation.zip) über **Download raw file** herunter. Verwende einen eigenen leeren FAT32-Stick. Bewahre vorhandene CarPlay- oder andere Installationssticks getrennt auf.
3. Entpacke die Installations-ZIP. Kopiere die fünf Einträge aus der folgenden Tabelle direkt ins Hauptverzeichnis des Sticks. Ein beim Entpacken entstandener Zwischenordner bleibt auf dem Rechner.

| Eintrag auf dem Stick | Aufgabe |
|---|---|
| `copie_scr.sh` | Startdatei für den CIC-Installer |
| `CFW/` | Framework, Laufzeit und Menüeinträge |
| `plugins/` | Live Monitor einschließlich `n57-monitor/MSD80.profile` |
| `licenses/` | Originalhinweise und Lizenzen |
| `LEEME.TXT` | Kurzanleitung des Entwicklers |

Das GitHub-Archiv **Code → Download ZIP** enthält das gesamte Repository. Für den Stick zählt ausschließlich der Inhalt der darin enthaltenen Installations-ZIP.

### Am Fahrzeug

1. Starte das CIC ohne Stick vollständig. Stecke den vorbereiteten Stick anschließend in den CIC-USB-Anschluss.
2. Warte den Installationsfortschritt und den automatischen Neustart ab. Während des Schreibens weder den Stick entfernen noch die Stromversorgung unterbrechen.
3. Öffne **Einstellungen → CFW → Install and manage apps** und wähle **+ BMW CIC Live Monitor**. Warte, bis die Installation abgeschlossen ist, und bestätige den angebotenen Neustart.
4. Öffne **Fahrzeuginfo → BMW CIC Live Monitor → Open BMW CIC Live Monitor**.

**Bedienung über iDrive**

Drehe den Controller oder bewege ihn nach links oder rechts, um die Seite zu wechseln. Auf **Driving** wechselst du mit hoch und runter das Layout. Drücken öffnet die Detailansicht. Mit **BACK** gelangst du zurück.

## Ladedruck verstehen

> [!NOTE]
> Am MSD80 kann der Ist-Ladedruck des Originalmonitors fehlen oder falsch sein. Der Grund steht unter [N54 Boost](#n54-boost-mit-m3-instrumenten).

![Die Motorseite zeigt den absoluten Istwert von 1820 hPa und den absoluten Sollwert von 1880 hPa](Engine.png)

*Simulierte Motorseite mit denselben Beispieldaten wie in der Fahransicht.*

**Driving** zeigt den Ladedruck relativ zum Umgebungsdruck in bar. Auf **Engine** stehen Ist und Soll als Absolutdruck in hPa nebeneinander. Für einen direkten Vergleich kannst du deshalb beide Werte auf **Engine** verwenden.

Bei einem angenommenen Umgebungsdruck von **980 hPa** ergeben die Werte aus den Bildern folgende Rechnung.

| Messwert | Absolutdruck | Relativer Druck |
|---|---|---|
| Ist | 1.820 hPa | (1.820 − 980) / 1.000 = **0,84 bar** |
| Soll | 1.880 hPa | (1.880 − 980) / 1.000 = **0,90 bar** |

Die Differenz beträgt in diesem Beispiel 0,06 bar. Ein einzelner Messpunkt reicht für eine Fehlerdiagnose nicht aus. `--` bedeutet, dass gerade kein gültiger Wert verfügbar ist. Ein echter Nullwert wird als Zahl angezeigt.

## Messwerte auswerten

1. Verwende für den Export einen separaten leeren FAT32-Stick. Öffne **Settings → CSV logging** im Live Monitor.
2. Zeichne eine Sitzung auf und beende die Aufnahme. Bediene den Monitor nur im Stand.
3. Wähle **Export logs to USB** und warte auf die Bestätigung. Die CSV-Dateien liegen unter `N57_EXPORT/export-…/session-….csv`.

| CSV-Kanal | Messgröße | Einheit |
|---|---|---|
| 3 | Ladedruck Ist, absolut | hPa |
| 4 | Umgebungsdruck | hPa |
| 6 | Ladedruck Soll, absolut | hPa |
| 32 | Berechneter relativer Ladedruck | bar |

Die optionalen [Mac-Prüfwerkzeuge](Mac-Prueftools.zip) bleiben auf dem Rechner. **Stick-pruefen.command** vergleicht den frisch vorbereiteten Stick mit allen 115 Installationsdateien. **Messung-pruefen.command** wertet die exportierte CSV lokal aus und vergleicht den errechneten Istwert mit Kanal 32. Dafür werden Python 3 und für die Auswertung die Xcode Command Line Tools benötigt. Die Prüfung kontrolliert die Berechnung. Die Genauigkeit der Sensoren erfordert eine unabhängige Referenz.

## Häufige Fragen

**Weshalb steht `APP_NOT_INSTALLED n57-monitor` im Bericht?**

Beim ersten Durchlauf richtet der USB-Installer CFW ein. Neue Apps werden anschließend im CFW-Menü ausgewählt. Die Meldung allein beschreibt keinen Installationsfehler.

**Was tun, wenn die Anzeige leer bleibt?**

Prüfe in **Diagnostics** die Verbindung und die erkannte DME. Bei einem Installationsproblem sichere zuerst `CFWINSTALL.TXT` vom Stick. Bei `PLUGIN_WRITE_FAILED` weitere Schreibversuche stoppen. Vor dem Teilen von Protokollen persönliche Daten und Fahrzeugkennungen entfernen.

**Wie entferne ich den Monitor?**

Öffne **Einstellungen → CFW → Install and manage apps → BMW CIC Live Monitor → Remove**. Der Ausbau des Frameworks ist ein separater Vorgang. Siehe [CFW-Installationsanleitung](https://github.com/josemalm32/cic-plugin-framework/blob/main/docs/user/install.md).

## Paket prüfen

[**paketcheck.py**](paketcheck.py) prüft mit Python 3 die heruntergeladene Installations-ZIP im selben Ordner. Optional vergleicht es jede enthaltene Datei mit dem vollständigen [Entwicklerarchiv aus Issue 8](https://github.com/josemalm32/cic-live-monitor/issues/8).

```sh
python3 paketcheck.py
python3 paketcheck.py --original CFW-0.9.2-Diagnostics-0.3.3-Monitor-0.5.7-usb.zip
```

SHA-256 von `CIC-MSD80-USB-Installation.zip`

```text
2e78eeb5154c8b40ee04dd2c267bea5574157d9ae34d58021786913a3a848740
```

## Quellen und Lizenz

Die 115 Dateien der USB-Auswahl wurden unverändert aus dem Testpaket von **josemalm32** übernommen. Die zusätzliche App BMW Diagnostics wurde weggelassen. Der Quellcode der CIC-Komponenten ist in den Originalprojekten verfügbar.

- [BMW CIC Live Monitor](https://github.com/josemalm32/cic-live-monitor)
- [CIC Plugin Framework](https://github.com/josemalm32/cic-plugin-framework)
- [Quellstände und Lizenzhinweise](NOTICE.md) · [PolyForm Noncommercial 1.0.0](LICENSE.md) · [LVGL-Lizenz](LVGL-LICENCE.txt)

Required Notice: Copyright (c) 2026 josemalm32 (https://github.com/josemalm32)

Unabhängiges, nichtkommerzielles Community-Projekt. Keine offizielle BMW-Software.
