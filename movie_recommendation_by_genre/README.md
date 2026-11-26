# CineMatch — Movie Recommendation by Genre

A beginner-friendly Python Flask web application for recommending movies by genre from a local dataset.

## Features
- Browse movies and filter by genre.
- Search by movie title or description.
- Recommend movies by selected genre and minimum rating.
- View movie details.
- Add movies with server-side validation.
- Store data locally in JSON and automatically synchronize CSV.
- Import valid rows from a CSV file and skip invalid rows.
- Export the catalogue as CSV.
- Analytics dashboard with total movies, genre counts, average rating, top-rated movies, and a Matplotlib chart.

## Requirements
- Python 3.10 or newer
- pip

## Run on Windows
1. Extract the ZIP file.
2. Open Command Prompt in the `movie_recommendation_by_genre` folder.
3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
4. Activate it:
   ```bash
   venv\Scripts\activate
   ```
5. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
6. Start the app:
   ```bash
   python app.py
   ```
7. Open `http://127.0.0.1:5000` in your browser.

## Run on macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```
Then open `http://127.0.0.1:5000`.

## Project structure
```text
movie_recommendation_by_genre/
├── app.py
├── requirements.txt
├── README.md
├── SRS.md
├── data/
│   ├── movies.json
│   └── movies.csv
├── reports/
├── static/
│   ├── css/style.css
│   └── js/main.js
└── templates/
    ├── base.html
    ├── index.html
    ├── recommend.html
    ├── add.html
    ├── detail.html
    └── analytics.html
```

## Main recommendation logic
1. Read the selected genre and optional minimum rating.
2. Load movie records from `data/movies.json`.
3. Filter records where the genre matches and rating is at least the selected threshold.
4. Sort matching records by rating in descending order.
5. Display the results.

## Data validation rules
- Title: required, maximum 100 characters.
- Genre: must be one of the supported genres.
- Year: 1888–2100.
- Rating: 0–10.
- Duration: 1–600 minutes.
- Description: required.
- CSV import: invalid rows are skipped; valid rows are saved.

## Notes
- This is an academic/demo application. The starter catalogue contains 36 sample movies.
- The application uses a local dataset and does not require a third-party movie API or internet access to recommend movies.
- For deployment, set a secure `FLASK_SECRET_KEY`, disable debug mode, and use a production WSGI server.