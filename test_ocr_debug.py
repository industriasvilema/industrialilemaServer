#!/usr/bin/env python3
"""
Script de prueba para verificar el funcionamiento
del OCR con modo debug activado.
Este script ejecuta el análisis de documentos con información
detallada de debug.
"""

import os
import sys
from test_documentai import main as main_documentai


def test_ocr_with_debug():
    """Ejecuta la prueba del OCR con debug activado."""

    print("🔍 INICIANDO PRUEBA DE OCR CON DEBUG ACTIVADO")
    print("=" * 60)

    # Verificar que existe el archivo de imagen
    image_file = "image.jpg"
    if not os.path.exists(image_file):
        print(f"❌ Error: No se encontró el archivo {image_file}")
        print("   Asegúrate de tener una imagen en el directorio actual.")
        return False

    print(f"✅ Archivo encontrado: {image_file}")
    print(f"📁 Directorio actual: {os.getcwd()}")

    # Configurar argumentos para simular la línea de comandos
    original_argv = sys.argv.copy()

    try:
        # Simular argumentos de línea de comandos con debug activado
        sys.argv = [
            'test_documentai.py',
            image_file,
            '--debug',           # ¡Activar modo debug!
            '--format', 'both',  # Mostrar tanto texto como JSON
            '--output', 'resultado_debug.json'  # Guardar resultado
        ]

        print(f"🚀 Ejecutando análisis OCR con argumentos: {sys.argv[1:]}")
        print("-" * 60)

        # Ejecutar el análisis
        main_documentai()

        print("-" * 60)
        print("✅ ¡Análisis completado exitosamente!")
        print("📄 El resultado se ha guardado en: resultado_debug.json")

        return True

    except Exception as e:
        print(f"❌ Error durante el análisis: {e}")
        return False

    finally:
        # Restaurar argumentos originales
        sys.argv = original_argv


def mostrar_instrucciones():
    """Muestra instrucciones para usar el script."""
    print("\n📚 INSTRUCCIONES DE USO:")
    print("-" * 40)
    print("1. Asegúrate de tener una imagen llamada 'image.jpg' en este directorio")
    print("2. Ejecuta este script: python test_ocr_debug.py")
    print("3. Revisa la salida de debug en la consola")
    print("4. Revisa el archivo 'resultado_debug.json' generado")
    print("\n🔧 MODOS DE DEBUG DISPONIBLES:")
    print("- Estadísticas del OCR (cobertura, confianza, etc.)")
    print("- Datos RAW extraídos (texto original + entidades)")
    print("- Datos procesados y validados")
    print("- Resumen final estructurado")


if __name__ == "__main__":
    print("🧪 SCRIPT DE PRUEBA - OCR DEBUG")
    print("=" * 50)

    if len(sys.argv) > 1 and sys.argv[1] == "--help":
        mostrar_instrucciones()
        sys.exit(0)

    success = test_ocr_with_debug()

    if success:
        print("\n🎉 ¡Prueba completada exitosamente!")
        print("🔍 Revisa la salida anterior para ver todos los detalles del debug.")
        mostrar_instrucciones()
    else:
        print("\n❌ La prueba falló. Revisa los errores anteriores.")
        mostrar_instrucciones()
        sys.exit(1)
