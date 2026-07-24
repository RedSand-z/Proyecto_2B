# CoreFit - Ecosistema de Transformación Digital Fitness

## Resumen Ejecutivo
[cite_start]Somos una firma consultora contratada para liderar la transformación digital de una PYME local del sector fitness que operaba de forma manual[cite: 2881]. [cite_start]Hemos desarrollado **Core FIT**, un ecosistema integrado en Python[cite: 2881]. [cite_start]Nuestro software centraliza las transacciones en caja, audita la inactividad de los usuarios de forma automática para reducir el abandono (Churn) y proyecta el aumento de la rentabilidad a través de un panel visual de decisiones gerenciales[cite: 2881].

---

## Arquitectura del Sistema
[cite_start]El ecosistema cumple con la automatización de procesos sin intervención humana en múltiples frentes, estructurado bajo el paradigma de Programación Orientada a Objetos (POO)[cite: 3051].

### Módulos Principales
* [cite_start]**Core Business (TPS):** Gestiona el registro de clientes, facturación de cargos adicionales y control de asistencia diaria[cite: 2845, 2849].
* [cite_start]**Módulo ERP (Financiero):** Recibe notificaciones automáticas en segundo plano desde el TPS para registrar los asientos contables e ingresos totales en tiempo real[cite: 2845, 2846].
* [cite_start]**Módulo CRM (Retención):** Ejecuta auditorías de inactividad, aislando a los usuarios con cero visitas y disparando alertas de deserción[cite: 2847, 2848]. 
* [cite_start]**Inteligencia de Negocios (BI):** Etiqueta dinámicamente a los clientes mediante un algoritmo de segmentación RFM (VIP, Estándar, Recuperable, En Riesgo)[cite: 2535].
* [cite_start]**Dashboard Gerencial:** Genera un tablero de control visual con la evolución temporal de operaciones, gráfico de pastel RFM y el KPI financiero del ERP[cite: 2537, 2538, 2539].

---

## Estructura de Archivos
[cite_start]El proyecto sigue un diseño de desarrollo modular para mantener bajo acoplamiento y alta cohesión[cite: 2208, 2210].

| Archivo | Descripción |
| :--- | :--- |
| `main.py` | [cite_start]Controlador de la interfaz interactiva de consola (Menú de 7 opciones)[cite: 2699]. |
| `sistema_central.py` | Contiene las clases `Cliente` y `SistemaGimnasio` (Lógica TPS y generación del Dashboard)[cite: 2699]. |
| `erp.py` | [cite_start]Clase `ModuloERP` encargada de la contabilidad centralizada[cite: 2699]. |
| `crm.py` | [cite_start]Clase `ModuloCRM` encargada de las alertas de riesgo de abandono[cite: 2699]. |
| `gym_churn_us.csv` | [cite_start]Base de datos principal con los perfiles consolidados y limpios de los clientes[cite: 2700]. |
| `log_operaciones.csv` | [cite_start]Archivo generado automáticamente para persistir el historial transaccional de la gráfica temporal[cite: 2700]. |

---

## Requisitos e Instalación
[cite_start]Para ejecutar este ecosistema en un entorno local, asegúrese de tener instalado Python 3.x y las siguientes librerías de análisis de datos[cite: 2203, 2974]:

1. Clonar este repositorio en su máquina local.
2. [cite_start]Abrir la terminal integrada de su IDE (ej. PyCharm o VS Code)[cite: 2265, 2267].
3. [cite_start]Ejecutar el siguiente comando para instalar las dependencias necesarias[cite: 2271]:
   `pip install pandas matplotlib numpy`

---

## Instrucciones de Uso
[cite_start]Para iniciar el sistema de gestión, navegue a la carpeta del proyecto y ejecute el archivo principal[cite: 2339, 2340]:

`python main.py`

### Opciones del Menú Operativo
1. **Ver información de un cliente:** Consulta el perfil y segmento RFM actual.
2. [cite_start]**Registrar venta extra:** Dispara el asiento contable automático hacia el ERP[cite: 2532].
3. [cite_start]**Ejecutar auditoría de inactividad:** Evalúa toda la base de datos y dispara alertas al CRM[cite: 2533].
4. [cite_start]**Ejecutar Segmentación RFM:** Clasifica a los clientes según su valor estratégico[cite: 2535].
5. [cite_start]**Abrir Dashboard Gerencial:** Renderiza el tablero visual interactivo[cite: 2537].
6. [cite_start]**Registrar asistencia diaria:** Incrementa la frecuencia de visitas y remueve alertas de riesgo en el CRM[cite: 2849].
7. [cite_start]**Salir y Guardar:** Ejecuta el protocolo de instantáneas (Snapshots) para respaldar los datos en los archivos CSV[cite: 2494, 2542].
