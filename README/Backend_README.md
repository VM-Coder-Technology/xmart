# Project Setup and Run Process

Follow the steps below to set up the Xmart project and run it:

## 1. Set Up Postgres Database

Create a Postgres database with the following credentials:

```plaintext
POSTGRES_USER_NAME=postgres
POSTGRES_PASSWORD=root
POSTGRES_HOST=localhost
POSTGRES_NAME=xmart
POSTGRES_PORT=5432
```

## 2. Email Credentials

Generate your own email credentials for email processes. Follow the instructions in this [video tutorial](https://www.youtube.com/shorts/IGOt3zo98Xw). Place the generated credentials inside a `.env` file as follows:

```plaintext
EMAIL_HOST_USER=your_email
EMAIL_HOST_PASSWORD=your_password
```

## 3. Python Environment Setup

Install Python 3.10 on your system. Create and activate a virtual environment using the following commands:

```bash
python -m venv xmart
xmart\Scripts\activate
```

## 4. Poetry Installation

Install Poetry using the command:

```bash
pip install poetry
```

If Poetry doesn't work for your system, use the following command:

```bash
pip install -r requirements.txt
```

## 5. Install Dependencies

Navigate to the `xmart\backend\` directory and run the following command:

```bash
poetry install
```

If you're not using Poetry, run:

```bash
pip install -r requirements.txt
```

## 6. Database Migrations

Go to the `xmart\backend\xmart_server` directory and run the following commands:

```bash
poetry run python manage.py migrate
```

## 7. Run the Server

Run the following command to start the development server:

```bash
poetry run python manage.py runserver
```

Now, your Xmart project should be set up and running. Visit `http://127.0.0.1:8000/` in your browser to access the application.


## 8. Postman collection
[<img src="https://run.pstmn.io/button.svg" alt="Run In Postman" style="width: 128px; height: 32px;">](https://cloudy-trinity-263578.postman.co/collection/24731958-d78b2d1f-d83e-4178-a20e-9ad2d23098eb?source=rip_markdown&env=32632875-d6c99b15-4ced-4da1-9ba8-977b5303439f)
