try:
    with open('sample.log','r',encoding='utf-8') as source_file:
        with open('error_report.txt','w', encoding='utf-8') as report_file:
            for line in source_file:
                if 'ERROR' in line:
                    report_file.write(line)
                    print(f"[+] Error found and logged: {line.strip()}")
    print("\nAnalysis complete! 'error_report.txt' has been created successfully.")
except FileNotFoundError:
    print("'sample.log' not found!")
except Exception as e:
    print(f"\n[!] An unexpected error occurred: {e}")