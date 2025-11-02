from config import get_connection
import datetime

def disponibilidad_libros():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT 
            SUM(CASE WHEN disponible = TRUE THEN 1 ELSE 0 END) AS disponibles,
            SUM(CASE WHEN disponible = FALSE THEN 1 ELSE 0 END) AS no_disponibles
        FROM libro
    """)
    data = cursor.fetchone()
    conn.close()
    return data

def libros_mas_reservados(limit=5):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT l.titulo, COUNT(r.id) AS total_reservas
        FROM reserva r
        JOIN libro l ON r.id_libro = l.id
        GROUP BY r.id_libro
        ORDER BY total_reservas DESC
        LIMIT %s
    """, (limit,))
    data = cursor.fetchall()
    conn.close()
    return data

def reservas_del_mes_actual():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    hoy = datetime.date.today()
    primer_dia = hoy.replace(day=1)
    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM reserva
        WHERE fecha_reserva >= %s
    """, (primer_dia,))
    data = cursor.fetchone()
    conn.close()
    return data

def libros_por_categoria():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT categoria, COUNT(*) AS cantidad
        FROM libro
        GROUP BY categoria
        ORDER BY cantidad DESC
    """)
    data = cursor.fetchall()
    conn.close()
    return data