# Reportes Tenable - Automatización

Scripts de Python para organizar y consolidar reportes mensuales de seguridad desde Tenable.

## Requisitos

- **Python**: 3.13 o superior
- **pdftk**: Debe estar instalado en el sistema
  ```bash
  sudo apt-get install pdftk  # Ubuntu/Debian
  ```

No se requieren dependencias adicionales de Python (solo librerías estándar).

## Flujo de Trabajo

### 1. Descargar archivos desde Tenable

Desde la plataforma Tenable, descarga:

**Advanced Scans (CSV y PDF):**
- Todos los archivos de escaneos avanzados

**Reportes de Dashboards** (solo PDF):
- Ir a: `Dashboards` → `Shared with me`
- Descargar los siguientes reportes:
  - Shared Vulnerability Management Overview
  - Shared Fundamental Cyber Hygiene Report Card
  - Shared General

### 2. Organizar archivos descargados

Coloca **SOLO los archivos de Advanced Scans** (CSV y PDF) en la carpeta:
```
downloaded_files/
```

### 3. Ejecutar script de limpieza y organización

```bash
python3 clean-scan-reports.py
```

**¿Qué hace este script?**
- Te solicita el mes y año en formato: `Mes-Año` (ejemplo: `Julio-2025`)
- Mueve los archivos CSV y PDF desde `downloaded_files/` a carpetas organizadas
- Normaliza los nombres de archivo para mejorar la legibilidad
- Agrupa archivos CSV y PDF relacionados en carpetas individuales
- Crea la estructura de directorios:
  ```
  Mes-Año/
  ├── Scans-Mes-Año/
  │   ├── Nessus_Network_OCI_Linux/
  │   │   ├── Nessus_Network_OCI_Linux.csv
  │   │   └── Nessus_Network_OCI_Linux.pdf
  │   └── ... (más carpetas de scans)
  └── Reportes-Mensuales-Mes-Año/  (vacía, para el siguiente paso)
  ```

### 4. Agregar reportes de Dashboards

Copia **manualmente** los 3 PDFs descargados de Dashboards en:
```
Mes-Año/Reportes-Mensuales-Mes-Año/
```

### 5. Generar reporte consolidado

```bash
python3 make-monthly-report.py
```

**¿Qué hace este script?**
- Te solicita nuevamente el mes y año (mismo formato: `Mes-Año`)
- Normaliza los nombres de todos los PDFs en la carpeta de reportes mensuales
- Unifica todos los PDFs en un solo archivo usando `pdftk`
- Guarda el reporte final como: `Mes-Año/Reporte-Mes-Año.pdf`

## Ejemplo Completo

```bash
# 1. Descargar archivos desde Tenable y colocarlos en downloaded_files/

# 2. Ejecutar script de organización
python3 clean-scan-reports.py
# → Ingresar: Julio-2025

# 3. Copiar los 3 PDFs de Dashboards en:
#    Julio-2025/Reportes-Mensuales-Julio-2025/

# 4. Generar reporte consolidado
python3 make-monthly-report.py
# → Ingresar: Julio-2025

# 5. El archivo final estará en:
#    Julio-2025/Reporte-Julio-2025.pdf
```

## Estructura Final de Directorios

```
Reportes-Tenable/
├── downloaded_files/          (vacía después de ejecutar clean-scan-reports.py)
├── Julio-2025/
│   ├── Scans-Julio-2025/
│   │   ├── Nessus_Network_OCI_Linux/
│   │   │   ├── Nessus_Network_OCI_Linux.csv
│   │   │   └── Nessus_Network_OCI_Linux.pdf
│   │   └── ... (más scans organizados)
│   ├── Reportes-Mensuales-Julio-2025/
│   │   ├── Shared_Vulnerability_Management_Overview.pdf
│   │   ├── Shared_Fundamental_Cyber_Hygiene_Report_Card.pdf
│   │   └── Shared_General.pdf
│   └── Reporte-Julio-2025.pdf  ← ARCHIVO FINAL
├── clean-scan-reports.py
├── make-monthly-report.py
└── README.md
```

## Notas

- Los nombres de los archivos PDF de Dashboards no necesitan un formato específico
- El script normaliza automáticamente todos los nombres de archivo
- Asegúrate de usar el mismo formato de mes y año (`Mes-Año`) en ambos scripts
- El reporte final consolida todos los PDFs en orden alfabético
