from config import get_connection

#Buscar libros
def buscar_libros(filtro, criterio):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Validar filtro válido
    if filtro not in ['titulo', 'autor', 'categoria']:
        filtro = 'titulo'

    query = f"SELECT * FROM libro WHERE {filtro} LIKE %s AND eliminado = FALSE"
    cursor.execute(query, (f"%{criterio}%",))
    libros = cursor.fetchall()
    conn.close()
    return libros

#Obtener todos los libros
def obtener_todos_los_libros():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM libro WHERE eliminado = FALSE")
    libros = cursor.fetchall()
    conn.close()
    return libros

#Obtener libro por id
def obtener_libro_por_id(libro_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM libro WHERE id = %s", (libro_id,))
    libro = cursor.fetchone()
    conn.close()
    return libro

#Obtener todas las categorias
def obtener_todas_las_categorias():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT categoria FROM libro WHERE categoria IS NOT NULL")
    categorias = [fila[0] for fila in cursor.fetchall()]
    conn.close()
    return categorias

#Obtener libros disponibles
def obtener_libros_disponibles():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM libro WHERE disponible = TRUE AND eliminado = FALSE")
    libros = cursor.fetchall()
    conn.close()
    return libros

#Actualizar disponibilidad
def actualizar_disponibilidad(libro_id, disponible):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE libro SET disponible = %s WHERE id = %s", (disponible, libro_id))
    conn.commit()
    conn.close()


#======== Para administradores ========
def insertar_libro(titulo, autor, categoria):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO libro (titulo, autor, categoria, disponible) VALUES (%s, %s, %s, TRUE)",
                   (titulo, autor, categoria))
    conn.commit()
    conn.close()

def eliminar_libro(id_libro):
    conn = get_connection()
    cursor = conn.cursor()

    #Verifica si tiene reservas activas
    cursor.execute("""
        SELECT COUNT(*) FROM reserva
        WHERE id_libro = %s AND estado = 'activa'
    """, (id_libro,))
    tiene_reservas_activas = cursor.fetchone()[0] > 0

    if tiene_reservas_activas:
        conn.close()
        return False  # No se puede eliminar si hay reservas activas

    #Borrado lógico: marcamos como eliminado
    cursor.execute("UPDATE libro SET eliminado = TRUE WHERE id = %s", (id_libro,))
    conn.commit()
    conn.close()
    return True

def obtener_libros_eliminados():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM libro WHERE eliminado = TRUE")
    libros = cursor.fetchall()
    conn.close()
    return libros

def actualizar_libro(id, titulo, autor, categoria, disponible):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE libro SET titulo = %s, autor = %s, categoria = %s, disponible = %s WHERE id = %s",
        (titulo, autor, categoria, disponible, id)
    )
    conn.commit()
    conn.close()