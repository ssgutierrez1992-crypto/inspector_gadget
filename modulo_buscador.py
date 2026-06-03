

import os
from pathlib import Path

def gadget_buscar_archivos(nombre_busqueda, ruta_inicial="/"):
    """
    Entrada: Nombre del archivo.
    Proceso: Rastrear todo el disco ignorando errores de carpetas protegidas.
    Salida: Lista de rutas encontradas.
    """
    archivos_encontrados = []
    ruta_base = Path(ruta_inicial).resolve()
    
    # Usamos un bloque try-except para atrapar los errores de permisos
    for carpeta_actual, subcarpetas, archivos in os.walk(ruta_base, onerror=lambda e: None):
        try:
            for archivo in archivos:
                if nombre_busqueda.lower() in archivo.lower():
                    ruta_completa = os.path.join(carpeta_actual, archivo)
                    archivos_encontrados.append(ruta_completa)
        except (PermissionError, FileNotFoundError):
            # Si no tenemos permisos para abrir una carpeta o archivo específico,
            # el Inspector simplemente la salta y continúa con el resto del disco.
            continue
                
    return archivos_encontrados

