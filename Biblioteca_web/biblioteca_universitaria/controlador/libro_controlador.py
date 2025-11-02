from flask import Blueprint, render_template, request, redirect, session, flash
from modelo.libro import buscar_libros, obtener_libro_por_id, obtener_todas_las_categorias, obtener_todos_los_libros
from modelo.reserva import crear_reserva
from datetime import datetime

libro_bp = Blueprint('libro', __name__)

@libro_bp.route('/buscar', methods=['GET', 'POST'])
def buscar():
    if 'usuario_id' not in session:
        return redirect('/login')

    categorias = obtener_todas_las_categorias()
    libros = obtener_todos_los_libros()  # default

    if request.method == 'POST':
        criterio = request.form.get('criterio', '').strip()
        filtro = request.form.get('filtro', 'titulo')

        if criterio:
            libros = buscar_libros(filtro, criterio)

    return render_template(
        'buscar_libros.html',
        libros=libros,
        nombre=session['nombre'],
        categorias=categorias,
        filtro_seleccionado=request.form.get('filtro', ''),
        criterio_ingresado=request.form.get('criterio', '')
    )

@libro_bp.route('/reservar/<int:libro_id>', methods=['POST'])
def reservar(libro_id):
    if 'usuario_id' not in session:
        return redirect('/login')

    fecha_recogida = request.form.get('fecha_recogida')

    try:
        #Validación de fecha
        datetime.strptime(fecha_recogida, "%Y-%m-%d")
        crear_reserva(session['usuario_id'], libro_id, fecha_recogida)
        flash('Reserva realizada correctamente', 'success')
    except:
        flash('Error en la reserva o en el formato de fecha', 'error')

    return redirect('/buscar')