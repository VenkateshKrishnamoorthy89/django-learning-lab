# Django Learning Lab

[![Django checks and tests](https://github.com/VenkateshKrishnamoorthy89/django-learning-lab/actions/workflows/django.yml/badge.svg?branch=main)](https://github.com/VenkateshKrishnamoorthy89/django-learning-lab/actions/workflows/django.yml)

Five independent Django projects follow an employee directory from basic server-rendered CRUD to a REST API. Each has its own dependencies, settings and migrations.

| Project | Source | Topics |
| --- | --- | --- |
| [employee-crud](employee-crud/) | `mysite` | URL routing, views, templates and employee CRUD |
| [template-inheritance](template-inheritance/) | `template-arch example` | Base templates and content blocks |
| [forms-and-static](forms-and-static/) | `django-forms`, `staticfiles+bootstrap` | ModelForms, form widgets, app-scoped CSS and Bootstrap. The forms version already includes the static assets and shared layout. |
| [orm-relationships](orm-relationships/) | `django-orm` | Model relationships, migrations, queries and aggregate statistics |
| [rest-api](rest-api/) | `django-rest` | DRF serializers, views and viewsets, filtering, pagination, authentication, permissions and OpenAPI |

## Run locally

Use Python 3.12 or later. From the repository root, choose one project directory. This PowerShell example runs the REST exercise using a fresh local environment.

```powershell
cd rest-api
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Open [the employee directory](http://127.0.0.1:8000/employees/) in any project. The REST exercise also serves [Swagger UI](http://127.0.0.1:8000/api/docs/) and [the live OpenAPI schema](http://127.0.0.1:8000/api/schema/). Run `manage.py createsuperuser` with the same interpreter if you want a local admin account.

The projects default to local SQLite, loopback hosts and development debug mode. A temporary secret key is generated at startup. To keep sessions and JWTs valid across restarts, set a private key in your shell before starting Django. For example, after installing requirements:

```powershell
$env:DJANGO_SECRET_KEY = .\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Set `DJANGO_DEBUG=0` in the environment to disable debug mode. Bootstrap and the API documentation UIs load browser assets from CDNs.

## Validation

Validated with Python 3.12.10 and Django 6.0.6 using the existing virtual environment. All five projects passed `manage.py check`, applied their migrations in memory and returned HTTP 200 for `/employees/`. The REST exercise passed all 42 existing tests. The other four projects discovered zero tests.

OpenAPI generation reports missing serializer metadata for some teaching endpoints and duplicate operation IDs. The generated schema can omit details for those endpoints.

## Java and Spring parallels

- Django URL patterns and views cover the routing and request-handling roles of Spring MVC request mappings and controllers.
- Django templates fill the server-side rendering role of Thymeleaf. Django forms combine input binding, validation and optional rendering.
- Django models and QuerySets cover entity mapping and query composition, roles often split across JPA entities and Spring Data repositories.
- DRF serializers combine request validation and response representation, commonly handled with DTOs, Bean Validation and Jackson in Spring.

## Source and attribution

The table traces each project to its local exercise. Django-generated scaffold comments and documentation references are preserved. The [Django BSD license notice](LICENSE-Django.txt) accompanies the scaffold. The templates reference [Bootstrap 5.3.8](https://github.com/twbs/bootstrap/tree/v5.3.8) via jsDelivr.

The original application code is available under the [MIT License](LICENSE). Third-party material retains its existing license and attribution.

AI assistance was used to organize the exercises, review local configuration and document validation.
