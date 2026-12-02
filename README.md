
# Python Practice Project

## About this project

I created this project as part of my technical assessment. I worked on three tasks using Python.

The main things I practised were getting data from an API, saving information in a database and reading data from a CSV file.

## Tools used

- Python
- SQLite
- JSON
- CSV
- REST API

## Task 1 - Books

I used the Open Library API to get book details.

The program gets the book title, author name and publication year. I stored these details in an SQLite database and displayed the saved records.

Database file: database/books.db

## Task 2 - Student scores

I created a small local API that returns student names and their scores.

Another Python program gets the data from that API and calculates the average score. It also creates a bar chart and saves it in the outputs folder.

The API runs locally on my computer because a student scores API URL was not provided in the assignment.

## Task 3 - CSV and database

I created a CSV file with student names and email addresses.

The Python program reads the CSV file and inserts the information into an SQLite database. I also displayed the records after inserting them.

Database file: database/users.db

## How to run

Run Task 1:

python task1_books_api.py

Start the student scores API:

python score_api_server.py

Open another terminal and run:

python task2_student_scores.py

Run Task 3:

python task3_csv_sqlite.py

## What I learned

While doing these tasks, I practised working with APIs, JSON data, SQL queries, CSV files and Python functions. I also learned how to create and use SQLite databases.
