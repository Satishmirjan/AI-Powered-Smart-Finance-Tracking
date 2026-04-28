from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import models
from datetime import datetime
import os

app = Flask(__name__)

# Load models safely
category_model, expense_model = models.load_models()

# CSV file path
DATA_PATH = "data/transactions.csv"

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

# Ensure CSV exists
if not os.path.exists(DATA_PATH):
    df = pd.DataFrame(columns=["date", "description", "amount"])
    df.to_csv(DATA_PATH, index=False)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    # Handle POST only if expense form was submitted
    if request.method == "POST" and "date" in request.form:
        date = request.form.get("date")
        description = request.form.get("description")
        amount = request.form.get("amount")

        if date and description and amount:
            new_transaction = pd.DataFrame(
                [[date, description, float(amount)]],
                columns=["date", "description", "amount"]
            )

            new_transaction.to_csv(DATA_PATH, mode="a", header=False, index=False)

        return redirect(url_for("dashboard"))

    # Load transactions safely
    transactions = pd.read_csv(DATA_PATH)

    # AI prediction (SAFE PLACEHOLDER LOGIC)
    if not transactions.empty:
        transactions["predicted_category"] = "General"
        transactions["predicted_amount"] = transactions["amount"]
    else:
        transactions["predicted_category"] = []
        transactions["predicted_amount"] = []

    # Calculate totals
    total_expense = transactions["amount"].sum() if not transactions.empty else 0
    future_expense = transactions["predicted_amount"].sum() if not transactions.empty else 0


    return render_template(
        "dashboard.html",
        table=transactions.to_html(classes="table table-striped", index=False),
        total_expense=total_expense,
        future_expense=future_expense
    )



if __name__ == "__main__":
    app.run(debug=True)