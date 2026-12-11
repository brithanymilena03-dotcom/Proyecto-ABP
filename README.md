# AutoTrack
### Sistema de gesti├│n y administraci├│n de talleres automotrices

Integrantes
-Manriquez
-Gonzalez
-Zailema
-Arce
-Burgos
-Reyes

## Descripci├│n del proyecto
AutoTrack es un sistema web desarrollado con Django que permite gestionar y organizar las actividades principales de un taller automotriz. 
Su prop├│sito es facilitar el registro y control de clientes, veh├¡culos, mec├ínicos, servicios, ├│rdenes de trabajo y repuestos, manteniendo 
la informaci├│n organizada en una sola plataforma.
El sistema busca mejorar la administraci├│n del taller, reducir el manejo manual de informaci├│n y facilitar el seguimiento de los trabajos 
realizados a cada veh├¡culo.

## Problem├ítica
En algunos talleres automotrices, la informaci├│n de los clientes, veh├¡culos, servicios y repuestos se administra de manera manual 
o desorganizada. Esto puede ocasionar p├®rdida de informaci├│n, dificultades para consultar registros y problemas al controlar las 
├│rdenes de trabajo y el inventario.
AutoTrack surge como una alternativa tecnol├│gica para centralizar estos procesos y facilitar la administraci├│n del taller.

## Objetivo general
Desarrollar un sistema web utilizando Django que permita administrar de manera organizada la informaci├│n y los procesos 
de un taller automotriz mediante una plataforma centralizada.

## Tecnolog├¡as utilizadas
- Python 3.14.
- Django 6.1.
- Django REST Framework.
- SQLite.
- HTML.
- CSS.
- Git y GitHub.

## Aplicaciones del sistema
El proyecto est├í organizado en las siguientes aplicaciones:
- **Clientes:** permite registrar y administrar clientes y sus veh├¡culos.
- **Taller:** permite gestionar mec├ínicos, servicios y ├│rdenes de trabajo.
- **Inventario:** permite administrar repuestos, detalles de repuestos y movimientos de inventario.
- **API:** proporciona acceso a los recursos del sistema mediante una API REST.

## Funcionalidades principales
1. Registro y consulta de clientes.
2. Registro y administraci├│n de veh├¡culos asociados a sus propietarios.
3. Gesti├│n de mec├ínicos y sus especialidades.
4. Registro de servicios y sus respectivos precios.
5. Creaci├│n y seguimiento de ├│rdenes de trabajo.
6. Administraci├│n de repuestos y control de existencias.
7. Registro de entradas y salidas de inventario.
8. Panel principal con indicadores generales del taller.
9. API REST con serializadores y autenticaci├│n.

## Arquitectura cliente-servidor
AutoTrack utiliza una arquitectura cliente-servidor. El usuario interact├║a con el sistema desde el navegador, 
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
El proyecto utiliza el patr├│n Modelo-Vista-Plantilla (MVT) de Django:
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
- **Modelo:** administra los datos y su relaci├│n con la base de datos.
- **Vista:** procesa las solicitudes y determina la informaci├│n que se mostrar├í.
- **Plantilla:** presenta la informaci├│n mediante p├íginas HTML.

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
La API utiliza autenticaci├│n mediante tokens y autenticaci├│n por sesi├│n.

## Instalaci├│n y ejecuci├│n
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
- Verificaci├│n de configuraci├│n con `python manage.py check`.
- Comprobaci├│n de migraciones.
- Pruebas automatizadas de modelos y relaciones.
- Validaci├│n del registro de informaci├│n.
- Pruebas de los endpoints de la API.
El proyecto cuenta con **12 pruebas automatizadas aprobadas**.

## Conclusi├│n
AutoTrack permite organizar y centralizar las actividades de un taller automotriz mediante herramientas de desarrollo web. 
Su implementaci├│n facilita la administraci├│n de clientes, veh├¡culos, ├│rdenes de trabajo e inventario, aplicando los 
conocimientos adquiridos sobre Django, bases de datos, arquitectura MVT y servicios API REST.
