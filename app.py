import os  
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Transaction

app = Flask(__name__)

# --- Configurations ---
app.config['SECRET_KEY'] = 'dev-key-123'


basedir = os.path.abspath(os.path.dirname(__file__))


if os.environ.get('VERCEL'):
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join('/tmp', 'finance.db')
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instance', 'finance.db')

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# --- Database & Login Setup ---
db.init_app(app)
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


with app.app_context():
    db.create_all()

# --- ROUTES ---

@app.route('/')
@login_required
def dashboard():
    user_transactions = Transaction.query.filter_by(user_id=current_user.id).order_by(Transaction.date.desc()).all()
    
    total_income = sum(t.amount for t in user_transactions if t.type == 'Income')
    total_expense = sum(t.amount for t in user_transactions if t.type == 'Expense')
    balance = total_income - total_expense
    
    return render_template('dashboard.html', 
                           transactions=user_transactions, 
                           income=total_income, 
                           expense=total_expense, 
                           balance=balance)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists!')
            return redirect(url_for('signup'))
        
        new_user = User(username=username, email=email, 
                        password=generate_password_hash(password, method='pbkdf2:sha256'))
        db.session.add(new_user)
        db.session.commit()
        flash('Account created! Please login.')
        return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password!')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/add', methods=['GET', 'POST'])
@login_required
def add_transaction():
    if request.method == 'POST':
        new_t = Transaction(
            amount=float(request.form.get('amount')),
            description=request.form.get('description'),
            category=request.form.get('category'),
            type=request.form.get('type'),
            user_id=current_user.id
        )
        db.session.add(new_t)
        db.session.commit()
        return redirect(url_for('dashboard'))
    return render_template('add_transaction.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_transaction(id):
    transaction = Transaction.query.get_or_404(id)
    if transaction.user_id != current_user.id:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        transaction.amount = float(request.form.get('amount'))
        transaction.description = request.form.get('description')
        transaction.category = request.form.get('category')
        transaction.type = request.form.get('type')
        db.session.commit()
        return redirect(url_for('dashboard'))
    return render_template('edit_transaction.html', transaction=transaction)

@app.route('/delete/<int:id>')
@login_required
def delete_transaction(id):
    transaction = Transaction.query.get_or_404(id)
    if transaction.user_id == current_user.id:
        db.session.delete(transaction)
        db.session.commit()
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)