class ModuloCRM:
    def __init__(self):
        self.clientes_en_riesgo = []

    def disparar_alerta_desercion(self, id_cliente):
        print(f"⚠️ [CRM - ALERTA] Cliente {id_cliente} en riesgo de deserción por inactividad.")
        if id_cliente not in self.clientes_en_riesgo:
            self.clientes_en_riesgo.append(id_cliente)