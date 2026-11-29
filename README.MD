# Python Assignment Projects

This repository has three small Python projects. Each project has its own folder, code, and README.

## Projects


1 . API Data Retrieval and Storage | Fetches books from a REST API, saves them in SQLite, and shows them in a table `api_data_retrieval_storage/` 
2 . CSV Data Import to a Database | Reads customer data from a CSV file and saves it in SQLite without duplicates
`csv_data_import/` 
3 . Data Processing and Visualization | Fetches student scores from an API, finds the averages, and draws a bar chart `student_score_data_visualization/` 

## Tools Used

- Python 3.9 or newer
- `requests`, `python-dotenv` (API calls and settings)
- `sqlite3` and `csv` (built into Python)
- `pandas`, `matplotlib` (data work and charts)

## How to Run

1. Open the project folder you want, for example:

   ```
   cd api_data_retrieval_storage
   ```

2. Install the packages:

   ```
   pip install -r requirements.txt
   ```

3. Create a `.env` file (see `.env.example` in the folder).

4. Run the main file:

   Commands for each Project

   1 . `python store_data.py` 
   2 . `python users_data.py` 
   3 .`python student_score.py` 

## Notes

- Each project writes a `.log` file when it runs.
- `.env`, `.db`, and `.log` files are not uploaded to GitHub (see `.gitignore`).