from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>مرحباً بك في نظام LawMu7</h1>"

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port)
