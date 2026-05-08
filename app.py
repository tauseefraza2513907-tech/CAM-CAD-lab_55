
from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>CAD CAM Engineering Calculator</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #e9ecef;
            text-align: center;
            padding: 40px;
        }
        .container {
            background: white;
            width: 450px;
            margin: auto;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0px 0px 15px rgba(0,0,0,0.2);
        }
        h1 {
            color: #007BFF;
        }
        input {
            width: 85%;
            padding: 10px;
            margin: 10px 0;
            border-radius: 5px;
            border: 1px solid #ccc;
        }
        button {
            width: 90%;
            padding: 12px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
        }
        button:hover {
            background-color: #0056b3;
        }
        .result {
            margin-top: 20px;
            font-size: 20px;
            color: green;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>CAD/CAM Lab Web App</h1>
        <p>Mechanical Engineering Mini Project</p>

        <form method="POST">
            <input type="number" step="any" name="length" placeholder="Enter Length (mm)" required>
            <input type="number" step="any" name="width" placeholder="Enter Width (mm)" required>
            <input type="number" step="any" name="height" placeholder="Enter Height (mm)" required>
            <button type="submit">Calculate Volume</button>
        </form>

        {% if volume %}
            <div class="result">
                Volume = {{ volume }} mm³
            </div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    volume = None

    if request.method == 'POST':
        length = float(request.form['length'])
        width = float(request.form['width'])
        height = float(request.form['height'])

        volume = length * width * height

    return render_template_string(HTML, volume=volume)

if __name__ == '__main__':
    app.run(debug=True)
```

---

# requirements.txt

```txt
Flask==3.0.3
gunicorn==22.0.0
```
