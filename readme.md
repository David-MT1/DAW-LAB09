# LAB09 - Relaciones en Base de Datos, PDF y Email con Django

> Curso: Desarrollo de Aplicaciones Web  
> Universidad: UNSA - EPIS  
> Alumno: David Mendoza  

---

## Descripción

Aplicación web desarrollada en Django que implementa:

- Relaciones **Uno a Muchos** (ForeignKey)
- Relaciones **Muchos a Muchos** (ManyToManyField)
- **Generación de PDFs** desde templates HTML con xhtml2pdf
- **Envío de emails** con SMTP usando Mailtrap

---

## Tecnologías usadas

| Tecnología | Versión | Uso |
|---|---|---|
| Python | 3.14 | Lenguaje principal |
| Django | 6.0.6 | Framework web |
| xhtml2pdf | 0.2.x | Generación de PDFs |
| SQLite | — | Base de datos |
| Mailtrap | — | Envío de emails (testing) |

---

## Estructura del proyecto

```
lab09/
├── manage.py
├── requirements.txt
├── .gitignore
├── templates/
│   ├── email.html
│   └── pdfs/
│       ├── reporte.html
│       └── simple.html
├── lab09/
│   ├── settings.py
│   ├── urls.py
│   ├── renderers.py
│   └── wsgi.py
└── ejer02/
    ├── models.py
    ├── views.py
    ├── urls.py
    └── migrations/
```

---

## Modelos

### Uno a Muchos — Language → Framework

Un lenguaje puede tener muchos frameworks, pero un framework pertenece a un solo lenguaje.

```python
class Language(models.Model):
    name = models.CharField(max_length=100)

class Framework(models.Model):
    name = models.CharField(max_length=100)
    lenguage = models.ForeignKey(Language, on_delete=models.CASCADE)
```

### Muchos a Muchos — Movie ↔ Character

Un personaje puede aparecer en muchas películas y una película puede tener muchos personajes.

```python
class Movie(models.Model):
    name = models.CharField(max_length=100)

class Character(models.Model):
    name = models.CharField(max_length=100)
    movies = models.ManyToManyField(Movie)
```

---

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/David-MT1/lab09.git
cd lab09
```

### 2. Crear entorno virtual e instalar dependencias

```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

pip install -r requirements.txt
```

### 3. Aplicar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Crear datos de prueba

```bash
python manage.py shell
```

```python
from ejer02.models import Language, Framework, Movie, Character

py = Language.objects.create(name="Python")
js = Language.objects.create(name="JavaScript")
Framework.objects.create(name="Django", lenguage=py)
Framework.objects.create(name="Flask", lenguage=py)
Framework.objects.create(name="React", lenguage=js)

m1 = Movie.objects.create(name="Avengers")
m2 = Movie.objects.create(name="Endgame")
iron = Character.objects.create(name="Iron Man")
thor = Character.objects.create(name="Thor")
iron.movies.add(m1, m2)
thor.movies.add(m1)
```

### 5. Ejecutar el servidor

```bash
python manage.py runserver
```

---

## Rutas disponibles

| URL | Descripción |
|---|---|
| `/` | Página principal |
| `/pdf/` | Reporte PDF con todos los datos |
| `/pdf/simple/` | PDF simple de prueba |
| `/email/` | Formulario para enviar email |

---

## Generación de PDF

Se usa **xhtml2pdf** para convertir templates HTML a PDF. El archivo `renderers.py` actúa como utilidad reutilizable:

```python
from lab09 import renderers

def mi_vista_pdf(request):
    context = {'datos': MiModelo.objects.all()}
    return renderers.render_to_pdf('mi_template.html', context)
```

---

## Envío de Email

Se usa **Mailtrap** para testing de emails en desarrollo. Configurar en `settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'sandbox.smtp.mailtrap.io'
EMAIL_PORT = 2525
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'tu_user_mailtrap'
EMAIL_HOST_PASSWORD = 'tu_pass_mailtrap'
```



## Licencia

Proyecto académico — UNSA 2025
