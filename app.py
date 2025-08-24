from flask import Flask, render_template
from flask_socketio import SocketIO, send, emit
from datetime import datetime

app = Flask(__name__)
socketio = SocketIO(app)

# Lista para guardar mensajes
mensajes = []
usuarios = {}

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    print('Usuario conectado')

@socketio.on('message')
def handle_message(msg):
    # Obtener la hora actual
    hora = datetime.now().strftime('%H:%M')
    
    # Crear mensaje simple 
    mensaje_completo = {
        'nombre': "Usuario",
        'mensaje': msg,
        'hora': hora
    }
    
    # Guardar mensaje en la lista
    mensajes.append(mensaje_completo)
    
    print(f"[{hora}] Usuario: {msg}")
    send(mensaje_completo, broadcast=True)

@socketio.on('cambiar_nombre')
def cambiar_nombre(data):
    # Simplificado - solo envía mensaje de confirmación
    hora = datetime.now().strftime('%H:%M')
    mensaje_sistema = {
        'nombre': "Sistema",
        'mensaje': f"Nombre cambiado a: {data}",
        'hora': hora
    }
    send(mensaje_sistema, broadcast=True)
    print(f"Usuario cambió nombre a: {data}")

@socketio.on('limpiar_chat')
def limpiar_chat():
    global mensajes
    mensajes = []
    emit('chat_limpiado', broadcast=True)
    print("Chat limpiado")

@socketio.on('cambiar_color')
def cambiar_color(color):
    emit('nuevo_color', color, broadcast=True)
    print(f"Color cambiado a: {color}")

if __name__ == '__main__':
    socketio.run(app, debug=True)