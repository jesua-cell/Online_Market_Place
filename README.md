## Proyecto base de una infraestructura de comunicacion 

# Tecnologías utilizadas

- **Django 6.0.6** - Framework web principal
- **Python 3.13** - Lenguaje de programación
- **SQLite3** - Base de datos (desarrollo)
- **HTML 5 & CSS 3** - Estructura y estilos
- **Pillow** - Manejo de imágenes
- **Git** - Control de versiones

# Estructura del proyecto

```
Online_Market_Place/
├── puddle/          # Configuración principal del proyecto
│   ├── settings.py
│   └── urls.py
├── conversation/    # Aplicación de mensajería
├── core/           # Funcionalidades centrales
├── dashboard/      # Panel de usuario
├── items/          # Gestión de artículos
├── media/          # Archivos subidos (imágenes)
├── myvenv/         # Entorno virtual
└── manage.py       # Punto de entrada
```

# Características principales

- Autenticación de usuarios (registro, login, logout)
- Publicación de artículos con imágenes
- Sistema de mensajería entre usuarios
- Panel de control personalizado
- Categorías de productos
