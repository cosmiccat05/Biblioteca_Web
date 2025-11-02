from config import get_connection
from datetime import date
from modelo.libro import actualizar_disponibilidad

#Crear nueva reserva
def crear_reserva(id_usuario, id_libro, fecha_recogida):
    conn = get_connection()
    cursor = conn.cursor()
    fecha_reserva = date.today()

    # Crea la reserva
    query = """
        INSERT INTO reserva (id_usuario, id_libro, fecha_reserva, fecha_recogida, estado)
        VALUES (%s, %s, %s, %s, 'activa')
    """
    cursor.execute(query, (id_usuario, id_libro, fecha_reserva, fecha_recogida))

    # Marcar libro como no disponible
    cursor.execute("UPDATE libro SET disponible = FALSE WHERE id = %s", (id_libro,))

    conn.commit()
    conn.close()


#Cancelar reserva
def cancelar_reserva(id_reserva):
    reserva = obtener_reserva_por_id(id_reserva)
    if not reserva or reserva['estado'] != 'activa':
        return False

    conn = get_connection()
    cursor = conn.cursor()
    #Cancelar la reserva
    cursor.execute("UPDATE reserva SET estado = 'cancelada' WHERE id = %s", (id_reserva,))
    #Marcar el libro como disponible nuevamente
    cursor.execute("UPDATE libro SET disponible = TRUE WHERE id = %s", (reserva['id_libro'],))
    conn.commit()
    conn.close()
    return True

#Obtener reservas por usuario
def obtener_reservas_por_usuario(id_usuario):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT r.id, l.titulo, r.fecha_reserva, r.fecha_recogida, r.estado
        FROM reserva r
        JOIN libro l ON r.id_libro = l.id
        WHERE r.id_usuario = %s
        ORDER BY r.fecha_reserva DESC
    """
    cursor.execute(query, (id_usuario,))
    reservas = cursor.fetchall()
    conn.close()
    return reservas

#Obtener reservaas por id de reserva
def obtener_reserva_por_id(id_reserva):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM reserva WHERE id = %s", (id_reserva,))
    reserva = cursor.fetchone()
    conn.close()
    return reserva

#Obtener reservas activas
def obtener_reservas_activas():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT r.id, u.nombre AS nombre_usuario, l.titulo AS titulo_libro,
               r.fecha_reserva, r.fecha_recogida, r.estado
        FROM reserva r
        JOIN usuario u ON r.id_usuario = u.id
        JOIN libro l ON r.id_libro = l.id
        WHERE r.estado = 'activa'
    """
    cursor.execute(query)
    reservas = cursor.fetchall()
    conn.close()
    return reservas