#!/usr/bin/env python3
import re
import shutil
from pathlib import Path


def normalize_filename(filename):
    """
    Normaliza los nombres de archivo eliminando caracteres especiales y patrones no deseados.
    Ejemplo:
    - Input: Nessus_Network___OCI___Linux_50knkh.pdf
    - Output: Nessus_Network_OCI_Linux.pdf
    """
    # Reemplazar múltiples guiones bajos o guiones por uno solo
    filename = re.sub(r"[_-]+", "_", filename)
    # Eliminar sufijos aleatorios como _tjc7dg antes de la extensión
    filename = re.sub(r"_([a-z0-9]{6})(\.[^.]+)$", r"\2", filename)
    return filename


def process_reports_directory(base_path, month_year):
    """
    Procesa los directorios CSV_Reports y PDF_Reports para normalizar nombres
    y organizar los archivos en carpetas por nombre común.
    """
    csv_dir = Path(base_path) / month_year / "Scans-Septiembre-2025" / "CSV_Reports"
    pdf_dir = Path(base_path) / month_year / "Scans-Septiembre-2025" / "PDF_Reports"
    output_base = Path(base_path) / month_year / "Scans-Septiembre-2025"

    # Crear directorio de salida si no existe
    output_base.mkdir(exist_ok=True)

    # Diccionario para agrupar archivos por nombre base
    file_groups = {}

    # Procesar archivos CSV
    for csv_file in csv_dir.glob("*.csv"):
        new_name = normalize_filename(csv_file.name)
        common_name = new_name.replace(".csv", "")
        file_groups[common_name] = {"csv": csv_file, "new_csv_name": new_name}

    # Procesar archivos PDF
    for pdf_file in pdf_dir.glob("*.pdf"):
        new_name = normalize_filename(pdf_file.name)
        common_name = new_name.replace(".pdf", "")

        if common_name in file_groups:
            file_groups[common_name]["pdf"] = pdf_file
            file_groups[common_name]["new_pdf_name"] = new_name
        else:
            file_groups[common_name] = {"pdf": pdf_file, "new_pdf_name": new_name}

    # Organizar archivos en carpetas
    for common_name, files in file_groups.items():
        report_dir = output_base / common_name
        report_dir.mkdir(exist_ok=True)

        # Mover y renombrar archivos CSV si existen
        if "csv" in files:
            new_csv_path = report_dir / files["new_csv_name"]
            shutil.move(str(files["csv"]), str(new_csv_path))
            print(f"Movido CSV: {files['csv'].name} -> {new_csv_path}")

        # Mover y renombrar archivos PDF si existen
        if "pdf" in files:
            new_pdf_path = report_dir / files["new_pdf_name"]
            shutil.move(str(files["pdf"]), str(new_pdf_path))
            print(f"Movido PDF: {files['pdf'].name} -> {new_pdf_path}")

    # Eliminar carpetas originales vacías
    try:
        csv_dir.rmdir()  # Eliminar CSV_Reports (debe estar vacío)
        print(f"Eliminada carpeta vacía: {csv_dir}")
    except OSError as e:
        print(f"No se pudo eliminar {csv_dir}: {e}")

    try:
        pdf_dir.rmdir()  # Eliminar PDF_Reports (debe estar vacío)
        print(f"Eliminada carpeta vacía: {pdf_dir}")
    except OSError as e:
        print(f"No se pudo eliminar {pdf_dir}: {e}")

    print(f"\nProceso completado. Reportes organizados en: {output_base}")


def main():
    print("=== Organizador de Reportes de Seguridad ===")
    # Obtener mes y año
    month_year = input("\nIngresa Mes y Año (ej: Julio-2025): ").strip()

    # Obtener la ruta base donde se ejecuta el script
    base_path = Path(__file__).parent

    # Crear la carpeta Mes-Año si no existe
    (base_path / month_year).mkdir(exist_ok=True)
    print(f"\nCarpeta creada: {base_path / month_year}")

    # Crear la carpeta Scans-Septiembre-2025 si no existe
    scans_base = base_path / month_year / "Scans-Septiembre-2025"
    scans_base.mkdir(parents=True, exist_ok=True)
    print(f"\nCarpeta de scans creada: {scans_base}")

    # mover los archivos csv de la carpeta downloded_files a la carpeta CSV_Reports
    # y los archivos pdf a la carpeta PDF_Reports
    # ambas carpetas dentro de Scans-Septiembre-2025
    files = Path(__file__).parent / "downloaded_files"
    if not files.exists():
        print(f"\nError: No se encontró el directorio {files}")
        return
    
    for file in files.iterdir():
        if file.suffix.lower() == ".csv":
            dest_dir = Path(__file__).parent / month_year / f"Scans-{month_year}" / "CSV_Reports"
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file), str(dest_dir / file.name))
            print(f"Movido CSV: {file.name} -> {dest_dir}")
        elif file.suffix.lower() == ".pdf":
            dest_dir = Path(__file__).parent / month_year / f"Scans-{month_year}" / "PDF_Reports"
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file), str(dest_dir / file.name))
            print(f"Movido PDF: {file.name} -> {dest_dir}")

    # Verificar estructura de directorios
    scans_dir = base_path / month_year / "Scans-Septiembre-2025"
    if not scans_dir.exists():
        print(f"\nError: No se encontró el directorio {scans_dir}")
        return

    # Procesar los reportes
    process_reports_directory(base_path, month_year)

    # Crear la carpeta Reportes-Mensuales-Septiembre-2025 si no existe
    report_dir = base_path / month_year / f"Reportes-Mensuales-{month_year}"
    report_dir.mkdir(exist_ok=True)
    print(f"\nCarpeta de reportes creada: {report_dir}")


if __name__ == "__main__":
    main()
