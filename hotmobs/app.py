import os, sqlite3
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, abort
app = Flask(__name__)
DB = Path(os.environ.get('HOTMOBS_DB', Path(__file__).with_name('leads.db')))
@app.get('/')
def home():
    return render_template('index.html', sent=request.args.get('sent') == '1')
@app.get('/privacy-policy')
def privacy():
    return render_template('privacy.html', email=os.getenv('HOTMOBS_EMAIL', '[Insert privacy contact email]'))
@app.get('/terms')
def terms():
    return render_template('terms.html')
@app.post('/contact')
def contact():
    fields = [request.form.get(k, '').strip() for k in ('name','email','service','message')]
    if not all(fields) or '@' not in fields[1] or any(len(x)>2000 for x in fields) or request.form.get('consent') != 'yes':
        abort(400, 'Please complete all fields and acknowledge the privacy policy.')
    with sqlite3.connect(DB) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS leads (id INTEGER PRIMARY KEY, name TEXT, email TEXT, service TEXT, message TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)')
        conn.execute('INSERT INTO leads(name,email,service,message) VALUES(?,?,?,?)', fields)
    return redirect(url_for('home', sent=1)+'#contact')
app.config['MAX_CONTENT_LENGTH'] = 16384
if __name__ == '__main__':
    app.run()
