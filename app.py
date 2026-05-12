from flask import Flask, render_template, redirect, url_for, request, flash, session
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

from admin import admin_bp
from user import user_bp
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(user_bp, url_prefix='/user')

@app.route('/')
def index():
    if 'user_id' in session:
        if session.get('role') == 'admin': return redirect(url_for('admin.dashboard'))
        return redirect(url_for('user.dashboard'))
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET','POST'])
def contact():
    if request.method == 'POST':
        from models import add_contact
        n=request.form.get('name','').strip(); e=request.form.get('email','').strip()
        s=request.form.get('subject','').strip(); m=request.form.get('message','').strip()
        if not all([n,e,s,m]): flash('All fields are required.','danger')
        else:
            add_contact(n,e,s,m); flash('Message sent! We will respond soon.','success')
            return redirect(url_for('contact'))
    return render_template('contact.html')

@app.errorhandler(404)
def not_found(e): return render_template('404.html'),404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=3000)
