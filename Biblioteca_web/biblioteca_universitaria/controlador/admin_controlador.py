from flask import Blueprint, render_template, request, redirect, session, flash
from modelo.libro import obtener_todos_los_libros, insertar_libro, eliminar_libro, obtener_libro_por_id, actualizar_libro
from modelo import reportes
from modelo.libro import obtener_libros_eliminados

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def solo_admin():
    return 'usuario_id' not in session or session.get('tipo') != 'administrador'

@admin_bp.route('/inventario')
def inventario():
    if solo_admin():
        return redirect('/login')

    libros = obtener_todos_los_libros()
    return render_template('admin_inventario.html', libros=libros)

@admin_bp.route('/agregar', methods=['GET', 'POST'])
def agregar():
    if solo_admin():
        return redirect('/login')

    if request.method == 'POST':
        titulo = request.form['titulo']
        autor = request.form['autor']
        categoria = request.form['categoria']
        insertar_libro(titulo, autor, categoria)
        flash('Libro agregado correctamente', 'success')
        return redirect('/admin/inventario')

    return render_template('admin_agregar.html')

@admin_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    if solo_admin():
        return redirect('/login')

    libro = obtener_libro_por_id(id)

    if request.method == 'POST':
        titulo = request.form['titulo']
        autor = request.form['autor']
        categoria = request.form['categoria']
        disponible = bool(request.form.get('disponible'))
        actualizar_libro(id, titulo, autor, categoria, disponible)
        flash('Libro actualizado correctamente', 'success')
        return redirect('/admin/inventario')

    return render_template('admin_editar.html', libro=libro)

@admin_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    if solo_admin():
        return redirect('/login')

    exito = eliminar_libro(id)
    if exito:
        flash('Libro eliminado correctamente.', 'success')
    else:
        flash('No se puede eliminar un libro con reservas activas.', 'error')

    return redirect('/admin/inventario')

@admin_bp.route('/reportes')
def ver_reportes():
    if solo_admin():
        return redirect('/login')
    
    disponibilidad = reportes.disponibilidad_libros()
    top_libros = reportes.libros_mas_reservados()
    reservas_mes = reportes.reservas_del_mes_actual()
    por_categoria = reportes.libros_por_categoria()
    libros_eliminados = obtener_libros_eliminados()

    return render_template('admin_reportes.html',
                       disponibilidad=disponibilidad,
                       top_libros=top_libros,
                       reservas_mes=reservas_mes,
                       por_categoria=por_categoria,
                       libros_eliminados=libros_eliminados)