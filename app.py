from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("olist_order_payments_dataset.csv")

@app.route("/payments")
def payments():
    return jsonify(df.head(1000).to_dict(orient="records"))

if __name__ == "__main__":
    app.run()