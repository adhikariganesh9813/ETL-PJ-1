# ETL Project 1

A simple Python ETL pipeline that combines data from multiple file formats, transforms units, and writes a consolidated output file.

## What This Project Does

- Extracts person data (`name`, `height`, `weight`) from:
- CSV files
- JSON files (newline-delimited JSON)
- XML files
- Transforms:
- `height` from inches to meters
- `weight` from pounds to kilograms
- Loads transformed data into `transformed_data.csv`
- Logs ETL progress to `log_file.txt`

## Project Structure

- `etl_code.py`: Main ETL script
- `source1.csv`, `source2.csv`, `source3.csv`: CSV input files
- `source1.json`, `source2.json`, `source3.json`: JSON input files
- `source1.xml`, `source2.xml`, `source3.xml`: XML input files
- `transformed_data.csv`: ETL output
- `log_file.txt`: Run logs

## Requirements

- Python 3.x
- `pandas`

Install dependency:

```bash
pip install pandas
```

## Run

From the project directory:

```bash
python3 etl_code.py
```

## Notes

- The script currently scans source files located in the same directory as `etl_code.py`.
- Output and logs are generated in the working directory where the script runs.
