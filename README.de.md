# KAMMA-Modelle

[English](README.md) · **Deutsch**

35 lokal trainierte KI-Modelle für die Astronomie, von Meteoren und Asteroiden bis zu Planeten, Sternen, Galaxien und dem kosmischen Netz. Jedes hat einen festen Namen und eine Credit-ID. So lässt sich bei einem Fund genau angeben, welches Modell geholfen hat.

### Meteore, Fälle und Krater

| Credit-ID | Name | Aufgabe | Prüfergebnis |
|---|---|---|---|
| `KAMMA-MET-01` | [KammaBolide](models/KAMMA-MET-01) | Bewertet eine fertige Meteorbahn: Helligkeit, Feuerkugel ja/nein, Typ | Feuerkugeln: AUC 0,995, mittlere Präzision 0,89. Helligkeit im Mittel auf 0,19 mag genau |
| `KAMMA-MET-02` | [KammaAblation](models/KAMMA-MET-02) | Sagt aus den Eintrittswerten voraus, in welcher Höhe ein Meteor verglüht | Endhöhe im Mittel auf 1,6 km genau (reine Physik: 3,0 km) |
| `KAMMA-MET-03` | [KammaRadarfall](models/KAMMA-MET-03) | Sucht im Wetterradar nach Echos fallender Steine | Findet 30 % der simulierten Fälle bei 4,4 % Fehlalarmen (alte Regel: 15 % bei 5,5 %) |
| `KAMMA-CRA-01` | [KammaCrater](models/KAMMA-CRA-01) | Sucht Einschlagstrukturen in Höhendaten (experimentell) | 15 von 41 echten Kratern bei 1 % Fehlalarmen gefunden (einfache Ringregel: 14) |

### Asteroiden und Kometen

| Credit-ID | Name | Aufgabe | Prüfergebnis |
|---|---|---|---|
| `KAMMA-AST-01` | [KammaMover](models/KAMMA-AST-01) | Erkennt bewegte Kleinkörper in ZTF-Meldungen | 93 % der bekannten Asteroiden bei 0,1 % Fehlalarmen erkannt |
| `KAMMA-AST-02` | [KammaTrack](models/KAMMA-AST-02) | Trennt echte schwache Asteroiden von Zufallstreffern in der Mehrbildsuche | Behält 94 % der echten Asteroiden bei 5 Fehlalarmen je 100 Felder (Regel: 52 %) |
| `KAMMA-AST-03` | [KammaStreak](models/KAMMA-AST-03) | Findet gerade Lichtspuren in ZTF-Bildausschnitten | Simulierte Spuren: 88 bis 98 % gefunden bei 0,1 % Fehlalarmen |
| `KAMMA-AST-04` | [KammaComet](models/KAMMA-AST-04) | Findet kometenartige Bahnen unter Asteroiden | 93 % der bekannten Kometen bei 1 % Fehlalarmen gefunden (nur aus der Bahn) |
| `KAMMA-MAT-01` | [KammaMaterial](models/KAMMA-MAT-01) | Schätzt das Material eines Asteroiden aus Farben, Albedo und Bahn | 73 % richtig in 8 Klassen (immer die häufigste Klasse: 43 %). Erdnah: kaum Gewinn |
| `KAMMA-MAT-02` | [KammaSpectra](models/KAMMA-MAT-02) | Liest die Klasse eines Asteroiden aus seinem Gaia-Spektrum | 72 % richtig in 9 Klassen (immer die häufigste Klasse: 42 %) |
| `KAMMA-MAT-03` | [KammaAlbedo](models/KAMMA-MAT-03) | Schätzt, wie dunkel oder hell die Oberfläche eines Asteroiden ist | Typischer Fehler 19 % |
| `KAMMA-ROT-01` | [KammaSpin](models/KAMMA-ROT-01) | Findet die Drehperiode eines Asteroiden in Gaia-Lichtkurven | Nie gesehene Asteroiden: 37 % richtig (v1.0: 34 %), 97 % bei sehr hoher Sicherheit (17 % der Fälle) |
| `KAMMA-FAM-01` | [KammaFamily](models/KAMMA-FAM-01) | Ordnet einen Asteroiden einer Kollisionsfamilie oder dem Hintergrund zu | 87 % Übereinstimmung mit der AstDyS-Familienliste, 98 % im Mittel über die Klassen |

### Planeten und Hinweise auf Leben oder Technik

| Credit-ID | Name | Aufgabe | Prüfergebnis |
|---|---|---|---|
| `KAMMA-PLA-01` | [KammaTransit](models/KAMMA-PLA-01) | Trennt echte Planeten von Fehlalarmen bei Kepler- und TESS-Transitsignalen | Kepler: AUC 0,970. TESS: AUC 0,957 |
| `KAMMA-BIO-01` | [KammaBiosphere](models/KAMMA-BIO-01) | Liest das Durchgangsspektrum eines Planeten: tote Welt, lebensähnliche Gase oder Spuren von Industrie | Nur Simulation: 86 % richtig in 7 Klassen bei Signal-Rausch 3 |
| `KAMMA-TEC-01` | [KammaDyson](models/KAMMA-TEC-01) | Sucht Sterne mit Infrarot-Überschuss wie bei einer teilweisen Dyson-Sphäre | Simulierte Hüllen ab 10 % Abdeckung: über 96 % gefunden bei 0,1 % Fehlalarmen |
| `KAMMA-JUP-01` | [KammaVortex](models/KAMMA-JUP-01) | Ordnet JunoCam-Nahaufnahmen von Jupiter: Wirbel, turbulent, Wolkenbänder, strukturlos | 87 % richtig in 4 Klassen (nur Farbe und Breitengrad: 76 %) |

