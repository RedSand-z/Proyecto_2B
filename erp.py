class ModuloERP:
    def __init__(self):
        self.ingresos_totales = 0.0

    def registrar_asiento_contable(self, id_cliente, monto):
        self.ingresos_totales += monto
        print(f"\n [ERP FINANCIERO] Asiento Contable automático: Ingreso de ${monto:.2f} registrado (Cliente {id_cliente}).")
        print(f"   -> Total actual en caja general: ${self.ingresos_totales:.2f}\n")






