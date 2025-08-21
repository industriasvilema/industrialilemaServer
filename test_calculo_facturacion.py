#!/usr/bin/env python3
"""
Script de prueba para el cálculo automático de facturación.
"""

from test_documentai import calcular_valores_facturacion, validar_y_completar_facturacion
import sys
import os

# Agregar el directorio actual al path
sys.path.append(os.path.dirname(__file__))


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
    valores_calculados = calcular_valores_facturacion(
        productos, datos_generales)

    print(f"\n🔢 CÁLCULOS AUTOMÁTICOS:")
    print(f"  Subtotal: ${valores_calculados['subtotal_calculado']}")
    print(f"  IVA (12%): ${valores_calculados['iva_calculado']}")
    print(f"  Total: ${valores_calculados['total_calculado']}")
    print(f"  Abono: ${valores_calculados['abono_valor']}")
    print(
        f"  Saldo Pendiente: ${valores_calculados['saldo_pendiente_calculado']}")

    # Probar validación con datos vacíos (deben rellenarse automáticamente)
    datos_facturacion_vacios = {
        'subtotal': None,
        'iva': None,
        'total': None,
        'abono': None,
        'saldo_pendiente': None
    }

    resultado, advertencias = validar_y_completar_facturacion(
        datos_facturacion_vacios, valores_calculados, datos_generales
    )

    print(f"\n✅ VALIDACIÓN CON DATOS VACÍOS:")
    print(f"  Subtotal: ${resultado['subtotal']}")
    print(f"  IVA: ${resultado['iva']}")
    print(f"  Total: ${resultado['total']}")
    print(f"  Abono: ${resultado['abono']}")
    print(f"  Saldo Pendiente: ${resultado['saldo_pendiente']}")

    print(f"\n⚠️  ADVERTENCIAS:")
    for advertencia in advertencias:
        print(f"  • {advertencia}")


def test_validacion_con_diferencias():
    """Prueba la validación cuando hay diferencias entre valores extraídos y calculados."""
    print(f"\n🧪 PROBANDO VALIDACIÓN CON DIFERENCIAS")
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
    valores_calculados = calcular_valores_facturacion(
        productos, datos_generales)

    # Datos de facturación con valores incorrectos (simulando OCR malo)
    datos_facturacion_incorrectos = {
        'subtotal': '90.00',  # Diferente al calculado (100.00)
        'iva': '15.00',       # Diferente al calculado (12.00)
        'total': '110.00',    # Diferente al calculado (112.00)
        'abono': '0',
        'saldo_pendiente': '105.00'  # Diferente al calculado (112.00)
    }

    resultado, advertencias = validar_y_completar_facturacion(
        datos_facturacion_incorrectos, valores_calculados, datos_generales
    )

    print(f"📊 VALORES EXTRAÍDOS (OCR):")
    for key, value in datos_facturacion_incorrectos.items():
        print(f"  {key}: ${value}")

    print(f"\n🔢 VALORES CALCULADOS:")
    for key, value in valores_calculados.items():
        if key != 'abono_valor':
            print(f"  {key}: ${value}")

    print(f"\n✅ RESULTADO FINAL:")
    for key, value in resultado.items():
        print(f"  {key}: ${value}")

    print(f"\n⚠️  ADVERTENCIAS DE DIFERENCIAS:")
    for advertencia in advertencias:
        print(f"  • {advertencia}")


def test_caso_real_ievm():
    """Prueba con datos más realistas del tipo que procesa IEVM."""
    print(f"\n🧪 PROBANDO CON DATOS REALISTAS IEVM")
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
    valores_calculados = calcular_valores_facturacion(
        productos, datos_generales)

    print(f"\n🤖 CÁLCULO AUTOMÁTICO:")
    print(f"  Subtotal: ${valores_calculados['subtotal_calculado']}")
    print(f"  IVA (12%): ${valores_calculados['iva_calculado']}")
    print(f"  Total: ${valores_calculados['total_calculado']}")
    print(f"  Abono: ${valores_calculados['abono_valor']}")
    print(
        f"  Saldo Pendiente: ${valores_calculados['saldo_pendiente_calculado']}")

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

    print(f"\n🎉 PRUEBAS COMPLETADAS")
    print("=" * 60)
    print("💡 El sistema ahora puede:")
    print("  • Calcular automáticamente subtotal, IVA, total y saldo")
    print("  • Detectar diferencias entre valores extraídos y calculados")
    print("  • Rellenar campos vacíos con valores calculados")
    print("  • Generar advertencias cuando hay discrepancias")
