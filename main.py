from scanner import load_rules, scan_file

rules = "rules.txt"
malware = "some_malware.exe"

result = scan_file(malware, load_rules(rules))

if bool(result) == False:
    print("Файл чистий")
else:
    print(f"Файл заражений, сигнатури - {result}")