from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    # Variables para mantener los valores ingresados
    nota1 = nota2 = nota3 = asistencia = ""

    if request.method == 'POST':
        # Se obtienen los datos del formulario
        nota1 = request.form['nota1']
        nota2 = request.form['nota2']
        nota3 = request.form['nota3']
        asistencia = request.form['asistencia']


        n1 = float(nota1.strip())
        n2 = float(nota2.strip())
        n3 = float(nota3.strip())
        asist = float(asistencia.strip())

        # Se calcula promedio
        promedio = (n1 + n2 + n3) / 3

        # Se determina si es que se  aprueba o no
        if promedio >= 40 and asist >= 75:
            estado = 'Aprobado'
        else:
            estado = 'Reprobado'

        # Se guarda resultado
        resultado = f'Promedio: {promedio:.2f} - Estado: {estado}'

    return render_template('ejercicio1.html', resultado=resultado,
                           nota1=nota1, nota2=nota2, nota3=nota3, asistencia=asistencia)



@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultado = None

    nombre1 = nombre2 = nombre3 = ""

    if request.method == 'POST':
        # Se obtienen los nombres ingresados
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']

        # Se crea la lista de nombres
        nombres = [nombre1, nombre2, nombre3]

        # Se busca el nombre más largo
        nombre_mas_largo = max(nombres, key=len)
        longitud = len(nombre_mas_largo)

        # Se guarda el resultado obtenido
        resultado = f'Nombre más largo: {nombre_mas_largo} ({longitud} caracteres)'

    return render_template('ejercicio2.html', resultado=resultado,
                           nombre1=nombre1, nombre2=nombre2, nombre3=nombre3)


if __name__ == '__main__':
    app.run(debug=True)
