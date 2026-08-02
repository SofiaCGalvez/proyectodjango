import re

from django.shortcuts import redirect, render, get_object_or_404

from .models import Usuario, Video


def validate_id(id_str):
    if re.match(r'^[A-Za-z0-9]+$', id_str):
        return True
    return False


def validate_nombre(nombre):
    if re.match(r'^[A-Za-z\s]+$', nombre):
        return True
    return False


def validate_cantidad(cantidad):
    try:
        num = int(cantidad)
        if num > 0:
            return True
    except Exception:
        pass
    return False


def validate_titulo(titulo):
    if re.match(r'^[A-Za-z0-9\s]+$', titulo):
        return True
    return False


def validate_nombre_video(nombre):
    if re.match(r'^[A-Za-z0-9\s._-]+$', nombre):
        return True
    return False


def validate_extension(ext):
    valid_extensions = ['mp4', 'avi', 'mov', 'mkv', 'flv', 'wmv', 'webm', 'mpg', 'mpeg']
    return ext.lower() in valid_extensions


def validate_file_size(file):
    """Validar que el archivo no supere 3 MB (en bytes: 3 * 1024 * 1024)."""
    max_size_bytes = 3 * 1024 * 1024
    return file.size <= max_size_bytes


def index(request):
    if request.method == 'POST':
        if 'confirmar' in request.POST:
            id_usuario = request.POST.get('id_usuario')
            nombre = request.POST.get('nombre')
            cantidad = request.POST.get('cantidad')
            errors = {}
            if not validate_id(id_usuario):
                errors['id_usuario'] = 'Nomina en formato incorrecto. Debe capturar solo numeros y letras.'
            if not validate_nombre(nombre):
                errors['nombre'] = 'Nombre de usuario en formato incorrecto. Debe capturar solo letras.'
            if not validate_cantidad(cantidad):
                errors['cantidad'] = 'Cantidad de videos en formato incorrecto. Debe capturar solo numeros.'
            if errors:
                return render(request, 'videos_app/form.html', {'errors': errors})
            return render(
                request,
                'videos_app/confirm.html',
                {'id_usuario': id_usuario, 'nombre': nombre, 'cantidad': cantidad},
            )
        if 'respuesta' in request.POST:
            if request.POST.get('respuesta') == 'si':
                id_usuario = request.POST.get('id_usuario')
                nombre = request.POST.get('nombre')
                cantidad = int(request.POST.get('cantidad'))
                return render(
                    request,
                    'videos_app/videos_form.html',
                    {
                        'id_usuario': id_usuario,
                        'nombre': nombre,
                        'cantidad': cantidad,
                        'range': range(1, cantidad + 1),
                        'errors': {i: {} for i in range(1, cantidad + 1)},
                    },
                )
            return redirect('index')
        if 'guardar' in request.POST:
            id_usuario = request.POST.get('id_usuario')
            nombre = request.POST.get('nombre')
            cantidad = int(request.POST.get('cantidad'))
            errors = {i: {} for i in range(1, cantidad + 1)}

            for i in range(1, cantidad + 1):
                titulo = request.POST.get(f'titulo_{i}')
                extension = request.POST.get(f'extension_{i}')
                archivo = request.FILES.get(f'archivo_{i}')

                video_errors = {}

                if not titulo or not validate_titulo(titulo):
                    video_errors['titulo'] = 'Titulo del video en formato incorrecto. Debe capturar solo numeros y letras.'

                if not extension or not validate_extension(extension):
                    video_errors['extension'] = 'Extension del video en formato incorrecto. Debe ser mp4, avi, mov, mkv, flv, wmv, webm, mpg o mpeg.'

                if not archivo:
                    video_errors['archivo'] = 'Debe seleccionar un archivo de video.'
                elif not validate_file_size(archivo):
                    video_errors['archivo'] = 'El archivo no debe pesar mas de 3 MB.'

                errors[i] = video_errors

            if any(errors.values()):
                return render(
                    request,
                    'videos_app/videos_form.html',
                    {
                        'id_usuario': id_usuario,
                        'nombre': nombre,
                        'cantidad': cantidad,
                        'range': range(1, cantidad + 1),
                        'errors': errors,
                    },
                )

            usuario, created = Usuario.objects.get_or_create(id=id_usuario, defaults={'nombre': nombre})
            if not created:
                usuario.nombre = nombre
                usuario.save()

            for i in range(1, cantidad + 1):
                titulo = request.POST.get(f'titulo_{i}')
                extension = request.POST.get(f'extension_{i}')
                archivo = request.FILES.get(f'archivo_{i}')
                tamano_mb = archivo.size / (1024 * 1024)

                Video.objects.create(
                    usuario=usuario,
                    titulo=titulo,
                    nombre=archivo.name,
                    archivo=archivo,
                    extension=extension,
                    tamano=round(tamano_mb, 2),
                )

            return render(request, 'videos_app/success.html')
    return render(request, 'videos_app/form.html')

def lista_videos(request):
    usuario_id = request.GET.get('usuario', '').strip()
    videos = Video.objects.select_related('usuario').all()
    
    if usuario_id:
        videos = videos.filter(usuario__id__icontains=usuario_id)  
        
        
    return render(
        request,
        'videos_app/lista_videos.html',
        {
            'videos': videos,
            'usuario_id': usuario_id,
        },
    )
    
def eliminar_video(request, video_id):
    if request.method != 'POST':
        return redirect('lista_videos')

    video = get_object_or_404(Video, id=video_id)
    if video.archivo:
        video.archivo.delete(save=False)
    video.delete()
    return redirect('lista_videos')