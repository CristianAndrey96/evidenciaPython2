from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
from db import mysql

app = Flask(__name__)
CORS(app)

# Configuración de MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'          # Cambia si usas otro usuario
app.config['MYSQL_PASSWORD'] = 'Crisbmx961503'          # Tu contraseña
app.config['MYSQL_DB'] = 'tienda'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

mysql.init_app(app)

# ==================== CELULARES ====================
@app.route('/api/celulares', methods=['GET'])
def obtener_celulares():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM celulares")
    data = cur.fetchall()
    return jsonify(data)

@app.route('/api/celulares/<int:id>', methods=['GET'])
def obtener_celular(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM celulares WHERE id = %s", (id,))
    data = cur.fetchone()
    return jsonify(data)

@app.route('/api/celulares', methods=['POST'])
def agregar_celular():
    datos = request.get_json()
    marca = datos['marca']
    modelo = datos['modelo']
    precio = datos['precio']
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO celulares (marca, modelo, precio) VALUES (%s, %s, %s)", (marca, modelo, precio))
    mysql.connection.commit()
    return jsonify({'mensaje': 'Celular agregado correctamente'})

@app.route('/api/celulares/<int:id>', methods=['PUT'])
def actualizar_celular(id):
    datos = request.get_json()
    marca = datos['marca']
    modelo = datos['modelo']
    precio = datos['precio']
    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE celulares SET marca=%s, modelo=%s, precio=%s WHERE id=%s
    """, (marca, modelo, precio, id))
    mysql.connection.commit()
    return jsonify({'mensaje': 'Celular actualizado correctamente'})

@app.route('/api/celulares/<int:id>', methods=['DELETE'])
def eliminar_celular(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM celulares WHERE id = %s", (id,))
    mysql.connection.commit()
    return jsonify({'mensaje': 'Celular eliminado'})

# ==================== CLIENTES ====================
@app.route('/api/clientes', methods=['GET'])
def obtener_clientes():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM clientes")
    data = cur.fetchall()
    return jsonify(data)

@app.route('/api/clientes/<int:id>', methods=['GET'])
def obtener_cliente(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM clientes WHERE id = %s", (id,))
    data = cur.fetchone()
    return jsonify(data)

@app.route('/api/clientes', methods=['POST'])
def agregar_cliente():
    datos = request.get_json()
    nombre = datos['nombre']
    correo = datos['correo']
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO clientes (nombre, correo) VALUES (%s, %s)", (nombre, correo))
    mysql.connection.commit()
    return jsonify({'mensaje': 'Cliente agregado correctamente'})

@app.route('/api/clientes/<int:id>', methods=['PUT'])
def actualizar_cliente(id):
    datos = request.get_json()
    nombre = datos['nombre']
    correo = datos['correo']
    cur = mysql.connection.cursor()
    cur.execute("UPDATE clientes SET nombre=%s, correo=%s WHERE id=%s", (nombre, correo, id))
    mysql.connection.commit()
    return jsonify({'mensaje': 'Cliente actualizado correctamente'})

@app.route('/api/clientes/<int:id>', methods=['DELETE'])
def eliminar_cliente(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM clientes WHERE id = %s", (id,))
    mysql.connection.commit()
    return jsonify({'mensaje': 'Cliente eliminado'})

# ==================== PROVEEDORES ====================
@app.route('/api/proveedores', methods=['GET'])
def obtener_proveedores():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM proveedores")
    data = cur.fetchall()
    return jsonify(data)

@app.route('/api/proveedores/<int:id>', methods=['GET'])
def obtener_proveedor(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM proveedores WHERE id = %s", (id,))
    data = cur.fetchone()
    return jsonify(data)

@app.route('/api/proveedores', methods=['POST'])
def agregar_proveedor():
    datos = request.get_json()
    nombre = datos['nombre']
    telefono = datos['telefono']
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO proveedores (nombre, telefono) VALUES (%s, %s)", (nombre, telefono))
    mysql.connection.commit()
    return jsonify({'mensaje': 'Proveedor agregado correctamente'})

@app.route('/api/proveedores/<int:id>', methods=['PUT'])
def actualizar_proveedor(id):
    datos = request.get_json()
    nombre = datos['nombre']
    telefono = datos['telefono']
    cur = mysql.connection.cursor()
    cur.execute("UPDATE proveedores SET nombre=%s, telefono=%s WHERE id=%s", (nombre, telefono, id))
    mysql.connection.commit()
    return jsonify({'mensaje': 'Proveedor actualizado correctamente'})

@app.route('/api/proveedores/<int:id>', methods=['DELETE'])
def eliminar_proveedor(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM proveedores WHERE id = %s", (id,))
    mysql.connection.commit()
    return jsonify({'mensaje': 'Proveedor eliminado'})

# ==================== FRONTEND ====================
@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