### Sterne, Pulsare und Explosionen

| Credit-ID | Name | Aufgabe | Prüfergebnis |
|---|---|---|---|
| `KAMMA-STA-01` | [KammaDwarf](models/KAMMA-STA-01) | Findet Braune Zwerge und ultrakühle Sterne und schätzt den Spektraltyp | AUC 0,960. Spektraltyp in der Hälfte der Fälle auf 1 Unterklasse genau |
| `KAMMA-STA-02` | [KammaDisk](models/KAMMA-STA-02) | Findet junge Sterne mit Staubscheibe | 82 % gefunden bei 1 % Fehlalarmen (nur Farbe K - W3: 3 %) |
| `KAMMA-PSR-01` | [KammaPulsar](models/KAMMA-PSR-01) | Ordnet Neutronensterne nach ihrem Takt: gewöhnlich, Doppelsystem, RRAT, Magnetar, XDINS | Magnetare: 91 % gefunden bei 1 % Fehlalarmen. RRATs: schwach |
| `KAMMA-XRY-01` | [KammaAccretor](models/KAMMA-XRY-01) | Sagt, was eine harte Röntgenquelle antreibt: Schwarzes Loch, Neutronenstern, Weißer Zwerg oder Haufen | 73 % im Mittel über 8 Klassen (Zufall 12,5 %) |
| `KAMMA-GAM-01` | [KammaGamma](models/KAMMA-GAM-01) | Ordnet Fermi-Gammaquellen: Pulsare, Blazar-Arten und andere | Pulsare: AUC 0,984. 84 % richtig in 5 Klassen |
| `KAMMA-FRB-01` | [KammaBurst](models/KAMMA-FRB-01) | Findet einzelne schnelle Radioblitze, die wie Wiederholer aussehen | AUC 0,915 je Blitz, etwa 0,84 je Quelle |
| `KAMMA-TRA-01` | [KammaTransient](models/KAMMA-TRA-01) | Ordnet helle Himmelsblitze nach ihrer Lichtkurve: Supernova-Arten, Nova, zerrissener Stern | Zerrissene Sterne: 65 bis 70 % gefunden bei 1 % Fehlalarmen |
| `KAMMA-NEB-01` | [KammaBubble](models/KAMMA-NEB-01) | Findet Infrarotblasen um heiße Sterne in WISE-Bildern | 91 % richtig, halb Blasen, halb Vergleichsfelder (ohne Form: 82 %) |

### Galaxien, Schwarze Löcher und das kosmische Netz

| Credit-ID | Name | Aufgabe | Prüfergebnis |
|---|---|---|---|
| `KAMMA-GAL-01` | [KammaGalaxy](models/KAMMA-GAL-01) | Erkennt die Form einer Galaxie, auch Einsteinringe | 91 % richtig in 4 echten Klassen. Ringe nur in der Simulation geprüft |
| `KAMMA-GAL-02` | [KammaTidal](models/KAMMA-GAL-02) | Findet gestörte und verschmelzende Galaxien | Gestört oder nicht: AUC 0,89. 63 % richtig in 4 Klassen (Zufall 25 %) |
| `KAMMA-GAL-03` | [KammaSubhalo](models/KAMMA-GAL-03) | Unterscheidet Zwerggalaxien mit Dunkler Materie von Kugelsternhaufen | Grenzbereich: 95 % richtig (Größenregel: 83 %) |
| `KAMMA-GAL-04` | [KammaDim](models/KAMMA-GAL-04) | Findet Gaswolken, die Galaxien ohne sichtbare Sterne sein könnten | AUC 0,848, 48 % gefunden bei 5 % Fehlalarmen |
| `KAMMA-AGN-01` | [KammaNucleus](models/KAMMA-AGN-01) | Findet aktive Schwarze Löcher in Galaxien aus Farben und Form | Breite Linien: AUC 0,962. Verdeckt (Seyfert 2): AUC 0,917 |
| `KAMMA-QSO-01` | [KammaQuasar](models/KAMMA-QSO-01) | Trennt Quasare von Sternen und Galaxien mit Gaia- und WISE-Daten | 98,6 % der Quasare gefunden bei 1 % Fehlalarmen, 86 % bei 0,1 % |
| `KAMMA-QSO-02` | [KammaRedshift](models/KAMMA-QSO-02) | Schätzt die Rotverschiebung eines Quasars ohne Spektrum vom Boden | Typischer Fehler 0,022 in Δz/(1+z), 26 % liegen mehr als 0,1 daneben |
| `KAMMA-LSS-01` | [KammaCluster](models/KAMMA-LSS-01) | Findet Galaxien, die zu einem Galaxienhaufen gehören | AUC 0,944. 50 von 141 Röntgenhaufen wiedergefunden |
| `KAMMA-LSS-02` | [KammaWeb](models/KAMMA-LSS-02) | Kartiert das kosmische Netz: Superhaufen, Filamente und Leerräume | Superhaufen AUC 0,920, Filamente 0,864, Leerräume 0,795 |

