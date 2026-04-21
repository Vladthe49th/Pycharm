from flask import Flask, render_template, request, redirect
from models import Transaction, transactions
from datetime import datetime, timedelta

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        amount = float(request.form['amount'])
        category = request.form['category']
        t_type = request.form['type']

        transaction = Transaction(amount, category, t_type)
        transactions.append(transaction)

        return redirect('/')

    balance = calculate_balance()
    return render_template('index.html', transactions=transactions, balance=balance)



def calculate_balance():
    balance = 0
    for t in transactions:
        if t.type == 'income':
            balance += t.amount
        else:
            balance -= t.amount
    return balance


@app.route('/report/<period>')
def report(period):
    now = datetime.now()

    if period == 'week':
        start_date = now - timedelta(days=7)
    elif period == 'month':
        start_date = now - timedelta(days=30)
    else:
        start_date = datetime.min

    filtered = [t for t in transactions if t.date >= start_date]

    return render_template('report.html', transactions=filtered)

if __name__ == '__main__':
    app.run(debug=True)