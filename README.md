#  AutoTrack – Sistema de Gestión de Taller Automotriz

Integrantes
-manriquez
-gonzalez
-zailema
-arce
-burgos
-reyes

1. Descripción del proyecto

AutoTrack es un sistema web desarrollado para facilitar la administración y organización de un taller automotriz. Su objetivo es permitir el registro y control de clientes, vehículos, reparaciones y repuestos desde una sola plataforma.

Este proyecto busca solucionar los problemas que presentan algunos talleres al llevar sus registros manualmente, como la pérdida de información, la desorganización de los datos y la dificultad para consultar el historial de mantenimiento de cada vehículo.

Mediante AutoTrack, el personal del taller podrá gestionar las reparaciones, consultar los trabajos pendientes y mantener un mejor control de los servicios realizados.

2. Características claves del sitio
El sistema contará con las siguientes funcionalidades principales:

Registro de clientes: permite guardar y consultar la información de los clientes del taller.
Registro de vehículos: permite almacenar datos como placa, marca, modelo y año del vehículo.
Historial de mantenimiento: guarda los servicios y reparaciones que se han realizado a cada vehículo.
Órdenes de trabajo: permite registrar las reparaciones solicitadas y los trabajos que debe realizar el mecánico.
Registro de repuestos: facilita el control de los repuestos disponibles y utilizados en las reparaciones.
Seguimiento de reparaciones: permite conocer el estado de cada trabajo, por ejemplo: pendiente, en proceso o finalizado.

3. Diagrama de arquitectura cliente-servidor
AutoTrack utiliza una arquitectura cliente-servidor. El navegador funciona como cliente, Django se encarga de procesar las solicitudes y la base de datos almacena la información del sistema.

Explicación del funcionamiento:

El usuario ingresa al sistema desde un navegador web.
El navegador envía una solicitud al servidor Django.
Django procesa la solicitud y consulta la base de datos cuando es necesario.
La base de datos devuelve la información solicitada.
Django prepara la respuesta y la envía al navegador para que el usuario pueda visualizarla.
4. Diagrama del patrón MVT (Model-View-Template)
Django utiliza el patrón MVT (Modelo, Vista y Plantilla), que permite organizar el código del proyecto y separar las funciones de cada parte.

Explicación de los componentes:

Model (Modelo): se encarga de definir y gestionar los datos del sistema, como clientes, vehículos, reparaciones y repuestos. También permite interactuar con la base de datos.
View (Vista): recibe las solicitudes del usuario, procesa la información y coordina la comunicación entre el modelo y la plantilla.
Template (Plantilla): contiene la estructura visual de las páginas que se muestran al usuario, como formularios, tablas y paneles de información.
Flujo de una petición:

El usuario realiza una acción, como consultar un vehículo.
El navegador envía la solicitud a Django.
La vista recibe y procesa la solicitud.
El modelo consulta la información en la base de datos.
Los datos regresan a la vista.
La vista envía los datos a la plantilla.
La plantilla genera la página HTML.
El navegador muestra el resultado al usuario.
5. Tecnologías utilizadas
Python: lenguaje de programación utilizado para desarrollar la lógica del sistema.
Django: framework utilizado para crear la aplicación web.
HTML: permite estructurar las páginas del sitio.
CSS: permite diseñar y dar estilo a la interfaz.
JavaScript: permite agregar interactividad.
Base de datos: permite almacenar y organizar la información del taller.
6. Objetivo del proyecto
Desarrollar un sistema web que permita administrar de manera organizada las actividades de un taller automotriz, facilitando el registro de clientes y vehículos, el control de repuestos y el seguimiento de las reparaciones.
