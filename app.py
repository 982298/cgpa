from flask import Flask, render_template, request
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():

    cgpa = None
    error = None

    if request.method == 'POST':

        values = [
            float(request.form['s1']),
            float(request.form['s2']),
            float(request.form['s3']),
            float(request.form['s4']),
            float(request.form['s5']),
            float(request.form['s6'])
        ]

        # Validation
        for sgpa in values:
            if sgpa < 0 or sgpa > 10:
                error = "SGPA must be between 0 and 10"
                return render_template('index.html', error=error)

        cgpa = round(sum(values) / len(values), 2)

    return render_template('index.html', cgpa=cgpa, error=error)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)