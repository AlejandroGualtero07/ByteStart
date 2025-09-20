from flask import Flask, render_template, request, flash, redirect, url_for
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'bytestart_secret_key_2024')

# Ruta principal
@app.route('/')
def index():
    return render_template('index.html')

# Ruta Quiénes Somos
@app.route('/quienes-somos')
def about():
    return render_template('about.html')

# Ruta Servicios
@app.route('/servicios')
def services():
    return render_template('services.html')

# Ruta Proyectos
@app.route('/proyectos')
def projects():
    return render_template('projects.html')

# Ruta Testimonios
@app.route('/testimonios')
def testimonials():
    return render_template('testimonials.html')

# Ruta Contacto (mejorada con manejo de formulario)
@app.route('/contacto', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Aquí procesarías el formulario
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        # Aquí podrías:
        # 1. Guardar en base de datos
        # 2. Enviar email
        # 3. Integrar con algún servicio
        
        print(f"Mensaje recibido de: {name} ({email})")
        print(f"Asunto: {subject}")
        print(f"Mensaje: {message}")
        
        # Flash message de éxito
        flash('¡Mensaje enviado correctamente! Te contactaremos pronto.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

# Manejo de errores 404
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

# Health check para verificar que la app está funcionando
@app.route('/health')
def health_check():
    return 'OK', 200

if __name__ == '__main__':
    # Obtener puerto de variables de entorno o usar 5000 por defecto
    port = int(os.environ.get('PORT', 5000))
    
    print("═" * 50)
    print("🚀 ByteStart iniciado correctamente!")
    print(f"🌐 Servidor corriendo en: http://localhost:{port}")
    print("📍 Rutas disponibles:")
    print(f"   • / - Página principal")
    print(f"   • /quienes-somos - Quiénes somos")
    print(f"   • /servicios - Servicios")
    print(f"   • /proyectos - Proyectos")
    print(f"   • /testimonios - Testimonios")
    print(f"   • /contacto - Contacto")
    print(f"   • /health - Health check")
    print("═" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=port)