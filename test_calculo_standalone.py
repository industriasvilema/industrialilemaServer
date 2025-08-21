#!/usr/bin/env python3
"""
Script de prueba para el cálculo automático de facturación (versión standalone).
"""

import re
from typing import Dict, Any, List, Tuple


def calcular_valores_facturacion_standalone(productos: List[Dict[str, Any]],
                                            datos_generales: Dict[str, Any]
                                            ) -> Dict[str, Any]:
    """
    Versión standalone del cálculo de facturación para pruebas.
    """
    # Inicializar valores calculados
    subtotal_calculado = 0.0
    iva_calculado = 0.0
    total_calculado = 0.0
    saldo_pendiente_calculado = 0.0

    # Calcular subtotal sumando valores totales de productos
    for producto in productos:
        try:
            valor_total_str = producto.get('valor_total', '0')
            # Limpiar el valor (remover símbolos de moneda, espacios, etc.)
            valor_limpio = re.sub(r'[^\d.,]', '', str(valor_total_str))
            valor_limpio = valor_limpio.replace(',', '.')

            if valor_limpio:
                valor_total = float(valor_limpio)
                subtotal_calculado += valor_total

        except (ValueError, TypeError):
            print(f"⚠️ No se pudo convertir valor_total del producto: "
                  f"{producto.get('valor_total')}")
            continue

    # Calcular IVA (12% estándar en Ecuador)
    iva_calculado = subtotal_calculado * 0.12

    # Calcular total
    total_calculado = subtotal_calculado + iva_calculado

    # Obtener abono si existe
    abono_extraido = datos_generales.get('abono')
    abono_valor = 0.0

    if (abono_extraido and str(abono_extraido).strip() and
            str(abono_extraido) != "null"):
        try:
            abono_limpio = re.sub(r'[^\d.,]', '', str(abono_extraido))
            abono_limpio = abono_limpio.replace(',', '.')
            if abono_limpio:
                abono_valor = float(abono_limpio)
        except (ValueError, TypeError):
            print(f"⚠️ No se pudo convertir abono: {abono_extraido}")

    # Calcular saldo pendiente
    saldo_pendiente_calculado = total_calculado - abono_valor

    return {
        'subtotal_calculado': round(subtotal_calculado, 2),
        'iva_calculado': round(iva_calculado, 2),
        'total_calculado': round(total_calculado, 2),
        'abono_valor': round(abono_valor, 2),
        'saldo_pendiente_calculado': round(saldo_pendiente_calculado, 2)
    }


def validar_y_completar_facturacion_standalone(
        datos_facturacion: Dict[str, Any],
        valores_calculados: Dict[str, Any],
        datos_generales: Dict[str, Any]
) -> Tuple[Dict[str, Any], List[str]]:
    """
    Versión standalone de la validación de facturación.
    """
    resultado = {}
    advertencias_validacion = []

    # Función auxiliar para limpiar y convertir valores
    def limpiar_valor(valor):
        if valor is None or str(valor).strip() == "" or str(valor) == "null":
            return None
        try:
            valor_limpio = re.sub(r'[^\d.,]', '', str(valor))
            valor_limpio = valor_limpio.replace(',', '.')
            return float(valor_limpio) if valor_limpio else None
        except (ValueError, TypeError):
            return None

    # Validar subtotal
    subtotal_extraido = limpiar_valor(datos_facturacion.get('subtotal'))
    if subtotal_extraido is None:
        resultado['subtotal'] = valores_calculados['subtotal_calculado']
        advertencias_validacion.append(
            "Subtotal calculado automáticamente basado en productos")
    else:
        resultado['subtotal'] = subtotal_extraido
        # Verificar si el subtotal extraído es muy diferente al calculado
        diferencia = abs(
            subtotal_extraido - valores_calculados['subtotal_calculado'])
        if diferencia > 1.0:  # Tolerancia de $1
            advertencias_validacion.append(
                f"Diferencia detectada en subtotal: "
                f"extraído ${subtotal_extraido}, "
                f"calculado ${valores_calculados['subtotal_calculado']}")

    # Validar IVA
    iva_extraido = limpiar_valor(datos_facturacion.get('iva'))
    if iva_extraido is None:
        resultado['iva'] = valores_calculados['iva_calculado']
        advertencias_validacion.append("IVA calculado automáticamente (12%)")
    else:
        resultado['iva'] = iva_extraido
        # Verificar si el IVA extraído es muy diferente al calculado
        diferencia = abs(
            iva_extraido - valores_calculados['iva_calculado'])
        if diferencia > 0.5:  # Tolerancia de $0.50
            advertencias_validacion.append(
                f"Diferencia detectada en IVA: "
                f"extraído ${iva_extraido}, "
                f"calculado ${valores_calculados['iva_calculado']}")

    # Validar total
    total_extraido = limpiar_valor(datos_facturacion.get('total'))
    if total_extraido is None:
        resultado['total'] = valores_calculados['total_calculado']
        advertencias_validacion.append(
            "Total calculado automáticamente (subtotal + IVA)")
    else:
        resultado['total'] = total_extraido
        # Verificar si el total extraído es muy diferente al calculado
        diferencia = abs(
            total_extraido - valores_calculados['total_calculado'])
        if diferencia > 1.0:  # Tolerancia de $1
            advertencias_validacion.append(
                f"Diferencia detectada en total: "
                f"extraído ${total_extraido}, "
                f"calculado ${valores_calculados['total_calculado']}")

    # Validar abono
    abono_extraido = limpiar_valor(datos_facturacion.get('abono'))
    if abono_extraido is None:
        resultado['abono'] = valores_calculados['abono_valor']
        if valores_calculados['abono_valor'] == 0:
            advertencias_validacion.append(
                "No se detectó abono - asumiendo $0")
    else:
        resultado['abono'] = abono_extraido

    # Validar saldo pendiente
    saldo_extraido = limpiar_valor(datos_facturacion.get('saldo_pendiente'))
    saldo_calculado_real = resultado['total'] - resultado['abono']

    if saldo_extraido is None:
        resultado['saldo_pendiente'] = round(saldo_calculado_real, 2)
        advertencias_validacion.append(
            "Saldo pendiente calculado automáticamente (total - abono)")
    else:
        resultado['saldo_pendiente'] = saldo_extraido
        # Verificar si el saldo extraído es muy diferente al calculado
        diferencia = abs(saldo_extraido - saldo_calculado_real)
        if diferencia > 1.0:  # Tolerancia de $1
            advertencias_validacion.append(
                f"Diferencia detectada en saldo: "
                f"extraído ${saldo_extraido}, "
                f"calculado ${saldo_calculado_real}")

    return resultado, advertencias_validacion


