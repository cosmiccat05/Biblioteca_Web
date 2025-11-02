#Login y Logout
from flask import Blueprint, render_template, request, redirect, session, flash
from modelo.usuario import obtener_usuario_por_correo

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        correo = request.form['correo']
        contrasena = request.form['contrasena']
        usuario = obtener_usuario_por_correo(correo)

        if usuario and usuario['contraseña'] == contrasena:
            session['usuario_id'] = usuario['id']
            session['nombre'] = usuario['nombre']
            session['tipo'] = usuario['tipo']

            if usuario['tipo'] == 'administrador':
                return redirect('/admin/inventario') #Si es admin lo redirige a la vista de inventario
            else:
                return redirect('/buscar')

        flash('Correo o contraseña incorrectos', 'error') #Mensaje flash de error de autenticacion
        return redirect('/login')
    
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect('/login')