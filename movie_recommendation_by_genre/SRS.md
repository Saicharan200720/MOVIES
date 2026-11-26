# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)
## Project: Movie Recommendation by Genre
**Version:** 1.0  
**Application type:** Python-based web application  
**Prepared for:** Academic / Hackathon Project

## 1. Introduction
### 1.1 Purpose
This document specifies the functional and non-functional requirements for Movie Recommendation by Genre. The system helps users discover movies by selecting a genre and optionally setting a minimum rating. It also provides catalogue management, search, local persistence, and summary analytics.

### 1.2 Scope
The application is a local web application developed with Python Flask. Users access it through a web browser. Movie records are stored locally in JSON, with CSV synchronization for import and export. Recommendations are generated from the local dataset; an external movie API is not required.

### 1.3 Intended Audience
- Students and project evaluators
- Users who want to discover movies by genre
- Developers who maintain or extend the application

### 1.4 Definitions
- **Genre:** A movie category such as Action, Comedy, Drama, or Sci-Fi.
- **Recommendation:** A movie returned because it matches the selected genre and rating filter.
- **Catalogue:** The set of movie records stored by the application.
- **CSV:** Comma-separated values file.
- **JSON:** JavaScript Object Notation data file.

## 2. Overall Description
### 2.1 Product Perspective
The product is a standalone, browser-based application. Flask handles HTTP requests and business logic. HTML templates, CSS, and JavaScript provide the user interface. JSON is the primary persistent store; CSV is used for data exchange and backup.

### 2.2 Product Functions
1. Display the movie catalogue.
2. Filter movies by genre.
3. Search by title or description.
4. Recommend movies matching a selected genre.
5. Apply an optional minimum rating.
6. Display details for an individual movie.
7. Add a movie after validating user input.
8. Import valid movie rows from CSV.
9. Export the catalogue to CSV.
10. Display summary statistics and a genre distribution chart.

### 2.3 User Classes
- **General user:** Browses, searches, filters, and receives recommendations.
- **Catalogue contributor:** Adds movie records and imports CSV data.
- **Evaluator / administrator:** Reviews analytics and verifies storage and application behavior.

### 2.4 Operating Environment
- Operating system: Windows, macOS, or Linux
- Python: 3.10+
- Browser: Current Chrome, Firefox, Edge, or Safari
- Runtime: Local Flask development server
- Dependencies: Flask and Matplotlib

### 2.5 Constraints
- Recommendations are limited to records in the local dataset.
- Internet access is not needed for core recommendation functionality.
- The starter dataset is illustrative and contains 36 sample records.
- The application is intended as a student/demo project, not a production streaming platform.

### 2.6 Assumptions and Dependencies
- Python and pip are installed.
- The user can run commands in a terminal.
- The application process has read/write permission for the project data directory.
- Flask and Matplotlib can be installed from the requirements file.

## 3. Functional Requirements
### FR-01: View Catalogue
The system shall display stored movies with title, genre, year, rating, duration, and a short description.

### FR-02: Genre Filtering
The system shall allow a user to select a genre and display only movies belonging to that genre.

### FR-03: Search
The system shall allow keyword search across movie titles and descriptions.

### FR-04: Recommendation
The system shall accept a selected genre and return all matching movies. Results shall be ordered by rating from highest to lowest.

### FR-05: Minimum Rating
The system shall optionally filter recommendations using a minimum rating from 0 to 10.

### FR-06: Movie Details
The system shall display the full stored details of a selected movie.

### FR-07: Add Movie
The system shall accept a new movie record and validate all required fields before saving it.

### FR-08: Input Validation
The system shall reject blank titles and descriptions, unsupported genres, invalid numeric values, years outside 1888–2100, ratings outside 0–10, and durations outside 1–600 minutes. Errors shall be shown without crashing the application.

### FR-09: Local Persistence
The system shall store movie records in `data/movies.json` and synchronize `data/movies.csv` after a successful save.

### FR-10: CSV Import
The system shall accept a CSV upload, validate each row, save valid records, and skip invalid rows without terminating the import process.

### FR-11: CSV Export
The system shall provide a downloadable CSV file containing the movie catalogue.

### FR-12: Analytics
The system shall calculate total movie count, number of represented genres, average rating, genre-wise movie counts, and top-rated movies.

### FR-13: Visualization
The system shall generate a Matplotlib bar chart showing the number of movies in each genre.

### FR-14: Missing or Invalid Data File
If the JSON data file is missing, malformed, or has an unexpected top-level structure, the system shall initialize an empty catalogue rather than exposing a raw parsing exception to the user.

## 4. External Interface Requirements
### 4.1 User Interface
The interface shall provide:
- Home / movie catalogue page
- Genre recommendation page
- Add movie form
- Movie details page
- Analytics page
- CSV import and export controls

