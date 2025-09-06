# graficos.py
import argparse
import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine, text
import os

OUTPUT_DIR = 'output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

engine = create_engine('postgresql://usuario:password@localhost:5432/tu_basedatos')

def saldo_por_cuenta(fecha_inicio: str, fecha_fin: str) -> pd.DataFrame:
    query = text(
        """
        SELECT c.nombre AS cuenta,
               SUM(t.debe) AS debe,
               SUM(t.haber) AS haber
        FROM transacciones t
        JOIN cuentas c ON t.cuenta_id = c.id
        WHERE t.fecha BETWEEN :fi AND :ff
        GROUP BY c.nombre;
        """
    )
    df = pd.read_sql(query, engine, params={"fi": fecha_inicio, "ff": fecha_fin})
    df['saldo'] = df['debe'] - df['haber']
    return df[['cuenta', 'saldo']]

def estado_resultados(fecha_inicio: str, fecha_fin: str) -> dict:
    df_saldos = saldo_por_cuenta(fecha_inicio, fecha_fin)
    ingresos = df_saldos[df_saldos['cuenta'].str.contains('ingreso', case=False)]['saldo'].sum()
    gastos = df_saldos[df_saldos['cuenta'].str.contains('gasto', case=False)]['saldo'].sum()
    utilidad = ingresos - gastos
    return {
        'total_ingresos': ingresos,
        'total_gastos': gastos,
        'utilidad': utilidad
    }

def grafico_saldos(df_saldos, fecha_inicio, fecha_fin):
    plt.figure()
    plt.bar(df_saldos['cuenta'], df_saldos['saldo'])
    plt.xlabel('Cuenta')
    plt.ylabel('Saldo')
    plt.title(f'Saldos {fecha_inicio} a {fecha_fin}')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/saldos_{fecha_inicio}_{fecha_fin}.png")
    plt.close()

def grafico_ingresos_gastos(fecha_inicio, fecha_fin):
    er = estado_resultados(fecha_inicio, fecha_fin)
    fechas = ['Resultados']
    ingresos = [er['total_ingresos']]
    gastos = [er['total_gastos']]

    plt.figure()
    plt.plot(fechas, ingresos, marker='o', label='Ingresos')
    plt.plot(fechas, gastos, marker='o', label='Gastos')
    plt.xlabel('')
    plt.ylabel('Monto')
    plt.title(f'Ingresos vs Gastos {fecha_inicio} a {fecha_fin}')
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/ing_gas_{fecha_inicio}_{fecha_fin}.png")
    plt.close()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--inicio', required=True)
    parser.add_argument('--fin', required=True)
    args = parser.parse_args()

    df = saldo_por_cuenta(args.inicio, args.fin)
    grafico_saldos(df, args.inicio, args.fin)
    grafico_ingresos_gastos(args.inicio, args.fin)

if __name__ == '__main__':
    main()


# pedidos.py
import os
import pandas as pd
import requests
from sqlalchemy import create_engine, text
from datetime import date

DB_ENGINE = create_engine('postgresql://usuario:password@localhost:5432/tu_basedatos')

WA_TOKEN = os.getenv('WHATSAPP_TOKEN')
WA_NUMBER = os.getenv('WHATSAPP_NUMBER')

if not WA_TOKEN or not WA_NUMBER:
    raise EnvironmentError("Faltan variables de entorno WHATSAPP_TOKEN o WHATSAPP_NUMBER")

os.makedirs('logs', exist_ok=True)

def enviar_whatsapp(numero: str, mensaje: str):
    url = f'https://graph.facebook.com/v18.0/{WA_NUMBER}/messages'
    headers = {
        'Authorization': f'Bearer {WA_TOKEN}',
        'Content-Type': 'application/json'
    }
    data = {
        "messaging_product": "whatsapp",
        "to": numero,
        "type": "text",
        "text": {"body": mensaje}
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code != 200:
        raise Exception(f"Error enviando mensaje: {response.status_code} {response.text}")

def crear_pedido(datos: dict) -> int:
    with DB_ENGINE.begin() as conn:
        res = conn.execute(
            text("INSERT INTO pedidos (cliente, fecha, estado, total) VALUES (:c, :f, :e, :t) RETURNING id"),
            {"c": datos['cliente'], "f": datos['fecha'], "e": 'nuevo', "t": datos['total']}
        )
        pedido_id = res.scalar()
        for item in datos['detalle']:
            conn.execute(
                text("INSERT INTO detalle_pedidos (pedido_id, producto, cantidad, precio_unitario)"
                     " VALUES (:pid, :p, :q, :u)"),
                {"pid": pedido_id, "p": item['producto'], "q": item['cantidad'], "u": item['precio_unitario']}
            )
    return pedido_id

def actualizar_estado(pedido_id: int, nuevo_estado: str):
    fecha = date.today()
    with DB_ENGINE.begin() as conn:
        conn.execute(
            text("UPDATE pedidos SET estado = :e WHERE id = :id"),
            {"e": nuevo_estado, "id": pedido_id}
        )
    with DB_ENGINE.connect() as conn:
        cliente = conn.execute(
            text("SELECT cliente FROM pedidos WHERE id = :id"), {"id": pedido_id}
        ).scalar()
    mensaje = f"Pedido #{pedido_id}: estado cambiado a {nuevo_estado} el {fecha}"
    try:
        enviar_whatsapp(cliente, mensaje)
    except Exception as e:
        with open('logs/whatsapp_errors.log', 'a') as f:
            f.write(f"Error al enviar al pedido {pedido_id}: {str(e)}\n")


# test_pedidos.py
import pytest
from pedidos import crear_pedido, actualizar_estado

def test_flujo_pedido(monkeypatch):
    monkeypatch.setattr('pedidos.enviar_whatsapp', lambda numero, mensaje: None)

    datos = {
        'cliente': '+1234567890',
        'fecha': '2025-06-01',
        'total': 500,
        'detalle': [
            {'producto': 'Prod A', 'cantidad': 2, 'precio_unitario': 100},
            {'producto': 'Prod B', 'cantidad': 1, 'precio_unitario': 300}
        ]
    }
    pid = crear_pedido(datos)
    assert isinstance(pid, int)

    actualizar_estado(pid, 'aprobado')
