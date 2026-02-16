
from flask import Flask, request, render_template, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'replace-this-key'

def check_url(url):
    suspicious_words = ["login", "secure", "account", "update", "verify"]

    if "https" not in url:
        return "⚠️ مشبوه (لا يستخدم HTTPS)"

    for word in suspicious_words:
        if word in url.lower():
            return "❌ تصيّد محتمل"

    return "✅ آمن"

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        url = request.form.get('url', '').strip()
        session['result'] = check_url(url) if url else None
        return redirect(url_for('index'))

    result = session.pop('result', None)
    return render_template('index.html', result=result)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)