from flask import Flask, render_template, request
import requests

app = Flask(__name__)
SOLR_URL = "http://localhost:8983/solr/products/select"

@app.route("/")
def home():
    query = request.args.get("q", "*:*")
    brand = request.args.get("brand", "")
    sort = request.args.get("sort", "")
    page = int(request.args.get("page", 0))
    rows = 3
    start = page * rows

    fq = []
    if brand:
        fq.append(f"brand:{brand}")

    params = {
        "q": query,
        "wt": "json",
        "start": start,
        "rows": rows,
        "hl": "true",
        "hl.fl": "description"
    }
    if fq:
        params["fq"] = fq
    if sort:
        params["sort"] = sort

    res = requests.get(SOLR_URL, params=params).json()
    docs = res["response"]["docs"]
    highlights = res.get("highlighting", {})
    numFound = res["response"]["numFound"]

    return render_template(
        "index.html",
        docs=docs,
        highlights=highlights,
        query=query,
        brand=brand,
        sort=sort,
        page=page,
        numFound=numFound,
        rows=rows
    )

if __name__ == "__main__":
    app.run(debug=True)