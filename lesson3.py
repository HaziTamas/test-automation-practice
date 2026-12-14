#1
print("1. task")

def check(text):
    try:
        v = float(text)
    except ValueError:
        print("invalid")
    else:
        print("valid", v)
    finally:
        print("checked")

check("12.4")
check("12,4")

#2 
print("2. task")

def parse_voltage(text):
    text = text.rstrip("V")
    try:
        v = float(text)
    except ValueError:
        return None
    else:
        return v

a = parse_voltage("11.2V")
b = parse_voltage("12V")
c = parse_voltage("abcV")

print(a)
print(b)
print(c)

#3 Safe
print("3. Task")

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


print(count_errors("bench.log"))
print(count_errors("nope.log"))

#4 Split
