from . import mathematics
from Maths.mathematics import summation, subtraction, multiplication

@app.route("/")
def render_index_page():
    return render_template('index.html')

@app.route("/sum")
def sum_path():
    a = float(request.args.get('num1'))
    b = float(request.args.get('num2'))
    result = summation(a, b)
    return str(result)

@app.route("/sub")
def sum_path():
    a = float(request.args.get('num1'))
    b = float(request.args.get('num2'))
    result = subtraction(a, b)
    return str(result)

@app.route("/mul")
def sum_path():
    a = float(request.args.get('num1'))
    b = float(request.args.get('num2'))
    result = multiplication(a, b)
    return str(result)

