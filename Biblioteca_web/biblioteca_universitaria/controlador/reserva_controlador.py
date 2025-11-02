from flask import Blueprint, render_template, session, redirect, flash, request
from modelo.reserva import obtener_reservas_por_usuario, cancelar_reserva

reserva_bp = Blueprint('reserva', __name__)

@reserva_bp.route('/mis_reservas')
def ver_historial():
    if 'usuario_id' not in session:
        return redirect('/login')

    reservas = obtener_reservas_por_usuario(session['usuario_id'])
    return render_template('mis_reservas.html', reservas=reservas)

@reserva_bp.route('/cancelar_reserva/<int:id_reserva>', methods=['POST'])
def cancelar(id_reserva):
    if 'usuario_id' not in session:
        return redirect('/login')

    exito = cancelar_reserva(id_reserva)
    if exito:
        flash('Reserva cancelada exitosamente.', 'success')
    else:
        flash('No se pudo cancelar la reserva.', 'error')

    return redirect('/mis_reservas')