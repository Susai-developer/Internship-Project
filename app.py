from flask import Flask, render_template, request, redirect, url_for
import psycopg2
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)


# =====================================
# DATABASE CONNECTION - SUPABASE
# =====================================

def get_connection():

    database_url = os.environ.get("DATABASE_URL")

    if not database_url:
        raise ValueError("DATABASE_URL is not configured")

    connection = psycopg2.connect(
        database_url,
        sslmode="require",
        connect_timeout=15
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
        dob = request.form.get('dob') or None
        country = request.form.get('country') or None
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        # Check passwords
        if password != confirm_password:
            return "Passwords do not match", 400

        # Encrypt password
        hashed_password = generate_password_hash(password)

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO public.signup
            (fullname, username, useremail, dob, country, password)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            fullname,
            username,
            useremail,
            dob,
            country,
            hashed_password
        )

        cursor.execute(query, values)
        connection.commit()

        return render_template('loginpage.html')

    except Exception:

        app.logger.exception("Registration failed")

        if connection:
            connection.rollback()

        return "Registration failed. Please check server logs.", 500

    finally:

        if cursor:
            cursor.close()

        if connection:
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
            cursor = connection.cursor()

            query = """
                SELECT password
                FROM public.signup
                WHERE useremail = %s
            """

            cursor.execute(query, (useremail,))
            user = cursor.fetchone()

            if user:

                stored_password = user[0]

                # Check encrypted password
                if check_password_hash(stored_password, password):
                    return redirect(url_for('index'))

            return render_template(
                'login.html',
                error="Invalid Email or Password"
            )

        except Exception:

            app.logger.exception("Login failed")

            return "Login failed. Please check server logs.", 500

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    return render_template('loginpage.html')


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

        from_place = request.form['FromPlace']
        to_place = request.form['ToPlace']
        start_date = request.form['start_date'] or None
        end_date = request.form['End'] or None
        guest_text = request.form.get('guest', '').strip()
        guest = int(guest_text.split()[0])

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO public.travel_list
            (fromplace, toplace, start_date, end_date, guest)
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            from_place,
            to_place,
            start_date,
            end_date,
            guest
        )

        cursor.execute(query, values)
        connection.commit()

        return render_template('registorpage.html')

    except Exception:

        app.logger.exception("Travel registration failed")

        if connection:
            connection.rollback()

        return "Travel registration failed. Please check server logs.", 500

    finally:

        if cursor:
            cursor.close()

        if connection:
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
        start_date = request.form['start_date'] or None
        person_text = request.form.get('person', '').strip()
        person = int(person_text.split()[0])
        special_request = request.form.get('Special_Request', '')

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO public.book_list
            (name, your_email, phone, place, start_date, person, special_request)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            name,
            your_email,
            phone,
            place,
            start_date,
            person,
            special_request
        )

        cursor.execute(query, values)
        connection.commit()

        return render_template('bookingpage.html')

    except Exception:

        app.logger.exception("Booking failed")

        if connection:
            connection.rollback()

        return "Booking failed. Please check server logs.", 500

    finally:

        if cursor:
            cursor.close()

        if connection:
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