def test_calculo_basico():
    """Prueba el cálculo básico de facturación."""
    print("🧪 PROBANDO CÁLCULO AUTOMÁTICO DE FACTURACIÓN")
    print("=" * 60)

    # Datos de prueba - productos simulados
    productos = [
        {
            'cantidad': '2',
            'codigo': 'ALU001',
            'detalle': 'Ventana de aluminio',
            'valor_unitario': '150.00',
            'valor_total': '300.00'
        },
        {
            'cantidad': '1',
            'codigo': 'VID001',
            'detalle': 'Vidrio templado',
            'valor_unitario': '85.50',
            'valor_total': '85.50'
        },
        {
            'cantidad': '3',
            'codigo': 'ACC001',
            'detalle': 'Accesorios varios',
            'valor_unitario': '25.00',
            'valor_total': '75.00'
        }
    ]

    # Datos generales (sin valores de facturación)
    datos_generales = {
        'abono': '100.00'  # Solo hay un abono
    }

    print("📊 PRODUCTOS DE PRUEBA:")
    for i, prod in enumerate(productos, 1):
        print(f"  {i}. {prod['detalle']}: "
              f"${prod['valor_unitario']} x {prod['cantidad']} = "
              f"${prod['valor_total']}")

    print(f"\n💰 ABONO: ${datos_generales['abono']}")

    # Calcular valores automáticamente
    valores_calculados = calcular_valores_facturacion_standalone(
        productos, datos_generales)

    print("\n🔢 CÁLCULOS AUTOMÁTICOS:")
    print(f"  Subtotal: ${valores_calculados['subtotal_calculado']}")
    print(f"  IVA (12%): ${valores_calculados['iva_calculado']}")
    print(f"  Total: ${valores_calculados['total_calculado']}")
    print(f"  Abono: ${valores_calculados['abono_valor']}")
    print(f"  Saldo Pendiente: "
          f"${valores_calculados['saldo_pendiente_calculado']}")

    # Probar validación con datos vacíos (deben rellenarse automáticamente)
    datos_facturacion_vacios = {
        'subtotal': None,
        'iva': None,
        'total': None,
        'abono': None,
        'saldo_pendiente': None
    }

    resultado, advertencias = validar_y_completar_facturacion_standalone(
        datos_facturacion_vacios, valores_calculados, datos_generales
    )

    print("\n✅ VALIDACIÓN CON DATOS VACÍOS:")
    print(f"  Subtotal: ${resultado['subtotal']}")
    print(f"  IVA: ${resultado['iva']}")
    print(f"  Total: ${resultado['total']}")
    print(f"  Abono: ${resultado['abono']}")
    print(f"  Saldo Pendiente: ${resultado['saldo_pendiente']}")

    print("\n⚠️  ADVERTENCIAS:")
    for advertencia in advertencias:
        print(f"  • {advertencia}")


