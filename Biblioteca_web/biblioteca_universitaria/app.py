from flask import Flask, redirect
from controlador.auth_controlador import auth_bp
from controlador.libro_controlador import libro_bp
from controlador.admin_controlador import admin_bp
from controlador.reserva_controlador import reserva_bp

app = Flask(__name__)
app.secret_key = 'biblioteca-secret'

# Registro rutas (controladores)
app.register_blueprint(auth_bp)
app.register_blueprint(libro_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(reserva_bp)

#inicia en el login
@app.route('/')
def inicio():
    return redirect('/login')

# Carpeta de vistas
app.template_folder = 'vista'
app.static_folder = 'css'

if __name__ == '__main__':
    app.run(debug=True)

    