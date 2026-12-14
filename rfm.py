import sqlite3
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
o = pd.read_sql("SELECT * FROM orders", sqlite3.connect("shop.db"), parse_dates=["order_date"])
ref = o.order_date.max() + pd.Timedelta(days=1)
r = o.groupby("customer_id").agg(recency=("order_date", lambda d: (ref - d.max()).days),
                                 frequency=("order_id", "count"), monetary=("amount", "sum"))
score = lambda s, labels: pd.qcut(s.rank(method="first"), 3, labels=labels).astype(int)
r["R"] = score(r.recency, [3, 2, 1]); r["F"] = score(r.frequency, [1, 2, 3]); r["M"] = score(r.monetary, [1, 2, 3])
def segment(x):
    if x.R == 3 and x.F >= 2 and x.M >= 2: return "Champions"
    if x.R >= 2 and x.F >= 2: return "Loyal"
    if x.R == 3: return "New or Recent"
    if x.R == 1 and (x.F >= 2 or x.M >= 2): return "At Risk"
    if x.R == 1: return "Lost"
    return "Needs Attention"
r["segment"] = r.apply(segment, axis=1)
r.to_csv("rfm_scores.csv")
s = r.groupby("segment").agg(customers=("monetary", "size"), sales=("monetary", "sum"),
        avg_recency=("recency", "mean"), avg_orders=("frequency", "mean")).sort_values("sales", ascending=False)
s["sales_pct"] = (100*s.sales/s.sales.sum()).round(1)
s = s.round(1); s.to_csv("segment_summary.csv"); print(s.to_string()); print(len(r), r.monetary.sum())
def F(n, b=False): return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", n)
im = Image.new("RGB", (1200, 1200), "#0f172a"); d = ImageDraw.Draw(im)
d.text((70, 60), "RFM Customer Segments", font=F(60, True), fill="white")
d.text((70, 150), "Share of sales • sample data", font=F(30), fill="#94a3b8")
for i, (n, x) in enumerate(s.iterrows()):
    y = 240 + i*140; w = 850*x.sales_pct/s.sales_pct.max()
    d.text((70, y), f"{n} ({int(x.customers)} customers)", font=F(34), fill="white")
    d.rectangle((70, y+55, 70+w, y+105), fill="#38bdf8")
    d.text((90+w, y+62), f"{x.sales_pct}%", font=F(32, True), fill="white")
im.save("rfm_chart.png")
