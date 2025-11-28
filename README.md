# Autor: Santiago Caputo

El proyecto expone las siguientes funcionalidades:

### 1. **Inicio (Home)**
- **URL:** `http://127.0.0.1:8000/`
- Muestra un saludo e información básica del sitio.

---

### 2. **Modelo Principal (Autos)**
- Clase: `Principal` (ubicada en `blog/models.py`)
- Cada auto incluye:
  - Modelo  
  - Fabricante  
  - Año  
  - Imagen  
  - Usuario creador  

---

### 3. **Carga de Autos**
- **Crear un nuevo auto:**  
  `http://127.0.0.1:8000/principal/nuevo/`  
- Solo usuarios autenticados pueden crear.

---

### 4. **Listado y Búsqueda**
- **Listado de autos:**  
  `http://127.0.0.1:8000/principal/`
- Permite buscar autos por modelo o fabricante.

---

### 5. **Detalle de un Auto**
- Al hacer clic en un elemento del listado, se muestra su detalle:
  - Modelo  
  - Fabricante  
  - Año  
  - Imagen  
  - Enlaces para editar y borrar (solo si lo creó el usuario actual)

---

### 6. **Edición y Eliminación (Protegidas por permisos)**
- **Editar:** `/principal/<id>/editar/`
- **Borrar:** `/principal/<id>/borrar/`
- Solo el creador del auto puede realizar estas acciones.

---

### 7. **Autenticación**
- Sistema de login, logout y registro.
- Usuarios no autenticados no pueden crear autos.

---

### 8. **Archivos Multimedia**
- Las imágenes se guardan en `media/`
- Asegurate de tener en `settings.py`:
  ```python
  MEDIA_URL = "/media/"
  MEDIA_ROOT = BASE_DIR / "media"