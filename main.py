from flask import Flask, render_template, request

app = Flask(__name__)

def calcular_promedio(valores):
    return valores / len(valores)

@app.route('/')
def index():  # put application's code here
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None
    if request.method == 'POST':
        notas = [
            float(request.form['nota1']),
            float(request.form['nota2']),
            float(request.form['nota3']),
        ]

        asistencia = float(request.form['asistencia'])
        promedio = sum(notas) / len(notas)
        if promedio >= 4.0 and asistencia >= 75:
            estado = 'Aprobado'
        else:
            estado = 'Reprobado'
    return render_template('ejercicio1.html', promedio=promedio, estado=estado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultado = None
    largo = None
    if request.method == 'POST':
        nombres = [
            request.form['nombre1'],
            request.form['nombre2'],
            request.form['nombre3']
        ]
        resultado = max(nombres, key=len)
        largo = len(resultado)
    return render_template('ejercicio2.html', resultado=resultado, largo=largo)

if __name__ == '__main__':
    app.run()
