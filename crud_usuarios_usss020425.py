from mysql.connector.errors import Error
import conexion

db = conexion.Conexion()


class crud_usuarios_usss020425:
    def consultar(self, buscar):
        patron = f"%{buscar}%"
        sql = """
            SELECT idUsuario, usuario, clave, nombre, direccion, telefono
            FROM usuarios_usss020425
            WHERE usuario LIKE %s OR nombre LIKE %s OR direccion LIKE %s
            ORDER BY nombre, usuario
        """
        return db.consultar(sql, (patron, patron, patron))

    def autenticar(self, usuario, clave):
        sql = """
            SELECT idUsuario, usuario, nombre
            FROM usuarios_usss020425
            WHERE usuario=%s AND clave=%s
            LIMIT 1
        """
        usuarios = db.consultar(sql, (usuario, clave))
        return usuarios[0] if usuarios else None

    def administrar(self, datos):
        try:
            if datos['accion'] == 'nuevo':
                sql = """
                    INSERT INTO usuarios_usss020425(usuario,clave,nombre,direccion,telefono)
                    VALUES(%s,%s,%s,%s,%s)
                """
                valores = (datos['usuario'], datos['clave'], datos['nombre'],
                           datos['direccion'], datos['telefono'])
            elif datos['accion'] == 'modificar':
                sql = """
                    UPDATE usuarios_usss020425 SET usuario=%s,clave=%s,nombre=%s,direccion=%s,telefono=%s
                    WHERE idUsuario=%s
                """
                valores = (datos['usuario'], datos['clave'], datos['nombre'],
                           datos['direccion'], datos['telefono'], datos['idUsuario'])
            else:
                sql = """
                    DELETE FROM usuarios_usss020425 WHERE idUsuario=%s
                """
                valores = (datos['idUsuario'],)
            return db.ejecutar(sql, valores)
        except Error as e:
            return f"Error al guardar el usuario: {e}"
