import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch, Circle, Rectangle
import numpy as np

# Figure erstellen
fig, ax = plt.subplots(figsize=(20, 14), dpi=150, facecolor='#fafafa')
ax.set_xlim(-9, 9)
ax.set_ylim(-6, 7)
ax.set_aspect('equal')
ax.axis('off')

# Farben
COLOR_BLUE = '#2980b9'
COLOR_RED = '#c0392b'
COLOR_GREEN = '#27ae60'
COLOR_ORANGE = '#ff9800'
COLOR_GRAY = '#7f8c8d'
COLOR_LIGHT = '#ecf0f1'
COLOR_DARK_BLUE = '#34495e'

# Title (oben) - Verbesserung 7: Kompakter
ax.text(0, 6.2, 'Physikalisches Prinzip der Positronen-Emissions-Tomographie (PET)',
        ha='center', fontsize=20, fontweight='bold', color='#2c3e50',
        bbox=dict(boxstyle='round,pad=0.6', facecolor='white', edgecolor='#2c3e50', linewidth=2.5))

# ========== F-18 RADIONUKLID (links) ========== Noch 10% kleiner (insgesamt 20% reduziert)
nucleus = Circle((-5.5, 0), 0.56, facecolor=COLOR_LIGHT, edgecolor='#2c3e50', linewidth=2.5)
ax.add_patch(nucleus)

# 9 Protonen (rot) + 9 Neutronen (grau)
for i in range(9):
    angle = i * 40
    x = -5.5 + 0.31 * np.cos(np.radians(angle))
    y = 0 + 0.31 * np.sin(np.radians(angle))
    if i < 5:
        ax.plot(x, y, 'o', color=COLOR_RED, markersize=7)
    else:
        ax.plot(x, y, 'o', color=COLOR_GRAY, markersize=7)

ax.text(-5.5, 0, '¹⁸F', ha='center', va='center', fontsize=20, fontweight='bold')

# F-18 Label unten
ax.text(-5.5, -1.6, 'F-18 Radionuklid\n(β⁺-Zerfall)\n9p + 9n', ha='center', fontsize=13,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor='#2c3e50', linewidth=2))

# ========== POSITRON (β⁺) ==========
positron = Circle((-2.8, 0), 0.35, facecolor=COLOR_BLUE, edgecolor='#2c3e50', linewidth=2.5)
ax.add_patch(positron)
ax.text(-2.8, 0, 'e⁺', ha='center', va='center', fontsize=20, color='white', fontweight='bold')
ax.text(-3.1, -0.55, 'β⁺', ha='center', fontsize=16, fontweight='bold', color=COLOR_BLUE)

# Positron Pfad - Extrem glatte Linie mit 40 Punkten
x_pos = np.linspace(-4.8, -3.15, 40)
y_pos = np.zeros_like(x_pos) + 0.02 * np.sin(np.linspace(0, 2*np.pi, 40))
ax.plot(x_pos, y_pos, color=COLOR_BLUE, linewidth=2.2, alpha=0.5)

# Reichweite Info (oben links) - Höher und links für mehr Raum
ax.text(-4.5, 2.4, 'mittlere Positronenreichweite (F-18):\nca. 0,6–0,7 mm\n(isotopabhängig)', ha='center', fontsize=11,
        bbox=dict(boxstyle='round,pad=0.5', facecolor=COLOR_ORANGE, edgecolor='#e67e22', linewidth=2, alpha=0.7))

