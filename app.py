from flask import Flask, render_template_string, request
import random
import os
app = Flask(__name__)

# 6 групп
GROUP_NAMES = [
    "Жетістік 🎯",
    "Энергия ⚡",
    "Бақыт 😊",
    "Денсаулық 💪",
    "Байлық 💰",
    "Шабыт ✨"
]

MAX_IN_GROUP = 10
groups = {name: [] for name in GROUP_NAMES}


HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Новогодние желания</title>
    
    <style>
        body { 
            font-family: Arial, sans-serif; 
            background: #f4f6f8; 
            padding: 10px; 
            text-align: center; 
        }

        h2 { color: #2c3e50; }
        h3 { color: #34495e; }

        .groups-container {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            margin-top: 10px;
        }

        .group {
            background: #fff;
            padding: 15px;
            margin: 10px;
            border-radius: 12px;
            text-align: left;
            min-width: 150px;
            max-width: 90%;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            flex: 1 1 200px;
        }

        .group b {
            display: block;
            font-size: 18px;
            margin-bottom: 8px;
        }

        ul {
            list-style: disc;
            padding-left: 20px;
            margin: 0;
        }

        input, button {
            width: 90%;
            max-width: 300px;
            padding: 12px;
            font-size: 16px;
            margin: 5px 0;
            border-radius: 8px;
            border: 1px solid #ccc;
        }

        button {
            background-color: #2ecc71;
            color: white;
            border: none;
            cursor: pointer;
            transition: 0.3s;
        }

        button:hover {
            background-color: #27ae60;
        }

        .reset-button {
            background-color: #e74c3c;
        }

        .reset-button:hover {
            background-color: #c0392b;
        }
    </style>
</head>
<body>

<h2>🎄 Сізді жаңа жылда не күтіп тұр?</h2>

<!-- Форма для ввода имени -->
<form method="post">
    <input type="text" name="name" placeholder="Аты-жөніңізді еңгізіңіз">
    <br>
    <button type="submit" name="action" value="add">✨ Басу</button>
</form>

{% if result %}
    <h3>{{ result }}</h3>
{% endif %}

<hr>
<h3>📋 Топтар тізімі</h3>

<div class="groups-container">
{% for group, people in groups.items() %}
<div class="group">
    <b>{{ group }} ({{ people|length }}/{{ max }})</b>
    <ul>
        {% for p in people %}
            <li>{{ p }}</li>
        {% endfor %}
    </ul>
</div>
{% endfor %}
</div>

<!-- Кнопка очистки после всего контента -->
<br><br>
<form method="post">
    <button type="submit" name="action" value="reset" class="reset-button">♻️ Барлық топтарды тазарту!</button>
</form>

</body>
</html>
<script>
function updateGroups() {
    fetch(window.location.href)
        .then(response => response.text())
        .then(html => {
            // Парсим только контейнер с группами
            let parser = new DOMParser();
            let doc = parser.parseFromString(html, 'text/html');
            let newGroups = doc.querySelector('.groups-container');
            document.querySelector('.groups-container').innerHTML = newGroups.innerHTML;
        });
}

// Обновляем каждые 5 секунд
setInterval(updateGroups, 5000);
</script>

"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        action = request.form.get("action")
        if action == "reset":
            for g in GROUP_NAMES:
                groups[g] = []
            result = "✅ Барлық топтар тазартылды!"
        elif action == "add":
            name = request.form.get("name", "").strip()
            if name:
                available = [g for g in GROUP_NAMES if len(groups[g]) < MAX_IN_GROUP]
                if available:
                    chosen = random.choice(available)
                    groups[chosen].append(name)
                    result = f"Вау, {chosen} "
                else:
                    result = "❌ Барлық топтар толық"
    return render_template_string(HTML, result=result, groups=groups, max=MAX_IN_GROUP)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)

