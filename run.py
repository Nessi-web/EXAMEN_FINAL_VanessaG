from flask import Flask, render_template, request

app = Flask(__name__)

#ruta principal
@app.route('/')
def inicio():
    return render_template('menu.html')

#ejercicio 1
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1_ruta():
    #precio fijo del tarro de pintura (9000)
    precio_tarro = 9000

    #variable para el resultado
    resultado_final = None

    #verificacion del metodo de envio
    if request.method == 'POST':
        try:
            #extraccion de datos del formulario
            nombre = request.form['nombre']
            #conversion de texto a numero entero
            edad = int(request.form['edad'])
            cantidad_tarros = int(request.form['cantidad_tarros'])

            #calculo del total sin descuento
            total_sin_descuento = cantidad_tarros * precio_tarro
            descuento_porcentaje = 0.0

            #logica de descuento
            if edad < 18:
                descuento_porcentaje = 0.00 #edad inferior a 18 no tiene descuento
            elif 18 <= edad <= 30:
                descuento_porcentaje = 0.15 #descuento de 15%
            elif edad > 30:
                descuento_porcentaje = 0.25 #descuento de 25%

            #calculo del descuento aplicado
            descuento_aplicado = total_sin_descuento * descuento_porcentaje

            #calculo del total final a pagar
            total_a_pagar = total_sin_descuento - descuento_aplicado

            #creacion de con los resultados
            resultado_final = {
                'nombre': nombre,
                'total_sin_descuento': total_sin_descuento,
                'descuento_aplicado': round(descuento_aplicado, 1),
                'total_a_pagar': round(total_a_pagar, 1)
            }

        except (ValueError, KeyError):
            #manejo de errores si los datos no son validos
            pass

    return render_template('ejercicio1.html', resultado_final=resultado_final)


# ejercicio 2
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2_ruta():
    #variable para el mensaje de respuesta
    mensaje = None
    #variables iniciales para la persistencia del formulario (hacen que los datos se sigan mostrando luego de verificar)
    nombre_ingresado = ''
    contrasena_ingresada = ''

    #usuarios registrados
    usuarios = {
        'juan': 'admin',
        'pepe': 'user'
    }

    #verificacion del metodo de envio
    if request.method == 'POST':
        #extraccion de datos del formulario
        nombre = request.form['nombre']
        contrasena = request.form['contrasena']

        #persistimos los datos ingresados, para que se sigan mostrando los datos
        nombre_ingresado = nombre
        contrasena_ingresada = contrasena

        #logica de validacion
        if nombre in usuarios and usuarios[nombre] == contrasena:
            #juan
            if nombre == 'juan':
                mensaje = "bienvenido administrador juan"
            #pepe
            elif nombre == 'pepe':
                mensaje = "bienvenido usuario pepe"
        else:
            #otros usuarios
            mensaje = "usuario o contraseña incorrectos"

    return render_template(
        'ejercicio2.html',
        mensaje=mensaje,
        nombre_ingresado=nombre_ingresado,
        contrasena_ingresada=contrasena_ingresada
    )

#ejecucion de la aplicacion
if __name__ == '__main__':
    app.run(debug=True)