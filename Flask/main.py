from flask import Flask, render_template

# Criação de uma instância do Flask
app = Flask(__name__)

# Definição de uma rota
@app.route('/')
def ola_mundo():
  return render_template('login.html')

@app.route('/tela_principal')
def tela_principal():
 return render_template('tela_principal.html')

@app.route('/cadastro.html')
def cadastro_cliente():
  return render_template('cadastro.html')

@app.route('/equipamentos.html')
def equip_ti():
  return render_template('equipamentos.html')

@app.route('/suporte.html')
def suporte_ti():
  return render_template('suporte.html')

#Inicia o servidor de desenvolvimento
if __name__ == '__main__':
 app.run(debug=True)