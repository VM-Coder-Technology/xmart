import subprocess
import psycopg2  
import mysql.connector 

def install_poetry():
    try:
        # Check if poetry is installed
        subprocess.run(["poetry", "--version"], check=True)
        print("Poetry is already installed.")
    except FileNotFoundError:
        print("Poetry is not installed.")
        install_response = input("Do you want to install Poetry? (Yes/No): ").strip().lower()
        if install_response == "yes":
            # Install poetry using pip
            subprocess.run(["pip", "install", "poetry"])
            print("Poetry has been installed successfully.")
        elif install_response == "no":
            print("Please install Poetry to proceed.")
        else:
            print("Invalid response. Please enter 'Yes' or 'No'.")

def project_setup():
    print("Setting up your project...")

def verify_postgresql_connection(host, port, username, password, database):
    try:
        conn = psycopg2.connect(
            host=host,
            port=port,
            user=username,
            password=password,
            database=database
        )
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        result = cursor.fetchone()
        print("PostgreSQL connection successful:", result)
        cursor.close()
        conn.close()
    except Exception as e:
        print("Error connecting to PostgreSQL:", e)

def verify_mysql_connection(host, port, username, password, database):
    try:
        conn = mysql.connector.connect(
            host=host,
            port=port,
            user=username,
            password=password,
            database=database
        )
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION();")
        result = cursor.fetchone()
        print("MySQL connection successful:", result)
        cursor.close()
        conn.close()
    except Exception as e:
        print("Error connecting to MySQL:", e)

if __name__ == "__main__":
    install_poetry()
    project_setup()

    db_choice = input("Select your database (PostgreSQL/MySQL): ").strip().lower()
    if db_choice == "postgresql":
        # Obtain PostgreSQL connection details from the user
        host = input("Enter PostgreSQL host: ")
        port = input("Enter PostgreSQL port: ")
        username = input("Enter PostgreSQL username: ")
        password = input("Enter PostgreSQL password: ")
        database = input("Enter PostgreSQL database name: ")
        verify_postgresql_connection(host, port, username, password, database)
    elif db_choice == "mysql":
        # Obtain MySQL connection details from the user
        host = input("Enter MySQL host: ")
        port = input("Enter MySQL port: ")
        username = input("Enter MySQL username: ")
        password = input("Enter MySQL password: ")
        database = input("Enter MySQL database name: ")
        verify_mysql_connection(host, port, username, password, database)
    else:
        print("Invalid choice. Please select PostgreSQL or MySQL.")
