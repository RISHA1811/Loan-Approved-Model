import pickle
from flask import Flask, request, jsonify, render_template
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

application = Flask(__name__)
app=application

ridge_model = pickle.load(open('model/ridge.pkl','rb'))
standard_model = pickle.load(open('model/scaler.pkl','rb'))


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/loan', methods=['POST','GET'])
def loan_predict():
    if request.method == 'POST':
        MARRIED=float(request.form.get('MARRIED'))
        EDUCATION=float(request.form.get('EDUCATION'))
        WORKING=float(request.form.get('WORKING'))
        INCOME=float(request.form.get('INCOME'))
        LOAN_AMOUNT=float(request.form.get('LOAN_AMOUNT'))
        CREDIT=float(request.form.get('CREDIT'))
        PROPERTY=float(request.form.get('PROPERTY'))
        MONTHLY_INSTALLMENT=float(request.form.get('MONTHLY_INSTALLMENT'))

        new_data_scaled= standard_model.transform([[MARRIED,EDUCATION,WORKING,INCOME,LOAN_AMOUNT,CREDIT,PROPERTY,MONTHLY_INSTALLMENT]])
        result=ridge_model.predict(new_data_scaled)
        result= np.where(result == 1, "Paid", "Not Paid")

        return render_template('approved.html', results=result[0])
    else:
        return render_template('index.html')
    


if __name__ == "__main__":
    app.run(host='0.0.0.0',port=8000)


