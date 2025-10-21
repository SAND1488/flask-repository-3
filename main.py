from flask import Flask, render_template, request

app = Flask("__name__")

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

if __name__ == "__main__":
    app.run(debug=True)
