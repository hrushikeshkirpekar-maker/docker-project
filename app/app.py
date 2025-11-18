from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    return "Docker Flask App Running Successfully!"

@app.route('/db')
def db_check():
    try:
        conn = mysql.connector.connect(
            host="db",
            user="root",
            password="root",
            database="testdb"
        )
        return "Database connection successful!"
    except:
        return "Database connection failed!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
