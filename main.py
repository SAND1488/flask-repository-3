from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime


app = Flask("__name__")

cart_items = []
order_history = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/category")
def categories():
    mahsulotlar = [
       {
        "name":"tiger-1  tank",
        "image":"image1.png"
        },
         {
        "name":"znachok  tank",
        "image":"image2.png"
        },
         {
        "name":"medal za pokupku",
        "image":"image.png"
        }
    ]
    
    return render_template("category.html", categories=mahsulotlar)

@app.route("/maxsulot")
def product():
    rasm_link = request.args.get("image")
    return render_template('product.html', rasm=rasm_link)

@app.route("/cart")
def cart():
    name = request.args.get("name")
    image = request.args.get("image")
    if name and image:
        cart_items.append({"name": name, "image": image})
    return render_template("cart.html", items=cart_items)

@app.route("/order", methods=["GET", "POST"])
def order():
    if request.method == "POST":
        ism = request.form["ism"]
        manzil = request.form["manzil"]
        for item in cart_items:
            order_history.append({
                "name": item["name"],
                "date": datetime.now().strftime("%Y-%m-%d %H:%M")
            })
        cart_items.clear()
        return redirect(url_for("history"))
    return render_template("order.html")

@app.route("/history")
def history():
    return render_template("history.html", orders=order_history)

if __name__ == "__main__":
    app.run(debug=True)
