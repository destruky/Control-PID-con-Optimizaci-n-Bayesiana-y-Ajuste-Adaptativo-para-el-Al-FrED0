# Control PID con Optimización Bayesiana y Ajuste Adaptativo para el Al-FrED0

Entrega Expoingenierías — Tecnológico de Monterrey, Campus Monterrey
Equipo Clásico · Mayo 2026

## Equipo
- Rodrigo Quintero Casso
- Sergio René Castillo Cantú
- Mariana Ameyali Aguilar González
- Hans Enrique Velarde Barrón
- Adrián Oswaldo Salazar González

**Docente:** Dr. Erick Guadalupe Ramírez Cedillo

## Resumen

Sistema de control automático para el extrusor de filamento Al-FrED0 (FrED Factory, Tec de Monterrey). Reemplaza la sintonización manual de PID por **Optimización Bayesiana** sobre modelos identificados con `tfest()`, minimizando el criterio ITAE. Incluye un **módulo adaptativo** que re-identifica la planta en línea y re-optimiza ganancias ante cambios de operación.

**Resultados clave (hardware):**
- Hotend: −50 % en ITAE vs PID manual, ESS = 0.14 °C, adaptativo logra 0.01 °C fuera del punto de diseño.
- Motor DC: ESS = 0.3 RPM, equivalente al PID Tuner (limitado por fricción mecánica del extrusor).

## Estructura del repositorio

```
Entrega_Expo_Clasico/
├── README.md                  ← este archivo
│
├── Apendice/                  ← Documentación final entregable
│   ├── Reporte/               · Reporte académico (.md + .pdf)
│   ├── Poster/                · Poster científico
│   └── Presentacion/          · Slide deck de presentación
│
├── MAIN_F/                    ← Firmware Arduino — control PID estático
│   ├── MAIN_F.ino             · Sketch principal
│   ├── MOTORDC.h              · Driver motor DC + encoder
│   ├── HOTEND.h               · Driver hotend + termistor Steinhart-Hart
│   ├── PIN_MAP.h              · Pinout RAMPS 1.4
│   └── AlFrED0_GUI.py         · GUI Python para envío de setpoints y captura
│
├── Adaptativo/                ← Sistema adaptativo (Python)
│   ├── BO_Adaptativo_Worker.py · Worker PyQt5 (monitoreo + re-sintonización)
│   ├── bo_pid.py              · Optimización Bayesiana online (gp_minimize)
│   ├── sysid.py               · Identificación ARX online
│   ├── drift_detector.py      · Detector de drift por NRMSE de residuos
│   ├── AlFrED0_GUI_Adaptativo.py · GUI adaptativa
│   └── README.md              · Documentación del módulo
│
├── MATLAB/                    ← Optimización Bayesiana offline + simulación
│   ├── BOPIDDCMOTOR.m         · BO motor con bayesopt()
│   ├── bo_hotend_python.py    · BO hotend con gp_minimize (Python)
│   ├── pidtuner_baseline.m    · Baseline PID Tuner
│   ├── simular_realista.m     · Simulación discreta con anti-windup + saturación
│   └── generar_figuras_reporte.m · Script de generación de figuras
│
├── PRBS_Test/                 ← Identificación experimental
│   ├── PRBS_Test_DC/          · Sketch PRBS motor DC
│   ├── PRBS_Test_Hotend/      · Sketch escalones hotend
│   └── Info/Buena/            · Datos CSV + scripts tfest() + G(s) mat
│
└── Resultados/                ← Datos y figuras finales
    ├── CSVs/                  · Capturas hardware (PID Manual, Tuner, BO, Adaptativo)
    └── Figuras/               · Plots overlay, validación G(s), trayectoria K(t)
```

## Metodología

1. **Identificación**: `tfest()` (MATLAB) sobre PRBS motor (FIT 64.7 %) y escalones hotend (FIT 88.1 %)
2. **Optimización BO**: `bayesopt()` MATLAB (motor) y `gp_minimize()` Python (hotend); 10 evaluaciones, minimizando ITAE
3. **Validación**: simulación discreta (Ts = 0.1 s) con saturación PWM + anti-windup + filtro encoder
4. **Implementación**: Arduino Mega 2560 + RAMPS 1.4 a 115 200 baud
5. **Adaptativo**: monitoreo continuo, ARX online, re-identificación + re-BO al detectar drift

## Hardware

- **Arduino Mega 2560 + RAMPS 1.4**
- **Motor DC**: encoder 4704 p/rev, zona muerta PWM < 120
- **Hotend**: termistor en T2 (A15), Steinhart-Hart, shutdown > 255 °C
- **Pinout**: motor D9, hotend D10, ventilador D8, termistor A15, encoder C1=18 / C2=19

## Referencias

Ver bibliografía completa en `Apendice/Reporte/Expoingenieria_Clasico.md`.
