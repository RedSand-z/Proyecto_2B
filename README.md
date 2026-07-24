# CORE FIT - Ecosistema de Transformación Digital Fitness

## Resumen Ejecutivo
Somos una firma consultora contratada para liderar la transformación digital de una PYME local del sector fitness que operaba de forma manual. Hemos desarrollado **CORE FIT**, un ecosistema integrado en Python. Nuestro software centraliza las transacciones en caja, audita la inactividad de los usuarios de forma automática para reducir el abandono (Churn) y proyecta el aumento de la rentabilidad a través de un panel visual de decisiones gerenciales.

---

## Arquitectura del Sistema
El ecosistema cumple con la automatización de procesos sin intervención humana en múltiples frentes, estructurado bajo el paradigma de Programación Orientada a Objetos (POO).

### Módulos Principales
* **Core Business (TPS):** Gestiona el registro de clientes, facturación de cargos adicionales y control de asistencia diaria.
* **Módulo ERP (Financiero):** Recibe notificaciones automáticas en segundo plano desde el TPS para registrar los asientos contables e ingresos totales en tiempo real.
* **Módulo CRM (Retención):** Ejecuta auditorías de inactividad, aislando a los usuarios con cero visitas y disparando alertas de deserción.
* **Inteligencia de Negocios (BI):** Etiqueta dinámicamente a los clientes mediante un algoritmo de segmentación RFM (VIP, Estándar, Recuperable, En Riesgo).
* **Dashboard Gerencial:** Genera un tablero de control visual con la evolución temporal de operaciones, gráfico de pastel RFM y el KPI financiero del ERP.

---

## Estructura de Archivos
El proyecto sigue un diseño de desarrollo modular para mantener bajo acoplamiento y alta cohesión.

| Archivo | Descripción |
| :--- | :--- |
| `main.py` | Controlador de la interfaz interactiva de consola (Menú de 7 opciones). |
| `sistema_central.py` | Contiene las clases `Cliente` y `SistemaGimnasio` (Lógica TPS y generación del Dashboard). |
| `erp.py` | Clase `ModuloERP` encargada de la contabilidad centralizada. |
| `crm.py` | Clase `ModuloCRM` encargada de las alertas de riesgo de abandono. |
| `gym_churn_us.csv` | Base de datos principal con los perfiles consolidados y limpios de los clientes. |
| `log_operaciones.csv` | Archivo generado automáticamente para persistir el historial transaccional de la gráfica temporal. |

---

## Requisitos e Instalación
Para ejecutar este ecosistema en un entorno local, asegúrese de tener instalado Python 3.x y las siguientes librerías de análisis de datos:

1. Clonar este repositorio en su máquina local:
   `git clone https://github.com/RedSand-z/Proyecto_2B.git`
   `cd Proyecto_2B`

2. Instalar las dependencias necesarias:
   `pip install pandas matplotlib numpy`

---

## Instrucciones de Uso
Para iniciar el sistema de gestión, navegue a la carpeta del proyecto y ejecute el archivo principal:

`python main.py`

### Opciones del Menú Operativo
1. **Ver información de un cliente:** Consulta el perfil y segmento RFM actual.
2. **Registrar venta extra:** Dispara el asiento contable automático hacia el ERP.
3. **Ejecutar auditoría de inactividad:** Evalúa toda la base de datos y dispara alertas al CRM.
4. **Ejecutar Segmentación RFM:** Clasifica a los clientes según su valor estratégico.
5. **Abrir Dashboard Gerencial:** Renderiza el tablero visual interactivo.
6. **Registrar asistencia diaria:** Incrementa la frecuencia de visitas y remueve alertas de riesgo en el CRM.
7. **Salir y Guardar:** Ejecuta el protocolo de instantáneas (Snapshots) para respaldar los datos en los archivos CSV.
