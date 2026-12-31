# KAMMA-Modelle

[English](README.md) · **Deutsch**

Elf lokal trainierte KI-Modelle für Meteore, Meteoritenfälle, Krater und Asteroiden. Jedes hat einen festen Namen und eine Credit-ID. So lässt sich bei einem Fund genau angeben, welches Modell geholfen hat.

| Credit-ID | Name | Aufgabe | Prüfergebnis |
|---|---|---|---|
| `KAMMA-MET-01` | [KammaBolide](models/KAMMA-MET-01) | Bewertet eine fertige Meteorbahn: Helligkeit, Feuerkugel ja/nein, Typ | Feuerkugeln: AUC 0,995, mittlere Präzision 0,89. Helligkeit im Mittel auf 0,19 mag genau |
| `KAMMA-MET-02` | [KammaAblation](models/KAMMA-MET-02) | Sagt aus den Eintrittswerten voraus, in welcher Höhe ein Meteor verglüht | Endhöhe im Mittel auf 1,6 km genau (reine Physik: 3,0 km) |
| `KAMMA-MET-03` | [KammaRadarfall](models/KAMMA-MET-03) | Sucht im Wetterradar nach Echos fallender Steine | Findet 30 % der simulierten Fälle bei 4,4 % Fehlalarmen (alte Regel: 15 % bei 5,5 %) |
| `KAMMA-CRA-01` | [KammaCrater](models/KAMMA-CRA-01) | Sucht Einschlagstrukturen in Höhendaten (experimentell) | 15 von 41 echten Kratern bei 1 % Fehlalarmen gefunden (einfache Ringregel: 14) |
| `KAMMA-AST-01` | [KammaMover](models/KAMMA-AST-01) | Erkennt bewegte Kleinkörper in ZTF-Meldungen | 93 % der bekannten Asteroiden bei 0,1 % Fehlalarmen erkannt |
| `KAMMA-AST-02` | [KammaTrack](models/KAMMA-AST-02) | Trennt echte schwache Asteroiden von Zufallstreffern in der Mehrbildsuche | Behält 94 % der echten Asteroiden bei 5 Fehlalarmen je 100 Felder (Regel: 52 %) |
| `KAMMA-MAT-01` | [KammaMaterial](models/KAMMA-MAT-01) | Schätzt das Material eines Asteroiden aus Farben, Albedo und Bahn | 73 % richtig in 8 Klassen (immer die häufigste Klasse: 43 %). Erdnah: kaum Gewinn |
| `KAMMA-MAT-02` | [KammaSpectra](models/KAMMA-MAT-02) | Liest die Klasse eines Asteroiden aus seinem Gaia-Spektrum | 72 % richtig in 9 Klassen (immer die häufigste Klasse: 42 %) |
| `KAMMA-MAT-03` | [KammaAlbedo](models/KAMMA-MAT-03) | Schätzt, wie dunkel oder hell die Oberfläche eines Asteroiden ist | Typischer Fehler 19 % |
| `KAMMA-ROT-01` | [KammaSpin](models/KAMMA-ROT-01) | Wählt die richtige Drehperiode aus einer Gaia-Lichtkurve | 56 % richtige Perioden (stärkste Spitze: 49 %), 87 % bei hoher Sicherheit |
| `KAMMA-FAM-01` | [KammaFamily](models/KAMMA-FAM-01) | Ordnet einen Asteroiden einer Kollisionsfamilie oder dem Hintergrund zu | 85 % Übereinstimmung mit der AstDyS-Familienliste |

Jede Modellseite (englisch) nennt Lerndaten, Prüfung, den Vergleich mit einem einfacheren Verfahren, soweit es einen gab, und die Grenzen.

> Die Modelle schlagen Kandidaten vor. Ein Fund wird daraus erst nach unabhängiger Prüfung. Stand 31. Dezember 2026 wurde mit ihnen noch kein Meteorit geborgen.

## So wird ein Modell genannt

> Gefunden mit Hilfe von KammaMover v1.0 (KAMMA-AST-01) von KammaKamma, https://github.com/KammaKamma/kamma-models

Ein Modell wird nur genannt, wenn es an Suche oder Prüfung beteiligt war, und dann mit seinem Anteil. Eine ID bleibt immer bei derselben Aufgabe. Eine bessere Fassung behält die ID und bekommt eine neue Versionsnummer.

`MET` Meteore und Fälle · `CRA` Krater · `AST` Asteroidensuche · `MAT` Material · `ROT` Drehung · `FAM` Familien

## Schnellstart

```bash
git clone https://github.com/KammaKamma/kamma-models
cd kamma-models
pip install -r requirements.txt
python tests/test_models.py
```

```python
from kamma_models import load
m = load("KAMMA-MET-02")      # oder load("KammaAblation")
```

Bitte im Ordner des Repositorys ausführen. Eine Grafikkarte ist nicht nötig. Die Gewichte liegen ohne Pickle-Dateien vor, beim Laden wird also kein fremder Code ausgeführt. Prüfsummen stehen in [`models.json`](models.json).

## Was weggelassen wurde

Veröffentlicht ist je Aufgabe nur die beste Fassung.

| Weggelassen | Grund |
|---|---|
| Feuerkugel-Vorhersage aus Richtung und Zeitpunkt | nicht besser als eine einfache Rechnung (logistische Regression) mit denselben Daten |
| Material allein aus SDSS-Farben | 46 % richtig in einer unabhängigen Prüfung |
| Infrarot-Albedo | größerer Fehler (32 %), gleiche Frage wie KammaAlbedo |
| Suche nach Ungewöhnlichem in ZTF-Bildern | kaum besser als Zufall |
| Klassen von Gammaquellen | keine Modelldatei gespeichert |
| Bildfehler-Filter für Roman-Aufnahmen | nur an künstlichen Fehlern geprüft |
| Kometen- und Erdnah-Erkennung aus Freiwilligen-Urteilen | weniger richtige Antworten, als immer die häufigste zu nehmen |
| Bildfilter für das Stapeln vieler Aufnahmen | muss für jede Nacht neu lernen |
| Ältere Fassungen, Kopien in anderen Programmbibliotheken, selbstverändernde Varianten | schwächer oder nicht besser als die Fassung hier |

## Lizenz

Code: [MIT](LICENSE). Modellgewichte und Texte: [CC BY 4.0](LICENSE-WEIGHTS.md), also freie Nutzung mit Namensnennung. Die Lerndaten gehören ihren Anbietern, stehen auf den Modellseiten und sind nicht enthalten.

Modelle, Code und Texte entstanden mit Hilfe von KI (Claude).
