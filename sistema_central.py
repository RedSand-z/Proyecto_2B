import pandas as pd
import matplotlib.pyplot as plt
from erp import ModuloERP
from crm import ModuloCRM
import numpy as np
from datetime import datetime, timedelta
import os
import shutil


class Cliente:
    def __init__(self, id_cliente, edad, genero, contrato_meses, cargos_adicionales, frecuencia_mes_actual,
                 frecuencia_total):
        self.id_cliente = id_cliente
        self.edad = edad
        self.genero = "Hombre" if genero == 1 else "Mujer"
        self.contrato_meses = contrato_meses
        self.cargos_adicionales = cargos_adicionales
        self.frecuencia_mes_actual = frecuencia_mes_actual
        self.frecuencia_total = frecuencia_total
        self.segmento_rfm = "No clasificado"

   def mostrar_info(self):
        print(
            f"ID: {self.id_cliente} | {self.genero}, {self.edad} años | Contrato: {self.contrato_meses} meses | Segmento: {self.segmento_rfm} | Gastos Extra: ${self.cargos_adicionales:.2f}"
        )


class SistemaGimnasio:
    def __init__(self, ruta_csv):
        self.clientes = []
        self.modulo_erp = ModuloERP()
        self.modulo_crm = ModuloCRM()

        self.archivo_log = 'log_operaciones.csv'
        if os.path.exists(self.archivo_log):
            self.df_operaciones = pd.read_csv(self.archivo_log)
        else:
            self.df_operaciones = pd.DataFrame(columns=['fecha_transaccion'])

        self.cargar_datos(ruta_csv)

    def cargar_datos(self, ruta_csv):
        try:
            df = pd.read_csv(ruta_csv)
            df = df.dropna(subset=['Age', 'gender', 'Contract_period'])
            self.df_base = df

            if self.df_operaciones.empty:
                print("ℹ [SISTEMA] Inicializando log histórico de operaciones para la gráfica...")
                np.random.seed(42)
                fechas_semana = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(7)]
                fechas_semana.reverse()
                probabilidades = [0.25, 0.20, 0.15, 0.10, 0.10, 0.05, 0.15]
                fechas_generadas = np.random.choice(fechas_semana, size=len(self.df_base), p=probabilidades)
                self.df_operaciones = pd.DataFrame({'fecha_transaccion': fechas_generadas})

            print(f"Base de datos principal '{ruta_csv}' cargada exitosamente.")

            for index, row in self.df_base.iterrows():
                nuevo_cliente = Cliente(
                    id_cliente=index,
                    edad=row['Age'],
                    genero=row['gender'],
                    contrato_meses=row['Contract_period'],
                    cargos_adicionales=row['Avg_additional_charges_total'],
                    frecuencia_mes_actual=row['Avg_class_frequency_current_month'],
                    frecuencia_total=row['Avg_class_frequency_total']
                )
                self.clientes.append(nuevo_cliente)
                self.modulo_erp.ingresos_totales += row['Avg_additional_charges_total']

            print(f" ¡Se procesaron {len(self.clientes)} clientes con éxito!")

        except FileNotFoundError:
            print(f" Error: No se encontró el archivo {ruta_csv}.")

    def registrar_cargo_adicional(self, id_cliente, monto_cargo):
        if monto_cargo <= 0:
            print("[BLOQUEO DE SEGURIDAD] Error: El monto del cargo debe ser mayor a cero.")
            return

        print(f"\n [SISTEMA CENTRAL] Procesando compra de ${monto_cargo:.2f} para el cliente {id_cliente}...")
        cliente_encontrado = next((c for c in self.clientes if c.id_cliente == id_cliente), None)

        if cliente_encontrado:
            cliente_encontrado.cargos_adicionales += monto_cargo
            print(f" [SISTEMA CENTRAL] Compra registrada en el perfil del cliente.")
            self.modulo_erp.registrar_asiento_contable(id_cliente, monto_cargo)

            fecha_hoy = datetime.now().strftime('%Y-%m-%d')
            nueva_op = pd.DataFrame({'fecha_transaccion': [fecha_hoy]})
            self.df_operaciones = pd.concat([self.df_operaciones, nueva_op], ignore_index=True)
            print(f" [DATOS] Nueva operación agregada al historial de gráficas.")
        else:
            print(" Error: Cliente no encontrado.")

    def registrar_visita(self, id_cliente):
        cliente_encontrado = next((c for c in self.clientes if c.id_cliente == id_cliente), None)

        if cliente_encontrado:
            cliente_encontrado.frecuencia_mes_actual += 1
            print(f"\n TPS: Visita registrada con éxito.")
            print(f"👤 Cliente ID {id_cliente} - Total de visitas en el mes: {int(cliente_encontrado.frecuencia_mes_actual)}")

            fecha_hoy = datetime.now().strftime('%Y-%m-%d')
            nueva_op = pd.DataFrame({'fecha_transaccion': [fecha_hoy]})
            self.df_operaciones = pd.concat([self.df_operaciones, nueva_op], ignore_index=True)

            if cliente_encontrado.frecuencia_mes_actual >= 2.0 and cliente_encontrado.cargos_adicionales > 100:
                cliente_encontrado.segmento_rfm = "VIP"
            elif 0 < cliente_encontrado.frecuencia_mes_actual < 2.0:
                cliente_encontrado.segmento_rfm = "Recuperable"
            else:
                cliente_encontrado.segmento_rfm = "Estándar"

            if id_cliente in self.modulo_crm.clientes_en_riesgo:
                self.modulo_crm.clientes_en_riesgo.remove(id_cliente)
                print(f" CRM: El cliente ha asistido. Removido de la lista de riesgo.")
        else:
            print("\n TPS: Cliente no encontrado.")

    def auditar_riesgo_abandono(self):
        print("\n [SISTEMA CENTRAL] Iniciando auditoría automática nocturna de inactividad...")
        contador = 0
        for cliente in self.clientes:
            if cliente.frecuencia_mes_actual == 0.0:
                self.modulo_crm.disparar_alerta_desercion(cliente.id_cliente)
                contador += 1
                if contador == 10:
                    print("   ...")
                    break
        print(f" Auditoría finalizada. Clientes detectados en riesgo: {len(self.modulo_crm.clientes_en_riesgo)}")

    def clasificar_rfm(self):
        print("\n [INTELIGENCIA DE NEGOCIOS] Ejecutando Segmentación RFM...")
        ejemplos = {"VIP": None, "Estándar": None, "Recuperable": None, "En Riesgo / Perdido": None}

        for c in self.clientes:
            if c.frecuencia_mes_actual >= 2.0 and c.cargos_adicionales > 100:
                c.segmento_rfm = "VIP"
            elif c.frecuencia_mes_actual == 0.0:
                c.segmento_rfm = "En Riesgo / Perdido"
            elif 0 < c.frecuencia_mes_actual < 2.0:
                c.segmento_rfm = "Recuperable"
            else:
                c.segmento_rfm = "Estándar"

            if ejemplos[c.segmento_rfm] is None:
                ejemplos[c.segmento_rfm] = c.id_cliente

        print(" Clientes segmentados exitosamente.")
        for segmento, id_ejemplo in ejemplos.items():
            print(f"   - Para ver un cliente {segmento}: Ingresa el ID {id_ejemplo}")

    def generar_dashboard(self):
        print("\n [DASHBOARD] Generando Tablero de Control Gerencial...")
        plt.close('all')

        segmentos = {"VIP": 0, "Estándar": 0, "Recuperable": 0, "En Riesgo / Perdido": 0}
        for c in self.clientes:
            seg = getattr(c, 'segmento_rfm', 'No clasificado')
            if seg in segmentos:
                segmentos[seg] += 1

        fig, axs = plt.subplots(1, 3, figsize=(15, 5))
        fig.suptitle('Tablero de Control Gerencial - Gimnasio', fontsize=16, fontweight='bold')

        # Gráfico 1
        if not self.df_operaciones.empty:
            conteo_diario = self.df_operaciones['fecha_transaccion'].value_counts().sort_index()
            dias = conteo_diario.index.tolist()
            operaciones = conteo_diario.values.astype(int).tolist()
        else:
            dias = ['Sin Fechas']
            operaciones = [0]

        axs[0].plot(dias, operaciones, marker='o', linestyle='-', color='purple', linewidth=2.5, markersize=6)
        if len(operaciones) > 0:
            axs[0].annotate(f'{operaciones[-1]}', xy=(dias[-1], operaciones[-1]), xytext=(0, 10),
                            textcoords='offset points', ha='center', fontweight='bold', color='purple', fontsize=12)

        axs[0].set_ylabel('Volumen de Operaciones')
        if len(operaciones) > 0:
            ymin = max(0, min(operaciones) - 10)
            ymax = max(operaciones) + 15
            axs[0].set_ylim(ymin, ymax)

        axs[0].set_title('1. Evolución Semanal ')
        axs[0].tick_params(axis='x', rotation=45)
        axs[0].grid(True, linestyle='--', alpha=0.6)

        # Gráfico 2
        labels = [k for k, v in segmentos.items() if v > 0]
        sizes = [v for k, v in segmentos.items() if v > 0]
        if len(sizes) > 0:
            axs[1].pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90,
                       colors=['gold', 'lightblue', 'orange', 'red'])
        else:
            axs[1].text(0.5, 0.5, 'Ejecute la Opción 4 primero', ha='center', va='center')
        axs[1].set_title('2. Segmentación')

        # Gráfico 3
        ingresos_reales = sum(c.cargos_adicionales for c in self.clientes)
        self.modulo_erp.ingresos_totales = ingresos_reales

        axs[2].axis('off')
        axs[2].text(0.5, 0.6, '3. KPI: Ingresos Totales ', ha='center', va='center', fontsize=14)
        axs[2].text(0.5, 0.4, f'${self.modulo_erp.ingresos_totales:,.2f}', ha='center', va='center', fontsize=24,
                    fontweight='bold', color='green')

        plt.tight_layout()
        plt.show()

    def guardar_cambios(self):
        print("\n [SISTEMA] Iniciando protocolo de guardado seguro...")
        nombre_archivo = 'gym_churn_us.csv'

        try:
            if os.path.exists(nombre_archivo):
                if not os.path.exists('backups'):
                    os.makedirs('backups')

                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                ruta_backup = f"backups/gym_churn_us_backup_{timestamp}.csv"
                shutil.copy(nombre_archivo, ruta_backup)
                print(f"🛡 [SEGURIDAD] Copia de respaldo automática creada: {ruta_backup}")
        except Exception as e:
            print(f"⚠️ [ADVERTENCIA] No se pudo crear el respaldo. Continuado guardado estándar...")

        for i, cliente in enumerate(self.clientes):
            if i < len(self.df_base):
                self.df_base.at[i, 'Avg_class_frequency_current_month'] = cliente.frecuencia_mes_actual
                self.df_base.at[i, 'Avg_additional_charges_total'] = cliente.cargos_adicionales

        self.df_base = self.df_base.dropna(subset=['Age', 'gender', 'Contract_period'])
        self.df_base.to_csv(nombre_archivo, index=False)

        if hasattr(self, 'archivo_log') and hasattr(self, 'df_operaciones'):
            self.df_operaciones.to_csv(self.archivo_log, index=False)

        print(f" ¡Éxito! Bases de datos guardadas de forma independiente.")
