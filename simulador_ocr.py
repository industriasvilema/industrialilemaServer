#!/usr/bin/env python3
"""
Simulador de Document AI para pruebas cuando el procesador está deshabilitado.
Este simulador genera datos de ejemplo basados en el
texto real que proporcionaste.
"""

import json
from typing import Dict, Any, List
from datetime import datetime


def simular_respuesta_documentai():
    """
    Simula la respuesta de Document AI con datos realistas
    basados en tu imagen.
    """

    # Texto completo extraído (basado en tu ejemplo)
    texto_completo = """ONY
VIQ
AW
INDUSTRIA METÁLICAS VILEMA IMEV CONTRATO
091
RUC: 0691784291001
contabilidad.imev@outlook.com
2010
01
ЭТНАГАЯТИО
Vía a Guano Km 32 a 5 minutos
del Paseo Shopping GUANO - ECUADOR
0000300
222 107/222 1076/0999716336 / 098 5180551 / 098 134 6157 www.imev.com.ec
SOJENIENTE: Andryck Cobus Jonge
Bolvoriulo
CIUDAD:
Reubenbie
RUC 00490111
DIRECCIÓN INSTALACIÓN: San Vicento de
TELFS: 098350.4093
0984915086 Ерог
Yonuquites
1 Cuzina
mas Abojo del Estadio de Tie ane
DATOS DE FACTURACIÓN:
| CORREO: jonge znadnak chutmoll.com
DIRECCIÓN FACTURA:
1
FECHA DE CONTRATO: 25 día
07 mes
año 2024 FECHA DE ENTREGA: 12 dia/08 mes"""

    # Entidades simuladas (lo que Document AI detectaría)
    entidades_simuladas = [
        {
            "type_": "Nombrecliente",
            "mention_text": "Andryck Cobus Jonge\nBolvoriulo",
            "confidence": 0.89
        },
        {
            "type_": "Ruc",
            "mention_text": "00490111",  # Este es el problema - extrae mal el RUC
            "confidence": 0.67
        },
        {
            "type_": "Ciudad",
            "mention_text": "Reubenbie",
            "confidence": 0.78
        },
        {
            "type_": "Correo",
            "mention_text": "jonge znadnak chutmoll.com",
            "confidence": 0.71
        },
        {
            "type_": "Telefono",
            "mention_text": "098350.4093\n0984915086",
            "confidence": 0.85
        },
        {
            "type_": "direccioninstalacion",
            "mention_text": "San Vicento de\nYonuquites\n1 Cuzina\nmas Abajo del Estadio de Tie ane",
            "confidence": 0.82
        },
        {
            "type_": "Direccion_factura",
            "mention_text": "1",
            "confidence": 0.45
        },
        {
            "type_": "Fecha_contrato",
            "mention_text": "25 día\n07 mes\naño 2024",
            "confidence": 0.91
        },
        {
            "type_": "Fecha_entrega",
            "mention_text": "12 dia/08 mes",
            "confidence": 0.88
        },
        {
            "type_": "codigocontrato",
            "mention_text": "0000300",
            "confidence": 0.93
        }
    ]

    return texto_completo, entidades_simuladas


class DocumentSimulado:
    """Simula la estructura de respuesta de Document AI."""

    def __init__(self, texto_completo: str, entidades: List[Dict]):
        self.text = texto_completo
        self.entities = [EntidadSimulada(ent) for ent in entidades]


class EntidadSimulada:
    """Simula una entidad de Document AI."""

    def __init__(self, datos: Dict):
        self.type_ = datos["type_"]
        self.mention_text = datos["mention_text"]
        self.confidence = datos["confidence"]

        # Simular coordenadas aleatorias
        self.page_anchor = None  # Simplificado para la simulación


class ResultadoSimulado:
    """Simula el resultado completo de Document AI."""

    def __init__(self, texto_completo: str, entidades: List[Dict]):
        self.document = DocumentSimulado(texto_completo, entidades)


def ejecutar_simulacion_debug():
    """
    Ejecuta el modo simulación con debug completo.
    """
    print("🎭 MODO SIMULACIÓN ACTIVADO")
    print("=" * 60)
    print("⚠️  Document AI está deshabilitado, usando datos simulados")
    print("📝 Estos datos están basados en tu imagen real")
    print("=" * 60)

    # Importar las funciones de debug
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))

    from test_documentai import (
        mostrar_estadisticas_ocr,
        mostrar_datos_ocr_raw,
        cargar_etiquetas,
        validar_cedula_ruc,
        normalizar_correo,
        validar_telefono_ecuador,
        extraer_ruc_del_texto_completo
    )

    # Generar datos simulados
    texto_completo, entidades = simular_respuesta_documentai()
    resultado_simulado = ResultadoSimulado(texto_completo, entidades)
    etiquetas_validas = cargar_etiquetas()

    # Ejecutar funciones de debug
    print("\n🔍 EJECUTANDO DEBUG CON DATOS SIMULADOS...\n")

    mostrar_estadisticas_ocr(resultado_simulado, etiquetas_validas)
    mostrar_datos_ocr_raw(resultado_simulado)

    # Simular el procesamiento
    print("\n🔧 SIMULANDO PROCESAMIENTO...")
    print("=" * 50)

    # Procesar RUC con debug
    print(f"\n🏷️ Procesando RUC...")
    ruc_detectado = "00490111"  # El RUC mal detectado
    ruc_procesado, ruc_valido = validar_cedula_ruc(ruc_detectado)
    print(f"Resultado: {ruc_procesado} (válido: {ruc_valido})")

    # Si el RUC falla, probar el backup
    if not ruc_valido:
        print(f"\n🔍 Probando función de backup...")
        ruc_backup, backup_valido = extraer_ruc_del_texto_completo(
            texto_completo)
        print(f"Backup resultado: {ruc_backup} (válido: {backup_valido})")

    # Procesar correo
    print(f"\n📧 Procesando correo...")
    correo_detectado = "jonge znadnak chutmoll.com"
    correo_procesado, correo_valido = normalizar_correo(correo_detectado)
    print(f"Resultado: {correo_procesado} (válido: {correo_valido})")

    # Procesar teléfono
    print(f"\n📱 Procesando teléfono...")
    telefono_detectado = "098350.4093\n0984915086"
    telefono_procesado, telefono_valido = validar_telefono_ecuador(
        telefono_detectado)
    print(f"Resultado: {telefono_procesado} (válido: {telefono_valido})")

    print(f"\n✅ SIMULACIÓN COMPLETADA")
    print("💡 Esto demuestra cómo funciona el debug cuando Document AI esté habilitado")


if __name__ == "__main__":
    ejecutar_simulacion_debug()
