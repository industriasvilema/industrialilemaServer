#!/bin/bash

echo "🔍 EJECUTANDO ANÁLISIS OCR CON DEBUG COMPLETO"
echo "=============================================="

# Verificar que existe el archivo de imagen
if [ ! -f "image.jpg" ]; then
    echo "❌ Error: No se encontró 'image.jpg' en el directorio actual"
    echo "   Coloca una imagen de factura con el nombre 'image.jpg' aquí"
    exit 1
fi

echo "✅ Imagen encontrada: image.jpg"
echo "🚀 Iniciando análisis con modo DEBUG activado..."
echo ""

# Ejecutar el análisis con debug
python3 test_documentai.py image.jpg --debug --format both --output resultado_debug.json

echo ""
echo "🎉 ¡Análisis completado!"
echo "📄 Resultado guardado en: resultado_debug.json"
echo ""
echo "🔍 El debug te mostró:"
echo "   1. 📊 Estadísticas del OCR (confianza, cobertura)"
echo "   2. 🏷️  Todas las entidades detectadas RAW"
echo "   3. 🔧 Datos procesados y validados"
echo "   4. 📋 Resumen final estructurado"
