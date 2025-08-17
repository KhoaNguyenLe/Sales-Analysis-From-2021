# Sales Analysis with SQLite

This Python script provides a `Search` class to analyze sales data stored in a SQLite database (`sales.sqlite`).  
It can calculate department totals, sales over date ranges, and identify top buyers.

---

## Project Structure

- **sales_analysis.py** → Contains the `Search` class for querying sales data  
- **sales.sqlite** → SQLite database with tables:
  - `SALES` → contains sales records
  - `BUYERS` → contains buyer information

---

### Class: `Search`

Connects to `sales.sqlite` and provides methods to query sales information.

### Methods:

- **`department_total(dept)`**  
  Returns the total amount of sales for the given department.

- **`department_total_bydate(dept, date)`**  
  Returns the total sales for a given department **on a specific date**.  
  - `date` format: `"YYYY-MM-DD"`

- **`country_count_date_range(country, start_date, end_date)`**  
  Returns the **total sales** for buyers in a specific country within a date range.  
  - `start_date` and `end_date` format: `"YYYY-MM-DD"`

- **`biggest_spender()`**  
  Returns the first and last name of the buyer with the **highest total spending** across all departments.

- **`biggest_spenders(how_many, department)`**  
  Returns a list of the top `how_many` buyers for a specific department, including their total spent.  
  - Example output: `[('Alice', 'Smith', 1234.56), ('Bob', 'Jones', 987.65)]`

---

## Requirements

- Python 3.x  
- SQLite3 (comes with standard Python library)  
- `sales.sqlite` database file must exist in the same directory as the script  

---

## 📦 Installation / Setup

1. Make sure Python 3.x is installed:  
```bash

python --version
