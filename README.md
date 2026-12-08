# Student Performance Analytics System

A Python-based student performance analytics application that manages student records, analyzes academic grades, and generates statistical visualizations using NumPy, Pandas, and Matplotlib.

## Features

- **Student Management:** Store and organize student information using Python dictionaries and lists.
- **JSON Data Persistence:** Save and load student records using JSON serialization.
- **Grade Statistics:** Analyze grade distributions using `Counter`, group students using `defaultdict`, and manage recent records using `deque`.
- **NumPy Analysis:** Calculate student averages, subject averages, highest grades, and passing student counts using vectorized operations.
- **Pandas Analysis:** Load CSV datasets, filter students, calculate averages, identify top-performing students, and perform grouped analysis.
- **Data Cleaning:** Handle missing values, rename columns, sort records, and prepare datasets for analysis.
- **Data Visualization:** Generate bar charts, histograms, and pie charts using Matplotlib.
- **Automated Testing:** Validate application functionality using pytest.

## Technologies

- Python 3
- NumPy
- Pandas
- Matplotlib
- pytest
- JSON
- CSV

## Project Structure

```text
student-performance/
├── data/
│   ├── students.json
│   └── grades.csv
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── student_manager.py
│   ├── data_loader.py
│   ├── statistics.py
│   ├── json_utils.py
│   ├── numpy_analysis.py
│   ├── pandas_analysis.py
│   ├── data_cleaning.py
│   └── visualization.py
├── tests/
│   ├── test_numpy_analysis.py
│   ├── test_pandas_analysis.py
│   ├── test_data_cleaning.py
│   └── test_visualization.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/alaeddinedaly/students-performance-analytics.git
cd students-performance-analytics
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application from the project root:

```bash
python -m src.main
```

The application provides an interactive command-line menu with the following options:

1. Display student records.
2. Display grade statistics.
3. Analyze grades using NumPy.
4. Analyze grades using Pandas.
5. Generate visualizations.
6. Save student data.
7. Exit.

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

**Current test results:** 29 tests passed.

## Learning Objectives

This project was developed to practice and consolidate:

- Python data structures and collections.
- Functions and modular programming.
- File handling and JSON serialization.
- NumPy arrays, indexing, aggregation, and vectorization.
- Pandas DataFrames, filtering, sorting, and GroupBy operations.
- Data cleaning and preprocessing.
- Statistical analysis and data visualization.
- Automated testing with pytest.

---

**Status:** Completed  
**Project type:** Educational / Data Analysis  
**Language:** Python