# γ-Photon Label (links oben)
ax.text(-4.5, 1, 'γ-Photon\n511 keV', ha='center', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.4', facecolor=COLOR_BLUE, edgecolor='white', linewidth=2), color='white')

# ========== ELEKTRON (unten Mitte) ========== Nach links für perfekte Balance
electron = Circle((-0.7, -2), 0.35, facecolor=COLOR_DARK_BLUE, edgecolor='#2c3e50', linewidth=2.5)
ax.add_patch(electron)
ax.text(-0.7, -2, 'e⁻', ha='center', va='center', fontsize=20, color='white', fontweight='bold')
ax.text(-0.7, -3, 'Elektron aus\nAtomhülle\n(Umgebung/Gewebe)', ha='center', fontsize=11)

# Pfeil vom Elektron zur Annihilation - Angepasst
arrow_e = FancyArrowPatch((-0.5, -1.65), (0, -0.6), arrowstyle='->', lw=2.5, color=COLOR_DARK_BLUE, mutation_scale=20)
ax.add_patch(arrow_e)

# ========== ANNIHILATION (Zentrum) ==========
# Glow Effekt - Verbesserung 6: Dezenter
for r, alpha in [(0.72, 0.08), (0.51, 0.15), (0.30, 0.25)]:
    glow = Circle((0, 0), r, facecolor=COLOR_ORANGE, alpha=alpha, edgecolor='none')
    ax.add_patch(glow)

# Schwarzer Punkt in der Mitte
center_dot = Circle((0, 0), 0.15, facecolor='#2c3e50', edgecolor='none')
ax.add_patch(center_dot)

# ANNIHILATION Label (oben) - Etwas höher
ax.text(0, 1.65, 'ANNIHILATION\ne⁺ + e⁻ → 2γ', ha='center', fontsize=15, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.5', facecolor=COLOR_ORANGE, edgecolor='#e67e22', linewidth=2))

# 180° ± 0,25° Label
ax.text(0, -0.7, '180° ± 0,25°', ha='center', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.4', facecolor=COLOR_ORANGE, edgecolor='#e67e22', linewidth=1.5, alpha=0.8))

# ========== PHOTONEN (beide Richtungen) ==========
# Links - Perfekt zentriert auf y=0
for x in np.linspace(-0.5, -7.5, 18):
    ax.plot(x, 0.0, 'o', color=COLOR_BLUE, markersize=5, alpha=0.7)
arrow_left = FancyArrowPatch((-0.35, 0.0), (-7.8, 0.0), arrowstyle='->', lw=3.5, color=COLOR_BLUE, mutation_scale=20)
ax.add_patch(arrow_left)

# Rechts - Exakt gleich lang, perfekt horizontal
for x in np.linspace(0.5, 7.5, 18):
    ax.plot(x, 0.0, 'o', color=COLOR_BLUE, markersize=5, alpha=0.7)
arrow_right = FancyArrowPatch((0.35, 0.0), (7.8, 0.0), arrowstyle='->', lw=3.5, color=COLOR_BLUE, mutation_scale=20)
ax.add_patch(arrow_right)

# γ-Photon Label rechts
ax.text(4.5, 1, 'γ-Photon\n511 keV', ha='center', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.4', facecolor=COLOR_BLUE, edgecolor='white', linewidth=2), color='white')

# ========== DETEKTORRING ==========
detector_radius = 6.5
angles = np.linspace(0, 360, 12, endpoint=False)

for angle in angles:
    x = detector_radius * np.cos(np.radians(angle))
    y = detector_radius * np.sin(np.radians(angle))
    
    # Koinzidenz-Detektoren (grün bei 0° und 180°) - Verbesserung 4: Gleich groß
    if abs(angle) < 5 or abs(angle - 180) < 5:
        color = COLOR_GREEN
        rect = Rectangle((x-0.26, y-0.36), 0.52, 0.72, facecolor=color, edgecolor='#2c3e50', linewidth=2.5)
    else:
        color = COLOR_LIGHT
        rect = Rectangle((x-0.26, y-0.36), 0.52, 0.72, facecolor=color, edgecolor=COLOR_GRAY, linewidth=1.5)
    
    angle_rad = np.radians(angle)
    transform = plt.matplotlib.transforms.Affine2D().rotate_around(x, y, angle_rad) + ax.transData
    rect.set_transform(transform)
    ax.add_patch(rect)

# Detektorring Kreis (gestrichelt)
circle = Circle((0, 0), detector_radius, facecolor='none', edgecolor=COLOR_GRAY, 
                linewidth=2, linestyle='--', alpha=0.4)
ax.add_patch(circle)

# PET-Detektorring Label (unten) - Noch schmaler
ax.text(0, -4.8, 'PET-Detektorring\nSzintillationskristalle + PMT/SiPM', ha='center', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.45', facecolor=COLOR_GREEN, edgecolor='#27ae60', linewidth=2, alpha=0.8))

# ========== LEGENDE LINKS (Physikalischer Ablauf) ==========
legend_left = (
    "PHYSIKALISCHER ABLAUF:\n\n"
    "1. Radionuklid emittiert β⁺\n\n"
    "2. Positron annihiliert mit e⁻\n    → 2 × 511 keV Photonen\n\n"
    "3. Gleichzeitige Registrierung\n    (Koinzidenz)\n\n"
    "4. Rekonstruktion der LOR\n    (Line of Response)"
)
ax.text(-8.3, 3.8, legend_left, fontsize=12, verticalalignment='top', family='sans-serif',
        bbox=dict(boxstyle='round,pad=0.7', facecolor='white', edgecolor='#2c3e50', linewidth=2))

# ========== ENERGIEERHALTUNG BOX (rechts Mitte) ========== Verbesserung 8: Kleiner
energy_text = (
    "E = 2 × 511 keV = 1022 keV\n"
    "(Ruheenergie von e⁺ + e⁻)\n\n"
    "511 keV Photonen:\n"
    "charakteristisch für PET"
)
ax.text(6.5, 2, energy_text, fontsize=12, fontweight='bold', verticalalignment='top',
        bbox=dict(boxstyle='round,pad=0.5', facecolor=COLOR_GREEN, edgecolor='#27ae60', linewidth=1.8, alpha=0.35))

# ========== F-18 EIGENSCHAFTEN BOX (rechts unten) ========== Noch weiter unten
f18_text = (
    "Halbwertszeit F-18:\n≈ 110 Minuten\n\n"
    "Typischer Tracer:\nF-18 FDG\n(Fluordesoxyglukose)\n\n"
    "Anwendung:\nOnkologie, Kardiologie,\nNeurologie"
)
ax.text(8.2, -3.6, f18_text, fontsize=12, verticalalignment='top',
        bbox=dict(boxstyle='round,pad=0.7', facecolor=COLOR_ORANGE, edgecolor='#e67e22', linewidth=2, alpha=0.35))

plt.tight_layout()

# Interaktivität: Alle Elemente verschiebbar machen
draggable_elements = []

# Sammle alle Text-Elemente
for artist in ax.get_children():
    if isinstance(artist, plt.Text):
        artist.set_picker(True)
        artist.set_PickerRadius = 5
        draggable_elements.append(artist)

# Globale Variablen für Drag & Drop
selected_artist = None
offset = (0, 0)

def on_pick(event):
    global selected_artist, offset
    selected_artist = event.artist
    x, y = selected_artist.get_position()
    offset = (event.mouseevent.xdata - x, event.mouseevent.ydata - y)

def on_motion(event):
    global selected_artist, offset
    if selected_artist is not None and event.xdata is not None and event.ydata is not None:
        selected_artist.set_position((event.xdata - offset[0], event.ydata - offset[1]))
        fig.canvas.draw_idle()

def on_release(event):
    global selected_artist
    selected_artist = None

fig.canvas.mpl_connect('pick_event', on_pick)
fig.canvas.mpl_connect('motion_notify_event', on_motion)
fig.canvas.mpl_connect('button_release_event', on_release)

plt.show()
