```python
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)


# =====================================
# DATABASE CONNECTION
# =====================================

def get_connection():

    connection = mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME"),
        port=int(os.environ.get("DB_PORT", 3306)),
        connection_timeout=15
    )

    return connection


# =====================================
# HOME PAGE
# =====================================

@app.route('/health')
def health():
    return "TravelX Flask Application is Running Successfully!"


@app.route('/test')
def test():
    return "TravelX Website Backend Working Successfully!"


@app.route('/')
def signup():
    return render_template('sign_up_page.html')


# =====================================
# USER REGISTRATION
# =====================================

@app.route('/form', methods=['POST'])
def form():

    connection = None
    cursor = None

    try:

        fullname = request.form['fullname']
        username = request.form['username']
        useremail = request.form['useremail']
        dob = request.form['dob']
        country = request.form['country']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            return "Passwords do not match", 400

        # Hash password before saving
        hashed_password = generate_password_hash(password)

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO signup
        (fullname, username, useremail, dob, country, password, confirm_password)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            fullname,
            username,
            useremail,
            dob,
            country,
            hashed_password,
            hashed_password
        )

        cursor.execute(query, values)
        connection.commit()

        return render_template('loginpage.html')

    except Exception:

        app.logger.exception("Registration failed")

        return "Registration failed. Please check server logs.", 500

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# =====================================
# USER LOGIN
# =====================================

@app.route('/login', methods=['GET', 'POST'])
def login():

    connection = None
    cursor = None

    if request.method == 'POST':

        try:

            useremail = request.form['useremail']
            password = request.form['password']

            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            query = """
            SELECT * FROM signup
            WHERE useremail = %s
            """

            cursor.execute(query, (useremail,))
            user = cursor.fetchone()

            if user:

                stored_password = user['password']

                # Verify hashed password
                if check_password_hash(stored_password, password):

                    return redirect(url_for('index'))

            error_message = "Invalid Email or Password"

            return render_template('login.html', error=error_message)

        except Exception:

            app.logger.exception("Login failed")

            return "Login failed. Please check server logs.", 500

        finally:

            if cursor:
                cursor.close()

            if connection and connection.is_connected():
                connection.close()

    return render_template('login.html')


# =====================================
# MAIN PAGE
# =====================================

@app.route('/index')
def index():
    return render_template('onlinemyproject.html')


# =====================================
# FIRST FORM - TRAVEL DETAILS
# =====================================

@app.route('/registor1', methods=['POST'])
def registor1():

    connection = None
    cursor = None

    try:

        FromPlace = request.form['FromPlace']
        ToPlace = request.form['ToPlace']
        start_date = request.form['start_date']
        End = request.form['End']
        guest = request.form['guest']

        connection = get_connection()
        cursor = connection.cursor()

        insert_query = """
        INSERT INTO travel_list
        (FromPlace, ToPlace, start_date, End, guest)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            FromPlace,
            ToPlace,
            start_date,
            End,
            guest
        )

        cursor.execute(insert_query, values)

        connection.commit()

        return render_template('registorpage.html')

    except Exception:

        app.logger.exception("Travel registration failed")

        return "Travel registration failed", 500

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# =====================================
# REGISTRATION SUCCESS
# =====================================

@app.route('/registor_suscess')
def registor_suscess():
    return render_template('onlinemyproject.html')


# =====================================
# BOOKING PAGE
# =====================================

@app.route('/book')
def book():
    return render_template('booknowpage.html')


# =====================================
# SECOND FORM - BOOKING DETAILS
# =====================================

@app.route('/registor2', methods=['GET', 'POST'])
def registor2():

    if request.method == 'GET':
        return render_template('booknowpage.html')

    connection = None
    cursor = None

    try:

        name = request.form['name']
        your_email = request.form['your_email']
        phone = request.form['phone']
        place = request.form['place']
        start_date = request.form['start_date']
        person = request.form['person']
        Special_Request = request.form.get('Special_Request', '')

        connection = get_connection()
        cursor = connection.cursor()

        insert_query1 = """
        INSERT INTO book_list
        (name, your_email, phone, place, start_date, person, Special_Request)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values1 = (
            name,
            your_email,
            phone,
            place,
            start_date,
            person,
            Special_Request
        )

        cursor.execute(insert_query1, values1)

        connection.commit()

        return render_template('bookingpage.html')

    except Exception:

        app.logger.exception("Booking failed")

        return "Booking failed. Please check server logs.", 500

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# =====================================
# BOOKING SUCCESS
# =====================================

@app.route('/book_suscess')
def book_suscess():
    return render_template('onlinemyproject.html')


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == '__main__':

    app.run(debug=True)
```
