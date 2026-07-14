from flask import Flask, render_template, request

app = Flask(__name__)

menu = {
    "Pizza": 250,
    "Burger": 120,
    "Pasta": 180,
    "Sandwich": 100,
    "French Fries": 90,
    "Cold Drink": 50
}

@app.route("/", methods=["GET", "POST"])
def home():

    bill = None
    customer = ""

    if request.method == "POST":

        customer = request.form["customer"]

        selected_items = request.form.getlist("food")

        total = 0

        order = []

        for item in selected_items:
            total += menu[item]
            order.append((item, menu[item]))

        bill = {
            "customer": customer,
            "items": order,
            "total": total
        }

    return render_template("index.html", menu=menu, bill=bill)

if __name__ == "__main__":
    app.run(debug=True)