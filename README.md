#  AutoTrack – Sistema de Gestión de Taller Automotriz

Integrantes
-Manriquez
-Gonzalez
-Zailema
-Arce
-Burgos
-Reyes

# AutoTrack
### Sistema de gestión y administración de talleres automotrices

## Descripción del proyecto
AutoTrack es un sistema web desarrollado con Django que permite gestionar y organizar las actividades principales de un taller automotriz. 
Su propósito es facilitar el registro y control de clientes, vehículos, mecánicos, servicios, órdenes de trabajo y repuestos, manteniendo 
la información organizada en una sola plataforma.
El sistema busca mejorar la administración del taller, reducir el manejo manual de información y facilitar el seguimiento de los trabajos 
realizados a cada vehículo.

## Problemática
En algunos talleres automotrices, la información de los clientes, vehículos, servicios y repuestos se administra de manera manual 
o desorganizada. Esto puede ocasionar pérdida de información, dificultades para consultar registros y problemas al controlar las 
órdenes de trabajo y el inventario.
AutoTrack surge como una alternativa tecnológica para centralizar estos procesos y facilitar la administración del taller.

## Objetivo general
Desarrollar un sistema web utilizando Django que permita administrar de manera organizada la información y los procesos 
de un taller automotriz mediante una plataforma centralizada.

## Tecnologías utilizadas
- Python 3.14.
- Django 6.1.
- Django REST Framework.
- SQLite.
- HTML.
- CSS.
- Git y GitHub.

## Aplicaciones del sistema
El proyecto está organizado en las siguientes aplicaciones:
- **Clientes:** permite registrar y administrar clientes y sus vehículos.
- **Taller:** permite gestionar mecánicos, servicios y órdenes de trabajo.
- **Inventario:** permite administrar repuestos, detalles de repuestos y movimientos de inventario.
- **API:** proporciona acceso a los recursos del sistema mediante una API REST.

## Funcionalidades principales
1. Registro y consulta de clientes.
2. Registro y administración de vehículos asociados a sus propietarios.
3. Gestión de mecánicos y sus especialidades.
4. Registro de servicios y sus respectivos precios.
5. Creación y seguimiento de órdenes de trabajo.
6. Administración de repuestos y control de existencias.
7. Registro de entradas y salidas de inventario.
8. Panel principal con indicadores generales del taller.
9. API REST con serializadores y autenticación.

## Arquitectura cliente-servidor
AutoTrack utiliza una arquitectura cliente-servidor. El usuario interactúa con el sistema desde el navegador, 
mientras que Django procesa las solicitudes, consulta la base de datos y devuelve las respuestas correspondientes.
```mermaid
flowchart LR
    A[Usuario] --> B[Navegador web]
    B --> C[Servidor Django]
    C --> D[Base de datos SQLite]
    D --> C
    C --> B
    B --> A
```

## Arquitectura MVT de Django
El proyecto utiliza el patrón Modelo-Vista-Plantilla (MVT) de Django:
```mermaid
flowchart TD
    A[Solicitud del usuario] --> B[URL]
    B --> C[Vista]
    C --> D[Modelo]
    D --> E[Base de datos]
    E --> D
    D --> C
    C --> F[Plantilla HTML]
    F --> G[Respuesta al usuario]
```
- **Modelo:** administra los datos y su relación con la base de datos.
- **Vista:** procesa las solicitudes y determina la información que se mostrará.
- **Plantilla:** presenta la información mediante páginas HTML.

## API REST

El sistema incluye una API desarrollada con Django REST Framework para consultar y administrar los recursos mediante endpoints.
Entre sus recursos se encuentran:
- `/api/clientes/`
- `/api/vehiculos/`
- `/api/mecanicos/`
- `/api/servicios/`
- `/api/ordenes/`
- `/api/repuestos/`
- `/api/detalles-repuestos/`
- `/api/movimientos/`
La API utiliza autenticación mediante tokens y autenticación por sesión.

## Instalación y ejecución
1. Clonar el repositorio:
```bash
git clone URL_DEL_REPOSITORIO
```

2. Ingresar a la carpeta del proyecto:
```bash
cd AutoTrack
```

3. Crear y activar un entorno virtual:
```bash
python -m venv .venv
```

En Windows:
```powershell
.venv\Scripts\activate
```

4. Instalar Django y las dependencias necesarias:
```bash
pip install django djangorestframework
```

5. Aplicar las migraciones:
```bash
python manage.py migrate
```

6. Iniciar el servidor:
```bash
python manage.py runserver
```

7. Abrir en el navegador:
```text
http://127.0.0.1:8000/
```

## Pruebas y validaciones
Se realizaron comprobaciones del sistema mediante:
- Verificación de configuración con `python manage.py check`.
- Comprobación de migraciones.
- Pruebas automatizadas de modelos y relaciones.
- Validación del registro de información.
- Pruebas de los endpoints de la API.
El proyecto cuenta con **12 pruebas automatizadas aprobadas**.

## Conclusión
AutoTrack permite organizar y centralizar las actividades de un taller automotriz mediante herramientas de desarrollo web. 
Su implementación facilita la administración de clientes, vehículos, órdenes de trabajo e inventario, aplicando los 
conocimientos adquiridos sobre Django, bases de datos, arquitectura MVT y servicios API REST.
