from flask import Flask
from catcho import catcho
app = Flask(__name__)

@catcho.auto_catcho
def appp(a='55',b=2,c=1,d=12):
    testing_catcho # error

# @app.route('/<a>/<b>/<c>/<d>/<e>', defaults={'a': 1, 'b': 45, 'c': 4, 'd': 'srm', 'e': 34})
@app.route('/<a>/<b>/<c>/<d>/<e>')
@catcho.auto_catcho
def home(a,b,c,d,e=23):
    appp(12,45,d=23)
    1/0 # error
    return 'Test Flask'