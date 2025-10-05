
from flask import Flask, render_template, request, redirect, url_for, flash
import json, os

app = Flask(__name__)
app.secret_key = "tailor_secret_key"

DATA_FILE = "customers.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_data(customers):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(customers, f, indent=4, ensure_ascii=False)

@app.route('/')
def index():
    customers = load_data()
    return render_template('index.html', customers=customers, title='Mudassar Tailor Management')

@app.route('/add', methods=['GET','POST'])
def add_customer():
    if request.method == 'POST':
        customers = load_data()
        data = request.form.to_dict()
        try:
            data['remaining'] = str(int(data.get('total','0')) - int(data.get('advance','0')))
        except:
            data['remaining'] = data.get('total','0')
        measurements = {
            'Length': data.pop('length',''),
            'Bazu': data.pop('bazu',''),
            'Tera': data.pop('tera',''),
            'Gala': data.pop('gala',''),
            'Chest': data.pop('chest',''),
            'Width': data.pop('width',''),
            'Ghera': data.pop('ghera',''),
            'Shalwar Length': data.pop('shalwar',''),
            'Coller/Ban': data.pop('coller',''),
            'Poncha': data.pop('poncha',''),
            'Front Pocket': data.pop('f_pocket',''),
            'Shalwar Pocket': data.pop('s_pocket',''),
            'Cuff Size': data.pop('cuff','')
        }
        data['measurements'] = measurements
        data['tafseel'] = data.get('tafseel','')
        customers.append(data)
        save_data(customers)
        flash('Customer added successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('add_customer.html', title='Add Customer - Mudassar Tailor Management')

@app.route('/edit/<int:index>', methods=['GET','POST'])
def edit_customer(index):
    customers = load_data()
    if index < 0 or index >= len(customers):
        flash('Invalid customer', 'danger')
        return redirect(url_for('index'))
    customer = customers[index]
    if request.method == 'POST':
        data = request.form.to_dict()
        try:
            data['remaining'] = str(int(data.get('total','0')) - int(data.get('advance','0')))
        except:
            data['remaining'] = data.get('total','0')
        measurements = {
            'Length': data.pop('length',''),
            'Bazu': data.pop('bazu',''),
            'Tera': data.pop('tera',''),
            'Gala': data.pop('gala',''),
            'Chest': data.pop('chest',''),
            'Width': data.pop('width',''),
            'Ghera': data.pop('ghera',''),
            'Shalwar Length': data.pop('shalwar',''),
            'Coller/Ban': data.pop('coller',''),
            'Poncha': data.pop('poncha',''),
            'Front Pocket': data.pop('f_pocket',''),
            'Shalwar Pocket': data.pop('s_pocket',''),
            'Cuff Size': data.pop('cuff','')
        }
        data['measurements'] = measurements
        data['tafseel'] = data.get('tafseel','')
        customers[index] = data
        save_data(customers)
        flash('Customer updated successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('edit_customer.html', customer=customer, index=index, title='Edit Customer - Mudassar Tailor Management')

@app.route('/delete/<int:index>')
def delete_customer(index):
    customers = load_data()
    if index < 0 or index >= len(customers):
        flash('Invalid customer', 'danger')
        return redirect(url_for('index'))
    customers.pop(index)
    save_data(customers)
    flash('Customer deleted', 'success')
    return redirect(url_for('index'))

@app.route('/print/<int:index>')
def print_customer(index):
    customers = load_data()
    if index < 0 or index >= len(customers):
        flash('Invalid customer', 'danger')
        return redirect(url_for('index'))
    customer = customers[index]
    return render_template('print_customer.html', customer=customer, index=index, title='Print - Mudassar Tailor Management')

if __name__ == '__main__':
    app.run(debug=True)
