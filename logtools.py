def parse_voltage(text):
    text = text.strip()
    text = text.rstrip("Vv")
    try:
        v = float(text)
    except ValueError:
        return None
    else:
        return v

def count_levels(lines):
    counts = {}
    for line in lines:
        level = line.split()[2]                    
        counts[level] = counts.get(level, 0) + 1   
    return counts

def count_errors(path):
    count = 0
    try:
        with open(path) as f:
            for line in f:
                if "ERROR" in line:
                    count += 1
        return count
    except FileNotFoundError:
        return None


def write_report(path, report_path):
    total = 0
    with open(path) as f:
        for line in f:
            total += 1                     # count every line

    with open(report_path, "w") as f:
        f.write("Bench report\n")
        f.write(f"Total Lines: {total}\n")
        f.write(f"Errors: {count_errors(path)}\n")

def check_voltage(v, low=11.5, high=14.5):
    if v < 0:
        raise ValueError("Voltage cannot be negative")
    if v < low:
        return "LOW"
    if v > high:
        return "HIGH"
    return "OK"


if __name__ == "__main__":
    print(count_errors("bench.log"))