#!/usr/bin/env python3
"""
Prueba local del sistema de validación de RUC sin dependencias de Google Cloud.
"""

import re
from typing import Tuple

INVALID_EMAIL_MESSAGE = "Extracción incorrecta"


def validar_cedula_ruc(texto: str) -> Tuple[str, bool]:
    """
    Valida y limpia una cédula o RUC ecuatoriano extraído por OCR.
    - Cédula: 10 dígitos
    - RUC: 13 dígitos
    Si no cumple, retorna mensaje de error y False.
    """
    print(f"🔍 DEBUG RUC - Texto original: '{texto}'")

    # Extrae solo dígitos (ignorando cualquier signo, espacio, letra)
    numeros = re.sub(r"[^\d]", "", texto)
    print(
        f"🔍 DEBUG RUC - Números extraídos: '{numeros}' (longitud: {len(numeros)})")

    if len(numeros) == 10:
        resultado = numeros  # Solo el número, sin prefijo "Cédula:"
        print(f"🔍 DEBUG RUC - Resultado: '{resultado}' (cédula válida)")
        return resultado, True
    elif len(numeros) == 13:
        resultado = numeros  # Solo el número, sin prefijo "RUC:"
        print(f"🔍 DEBUG RUC - Resultado: '{resultado}' (RUC válido)")
        return resultado, True
    else:
        print(f"🔍 DEBUG RUC - Resultado: '{INVALID_EMAIL_MESSAGE}' (inválido)")
        return INVALID_EMAIL_MESSAGE, False


def extraer_ruc_del_texto_completo(texto_completo: str) -> Tuple[str, bool]:
    """
    Función de respaldo para extraer RUC directamente del texto completo
    cuando Document AI no lo detecta como entidad.
    """
    print(f"🔍 BACKUP RUC - Buscando en texto completo...")

    # Patrones para buscar RUC en el texto
    patrones_ruc = [
        r'RUC:?\s*(\d{13})',           # RUC: 1234567890123
        r'RUC\s*(\d{13})',             # RUC 1234567890123
        r'ruc:?\s*(\d{13})',           # ruc: 1234567890123
        r'R\.?U\.?C\.?:?\s*(\d{13})',  # R.U.C.: 1234567890123
    ]

    for patron in patrones_ruc:
        match = re.search(patron, texto_completo)
        if match:
            numero_ruc = match.group(1)
            print(f"🔍 BACKUP RUC - Encontrado: {numero_ruc}")
            return numero_ruc, True  # Solo el número, sin prefijo

    # También buscar números de 13 dígitos que puedan ser RUCs
    numeros_13_digitos = re.findall(r'\b(\d{13})\b', texto_completo)
    if numeros_13_digitos:
        for numero in numeros_13_digitos:
            print(f"🔍 BACKUP RUC - Posible RUC encontrado: {numero}")
            return numero, True  # Solo el número, sin prefijo

    print(f"🔍 BACKUP RUC - No se encontró RUC en el texto")
    return INVALID_EMAIL_MESSAGE, False


def test_ruc_validation():
    """
    Prueba las funciones de validación y extracción de RUC.
    """
    print("🧪 PRUEBAS DE VALIDACIÓN DE RUC")
    print("=" * 50)

    # Casos de prueba
    casos_prueba = [
        # (descripción, texto_input, resultado_esperado)
        ("RUC mal detectado por OCR", "00490111", "Extracción incorrecta"),
        ("RUC completo", "0691784291001", "0691784291001"),
        ("Cédula", "1234567890", "1234567890"),
        ("Texto con RUC", "RUC: 0691784291001", "0691784291001"),
    ]

    print("\n📋 PRUEBAS DIRECTAS:")
    print("-" * 30)
    for descripcion, input_text, esperado in casos_prueba:
        print(f"\n🔬 {descripcion}")
        resultado, valido = validar_cedula_ruc(input_text)
        status = "✅" if resultado == esperado else "❌"
        print(f"{status} Esperado: '{esperado}', Obtenido: '{resultado}'")

    # Prueba del texto completo (tu ejemplo real)
    texto_real = """ONY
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

    print("\n📄 PRUEBA CON TEXTO COMPLETO:")
    print("-" * 40)
    print("🔍 Simulando que Document AI detectó mal el RUC como '00490111'...")
    ruc_mal_detectado, valido = validar_cedula_ruc("00490111")
    print(
        f"Resultado validación directa: '{ruc_mal_detectado}' (válido: {valido})")

    if not valido:
        print("\n🔍 Aplicando función de backup...")
        ruc_backup, backup_valido = extraer_ruc_del_texto_completo(texto_real)
        print(f"Resultado backup: '{ruc_backup}' (válido: {backup_valido})")

        if backup_valido:
            print(
                f"✅ ¡Éxito! RUC corregido de '{ruc_mal_detectado}' a '{ruc_backup}'")
        else:
            print(f"❌ No se pudo corregir el RUC")


if __name__ == "__main__":
    test_ruc_validation()
