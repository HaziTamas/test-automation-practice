#1

voltages = [12.1, 11.8, 12.4, 13.9, 11.2, 12.0]

def average(values):
    return round(sum(values) / len(values), 2)

print(average(voltages))

#2

def count_levels(lines):
    counts = {}
    for line in lines:
        level = line.split()[2]                    
        counts[level] = counts.get(level, 0) + 1   
    return counts

#3

def count_errors(path):
    count = 0
    with open(path) as f:
        for line in f:
            if "ERROR" in line:
                count += 1
    return count

print(count_errors("bench.log"))

#4

def write_report(path, report_path):
    total = 0
    with open(path) as f:
        for line in f:
            total += 1                     # count every line

    with open(report_path, "w") as f:
        f.write("Bench report\n")
        f.write(f"Total Lines: {total}\n")
        f.write(f"Errors: {count_errors(path)}\n")

write_report("bench.log", "report.txt")