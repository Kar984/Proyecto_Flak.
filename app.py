from flask import Flask
app = Flask(__name__)

@app.route('/')
def inicio():
    return 'Hola, mundo Flask!'

@app.route('/usuario/<nombre>')
def usuario(Karina):
    return f'Bienvenido, {Karina}!'

if __name__ == '__Karina__':
    app.run(debug=True)
