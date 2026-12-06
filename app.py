from pathlib import Path
import sqlite3
from flask import Flask, g, jsonify, render_template, request

app = Flask(__name__)
DB = Path(__file__).parent / "instance" / "analytics.db"

def db():
    if "db" not in g:
        DB.parent.mkdir(exist_ok=True)
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
        g.db.execute("""CREATE TABLE IF NOT EXISTS sales (
          id INTEGER PRIMARY KEY AUTOINCREMENT, order_date TEXT NOT NULL,
          product TEXT NOT NULL, region TEXT NOT NULL, quantity INTEGER NOT NULL,
          unit_price REAL NOT NULL, customer_type TEXT NOT NULL)""")
        g.db.commit()
    return g.db

@app.teardown_appcontext
def close_db(error=None):
    conn = g.pop("db", None)
    if conn: conn.close()

def as_dict(row):
    d = dict(row)
    d["revenue"] = round(d["quantity"] * d["unit_price"], 2)
    return d

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify(status="ok", database="sqlite")

@app.get("/api/sales")
def sales():
    rows = db().execute("SELECT * FROM sales ORDER BY order_date DESC, id DESC").fetchall()
    return jsonify([as_dict(r) for r in rows])

@app.post("/api/sales")
def add_sale():
    x = request.get_json(silent=True) or {}
    try:
        values = (str(x["order_date"]), str(x["product"]).strip(), str(x["region"]),
                  int(x["quantity"]), float(x["unit_price"]), str(x["customer_type"]))
        if not values[1] or values[3] < 1 or values[4] < 0: raise ValueError()
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Enter a date, product, region, positive quantity and valid price."), 400
    cur = db().execute("""INSERT INTO sales
      (order_date,product,region,quantity,unit_price,customer_type) VALUES (?,?,?,?,?,?)""", values)
    db().commit()
    row = db().execute("SELECT * FROM sales WHERE id=?", (cur.lastrowid,)).fetchone()
    return jsonify(as_dict(row)), 201

@app.delete("/api/sales/<int:sale_id>")
def delete_sale(sale_id):
    cur = db().execute("DELETE FROM sales WHERE id=?", (sale_id,))
    db().commit()
    if not cur.rowcount: return jsonify(error="Sale not found"), 404
    return jsonify(deleted=sale_id)

@app.get("/api/summary")
def summary():
    c = db()
    totals = c.execute("""SELECT COUNT(*) orders, COALESCE(SUM(quantity),0) units,
      COALESCE(SUM(quantity*unit_price),0) revenue,
      COALESCE(AVG(quantity*unit_price),0) average_order FROM sales""").fetchone()
    def grouped(sql): return [dict(r) for r in c.execute(sql).fetchall()]
    return jsonify(totals=dict(totals),
      products=grouped("SELECT product, ROUND(SUM(quantity*unit_price),2) revenue FROM sales GROUP BY product ORDER BY revenue DESC"),
      regions=grouped("SELECT region, ROUND(SUM(quantity*unit_price),2) revenue FROM sales GROUP BY region ORDER BY revenue DESC"),
      monthly=grouped("SELECT substr(order_date,1,7) month, ROUND(SUM(quantity*unit_price),2) revenue FROM sales GROUP BY month ORDER BY month"))

def seed():
    c = db()
    if c.execute("SELECT COUNT(*) FROM sales").fetchone()[0] == 0:
        c.executemany("""INSERT INTO sales(order_date,product,region,quantity,unit_price,customer_type)
          VALUES(?,?,?,?,?,?)""", [
          ("2026-01-05","Laptop","North",2,899,"Returning"),
          ("2026-01-12","Monitor","West",3,249,"New"),
          ("2026-02-03","Keyboard","South",5,69,"Returning"),
          ("2026-02-18","Headphones","East",2,119,"New"),
          ("2026-03-02","Laptop","West",1,929,"Returning"),
          ("2026-03-14","Mouse","North",8,35,"New"),
          ("2026-04-08","Webcam","South",4,79,"Returning"),
          ("2026-04-21","Monitor","East",2,259,"New")])
        c.commit()

with app.app_context(): seed()
if __name__ == "__main__": app.run(debug=True)
