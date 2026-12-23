# Student List App

Flask + SQLite app for DevOps practice.

## Run
    pip install -r requirements.txt
    flask run

## Test
    python -m pytest

## Docker
    docker build -t student-app .
    docker run -p 5000:5000 -v student-data:/data student-app
