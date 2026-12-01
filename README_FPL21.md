# Lab 4 – FPL21: Missing-Value Cleaning and Group Summary

## Description
This program reads category-value records into a Pandas DataFrame. The text
`NA` is converted to a missing numeric value. Each missing value is replaced
with the mean of the available values in its category.

The program reports the number of values filled, prints each category's final
average in alphabetical order to two decimal places, and saves the cleaned
records to `cleaned_data.csv`.

## Requirements
Python 3 and Pandas.

Install Pandas:
```bash
pip install pandas
```

## Run
```bash
python missing_value_cleaning.py
```

## Input format
- First line: number of records (`n`)
- Next `n` lines: `category value`

Each category has at least one non-missing value.

## Generated CSV
`cleaned_data.csv` is included as a generated example for Sample 1.
Running the program creates or overwrites this file using the input provided.

## Sample runs
See `FPL21_sample_outputs.txt` for three sample input/output pairs, including
a test with no missing values.
