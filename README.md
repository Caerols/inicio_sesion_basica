# EVA1 - Auth sin Base de Datos (Django)

## Estructura
- Plantillas: `base.html`, `home.html`, `login.html`, `register.html`, `welcome.html`
- Sesión con **cookies firmadas** (sin tabla de sesiones)
- Usuarios en memoria (`core/store.py`)

## Ejecutar
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
# source venv/bin/activate

pip install django
python manage.py runserver 8000
```

Abrir: http://127.0.0.1:8000/

## Flujo
- Registro -> valida usuario único, email único y contraseña (8+, 1 mayúscula, 1 número)
- Login -> tras éxito redirige a `/welcome` (muestra "Bienvenido")
- Tras 3 intentos fallidos -> "Clave bloqueada"

## Criterios de la pauta
- Proyecto y entorno ✅
- `urls.py`, `views.py`, `settings.py` ✅
- Plantillas con herencia y `{% csrf_token %}`, `{% load static %}` ✅
- Contexto en templates ✅
- Estáticos (CSS/JS) ✅
- Servidor funciona ✅
- Explicación en comentarios/README ✅
