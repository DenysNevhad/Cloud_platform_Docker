from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# HTML інтерфейс
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>API Demo - Docker</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 800px; margin: 0 auto; }
        .header { text-align: center; color: white; margin-bottom: 30px; }
        .header h1 { font-size: 2.5em; margin-bottom: 10px; }
        .badge {
            background: #2496ed;
            color: white;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 14px;
            display: inline-block;
        }
        .card {
            background: white;
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .card h2 { color: #667eea; margin-bottom: 20px; }
        .input-group { margin-bottom: 15px; }
        .input-group label { display: block; margin-bottom: 5px; font-weight: 600; }
        .input-group input, .input-group textarea {
            width: 100%;
            padding: 12px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 16px;
        }
        button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
        }
        button:hover { transform: translateY(-2px); }
        .response { margin-top: 20px; padding: 15px; background: #f5f5f5; border-radius: 8px; display: none; }
        .response.show { display: block; }
        .response pre { background: #2d2d2d; color: #f8f8f2; padding: 15px; border-radius: 5px; font-size: 14px; }
        .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🐳 API Demo</h1>
            <span class="badge">Docker Container</span>
        </div>
        
        <div class="card">
            <h2>📨 Echo</h2>
            <div class="input-group">
                <label>Ім'я:</label>
                <input type="text" id="echoName">
            </div>
            <div class="input-group">
                <label>Повідомлення:</label>
                <textarea id="echoMessage" rows="3"></textarea>
            </div>
            <button onclick="sendEcho()">Надіслати</button>
            <div id="echoResponse" class="response"></div>
        </div>
        
        <div class="card">
            <h2>🧮 Калькулятор</h2>
            <div class="grid">
                <div class="input-group">
                    <label>A:</label>
                    <input type="number" id="numA" value="10">
                </div>
                <div class="input-group">
                    <label>B:</label>
                    <input type="number" id="numB" value="5">
                </div>
            </div>
            <button onclick="calculate()">Обчислити</button>
            <div id="calcResponse" class="response"></div>
        </div>
    </div>
    
    <script>
        async function sendEcho() {
            const name = document.getElementById('echoName').value;
            const message = document.getElementById('echoMessage').value;
            const div = document.getElementById('echoResponse');
            try {
                const res = await fetch('/api/echo', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ name, message })
                });
                const data = await res.json();
                div.innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
                div.classList.add('show');
            } catch (e) {
                div.innerHTML = '<pre>Error: ' + e.message + '</pre>';
                div.classList.add('show');
            }
        }
        
        async function calculate() {
            const a = parseFloat(document.getElementById('numA').value);
            const b = parseFloat(document.getElementById('numB').value);
            const div = document.getElementById('calcResponse');
            try {
                const res = await fetch('/api/calculate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ a, b })
                });
                const data = await res.json();
                div.innerHTML = '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
                div.classList.add('show');
            } catch (e) {
                div.innerHTML = '<pre>Error: ' + e.message + '</pre>';
                div.classList.add('show');
            }
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return HTML_TEMPLATE

@app.route('/api')
def hello():
    return jsonify({
        'message': 'API працює в Docker!',
        'platform': 'docker',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/test')
def test():
    return jsonify({
        'status': 'success',
        'platform': 'docker',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/echo', methods=['POST'])
def echo():
    data = request.get_json()
    return jsonify({
        'status': 'success',
        'received_data': data,
        'platform': 'docker',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    if not data or 'a' not in data or 'b' not in data:
        return jsonify({'error': 'Потрібні a і b'}), 400
    
    try:
        a = float(data['a'])
        b = float(data['b'])
        return jsonify({
            'status': 'success',
            'results': {
                'sum': a + b,
                'difference': a - b,
                'product': a * b,
                'division': a / b if b != 0 else 'infinity'
            },
            'timestamp': datetime.now().isoformat()
        })
    except:
        return jsonify({'error': 'Помилка'}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)