def test_validacion_con_diferencias():
    """Prueba la validación cuando hay diferencias."""
    print("\n🧪 PROBANDO VALIDACIÓN CON DIFERENCIAS")
    print("=" * 60)

    productos = [
        {
            'cantidad': '1',
            'codigo': 'TEST001',
            'detalle': 'Producto de prueba',
            'valor_unitario': '100.00',
            'valor_total': '100.00'
        }
    ]

    datos_generales = {'abono': '0'}

    # Calcular valores correctos
    valores_calculados = calcular_valores_facturacion_standalone(
        productos, datos_generales)

    # Datos de facturación con valores incorrectos (simulando OCR malo)
    datos_facturacion_incorrectos = {
        'subtotal': '90.00',  # Diferente al calculado (100.00)
        'iva': '15.00',       # Diferente al calculado (12.00)
        'total': '110.00',    # Diferente al calculado (112.00)
        'abono': '0',
        'saldo_pendiente': '105.00'  # Diferente al calculado (112.00)
    }

    resultado, advertencias = validar_y_completar_facturacion_standalone(
        datos_facturacion_incorrectos, valores_calculados, datos_generales
    )

    print("📊 VALORES EXTRAÍDOS (OCR):")
    for key, value in datos_facturacion_incorrectos.items():
        print(f"  {key}: ${value}")

    print("\n🔢 VALORES CALCULADOS:")
    for key, value in valores_calculados.items():
        if key != 'abono_valor':
            print(f"  {key}: ${value}")

    print("\n✅ RESULTADO FINAL:")
    for key, value in resultado.items():
        print(f"  {key}: ${value}")

    print("\n⚠️  ADVERTENCIAS DE DIFERENCIAS:")
    for advertencia in advertencias:
        print(f"  • {advertencia}")


def test_caso_real_ievm():
    """Prueba con datos más realistas del tipo que procesa IEVM."""
    print("\n🧪 PROBANDO CON DATOS REALISTAS IEVM")
    print("=" * 60)

    productos = [
        {
            'cantidad': '2',
            'codigo': 'ALU-VEN-001',
            'detalle': 'Ventana corrediza de aluminio 1.20x1.00m',
            'valor_unitario': '245.00',
            'valor_total': '490.00'
        },
        {
            'cantidad': '1',
            'codigo': 'VID-TEM-002',
            'detalle': 'Vidrio templado 6mm',
            'valor_unitario': '125.50',
            'valor_total': '125.50'
        },
        {
            'cantidad': '4',
            'codigo': 'CER-CHA-003',
            'detalle': 'Chapa de seguridad',
            'valor_unitario': '35.75',
            'valor_total': '143.00'
        },
        {
            'cantidad': '1',
            'codigo': 'INS-SER-004',
            'detalle': 'Servicio de instalación',
            'valor_unitario': '180.00',
            'valor_total': '180.00'
        }
    ]

    datos_generales = {
        'abono': '300.00'  # Abono parcial
    }

    print("🏭 PRODUCTOS IEVM:")
    total_manual = 0
    for i, prod in enumerate(productos, 1):
        valor = float(prod['valor_total'])
        total_manual += valor
        print(f"  {i}. {prod['detalle']}: "
              f"${prod['valor_unitario']} x {prod['cantidad']} = "
              f"${prod['valor_total']}")

    print(f"\n📋 RESUMEN MANUAL:")
    print(f"  Subtotal: ${total_manual}")
    print(f"  IVA (12%): ${total_manual * 0.12:.2f}")
    print(f"  Total: ${total_manual * 1.12:.2f}")
    print(f"  Abono: ${datos_generales['abono']}")
    print(
        f"  Saldo: ${(total_manual * 1.12) - float(datos_generales['abono']):.2f}")

    # Calcular automáticamente
    valores_calculados = calcular_valores_facturacion_standalone(
        productos, datos_generales)

    print("\n🤖 CÁLCULO AUTOMÁTICO:")
    print(f"  Subtotal: ${valores_calculados['subtotal_calculado']}")
    print(f"  IVA (12%): ${valores_calculados['iva_calculado']}")
    print(f"  Total: ${valores_calculados['total_calculado']}")
    print(f"  Abono: ${valores_calculados['abono_valor']}")
    print(f"  Saldo Pendiente: "
          f"${valores_calculados['saldo_pendiente_calculado']}")

    # Verificar precisión
    precision_ok = (
        valores_calculados['subtotal_calculado'] == total_manual and
        abs(valores_calculados['iva_calculado'] - (total_manual * 0.12)) < 0.01
    )

    print(f"\n✅ PRECISIÓN: {'CORRECTA' if precision_ok else 'ERROR'}")


if __name__ == "__main__":
    test_calculo_basico()
    test_validacion_con_diferencias()
    test_caso_real_ievm()

    print("\n🎉 PRUEBAS COMPLETADAS")
    print("=" * 60)
    print("💡 El sistema ahora puede:")
    print("  • Calcular automáticamente subtotal, IVA, total y saldo")
    print("  • Detectar diferencias entre valores extraídos y calculados")
    print("  • Rellenar campos vacíos con valores calculados")
    print("  • Generar advertencias cuando hay discrepancias")

    print("\n🔧 INTEGRACIÓN EN EL SISTEMA:")
    print("  • La función se ejecuta en preparar_datos_para_bd()")
    print("  • Los datos se validan automáticamente")
    print("  • Las advertencias se incluyen en el resultado final")
    print("  • Funciona tanto para datos extraídos como campos vacíos")
