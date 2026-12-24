from flask import Flask, render_template, request
import requests

app = Flask(__name__, template_folder="tempelates")

def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    amount = 100
    from_curr = "USD"
    to_curr = "INR"

    if request.method == "POST":
        try:
            amount = float(request.form.get("amount", 1))
            from_curr = request.form.get("from_curr", "USD")
            to_curr = request.form.get("to_curr", "INR")

            if from_curr == to_curr:
                result = f"{amount:.2f} {to_curr}"
            else:
                url = f"https://api.frankfurter.app/latest?amount={amount}&from={from_curr}&to={to_curr}"
                response = requests.get(url, timeout=5)
                data = response.json()
                converted = data["rates"][to_curr]
                result = f"{converted:,.2f} {to_curr}"
        except Exception:
            error = "Rate fetch nahi ho paya. Thodi der baad dobara try karein."

    return render_template(
        "index.html",
        result=result,
        error=error,
        amount=amount,
        from_curr=from_curr,
        to_curr=to_curr,
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
