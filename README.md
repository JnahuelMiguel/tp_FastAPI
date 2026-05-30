# Trabajo Práctico - API REST con FastAPI

## Descripción

Este proyecto consiste en el desarrollo de una API REST utilizando FastAPI como parte de las actividades prácticas de la materia BackEnd de la Tecnicatura en Desarrollo de Software.

La aplicación permite gestionar usuarios y alumnos mediante operaciones básicas de creación y consulta de datos. Para ello se implementó una arquitectura organizada en capas, separando la definición de modelos, esquemas de validación, lógica de acceso a datos y endpoints de la API.

La persistencia de la información se realiza mediante SQLite, utilizando SQLAlchemy en modo asíncrono como ORM para la interacción con la base de datos. Además, se incorporó Alembic para la gestión de migraciones, permitiendo mantener sincronizada la estructura de la base de datos con los modelos definidos en la aplicación.

Como parte del trabajo se implementó una relación uno a uno entre las entidades Usuario y Alumno, permitiendo asociar la información académica de un alumno con los datos de un usuario registrado.

## Tecnologías utilizadas

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Alembic
* Pydantic
* Uvicorn

## Estructura del proyecto

```text
app/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── dal.py
└── routers/
    ├── usuarios.py
    └── alumnos.py

alembic/
requirements.txt
```

## Funcionalidades

* Creación de usuarios.
* Consulta de usuarios registrados.
* Creación de alumnos asociados a un usuario.
* Consulta de alumnos con sus datos relacionados.
* Validación de datos mediante Pydantic.
* Persistencia en base de datos SQLite.
* Migraciones de base de datos con Alembic.

## Endpoints

### Usuarios

| Método | Endpoint     |
| ------ | ------------ |
| POST   | `/usuarios/` |
| GET    | `/usuarios/` |

### Alumnos

| Método | Endpoint    |
| ------ | ----------- |
| POST   | `/alumnos/` |
| GET    | `/alumnos/` |

## Ejecución del proyecto

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Aplicar migraciones:

```bash
alembic upgrade head
```

Iniciar el servidor:

```bash
uvicorn app.main:app --reload
```

## Documentación interactiva

Una vez iniciado el servidor, la documentación automática generada por FastAPI se encuentra disponible en:

```text
http://localhost:8000/docs
```

## Objetivo del trabajo

El objetivo principal de este proyecto fue aplicar conceptos fundamentales de desarrollo backend utilizando FastAPI, incluyendo el diseño de APIs REST, validación de datos, persistencia mediante ORM, relaciones entre entidades y administración de migraciones de base de datos.
