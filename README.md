# Sistema de impuestos a las actividades económicas

Proyecto en Python (servidor HTTP con la librería estándar) + MySQL/MariaDB + HTML/JS.

## Base de datos

1. Ejecute el script `db.sql` en MySQL o MariaDB (puede importarlo desde phpMyAdmin):

   ```bash
   mysql -u root -p < db.sql
   ```

   El script crea la base de datos `db_academica` y las tablas:
   - `usuarios_usss020425` (idUsuario, usuario, clave, nombre, direccion, telefono)
   - `clientes`
   - `productos`

2. Usuario inicial del sistema: `admin` / `admin123`.

Si su MySQL usa otra contraseña, cámbiela en `conexion.py`.

## Dependencias de Python

```bash
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución

```bash
python server.py
```

Abra `http://localhost:3000`. El login es la primera pantalla que se muestra;
sin una sesión válida no se puede acceder al sistema ni a sus formularios.

## Módulos

- **Usuarios**: registro, búsqueda, edición y eliminación
  (`modulos/usuarios.html`, `modulos/busqueda_usuarios.html`,
  `crud_usuarios_usss020425.py`).
- **Clientes** y **Productos**: módulos existentes del sistema.
