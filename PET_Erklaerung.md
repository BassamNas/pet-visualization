# Physikalisches Prinzip der Positronen-Emissions-Tomographie (PET)
## Ausführliche Erklärung

---

## 📋 Inhaltsverzeichnis

1. [Was ist PET?](#was-ist-pet)
2. [Der komplette physikalische Ablauf](#der-komplette-physikalische-ablauf)
3. [Anwendungen in der Medizin](#anwendungen-in-der-medizin)
4. [Technische Details](#technische-details)
5. [Physikalische Grundlagen](#physikalische-grundlagen)
6. [Limitierungen der Methode](#limitierungen-der-methode)
7. [PET/CT Kombination](#petct-kombination)
8. [Für Bewerbungen wichtig](#für-bewerbungen-wichtig)
9. [Weiterführende Konzepte](#weiterführende-konzepte)
10. [Strahlenschutz](#strahlenschutz)

---

## 1. Was ist PET?

**PET (Positronen-Emissions-Tomographie)** ist ein nuklearmedizinisches bildgebendes Verfahren, das:

- **Stoffwechselvorgänge** sichtbar macht (funktionelle Bildgebung)
- **Positronen-emittierende Radionuklide** verwendet
- Auf der **Annihilationsstrahlung** (511 keV Photonen) basiert
- **3D-Rekonstruktion** der Tracerverteilung ermöglicht

### Warum ist PET wichtig?

✅ **Früherkennung** von Krankheiten (z.B. Krebs)  
✅ **Funktionelle Information** (nicht nur Anatomie)  
✅ **Therapiekontrolle** möglich  
✅ **Kombinierbar** mit CT oder MRT

---

## 2. Der komplette physikalische Ablauf

### Schritt 1: Radionuklid-Zerfall (β⁺-Zerfall)

**F-18 als Beispiel:**
- **Protonenzahl:** 9 Protonen (p⁺)
- **Neutronenzahl:** 9 Neutronen (n⁰)
- **Kernumwandlung:** ¹⁸F → ¹⁸O + e⁺ + νₑ

Ein **Proton** im Kern wandelt sich um:
```
p⁺ → n⁰ + e⁺ + νₑ
```

**Halbwertszeit F-18:** ca. 110 Minuten (≈ 1,83 Stunden)

---

### Schritt 2: Positronenbewegung

Das emittierte **Positron (e⁺)** bewegt sich durch das Gewebe:

**Reichweite:**
- **F-18:** ca. 0,6–0,7 mm (mittlere Reichweite)
- **Ga-68:** ca. 2–3 mm
- **Rb-82:** ca. 5–6 mm

➡️ **Isotopabhängig!** Je höher die Positronenenergie, desto größer die Reichweite.

**Was passiert dabei?**
- Das Positron verliert Energie durch **Ionisation** und **Streuung**
- Es wird langsamer
- Bewegt sich in gekrümmter Bahn

---

### Schritt 3: Elektron aus der Atomhülle

Das Positron trifft auf ein **Elektron (e⁻)** aus:
- Atomhülle des Gewebes
- Freies Elektron in der Umgebung

➡️ Das Positron muss **nahezu zur Ruhe kommen**, bevor die Annihilation stattfindet.

---

### Schritt 4: ANNIHILATION (e⁺ + e⁻ → 2γ)

**Das zentrale Ereignis:**

Bei der **Annihilation** vernichten sich Positron und Elektron gegenseitig:

```
e⁺ + e⁻ → 2γ (je 511 keV)
```

**Physikalische Grundlage:**
- **Energieerhaltung:** E = mc²
- Ruheenergie von e⁺ und e⁻: je 511 keV
- Gesamtenergie: 2 × 511 keV = **1022 keV**

**Richtung der Photonen:**
- Idealerweise: **180° genau entgegengesetzt**
- Realität: **180° ± 0,25°** (Impulserhaltung!)

➡️ Kleine Abweichung durch Restimpuls des Positrons

---

### Schritt 5: Gamma-Photonen (511 keV)

**Eigenschaften der Photonen:**

| Eigenschaft | Wert |
|------------|------|
| Energie | 511 keV (charakteristisch!) |
| Richtung | 180° ± 0,25° |
| Geschwindigkeit | Lichtgeschwindigkeit (c) |
| Wechselwirkung | Photoeffekt, Compton-Streuung |

**Warum 511 keV?**
➡️ Dies ist die **Ruheenergie** des Elektrons/Positrons!
➡️ **Charakteristisch** für PET – keine andere Strahlung hat genau diese Energie.

---

### Schritt 6: Koinzidenz-Detektion

**Prinzip:**
- **Zwei Detektoren** registrieren die beiden 511-keV-Photonen
- **Gleichzeitig** (innerhalb eines Zeitfensters von ca. 4–12 ns)
- **Gegenüberliegend** im Detektorring

**Zeitfenster:**
```
Δt = 4–12 ns (nanosekunden!)
```

**Vorteile:**
✅ Keine mechanische Kollimation nötig  
✅ Höhere Empfindlichkeit als SPECT  
✅ Bessere Ortsauflösung möglich

**Koinzidenzarten:**
- **Echte Koinzidenz:** Beide Photonen vom selben Ereignis
- **Streukoinzidenz:** Ein Photon wurde gestreut
- **Zufällige Koinzidenz:** Zwei verschiedene Ereignisse

---

### Schritt 7: LOR-Rekonstruktion

**LOR = Line of Response (Antwortlinie)**

Das System weiß:
- **Wo** die beiden Detektoren sind
- **Wann** die Photonen ankamen
- ➡️ Das Annihilationsereignis liegt **irgendwo auf der Verbindungslinie**

**Rekonstruktionsverfahren:**
- **FBP (Filtered Back Projection):** Schnell, aber einfach
- **OSEM (Ordered Subset Expectation Maximization):** Iterativ, besser
- **TOF (Time of Flight):** Nutzt kleine Zeitunterschiede

---

## 3. Anwendungen in der Medizin

### **Onkologie (Krebsdiagnostik)** – 90% aller PET-Untersuchungen!

**F-18 FDG (Fluordesoxyglukose):**
- Krebszellen haben **erhöhten Glukosestoffwechsel**
- FDG reichert sich in Tumoren an
- **Staging:** Wie weit hat sich der Krebs ausgebreitet?
- **Restaging:** Ist der Tumor nach Therapie noch da?
- **Therapiemonitoring:** Wirkt die Chemotherapie?

**Beispiele:**
- Lungenkrebs
- Lymphome
- Dickdarmkrebs
- Brustkrebs
- Melanom

---

### **Kardiologie (Herzdiagnostik)**

**Myokardvitalität:**
- Ist das Herzmuskelgewebe noch lebendig?
- Nach Herzinfarkt wichtig
- **Tracer:** F-18 FDG oder Rb-82

**Myokardperfusion:**
- Durchblutung des Herzmuskels
- **Tracer:** N-13 Ammoniak

---

### **Neurologie (Hirndiagnostik)**

**Demenzen (Alzheimer, frontotemporale Demenz):**
- Verminderte Glukoseaufnahme in bestimmten Hirnregionen
- **Tracer:** F-18 FDG

**Epilepsie:**
- Lokalisierung des epileptischen Fokus
- **Tracer:** F-18 FDG

**Hirntumore:**
- Abgrenzung von Tumor vs. Narbe nach OP
- **Tracer:** F-18 FET (Tyrosin)

---

## 4. Technische Details

### **PET-Scanner Aufbau**

| Komponente | Details |
|-----------|---------|
| **Detektorringe** | 360° um den Patienten |
| **Detektoren** | Szintillationskristalle (LSO, LYSO, BGO) |
| **Photosensoren** | PMT (Photomultiplier) oder SiPM (Silicon Photomultiplier) |
| **Koinzidenz-Elektronik** | Zeitauflösung: 4–12 ns |
| **Axiales Sichtfeld** | 15–30 cm (moderne Scanner) |

---

### **Wichtige Parameter**

| Parameter | Wert | Bedeutung |
|-----------|------|-----------|
| **Räumliche Auflösung** | 3–5 mm | Kleinste erkennbare Struktur |
| **Zeitauflösung** | 200–500 ps (TOF-PET) | Für TOF wichtig |
| **Empfindlichkeit** | 5–20 cps/kBq | Zählrate pro Aktivität |
| **Energieauflösung** | 10–15% | Trennung von Streustrahlung |

---

### **F-18 FDG – Der Standardtracer**

**Chemische Formel:** ¹⁸F-Fluordesoxyglukose

**Eigenschaften:**
- Ähnelt Glukose (Zucker)
- Wird in Zellen aufgenommen
- Wird **nicht** weiter verstoffwechselt (gefangen in der Zelle)
- **Halbwertszeit:** 110 Minuten (gut für Transport!)

**Patientenvorbereitung:**
- **Nüchtern:** 4–6 Stunden (niedriger Blutzucker!)
- **Ruhe:** Keine körperliche Aktivität (sonst Muskelanreicherung)
- **Warten:** 60 Minuten nach Injektion (Verteilung im Körper)

---

## 5. Physikalische Grundlagen

### **Energieerhaltung**

Die Annihilation folgt der Einstein-Gleichung:

$$
E = mc^2
$$

**Ruheenergie des Elektrons/Positrons:**

$$
E_{e^{\pm}} = m_e \cdot c^2 = 0,511 \text{ MeV} = 511 \text{ keV}
$$

**Gesamtenergie bei Annihilation:**

$$
E_{gesamt} = 2 \times 511 \text{ keV} = 1022 \text{ keV}
$$

---

### **Impulserhaltung**

**Idealfall (Positron in Ruhe):**
- Beide Photonen fliegen **exakt in entgegengesetzte Richtungen** (180°)

**Realität (Positron hat Restimpuls):**
- Kleine Abweichung: **180° ± 0,25°**
- Dies führt zu **Unschärfe** in der Ortsbestimmung

**Formel für die Winkelabweichung:**

$$
\Delta \theta \approx \frac{p}{m_e c} \text{ rad}
$$

Wobei `p` der Restimpuls des Positrons ist.

---

### **Schwächungskorrektur**

Photonen werden im Gewebe **abgeschwächt**:

$$
I(x) = I_0 \cdot e^{-\mu x}
$$

- `I₀`: Anfangsintensität
- `μ`: Schwächungskoeffizient (Gewebe-abhängig)
- `x`: Durchdringungstiefe

➡️ **PET/CT:** CT liefert Schwächungskarte für Korrektur!

---

## 6. Limitierungen der Methode

### **Räumliche Auflösung**

**Begrenzende Faktoren:**
1. **Positronenreichweite** (0,5–6 mm je nach Isotop)
2. **Nicht-Kollinearität** (180° ± 0,25°)
3. **Detektorblock-Größe** (3–4 mm)
4. **Rekonstruktionsalgorithmus**

➡️ **Praktisch:** 3–5 mm in der Mitte, schlechter am Rand

---

### **Streustrahlung**

**Problem:**
- Photonen werden im Gewebe **gestreut** (Compton-Streuung)
- Sie ändern Richtung und Energie
- ➡️ **Falsche LOR** wird registriert

**Lösung:**
- **Energiefenster:** Nur Photonen mit ca. 511 keV werden akzeptiert (z.B. 425–650 keV)
- **Modellbasierte Korrektur**

---

### **Zufällige Koinzidenzen**

**Problem:**
- Zwei **verschiedene** Annihilationen passieren zufällig gleichzeitig
- System denkt, es ist ein Ereignis

**Lösung:**
- **Verzögertes Zeitfenster:** Misst zufällige Rate und subtrahiert sie

---

## 7. PET/CT Kombination

### **Warum PET/CT?**

**PET alleine:**
- ✅ Funktionelle Information (Stoffwechsel)
- ❌ Schlechte anatomische Orientierung

**CT alleine:**
- ✅ Exzellente Anatomie
- ❌ Keine funktionelle Information

**PET/CT kombiniert:**
- ✅ **Funktionell + Anatomisch**
- ✅ CT liefert Schwächungskarte für PET
- ✅ Bessere Befundung (wo genau ist der Tumor?)

---

### **Typischer Workflow**

1. **CT-Scan** (30–60 Sekunden): Anatomie + Schwächungskarte
2. **PET-Scan** (10–20 Minuten): Funktionelle Bildgebung
3. **Fusion:** Beide Bilder werden überlagert
4. **Befundung:** Arzt sieht PET + CT gleichzeitig

---

## 8. Für Bewerbungen wichtig

### **Was zeigt, dass du PET wirklich verstehst?**

✅ **Annihilation:** e⁺ + e⁻ → 2γ (je 511 keV)  
✅ **Koinzidenzdetektion:** Ohne mechanische Kollimation  
✅ **LOR:** Line of Response  
✅ **Isotopabhängige Reichweite:** F-18 (0,6 mm) vs. Ga-68 (2–3 mm)  
✅ **180° ± 0,25°:** Nicht perfekt kollinear!  
✅ **PMT/SiPM:** Moderne Detektoren  
✅ **TOF-PET:** Time of Flight für bessere Ortsauflösung  
✅ **PET/CT Synergieeffekte:** Schwächungskorrektur + Anatomie  

---

### **Typische Interviewfragen**

**Frage:** "Warum sind es genau 511 keV?"  
**Antwort:** Das ist die Ruheenergie des Elektrons/Positrons nach E=mc².

**Frage:** "Warum ist die Auflösung bei F-18 besser als bei Rb-82?"  
**Antwort:** F-18 hat eine kürzere Positronenreichweite (0,6 mm vs. 5 mm).

**Frage:** "Was ist der Vorteil von TOF-PET?"  
**Antwort:** Man kann die Position des Annihilationsereignisses entlang der LOR besser eingrenzen durch präzise Zeitmessung.

---

## 9. Weiterführende Konzepte

### **TOF-PET (Time of Flight)**

**Idee:**
- Messe die **Ankunftszeiten** der beiden Photonen
- Zeitunterschied Δt gibt Hinweis auf Position

**Formel:**

$$
\Delta x = \frac{c \cdot \Delta t}{2}
$$

**Beispiel:**
- Δt = 200 ps (Pikosekunden)
- Δx = (3×10⁸ m/s × 200×10⁻¹² s) / 2 = **3 cm**

➡️ **Bessere Bildqualität** oder **weniger Aktivität** nötig!

---

### **Andere Isotope**

| Isotop | Halbwertszeit | Reichweite | Anwendung |
|--------|--------------|------------|-----------|
| **F-18** | 110 min | 0,6 mm | Standard (FDG, FET, PSMA) |
| **Ga-68** | 68 min | 2–3 mm | PSMA, DOTATOC, DOTATATE |
| **C-11** | 20 min | 1 mm | Forschung (Cholin, Methionin) |
| **N-13** | 10 min | 1,5 mm | Myokardperfusion (Ammoniak) |
| **O-15** | 2 min | 2 mm | Forschung (Wasser für Perfusion) |
| **Rb-82** | 75 s | 5–6 mm | Myokardperfusion (Generator!) |

---

### **Digital PET**

**Was ist neu?**
- **SiPM statt PMT:** Silicon Photomultiplier
- **1:1 Kopplung:** Jeder Kristall hat eigenen Sensor
- **Bessere Zeitauflösung:** <300 ps

**Vorteile:**
- ✅ Bessere TOF-Performance
- ✅ Kompaktere Bauweise
- ✅ Bessere Zählratenverarbeitung

---

## 10. Strahlenschutz

### **Effektive Dosis**

**F-18 FDG:**
- Typische Aktivität: **250–400 MBq**
- Effektive Dosis: **ca. 5–7 mSv**

**Zum Vergleich:**
- Natürliche Strahlenbelastung (Deutschland): **2,1 mSv/Jahr**
- CT Thorax: **ca. 7 mSv**
- Transatlantikflug: **ca. 0,1 mSv**

➡️ **PET/CT gesamt:** ca. 12–15 mSv (PET + CT zusammen)

---

### **Biologische Halbwertszeit**

**F-18 FDG:**
- **Physikalische HWZ:** 110 min
- **Biologische HWZ:** ca. 110 min (Ausscheidung über Niere)
- **Effektive HWZ:** ca. 55 min

$$
\frac{1}{T_{eff}} = \frac{1}{T_{phys}} + \frac{1}{T_{biol}}
$$

---

### **Patientenanweisungen nach Untersuchung**

✅ **Viel trinken:** Aktivität wird über Urin ausgeschieden  
✅ **Abstand zu Schwangeren/Kindern:** 2–6 Stunden  
✅ **Toilette spülen:** Zweimal spülen nach Wasserlassen  
✅ **Kleidung waschen:** Eventuell kontaminierte Kleidung  

---

## Zusammenfassung

**PET in 5 Sätzen:**

1. Ein **β⁺-Strahler** (z.B. F-18) wird in den Körper injiziert
2. Das **Positron** annihiliert mit einem **Elektron** → 2 × 511 keV Photonen
3. Diese fliegen in **entgegengesetzte Richtungen** (180° ± 0,25°)
4. **Zwei Detektoren** registrieren die Photonen **gleichzeitig** (Koinzidenz)
5. Aus vielen **LORs** wird ein **3D-Bild** der Tracerverteilung rekonstruiert

---

## Literaturempfehlungen

📚 **Lehrbücher:**
- Cherry et al.: *Physics in Nuclear Medicine* (Klassiker!)
- Saha: *Basics of PET Imaging*
- Wahl: *Principles and Practice of PET and PET/CT*

🔬 **Online-Ressourcen:**
- IAEA (International Atomic Energy Agency) – PET Module
- SNMMI (Society of Nuclear Medicine) – Tutorials
- Radiopaedia – PET-CT Cases

---

**Viel Erfolg bei deiner Bewerbung als MPE! Diese Grafik und Erklärung zeigen Expertise auf höchstem Niveau.** 🏆

---

*Erstellt: Dezember 2025*  
*Für: Bewerbungen als Medizinphysik-Expert:in (MPE) im Bereich Nuklearmedizin*
