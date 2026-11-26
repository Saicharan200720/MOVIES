from flask import Flask, render_template, request, redirect, url_for, flash, send_file, jsonify
from pathlib import Path
import json, csv, io
from collections import Counter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
JSON_FILE = DATA / "movies.json"
CSV_FILE = DATA / "movies.csv"
GENRES = ["Action", "Adventure", "Animation", "Comedy", "Drama", "Horror", "Romance", "Sci-Fi", "Thriller"]

def load_movies():
    DATA.mkdir(exist_ok=True)
    try:
        with JSON_FILE.open(encoding="utf-8") as f:
            records = json.load(f)
        if not isinstance(records, list):
            raise ValueError("Movie data must be a list.")
        return records
    except (FileNotFoundError, json.JSONDecodeError, ValueError):
        records = []
        save_movies(records)
        return records

def save_movies(records):
    DATA.mkdir(exist_ok=True)
    with JSON_FILE.open("w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    fields = ["id", "title", "genre", "year", "rating", "duration", "description", "language"]
    with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

def validate_movie(form):
    title = form.get("title", "").strip()
    genre = form.get("genre", "").strip()
    description = form.get("description", "").strip()
    language = form.get("language", "English").strip() or "English"
    try:
        year = int(form.get("year", ""))
        rating = float(form.get("rating", ""))
        duration = int(form.get("duration", ""))
    except (TypeError, ValueError):
        raise ValueError("Year, rating and duration must be valid numbers.")
    if not title or len(title) > 100:
        raise ValueError("Title is required and must be under 100 characters.")
    if genre not in GENRES:
        raise ValueError("Please choose a valid genre.")
    if not 1888 <= year <= 2100:
        raise ValueError("Year must be between 1888 and 2100.")
    if not 0 <= rating <= 10:
        raise ValueError("Rating must be between 0 and 10.")
    if not 1 <= duration <= 600:
        raise ValueError("Duration must be between 1 and 600 minutes.")
    if not description:
        raise ValueError("Description is required.")
    return {"title": title, "genre": genre, "year": year, "rating": round(rating, 1),
            "duration": duration, "description": description, "language": language}

@app.route("/")
def index():
    records = load_movies()
    selected = request.args.get("genre", "")
    sort = request.args.get("sort", "rating")
    query = request.args.get("q", "").strip().lower()
    filtered = records
    if selected in GENRES:
        filtered = [m for m in filtered if m["genre"] == selected]
    if query:
        filtered = [m for m in filtered if query in m["title"].lower() or query in m["description"].lower()]
    if sort == "year":
        filtered.sort(key=lambda m: m["year"], reverse=True)
    elif sort == "title":
        filtered.sort(key=lambda m: m["title"].lower())
    else:
        filtered.sort(key=lambda m: float(m["rating"]), reverse=True)
    featured = sorted(records, key=lambda m: float(m["rating"]), reverse=True)[:3]
    return render_template("index.html", movies=filtered, genres=GENRES, selected=selected,
                           query=request.args.get("q", ""), sort=sort, featured=featured)

@app.route("/movie/<int:movie_id>")
def movie_detail(movie_id):
    movie = next((m for m in load_movies() if int(m["id"]) == movie_id), None)
    if not movie:
        flash("Movie not found.", "error")
        return redirect(url_for("index"))
    return render_template("detail.html", movie=movie)

@app.route("/add", methods=["GET", "POST"])
def add_movie():
    if request.method == "POST":
        try:
            data = validate_movie(request.form)
            records = load_movies()
            data["id"] = max([int(m["id"]) for m in records], default=0) + 1
            records.append(data)
            save_movies(records)
            flash("Movie added successfully.", "success")
            return redirect(url_for("index"))
        except ValueError as e:
            flash(str(e), "error")
    return render_template("add.html", genres=GENRES)

@app.route("/recommend")
def recommend():
    genre = request.args.get("genre", "")
    minimum = request.args.get("min_rating", "0")
    try:
        minimum = float(minimum)
        if not 0 <= minimum <= 10:
            raise ValueError
    except ValueError:
        minimum = 0
        flash("Invalid rating filter; showing all ratings.", "error")
    results = [m for m in load_movies() if m["genre"] == genre and float(m["rating"]) >= minimum]
    results.sort(key=lambda m: float(m["rating"]), reverse=True)
    return render_template("recommend.html", movies=results, genres=GENRES, selected=genre, minimum=minimum)

@app.route("/analytics")
def analytics():
    records = load_movies()
    genre_counts = Counter(m["genre"] for m in records)
    average = round(sum(float(m["rating"]) for m in records) / len(records), 2) if records else 0
    top = sorted(records, key=lambda m: float(m["rating"]), reverse=True)[:5]
    chart_path = ROOT / "static" / "genre_chart.png"
    if genre_counts:
        plt.figure(figsize=(8, 4))
        plt.bar(list(genre_counts.keys()), list(genre_counts.values()))
        plt.title("Movies by Genre")
        plt.xlabel("Genre")
        plt.ylabel("Number of movies")
        plt.xticks(rotation=25, ha="right")
        plt.tight_layout()
        plt.savefig(chart_path)
        plt.close()
    return render_template("analytics.html", total=len(records), average=average,
                           genre_counts=dict(genre_counts), top=top, chart_exists=bool(genre_counts))

@app.route("/export/csv")
def export_csv():
    if not CSV_FILE.exists():
        save_movies(load_movies())
    return send_file(CSV_FILE, as_attachment=True, download_name="movie_catalogue.csv")

@app.route("/import", methods=["POST"])
def import_csv():
    file = request.files.get("file")
    if not file or not file.filename.lower().endswith(".csv"):
        flash("Please select a CSV file.", "error")
        return redirect(url_for("index"))
    try:
        text = io.StringIO(file.stream.read().decode("utf-8-sig"))
        reader = csv.DictReader(text)
        existing = load_movies()
        next_id = max([int(m["id"]) for m in existing], default=0) + 1
        added = 0
        for row in reader:
            try:
                item = validate_movie(row)
                item["id"] = next_id
                existing.append(item)
                next_id += 1
                added += 1
            except (ValueError, TypeError):
                continue
        save_movies(existing)
        flash(f"Imported {added} valid movie(s). Invalid rows were skipped.", "success")
    except Exception:
        flash("Could not read this CSV file. Check its format and try again.", "error")
    return redirect(url_for("index"))

@app.route("/api/genres")
def api_genres():
    records = load_movies()
    return jsonify({g: sum(1 for m in records if m["genre"] == g) for g in GENRES})

if __name__ == "__main__":
    if not JSON_FILE.exists():
        save_movies([])
    app.run(debug=True)
    