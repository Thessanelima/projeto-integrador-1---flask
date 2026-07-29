from flask import Flask, render_template

# Criação de uma instância do Flask
app = Flask(__name__)

# Definição de uma rota
@app.route('/')
def ola_mundo():
  return render_template('login.html')


@app.route('/tela_principal')
def tela_principal():
 nomeTeste = "Thessane"
 return render_template('tela_principal.html', nome=nomeTeste )

app.run()