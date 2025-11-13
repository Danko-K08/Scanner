def load_rules(path_to_rules):
    with open(path_to_rules, "r") as file:
        data = file.read()
        rules = data.split("|") # Правила подавати через знака |
    return rules

def scan_file(path_to_file, rules):
    suspicious_lines = []
    with open(path_to_file, "rb") as test_file:
        content = test_file.read()
        for suspicious in rules:
            pos = content.find(suspicious)
            if pos != -1:
                suspicious_lines += suspicious
    return suspicious_lines