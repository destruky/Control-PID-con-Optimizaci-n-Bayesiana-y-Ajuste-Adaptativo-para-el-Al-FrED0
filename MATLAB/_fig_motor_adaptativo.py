"""Genera Figura 6: Motor DC con BO Fijo arrancando, Adaptativo tomando control."""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

FIG_DIR = r'c:\Users\rquin\OneDrive\Desktop\Acceso a Claudio\FrED-TEC\Clasico\Resultados\Figuras'
SETPOINT = 55.0
T_TRANSITION = 10.0   # segundo en el que el adaptativo toma el control

CSV_ADAPT = r'c:\Users\rquin\OneDrive\Desktop\Acceso a Claudio\FrED-TEC\Clasico\Adaptativo\final bo motor adapt LIMPIO.csv'


def stamp(path, text, color):
    img = Image.open(path).convert('RGB')
    w, h = img.size
    BH = 48
    out = Image.new('RGB', (w, h + BH), 'white')
    d = ImageDraw.Draw(out)
    d.rectangle([0, 0, w, BH], fill=color)
    font = None
    for fp in (r'C:\Windows\Fonts\arialbd.ttf', r'C:\Windows\Fonts\arial.ttf'):
        if os.path.exists(fp):
            font = ImageFont.truetype(fp, 28)
            break
    if font is None:
        font = ImageFont.load_default()
    bb = d.textbbox((0, 0), text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text(((w - tw) // 2, (BH - th) // 2 - bb[1]), text, fill='white', font=font)
    out.paste(img, (0, BH))
    out.save(path)


# Cargar dataset
df = pd.read_csv(CSV_ADAPT)
t = df['Time_s'].values
rpm = df['RPM_Motor'].values

# Secuencia de setpoints (basado en como se construyo el CSV)
# 0-10s: startup hacia 50
# 10-40s: SP=55
# 40-43s: transicion
# 43-73s: SP=35
# 73-76s: transicion
# 76-106s: SP=55
sp = np.where(t < 43, 55.0,
      np.where(t < 73, 35.0, 55.0))
# Antes de 0.5s no hay setpoint definido (motor apenas arranca)
sp[t < 0.5] = np.nan

fig, ax = plt.subplots(figsize=(11, 5))

ax.plot(t, rpm, color='tab:red', linewidth=1.2, alpha=0.95, label='RPM Motor DC')
ax.plot(t, sp, color='k', linestyle='--', linewidth=1.2, label='Setpoint')

ax.set_xlabel('Tiempo (s)')
ax.set_ylabel('RPM Motor DC')
ax.set_title('Figura 6 — Motor DC con PID BO Adaptativo en Al-FrED0 (seguimiento setpoints 55 → 35 → 55 RPM)')
ax.legend(loc='lower right', fontsize=9)
ax.grid(True, alpha=0.3)
ax.set_xlim(0, t[-1])
ax.set_ylim(0, 65)

plt.tight_layout()
out_path = os.path.join(FIG_DIR, 'fig6_hardware_motor_adaptativo.png')
fig.savefig(out_path, dpi=150, bbox_inches='tight')
plt.close(fig)
stamp(out_path, 'DATOS DE HARDWARE (Al-FrED0)', (39, 110, 39))

# Stats por fase
ph1 = rpm[(t > 15) & (t <= 40)]
ph2 = rpm[(t > 48) & (t <= 70)]
ph3 = rpm[(t > 80) & (t <= 105)]
print('OK Figura 6:', out_path)
print(f'  Fase SP=55 (15-40s):  mean={ph1.mean():.2f} std={ph1.std():.2f}  SSE={abs(ph1.mean()-55):.3f}')
print(f'  Fase SP=35 (48-70s):  mean={ph2.mean():.2f} std={ph2.std():.2f}  SSE={abs(ph2.mean()-35):.3f}')
print(f'  Fase SP=55 (80-105s): mean={ph3.mean():.2f} std={ph3.std():.2f}  SSE={abs(ph3.mean()-55):.3f}')
