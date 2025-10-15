# Simple Log Analyzer

## Description

This is a simple Python script designed to read through a log file (`sample.log`), identify lines containing the keyword "ERROR", and write these lines into a separate report file (`error_report.txt`).

This project serves as a basic example of file I/O operations and string searching in Python, a fundamental skill for cybersecurity automation and log analysis.

## How to Use

1.  Make sure you have Python installed on your system.
2.  Place the `log_analyzer.py` script and your log file (named `sample.log`) in the same directory.
3.  Open your terminal or command prompt.
4.  Navigate to the directory where the files are located.
5.  Run the script using the following command:

    ```bash
    python log_analyzer.py
    ```

## Output

After running the script, a new file named `error_report.txt` will be created in the same directory. This file will contain only the lines from `sample.log` that include the word "ERROR".

