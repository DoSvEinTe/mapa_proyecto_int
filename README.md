# 🗺️ Proyecto de Mapa con Django y MySQL

Este es un proyecto web construido con Django que permite a los usuarios:
* Visualizar un mapa interactivo (usando Leaflet.js).
* Buscar direcciones usando un geocodificador (Nominatim).
* Hacer clic en el mapa para seleccionar una ubicación.
* Guardar el nombre y las coordenadas (latitud, longitud) de la ubicación en una base de datos MySQL.

---

## 🛠️ Tecnologías Utilizadas

* **Backend:** Django
* **Base de Datos:** MySQL (conectado con `mysqlclient`)
* **Frontend:** Plantillas de Django (HTML)
* **Mapas:** Leaflet.js y OpenStreetMap
* **Geocodificación:** leaflet-control-geocoder (Nominatim)
* **Gestión de Secretos:** python-decouple

---

## 🚀 Cómo ejecutarlo localmente

Sigue estos pasos para poner en marcha el proyecto en tu máquina.

### 1. Prerrequisitos

* Python 3.x
* Git
* Un servidor MySQL en ejecución

### 2. Instalación

1.  **Clona el repositorio:**
    ```bash
    git clone [https://github.com/TU_USUARIO/TU_REPOSITORIO.git](https://github.com/TU_USUARIO/TU_REPOSITORIO.git)
    cd TU_REPOSITORIO
    ```

2.  **Crea y activa un entorno virtual:**
    ```bash
    # En Mac/Linux
    python3 -m venv venv
    source venv/bin/activate

    # En Windows
    python -m venv venv
    venv\Scripts\activate
    ```

3.  **Instala las dependencias:**
    (Este comando usa el archivo `requirements.txt` que creaste)
    ```bash
    pip install -r requirements.txt
    ```

4.  **Crea el archivo `.env`:**
    Crea un archivo llamado `.env` en la raíz del proyecto (junto a `manage.py`) y añade tus credenciales. Usa la misma estructura que definiste en `settings.py`:
    ```ini
    SECRET_KEY='tu-clave-secreta-de-django'
    DB_NAME='mi_mapa_db'
    DB_USER='root'
    DB_PASSWORD='tu_password'
    DB_HOST='127.0.0.1'
    ```

5.  **Crea la base de datos:**
    Asegúrate de haber creado la base de datos `mi_mapa_db` en tu servidor MySQL.

6.  **Aplica las migraciones:**
    Esto creará las tablas (como `mapapp_ubicacion`) en tu base de datos.
    ```bash
    python manage.py migrate
    ```

### 3. Ejecuta el servidor

1.  **Inicia el servidor de desarrollo de Django:**
    ```bash
    python manage.py runserver
    ```

2.  **¡Visita la aplicación!**
    Abre tu navegador y ve a `http://127.0.0.1:8000/mapa/`