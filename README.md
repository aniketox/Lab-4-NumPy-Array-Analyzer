# Lab 4 – FPL20: Pandas Filtering and Sorting

## Description
This Python program reads student records and stores them in a Pandas DataFrame.
Each record contains a name, marks, and attendance percentage.

A student is eligible when:
- Marks are at least 60.
- Attendance is at least 75.

The program filters eligible students, sorts them by marks in descending order,
uses alphabetical name order to break ties, and displays the eligible records
and total eligible count. If nobody qualifies, it displays `No Eligible Students`.

## Requirements
Python 3 and Pandas.

Install Pandas:
```bash
pip install pandas
```

## Run
```bash
python pandas_filter.py
```

## Input format
- First line: number of students (`n`)
- Next `n` lines: `name marks attendance`

Names contain no spaces. Marks and attendance are integers from 0 to 100.

## Sample runs
See `sample_outputs.txt` for three sample input/output pairs covering eligible
students, no eligible students, and tied marks.
