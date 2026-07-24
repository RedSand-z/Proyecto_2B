from sistema_central import SistemaGimnasio

def menu_principal():
    ruta_archivo = 'gym_churn_us.csv'
    mi_gimnasio = SistemaGimnasio(ruta_archivo)

    if not mi_gimnasio.clientes:
        print("❌ No se pudieron cargar datos de clientes. Finalizando programa.")
        return

    while True:
        print("\n" + "="*50)
        print("         SISTEMA DE GESTIÓN ")
        print("="*50)
        print("1. Ver información de un cliente")
        print("2. Registrar venta extra")
        print("3. Ejecutar auditoría de inactividad")
        print("4. Ejecutar Segmentación RFM")
        print("5. Abrir Dashboard Gerencial Visual")
        print("6. Registrar asistencia diaria de cliente")
        print("7. Salir y Guardar")
        print("="*50)

        opcion = input("Seleccione una opción: ").strip()

        if opcion == '1':
            try:
                id_buscado = int(input("Ingrese el ID del cliente (ej. 0, 1, 2...): "))
                cliente = next((c for c in mi_gimnasio.clientes if c.id_cliente == id_buscado), None)
                if cliente:
                    cliente.mostrar_info()
                else:
                    print(" Cliente no encontrado.")
            except ValueError:
                print(" [ERROR DE ENTRADA] Por favor, ingrese únicamente números enteros para el ID.")

        elif opcion == '2':
            try:
                id_buscado = int(input("Ingrese el ID del cliente que realiza la compra: "))
                monto = float(input("Ingrese el monto (ej. 15.50): "))
                mi_gimnasio.registrar_cargo_adicional(id_buscado, monto)
            except ValueError:
                print(" [ERROR DE ENTRADA] Tipo de dato incorrecto. Asegúrese de ingresar solo números (utilice '.' para decimales).")

        elif opcion == '3':
            mi_gimnasio.auditar_riesgo_abandono()

        elif opcion == '4':
            mi_gimnasio.clasificar_rfm()

        elif opcion == '5':
            mi_gimnasio.generar_dashboard()

        elif opcion == '6':
            try:
                id_ingresado = int(input("Ingrese el ID del cliente que asiste hoy: "))
                mi_gimnasio.registrar_visita(id_ingresado)
            except ValueError:
                print(" [ERROR DE ENTRADA] El ID debe ser un número entero.")

        elif opcion == '7':
            mi_gimnasio.guardar_cambios()
            print("\n Saliendo del sistema de forma segura... ¡Mucho éxito en su defensa!")
            break

        else:
            print(" Opción no válida. Por favor, seleccione un número del 1 al 7.")

if __name__ == "__main__":
    menu_principal()