The design shall be responsive and usable on desktop and mobile screen sizes.

### 4.2 Software Interfaces
- Flask: HTTP routing and server-side rendering
- JSON: primary local data storage
- CSV: import/export format
- Matplotlib: chart generation
- Browser: client interface

### 4.3 Communication Interfaces
The browser communicates with the Flask application over HTTP on the local machine, normally at `http://127.0.0.1:5000`.

## 5. Non-Functional Requirements
### NFR-01 Usability
Navigation and forms shall be simple, consistent, and understandable to a beginner.

### NFR-02 Performance
For a small local dataset of approximately 30–50 records, catalogue filtering and recommendation results should appear within a few seconds on a typical student computer.

### NFR-03 Reliability
Invalid form inputs and invalid CSV rows shall be handled gracefully. The application shall not intentionally terminate because of a user input error.

### NFR-04 Data Persistence
Successfully added records shall remain available after the Flask application is restarted.

### NFR-05 Maintainability
The code shall use clear functions for loading, saving, validating, filtering, and reporting.

### NFR-06 Portability
The application shall run on common operating systems that support Python 3.10+.

### NFR-07 Security
The application shall validate inputs on the server. Before public deployment, the developer must configure a strong secret key, disable debug mode, restrict uploads, and use a production server.

## 6. Data Requirements
### 6.1 Movie Record
Each movie record contains:
- `id`: unique integer identifier
- `title`: movie title
- `genre`: supported category
- `year`: release year
- `rating`: numeric score from 0 to 10
- `duration`: runtime in minutes
- `description`: short synopsis
- `language`: movie language

### 6.2 Supported Genres
Action, Adventure, Animation, Comedy, Drama, Horror, Romance, Sci-Fi, Thriller.

### 6.3 Storage
- Primary file: `data/movies.json`
- Exchange file: `data/movies.csv`
- Chart output: `static/genre_chart.png`

## 7. Use Case Summary
### UC-01: Get Movie Recommendations
**Actor:** General user  
**Precondition:** The application is running and movie records exist.  
**Main flow:** Open Recommend → select genre → optionally select minimum rating → submit → view ranked matching movies.  
**Alternative flow:** If no records match, display a helpful no-results message.  
**Postcondition:** Matching recommendations are displayed.

### UC-02: Add a Movie
**Actor:** Catalogue contributor  
**Main flow:** Open Add Movie → enter details → submit → validate → assign ID → save JSON and CSV → show success message.  
**Alternative flow:** If validation fails, show the relevant error and retain the form page.  
**Postcondition:** Valid movie record is stored.

### UC-03: Search Catalogue
**Actor:** General user  
**Main flow:** Enter a keyword → optionally select genre and sort order → submit → view matching movies.  
**Postcondition:** Filtered movie list is displayed.

### UC-04: View Analytics
**Actor:** Evaluator / administrator  
**Main flow:** Open Analytics → calculate summary values → generate chart → display statistics and top-rated movies.  
**Postcondition:** Current catalogue summary is displayed.

## 8. System Architecture
The application follows a simple three-layer structure:
1. **Presentation layer:** HTML templates, CSS, and JavaScript.
2. **Application layer:** Flask routes, validation, recommendation logic, and analytics.
3. **Data layer:** Local JSON and CSV files.

## 9. Acceptance Testing
| Test ID | Test case | Expected result |
|---|---|---|
| AT-01 | Open home page | Catalogue is displayed |
| AT-02 | Select Action genre | Only Action movies are shown |
| AT-03 | Search for a movie title | Matching records are displayed |
| AT-04 | Select genre and minimum rating 8 | Matching movies with rating >= 8 are shown |
| AT-05 | Add a valid movie | Record is saved and appears in catalogue |
| AT-06 | Submit rating 11 | Validation error is displayed |
| AT-07 | Submit blank title | Validation error is displayed |
| AT-08 | Export CSV | CSV download starts |
| AT-09 | Import CSV with valid and invalid rows | Valid rows are imported; invalid rows are skipped |
| AT-10 | Open analytics page | Counts, average rating, top movies, and chart are displayed |
| AT-11 | Restart application after adding a movie | Added record remains stored |
| AT-12 | Remove or corrupt JSON file and restart | Application initializes an empty catalogue |

## 10. Future Enhancements
- User registration and login
- Favorite / watchlist feature
- Multiple genre selection
- Recommendation based on user ratings and viewing history
- External movie database API integration
- Database migration to SQLite or PostgreSQL
- Pagination and advanced filtering

## 11. Conclusion
Movie Recommendation by Genre provides a simple and maintainable way to discover movies from a local dataset. It combines genre-based recommendation logic, validated catalogue management, persistent storage, search, CSV exchange, and visual analytics in a Python web application.