from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

contacts = [
    {"id": 1, "name": "Иван Иванов", "phone": "+7 999 111-22-33"},
    {"id": 2, "name": "Мария Петрова", "phone": "+7 888 444-55-66"}
]
next_id = 3

@app.route('/')
def index():
    search_query = request.args.get('search', '').lower()
    
    if search_query:
        filtered_contacts = [c for c in contacts if search_query in c['name'].lower()]
    else:
        filtered_contacts = contacts
        
    return render_template('index.html', contacts=filtered_contacts, search=search_query)

@app.route('/add', methods=['GET', 'POST'])
def add():
    global next_id
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        
        contacts.append({"id": next_id, "name": name, "phone": phone})
        next_id += 1
        
        return redirect(url_for('index'))
        
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    contact = next((c for c in contacts if c['id'] == id), None)
    
    if not contact:
        return "Контакт не найден", 404

    if request.method == 'POST':
        contact['name'] = request.form['name']
        contact['phone'] = request.form['phone']
        return redirect(url_for('index'))
        
    return render_template('edit.html', contact=contact)

@app.route('/delete/<int:id>')
def delete(id):
    global contacts
    contacts = [c for c in contacts if c['id'] != id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)