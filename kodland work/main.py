from flask import Flask
import random

app = Flask(__name__)

@app.route("/")
def text():
    return 'Привет, я расскажу о том как создал этот сайт! <br> Я использовал Flask что бы написать этот текст и сделать сайт(локальный). <br> переди по тому же домену сайта но добавь в конце .../leasson'
@app.route("/leasson")
def text2():
    return 'На этом уроке я изучил как создавать сайты и делать проекты на <br> Python--->Flask--->http'

app.run(debug=True)