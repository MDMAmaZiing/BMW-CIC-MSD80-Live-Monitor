# Herkunft der Software

Required Notice: Copyright (c) 2026 josemalm32 (https://github.com/josemalm32)

[CFW](https://github.com/josemalm32/cic-plugin-framework) und [BMW CIC Live Monitor](https://github.com/josemalm32/cic-live-monitor) stammen von **josemalm32**. Für diese Projekte gilt die [PolyForm Noncommercial License 1.0.0](LICENSE.md). Bitte die Lizenz und die Originalhinweise bei jeder Weitergabe beilegen. Die ZIP-Dateien enthalten die jeweiligen Lizenz- und Hinweistexte.

## USB-Paket

Die Quelle ist das vom Projektinhaber am 22. Dezember 2026 in [Issue 8](https://github.com/josemalm32/cic-live-monitor/issues/8) bereitgestellte Testarchiv `CFW-0.9.2-Diagnostics-0.3.3-Monitor-0.5.7-usb.zip`. Die dortige Fehlermeldung betraf ein MSD81.

SHA-256 des vollständigen Ausgangsarchivs

```text
a72a7d6d2dbcbfe99dde407acd00f0b6ed7e271c61a7cb944e01c28194a65c63
```

Die Auswahl für das E90-Projekt umfasst 115 unveränderte Dateien. Die separate App BMW Diagnostics und ihre zugehörigen Lizenzdateien wurden ausgelassen. Die Komprimierung und die Verzeichnisstruktur des ZIP-Containers können sich vom Original unterscheiden. Die enthaltenen Programme wurden als Binärdateien übernommen. Ein reproduzierbarer Neubau der Binärdateien wurde hier nicht nachgewiesen.

## N54 Boost 0.5.19 und 0.5.8

N54 Boost ist eine nichtkommerzielle Abwandlung von [CIC Live Monitor 0.5.10](https://github.com/josemalm32/cic-live-monitor/tree/v0.5.10) von **josemalm32** und steht ebenfalls unter der [PolyForm Noncommercial License 1.0.0](LICENSE.md). Geändert wurden vor allem die M5-Ansicht, die Bildausgabe, die Abfrage der Messwerte und das MSD80-Profil. Neu sind die Seiten Injektoren und Performance sowie das Lesen und Löschen des Fehlerspeichers, seit 0.5.19 auch die Ganganzeige, die Klappensteuerung und die Sprachauswahl. Die vollständige Differenz zum Original liegt im jeweiligen Quellarchiv unter `Entwicklung`. Die USB-Pakete wurden mit dem offenen Compiler [qnx6-sh4](https://github.com/ubis/qnx6-sh4-toolchain) (GCC 13.5.0) gebaut. Dessen Lizenztexte liegen den Paketen bei.

## Quellen und Ergänzungen

| Bestandteil | Herkunft |
|---|---|
| CFW 0.9.2 | [Quellstand des im Monitor referenzierten Frameworks](https://github.com/josemalm32/cic-plugin-framework/tree/dfc0380717a4cff4a57212db3a09d8d3bc3f446c) |
| Live Monitor 0.5.7 | [Zum Vergleich verwendeter Quellstand](https://github.com/josemalm32/cic-live-monitor/tree/9366ddc1aa4a412f42cf3953f8c55cc4a1beb554) |
| Grafikausgabe | [LVGL 8.3.11](https://github.com/lvgl/lvgl/tree/74d0a816a440eea53e030c4f1af842a94f7ce3d3) unter der [MIT-Lizenz](LVGL-LICENCE.txt) |
| Driving.png und Engine.png | Mit der Originalansicht des Live Monitors auf dem Mac erzeugte Darstellungen mit synthetischen Testwerten |
| M5.png, Optionen.png und Injektoren.png | Mac-Vorschau von N54 Boost mit synthetischen Testwerten |
| Mac-Prueftools.zip | Lokale USB-Prüfung und Auswertung mit einem für N54 Boost 0.3 angepassten Rechenkern aus dem Live Monitor. C- und Python-Quellen liegen im Archiv. |
| Deutsche Anleitung und Paketprüfung | Ergänzungen für diese Zusammenstellung |

Die Rechte der jeweiligen Urheber bleiben bestehen. Dieses Projekt ist unabhängig von BMW und den Originalprojekten. Die hier ergänzten Dateien werden ebenfalls für nichtkommerzielle Nutzung unter der [PolyForm Noncommercial License 1.0.0](LICENSE.md) bereitgestellt. Ausgenommen sind Bestandteile mit eigenen Lizenzbedingungen.