### Teilchenphysik

| Credit-ID | Name | Aufgabe | Prüfergebnis |
|---|---|---|---|
| `KAMMA-JET-01` | [KammaJet](models/KAMMA-JET-01) | Sagt, ob ein Quark oder ein Gluon einen Teilchenstrahl ausgelöst hat | Simulation: AUC 0,902 (Formwerte: 0,876) |

Jede Modellseite (englisch) nennt Lerndaten, Prüfung, den Vergleich mit einem einfacheren Verfahren, soweit es einen gab, und die Grenzen.

> Die Modelle schlagen Kandidaten vor. Ein Fund wird daraus erst nach unabhängiger Prüfung. Stand 1. Januar 2027 wurde mit ihnen noch kein Meteorit geborgen und kein Zeichen von Leben oder Technik gefunden. Wurde ein Modell nur in der Simulation geprüft, steht das auf seiner Seite.

## So wird ein Modell genannt

> Gefunden mit Hilfe von KammaMover v1.0 (KAMMA-AST-01) von KammaKamma, https://github.com/KammaKamma/kamma-models

Ein Modell wird nur genannt, wenn es an Suche oder Prüfung beteiligt war, und dann mit seinem Anteil. Eine ID bleibt immer bei derselben Aufgabe. Eine bessere Fassung behält die ID und bekommt eine neue Versionsnummer.

`MET` Meteore und Fälle · `CRA` Krater · `AST` Asteroiden, Kometen, Lichtspuren · `MAT` Material · `ROT` Drehung · `FAM` Familien · `PLA` Exoplaneten · `BIO` Lebensspuren · `TEC` Technosignaturen · `JUP` Jupiter · `STA` Sterne · `PSR` Pulsare · `XRY` Röntgenquellen · `GAM` Gammaquellen · `FRB` schnelle Radioblitze · `TRA` kurzzeitige Himmelsereignisse · `NEB` Nebel · `GAL` Galaxien · `AGN` aktive Galaxienkerne · `QSO` Quasare · `LSS` großräumige Struktur · `JET` Teilchenstrahlen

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

Bitte im Ordner des Repositorys ausführen. Eine Grafikkarte ist nicht nötig. Die Gewichte liegen ohne Pickle-Dateien vor, beim Laden wird also kein fremder Code ausgeführt. Prüfsummen stehen in [`models.json`](models.json). Die Modelle liegen auch auf [Hugging Face](https://huggingface.co/kammakamma), jedes mit eigener Seite.

## Was weggelassen wurde

Veröffentlicht ist je Aufgabe nur die beste Fassung.

| Weggelassen | Grund |
|---|---|
| Feuerkugel-Vorhersage aus Richtung und Zeitpunkt | nicht besser als eine einfache Rechnung (logistische Regression) mit denselben Daten |
| Material allein aus SDSS-Farben | 46 % richtig in einer unabhängigen Prüfung |
| Infrarot-Albedo | größerer Fehler (32 %), gleiche Frage wie KammaAlbedo |
| Suche nach Ungewöhnlichem in ZTF-Bildern | kaum besser als Zufall |
| Mikrolinsen, Maser, sichtbare Nebelbilder | die Bedingungen der Datenanbieter erlauben die Weitergabe nicht eindeutig |
| Seltsame Röntgenblitze, ungewöhnliche Bauformen vor Sternen, kosmische Strings, Rotlicht-Überschuss, Weiße Zwerge | nicht besser als eine einfache Regel oder zu wenige echte Beispiele |
| Massen exotischer Hadronen | zu wenige gemessene Teilchen für eine faire Prüfung |
| Bildfehler-Filter für Roman-Aufnahmen | nur an künstlichen Fehlern geprüft |
| Kometen- und Erdnah-Erkennung aus Freiwilligen-Urteilen | weniger richtige Antworten, als immer die häufigste zu nehmen |
| Bildfilter für das Stapeln vieler Aufnahmen | muss für jede Nacht neu lernen |
| Ältere Fassungen, Kopien in anderen Programmbibliotheken, selbstverändernde Varianten | schwächer oder nicht besser als die Fassung hier |

## Lizenz

Code: [MIT](LICENSE). Modellgewichte und Texte: [CC BY 4.0](LICENSE-WEIGHTS.md), also freie Nutzung mit Namensnennung. Die Lerndaten gehören ihren Anbietern, stehen auf den Modellseiten und sind nicht enthalten.

Modelle, Code und Texte entstanden mit Hilfe von KI (Claude).
