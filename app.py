from flask import Flask, render_template_string, request
import random
from telegram import Update, WebAppInfo, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "7966217901:AAFx-OxxjHL1OoreTQF44zquJmpdvqFQfHk"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎄 Войти в новогоднее приложение", web_app=WebAppInfo(url="https://твой_сервер/"))]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Нажмите кнопку, чтобы попасть в приложение:", reply_markup=reply_markup)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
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

MAX_IN_GROUP = 10  # 75 человек / 6 групп
groups = {name: [] for name in GROUP_NAMES}

# HTML с автообновлением каждые 5 секунд
HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Жаңа жылдық тілек</title>
    <meta http-equiv="refresh" content="5">
    <style>
        body {
            font-family: Arial;
            background: #f4f6f8;
            padding: 20px;
            text-align: center;
        }
        h2 { color: #2c3e50; }
        .group {
            background: white;
            padding: 10px;
            margin: 10px 0;
            border-radius: 8px;
            display: inline-block;
            text-align: left;
            min-width: 200px;
        }
        button {
            padding: 10px 15px;
            font-size: 16px;
            cursor: pointer;
        }
        input {
            padding: 8px;
            font-size: 16px;
        }
    </style>
</head>
<body>

<h2>🎄 Сізді жаңа жылда..... күтіп тұр</h2>

<form method="post">
    <input type="text" name="name" placeholder="Есіміңізді еңгізіңіз" required>
    <br><br>
    <button type="submit">✨ Басу</button>
</form>

{% if result %}
    <h3>Сіз: {{ result }}тобына түстіңіз</h3>
{% endif %}

<hr>

<h3>📋 Список групп (обновляется автоматически)</h3>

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

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        name = request.form["name"].strip()
        if name:
            # Список доступных групп (не заполненных)
            available = [g for g in GROUP_NAMES if len(groups[g]) < MAX_IN_GROUP]
            if available:
                chosen = random.choice(available)
                groups[chosen].append(name)
                result = chosen
            else:
                result = "❌ Барлық топтар толық"

    return render_template_string(HTML, result=result, groups=groups, max=MAX_IN_GROUP)

if __name__ == "__main__":
    app.run(debug=True)
