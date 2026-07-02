# Práctica Semana 12/13 - API RESTful con Django REST Framework

Esta práctica consistió en diseñar e implementar una API RESTful lista para producción utilizando Django REST Framework (DRF), aplicando principios arquitectónicos REST y HATEOAS.

## 🚀 Objetivo
Construí una API robusta gestionando la serialización, ruteo automático con ViewSets y Routers, además de paginación, filtros y throttling. También configuré middlewares para CORS y manejo de CSRF, y automaticé la documentación OpenAPI con Swagger.

A continuación presento la evidencia paso a paso del desarrollo realizado.

## 🛠 Entorno y Configuración Inicial

Para arrancar el proyecto, preparé mi entorno virtual y configuré el archivo `settings.py` integrando DRF, CORS Headers y DRF Spectacular.

*(Captura de pantalla: Configuración inicial, instalación de librerías y estructura base)*
![Configuración Inicial](capturas/paso_1_configuracion.png)

## 📦 Modelos y Serialización Avanzada

Creé el modelo `Product` con sus respectivos atributos de negocio. En la capa de serialización (en `serializers.py`), utilicé `HyperlinkedModelSerializer` para cumplir con HATEOAS. También implementé `SerializerMethodField` para el precio con descuento, `ReadOnlyField` para la fecha de creación, y validaciones personalizadas para que el precio y el stock no sean negativos.

*(Captura de pantalla: Código del modelo y el serializador)*
![Serialización y Modelo](capturas/paso_2_serializacion.png)

## 🛣 ViewSets y Routers

Para mantener mi código limpio y DRY (Don't Repeat Yourself), usé un `ModelViewSet` en `views.py`. Esto mapea automáticamente los verbos HTTP a las acciones CRUD. Luego lo registré utilizando un `DefaultRouter` en `urls.py`.

*(Captura de pantalla: Configuración del ViewSet y Router)*
![ViewSets y Routers](capturas/paso_3_viewsets_routers.png)

## 🔍 Filtrado, Paginación y Throttling

A través de la configuración global y específica en mi ViewSet, integré un sistema de paginación de 10 elementos por página (`PageNumberPagination`). También agregué filtros exactos (`DjangoFilterBackend`), búsqueda por palabras (`SearchFilter`) y ordenamiento (`OrderingFilter`).
Adicionalmente, implementé límites de solicitudes (Throttling) configurados para anónimos y usuarios registrados.

*(Captura de pantalla: Demostración de uso de filtros y paginación en Postman/Navegador)*
![Filtros y Paginación](capturas/paso_4_filtros_throttling.png)

## 🌐 CORS, CSRF y Documentación con Swagger

Habilité `django-cors-headers` agregándolo a los `INSTALLED_APPS` y middlewares para asegurar que las aplicaciones cliente en distintos orígenes puedan consumir la API. 
Finalmente, con `drf-spectacular`, autogeneré la documentación basada en el esquema OpenAPI.

*(Captura de pantalla: Visualización de Swagger UI interactivo)*
![Swagger Documentación OpenAPI](capturas/paso_5_swagger.png)

---
*Este proyecto está estructurado de manera que puede ser utilizado como base para microservicios y contenedorización en las siguientes fases del curso.*
