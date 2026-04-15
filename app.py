from flask import Flask, render_template, request
from Bio import Entrez

app = Flask(__name__)

Entrez.email = "anjalishibuj@gmail.com"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():

    query = request.form.get("disease_name")
    
    handle = Entrez.esearch(db="mesh", term=query, retmax=1)
    record = Entrez.read(handle)
    handle.close()
    
    ids = record["IdList"]
    result_data = None

    if ids:
        summary_handle = Entrez.esummary(db="mesh", id=ids[0])
        summary = Entrez.read(summary_handle)
        summary_handle.close()
        
        raw_result = summary[0]
        
        result_data = {
            "Title": raw_result.get("Title", "No Title Found"),
            "Description": raw_result.get("Description") or 
                           "No description available for this entry."
        }

    return render_template("results.html", res=result_data, query=query)

if __name__ == "__main__":
    app.run(debug=True)