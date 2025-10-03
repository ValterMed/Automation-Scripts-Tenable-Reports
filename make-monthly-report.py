#!/usr/bin/env python3
import os
import re
import subprocess


def normalize_filename(filename):
    new_name = filename.replace("Shared+-+", "")
    new_name = re.sub(r"[\+\-\(\)]", "_", new_name)
    new_name = new_name.replace(" ", "_")
    new_name = re.sub(r"_+", "_", new_name)
    parts = new_name.rsplit("_", 1)
    new_filename = "".join(parts)
    return new_filename


def clean_pdf_names(directory_path):
    """Limpia los nombres de los archivos PDF en el directorio especificado"""
    try:
        if not os.path.exists(directory_path):
            print(f"Error: El directorio {directory_path} no existe")
            return False

        renamed_files = []
        for filename in os.listdir(directory_path):
            if filename.lower().endswith(".pdf"):
                old_path = os.path.join(directory_path, filename)
                new_name = normalize_filename(filename)
                new_path = os.path.join(directory_path, new_name)

                if new_path != old_path:
                    print(f'Renombrando: "{filename}" -> "{new_name}"')
                    os.rename(old_path, new_path)
                    renamed_files.append(new_name)

        return True
    except Exception as e:
        print(f"Error al renombrar archivos: {str(e)}")
        return False


def merge_pdfs_with_pdftk(directory_path, output_filename):
    """Une todos los PDFs en un directorio usando pdftk"""
    try:
        # Verificar si pdftk está instalado
        if not subprocess.run(["which", "pdftk"], capture_output=True).returncode == 0:
            print("Error: pdftk no está instalado en el sistema.")
            return False

        # Obtener lista de PDFs ordenados
        pdf_files = sorted(
            [f for f in os.listdir(directory_path) if f.lower().endswith(".pdf")]
        )

        if not pdf_files:
            print("Error: No se encontraron archivos PDF en el directorio.")
            return False

        # Mostrar archivos que se van a unir
        print("\nArchivos PDF que se unirán:")
        for pdf in pdf_files:
            print(f"  - {pdf}")

        # Construir comando pdftk
        input_files = " ".join(
            [f'"{os.path.join(directory_path, f)}"' for f in pdf_files]
        )
        cmd = f'pdftk {input_files} cat output "{output_filename}"'

        print(f"\nEjecutando: {cmd}")

        # Ejecutar pdftk
        result = subprocess.run(cmd, shell=True, check=True)

        if result.returncode == 0:
            file_size = os.path.getsize(output_filename) / (1024 * 1024)  # Tamaño en MB
            print(f"\n✓ PDF unificado creado exitosamente: {output_filename}")
            print(f"Tamaño del archivo: {file_size:.2f} MB")
            # Mover el archivo unificado una carpeta arriba
            parent_dir = os.path.dirname(directory_path)
            final_path = os.path.join(parent_dir, os.path.basename(output_filename))
            os.rename(output_filename, final_path)

            # El archivo debio quedar en la ruta Reportes-Tenable/Julio-2025/Reporte-Julio-2025.pdf

            print(f"El archivo se ha movido a: {final_path}")
            return True
        else:
            print("\n✗ Error al unir los archivos PDF.")
            return False

    except subprocess.CalledProcessError as e:
        print(f"Error en pdftk: {str(e)}")
        return False
    except Exception as e:
        print(f"Error inesperado: {str(e)}")
        return False


def main():
    print("=== Script de Procesamiento de Reportes Mensuales ===")

    # Obtener mes y año
    period = input("\nIngresa Mes y Año separado por guión, ej: Julio-2025: ").strip()
    directory_path = f"./{period}/Reportes-Mensuales-{period}"
    # crear el directorio si no existe
    os.makedirs(directory_path, exist_ok=True)
    output_pdf = f"./{period}/Reporte-{period}.pdf"

    # Paso 1: Limpiar nombres de archivos
    print("\n[Paso 1/2] Normalizando nombres de archivos...")
    if not clean_pdf_names(directory_path):
        return

    # Paso 2: Unir PDFs
    print("\n[Paso 2/2] Uniendo archivos PDF...")
    merge_pdfs_with_pdftk(directory_path, output_pdf)


if __name__ == "__main__":
    main()
