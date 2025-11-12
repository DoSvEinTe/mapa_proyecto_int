from django.shortcuts import render, redirect
from .models import Ubicacion  # <-- Importa tu modelo

def mostrar_mapa(request):
    
    # --- Lógica para GUARDAR (POST) ---
    if request.method == 'POST':
        # 1. Obtener los datos del formulario (del <form> en el HTML)
        # Los nombres ('nombre', 'latitud', 'longitud') deben coincidir
        # con el atributo 'name' de los <input>
        nombre_lugar = request.POST.get('nombre')
        latitud_lugar = request.POST.get('latitud')
        longitud_lugar = request.POST.get('longitud')

        # 2. Validar que los datos no estén vacíos
        if nombre_lugar and latitud_lugar and longitud_lugar:
            
            # 3. Crear el objeto Ubicacion y guardarlo
            try:
                nueva_ubicacion = Ubicacion(
                    nombre=nombre_lugar,
                    latitud=latitud_lugar,
                    longitud=longitud_lugar
                )
                nueva_ubicacion.save() # Aquí se guarda en la BD MySQL
                
                # 4. Redirigir a la misma página (para limpiar el formulario)
                # Esto evita que se re-envíe el formulario si el usuario recarga
                return redirect('mostrar_mapa')
            
            except Exception as e:
                # Manejar el error (ej. si la latitud no es un número)
                print(f"Error al guardar: {e}") 
                # (En un proyecto real, aquí mostrarías un mensaje de error al usuario)

    # --- Lógica para MOSTRAR (GET) ---
    # Si no es POST, es GET (la primera vez que se carga la página).
    # Opcional: Cargar ubicaciones existentes para mostrarlas en el mapa
    ubicaciones_guardadas = Ubicacion.objects.all()

    # 5. Pasamos las ubicaciones guardadas a la plantilla
    # (Para mostrarlas en el mapa, necesitarías más JS en la plantilla)
    contexto = {
        'ubicaciones': ubicaciones_guardadas
    }
    
    return render(request, 'mapapp/mapa.html', contexto)