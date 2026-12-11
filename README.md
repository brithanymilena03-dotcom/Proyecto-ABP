# 🚗 AutoTrack – Sistema de Gestión Automotriz

## 1. Descripción del proyecto
AutoTrack es una aplicación web desarrollada con Django y Python, diseñada para automatizar y facilitar la administración 
de un taller automotriz.
El sistema permite organizar la información de clientes, vehículos, mecánicos, servicios, órdenes de trabajo y repuestos 
desde una sola plataforma.

## 2. Problemática que resuelve
Muchos talleres automotrices gestionan sus actividades mediante registros manuales, hojas de cálculo o documentos 
separados. Esto puede ocasionar pérdida de información, dificultades para controlar las reparaciones y problemas al 
administrar los repuestos.
AutoTrack propone una solución digital que centraliza la información y permite llevar un mejor control de las 
actividades del taller.

## 3. Objetivo general
Desarrollar una aplicación web que automatice los principales procesos administrativos de un taller automotriz mediante 
herramientas tecnológicas y una base de datos organizada.

## 4. Características principales
1. **Gestión de clientes:** permite registrar y administrar la información de los clientes.
2. **Control de vehículos:** almacena los datos de los vehículos asociados a cada cliente.
3. **Gestión de mecánicos:** permite organizar la información del personal del taller.
4. **Administración de servicios:** facilita el registro de los servicios automotrices.
5. **Órdenes de trabajo:** permite gestionar las reparaciones y trabajos solicitados.
6. **Control de inventario:** administra los repuestos disponibles.
7. **Panel principal:** presenta un resumen de la información del taller.
8. **API REST:** permite consultar y administrar información mediante endpoints.
9. **Autenticación:** incorpora mecanismos de autenticación para proteger el acceso a la API.

## 5. Tecnologías utilizadas
- Python.
- Django.
- Django REST Framework.
- HTML5.
- CSS3.
- SQLite.
- PyCharm.

## 6. Estructura del proyecto
El proyecto está organizado en las siguientes aplicaciones:
- `clientes`: administración de clientes y vehículos.
- `taller`: gestión de mecánicos, servicios y órdenes de trabajo.
- `inventario`: administración de repuestos y movimientos.
- `api`: serialización y exposición de datos mediante API REST.

## 7. Arquitectura cliente-servidor
AutoTrack utiliza una arquitectura cliente-servidor. El navegador realiza las solicitudes, Django procesa las peticiones
y se comunica con la base de datos para recuperar o almacenar información.
```mermaid
flowchart LR
    A["Usuario"] --> B["Navegador web"]
    B -->|"Solicitud HTTP"| C["Servidor Django"]
    C --> D["Vistas y lógica"]
    D --> E[("Base de datos SQLite")]
    E --> D
    D -->|"Respuesta"| C
    C -->|"HTML / JSON"| B
```

## 8. Patrón MVT (Model-View-Template)
Django utiliza el patrón Model-View-Template para organizar el funcionamiento de la aplicación.
```mermaid
flowchart TD
    A["Usuario realiza una petición"] --> B["URL"]
    B --> C["View - Vista"]
    C --> D["Model - Modelo"]
    D --> E[("Base de datos")]
    E --> D
    D --> C
    C --> F["Template - Plantilla"]
    F --> G["Respuesta HTTP"]
    G --> H["Navegador"]
```

**Descripción del flujo:**
1. El usuario realiza una petición desde el navegador.
2. Django recibe la solicitud y consulta la URL correspondiente.
3. La vista procesa la solicitud.
4. El modelo interactúa con la base de datos.
5. La plantilla organiza la información que se mostrará.
6. Django devuelve una respuesta al navegador.

## 9. API REST
El proyecto incorpora Django REST Framework para facilitar el acceso a los datos mediante endpoints.
Entre sus principales recursos se encuentran:
- `/api/clientes/`
- `/api/vehiculos/`
- `/api/mecanicos/`
- `/api/servicios/`
- `/api/ordenes/`
- `/api/repuestos/`
- `/api/detalles-repuestos/`
- `/api/movimientos/`
La API utiliza serializadores para transformar los datos y autenticación mediante tokens para controlar el acceso.

## 10. Instalación y ejecución
1. Descargar o clonar el proyecto.
2. Crear y activar un entorno virtual.
3. Instalar Django y Django REST Framework.
4. Aplicar las migraciones.
5. Ejecutar el servidor.

Comandos principales:
```bash
pip install django djangorestframework
python manage.py migrate
python manage.py runserver
```

Para acceder al sistema desde el navegador:
`http://127.0.0.1:8000/`

## 11. Conclusión
AutoTrack representa una alternativa tecnológica para mejorar la organización y administración de un taller automotriz. 
Mediante Django, Python y una base de datos relacional, permite centralizar información y facilitar el control de los 
procesos del negocio.
