from flask import Flask, request, jsonify
import joblib
import numpy as np


# inisialisasi Flask
app = Flask(__name__)

# Memuat model yang telah disimpan
joblib_model = joblib.load('gbr_model.joblib') # Pastikan path file sesuai dengan penyimpanan Anda


@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()  # Mendapatkan data JSON dari permintaan POST
  # Konversi data ke numpy array
    data_array = np.array(data['data'])  # Pastikan data dalam bentuk array
    
    prediction = joblib_model.predict(data_array)  # Melakukan prediksi menggunakan model yang dimuat
    return jsonify({"prediction": prediction.tolist()})  # Mengembalikan hasil prediksi sebagai JSON


if __name__ == '__main__':
    app.run(debug=True)  # Menjalankan aplikasi Flask dengan mode debug