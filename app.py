from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Professional fleet list without rates
    my_fleet = [
        {"type": "4 Seater Sedan", "desc": "Perfect for small families and city commutes."},
        {"type": "7 Seater SUV", "desc": "Spacious and comfortable for long-distance travel."},
        {"type": "11 Seater Luxury Van", "desc": "Ideal for group tours, weddings, and large parties."}
    ]
    return render_template('index.html', cars=my_fleet)

if __name__ == '__main__':
    app.run(debug=True)