# PetStore API - FastAPI

## Descripción

Este proyecto consiste en la implementación de una API RESTful utilizando Python y FastAPI, basada en la especificación OpenAPI de PetStore. La aplicación permite gestionar mascotas, órdenes de compra y usuarios utilizando una base de datos SQLite persistente.

## Tecnologías utilizadas

* Python 3.x
* FastAPI
* Uvicorn
* Pydantic
* SQLite3

## Estructura del proyecto

```text
petstore-fastapi/
│
├── capturas/
├── database.py
├── main.py
├── models.py
├── petstore.db
├── requirements.txt
└── README.md
```

## Instalación

1. Clonar o descargar el proyecto.

2. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Desde la carpeta raíz del proyecto ejecutar:

```bash
uvicorn main:app --reload
```

La aplicación quedará disponible en:

```text
http://127.0.0.1:8000
```

## Documentación Swagger

Una vez iniciada la aplicación, acceder a:

```text
http://127.0.0.1:8000/docs
```

Desde Swagger UI es posible probar todos los endpoints implementados.

## Endpoints implementados

### Pet

* POST /pet
* PUT /pet
* GET /pet/findByStatus
* GET /pet/{pet_id}
* DELETE /pet/{pet_id}

### Store

* GET /store/inventory
* POST /store/order
* GET /store/order/{order_id}
* DELETE /store/order/{order_id}

### User

* POST /user
* GET /user/{username}
* GET /user/login
* GET /user/logout

### Endpoint adicional

* GET /pets/count

## Base de datos

Se utiliza SQLite mediante el archivo:

```text
petstore.db
```

La base de datos almacena la información de mascotas, órdenes y usuarios.

## Evidencias de funcionamiento

Las capturas de pantalla de las pruebas realizadas en Swagger UI se encuentran en la carpeta:

```text
capturas/
```

Las evidencias incluyen pruebas de creación, consulta, actualización y eliminación de registros, así como pruebas de los endpoints de usuarios y órdenes.

## Autor

Gustavo Acosta

Tarea 1 – Implementación de API RESTful
Universidad Comunera (UCOM)
