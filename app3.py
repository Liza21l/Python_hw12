from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
registered_participants = []

@app.route('/', methods=['GET', 'POST'])
def event_register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        time = request.form['time']

        if not name or not email or not time:
            error = "Заповніть усі поля."
            return render_template('event_register.html', error=error)

        registered_participants.append({'name': name, 'email': email, 'time': time})
        return redirect(url_for('participants'))

    return render_template('event_register.html')

@app.route('/participants')
def participants():
    return render_template('participants.html', participants=registered_participants)

if __name__ == '__main__':
    app.run(debug=True)
