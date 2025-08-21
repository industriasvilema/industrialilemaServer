# 🔍 Guía de Debug para OCR Document AI

## ¿Qué se agregó?

Se han añadido funciones de **debug completo** al sistema OCR para que puedas verificar en detalle qué está extrayendo Document AI de tus imágenes.

## 🆕 Nuevas Características de Debug

### 1. **Estadísticas del OCR** 📊

- Número total de entidades detectadas
- Confianza promedio, mínima y máxima
- Cobertura de campos esperados
- Campos faltantes vs encontrados

### 2. **Datos RAW del OCR** 🏷️

- Texto completo extraído de la imagen
- Lista de TODAS las entidades detectadas
- Tipos de entidad, texto extraído y nivel de confianza
- Coordenadas de cada elemento (posición en la imagen)

### 3. **Datos Procesados** 🔧

- Datos después de validación y limpieza
- Lista de advertencias de validación
- Productos organizados
- Campos faltantes

### 4. **Resumen Estructurado** 📋

- Datos organizados por tablas de BD
- Formato listo para insertar en base de datos

## 🚀 Cómo Usar

### Opción 1: Script Automático (Recomendado)

```bash
# Ejecutar script con todo configurado
./run_debug_ocr.sh
```

### Opción 2: Comando Manual

```bash
# Ejecutar con debug activado
python3 test_documentai.py image.jpg --debug --format both --output resultado.json
```

### Opción 3: Script de Python

```bash
# Usar el script de prueba
python3 test_ocr_debug.py
```

## 📋 Parámetros Disponibles

| Parámetro               | Descripción                              |
| ----------------------- | ---------------------------------------- |
| `--debug`               | **NUEVO**: Activa modo debug completo    |
| `--format text`         | Solo mostrar en consola                  |
| `--format json`         | Solo guardar en JSON                     |
| `--format both`         | Mostrar en consola Y guardar JSON        |
| `--output archivo.json` | Especificar nombre del archivo de salida |

## 🔍 Qué Revisar en el Debug

### 1. **Estadísticas de Confianza**

```
📊 Confianza promedio: 85.2%
📊 Confianza mínima: 45.3%
📊 Confianza máxima: 98.7%
```

- **Confianza alta (>80%)**: Datos muy confiables
- **Confianza media (50-80%)**: Revisar manualmente
- **Confianza baja (<50%)**: Probablemente incorrecto

### 2. **Cobertura de Campos**

```
🎯 COBERTURA DE CAMPOS ESPERADOS:
   Encontrados: 15 de 23 (65.2%)
```

- Indica qué porcentaje de campos esperados se detectaron
- Ayuda a identificar si la imagen es de buena calidad

### 3. **Entidades RAW**

```
[1] Tipo: 'Nombrecliente'
    Texto: 'Juan Pérez'
    Confianza: 0.923
    Posición: (45,123) -> (180,145)
```

- Verifica si el OCR está leyendo correctamente
- La posición te dice dónde está en la imagen

### 4. **Advertencias de Validación**

```
⚠️ ADVERTENCIAS DE VALIDACIÓN:
1. Teléfono '0988123456' no tiene formato ecuatoriano válido
2. Correo 'usuario@gmial.com' podría ser inválido
```

- Te dice qué campos necesitan revisión manual

## 🛠️ Solución de Problemas

### Si no detecta bien los datos:

1. **Revisa la confianza**: Si es <50%, la imagen puede ser de mala calidad
2. **Verifica las coordenadas**: Si están muy dispersas, puede haber mucho ruido
3. **Mira el texto completo**: ¿El OCR está leyendo bien el texto?

### Si faltan muchos campos:

1. **Revisa la cobertura**: Si es <40%, mejora la calidad de la imagen
2. **Verifica campos adicionales**: ¿Hay datos que se detectan pero no se esperan?
3. **Ajusta las etiquetas**: Quizás faltan tipos de entidad en el modelo

### Si los datos están mal formateados:

1. **Revisa las advertencias**: Te dicen exactamente qué está mal
2. **Mira los datos RAW**: ¿El problema está en la detección o en la validación?

## 📁 Archivos de Salida

- `resultado_debug.json`: Datos estructurados para BD
- Consola: Debug completo con estadísticas y datos RAW

## ⚡ Ejemplo de Uso Completo

```bash
# 1. Coloca tu imagen como 'image.jpg'
cp mi_factura.jpg image.jpg

# 2. Ejecuta el debug
./run_debug_ocr.sh

# 3. Revisa la salida en consola
# 4. Revisa el archivo resultado_debug.json
```

¡Ya tienes debug completo para verificar que el OCR esté funcionando correctamente! 🎉
