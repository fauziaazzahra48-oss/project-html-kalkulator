from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def hello_world():
    return "hello semuanya"

# --- Rute Baru untuk Kalkulator ---
@app.route('/kalkulator', methods=['GET', 'POST'])
def kalkulator():
    rata_rata = None
    if request.method == 'POST':
        try:
            # Mengambil data dari form
            total_pendapatan = float(request.form['total_pendapatan'])
            jumlah_bulan = int(request.form['jumlah_bulan'])
            
            if jumlah_bulan > 0:
                rata_rata = total_pendapatan / jumlah_bulan
        except:
            rata_rata = "Error: Input tidak valid"
            
    return render_template('kalkulator.html', hasil=rata_rata)

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)