from flask import Flask, request, render_template
from urllib.parse import urlparse

app = Flask(__name__)


def check_url(url):
    suspicious_words = ["login", "secure", "account", "update", "verify"]
    if not url:
        return "⚠️ لم يتم إدخال رابط"

    parsed = urlparse(url)
    # basic validation: require https scheme and a network location
    if parsed.scheme.lower() != 'https' or not parsed.netloc:
        return "⚠️ مشبوه (يجب أن يبدأ بـ https:// ويحتوي على مضيف صالح)"

    lowered = url.lower()
    for word in suspicious_words:
        if word in lowered:
            return "❌ تصيّد محتمل"

    return "✅ آمن"


@app.after_request
def set_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Referrer-Policy'] = 'no-referrer-when-downgrade'
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=()'
    response.headers['Strict-Transport-Security'] = 'max-age=63072000; includeSubDomains; preload'
    response.headers['Content-Security-Policy'] = "default-src 'self'; img-src 'self' data:; script-src 'self'; style-src 'self' 'unsafe-inline'"
    return response


@app.route('/', methods=['GET', 'POST'])
def home():
    result = ""
    if request.method == 'POST':
        url = request.form.get('url', '')
        result = check_url(url)
    return render_template('index.html', result=result)


if __name__ == '__main__':
    app.run(debug=False)
