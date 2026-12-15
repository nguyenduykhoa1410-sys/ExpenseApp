from flask import Flask, render_template, request, redirect, url_for
from db import (
    init_db,
    get_all_transactions,
    insert_transaction,
    delete_transaction_by_id,
)

app = Flask(__name__)
init_db()

@app.route("/", methods= ["GET"])
def index():
    items = get_all_transactions()

    total_income = sum(x["amount"] for x in items if x["tx_type"] == "income")
    total_expenses = sum(x["amount"] for x in items if x["tx_type"] == "expense")

    return render_template(
        "index.html",
        items=items,
        total_income=total_income,
        total_expense=total_expenses,
        balance=total_income - total_expenses,
    
    )
@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    amount_raw = request.form.get("amount", "").strip()
    tx_type = request.form.get("tx_type","expense")
    try:
        amount = int(amount_raw)
    except ValueError:
        amount = 0 
    if title and amount > 0 and tx_type in ("income", "expense"):
        insert_transaction(title, amount, tx_type)

    return redirect(url_for("index"))

@app.route("/delete/<int:item_id>", methods=["POST"])
def delete(item_id):
    delete_transaction_by_id(item_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)



    