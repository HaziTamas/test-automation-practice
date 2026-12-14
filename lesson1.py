voltage = 12.4        # float
count = 3             # int
name = "ECU_1"        # str
passed = True         # bool
print(type(voltage))  # <class 'float'>

s = "python"
s[0]       # 'p'
s[-1]      # 'n'   (negative counts from the end)
s[0:3]     # 'pyt'
s[::-1]    # 'nohtyp'  (step -1 = reverse)
"th" in s  # True
s.upper()  # 'PYTHON'
"a b c".split()          # ['a', 'b', 'c']
f"Name: {s}, len {len(s)}"  # f-string: put variables in text

v = [12.1, 11.8, 12.4]
v.append(13.0)    # add to end
v[0]              # 12.1
len(v), max(v), min(v), sum(v)
sorted(v)         # new sorted list

status = {"ECU_1": "OK", "ECU_2": "FAIL"}
status["ECU_3"] = "OK"          # add or update
status["ECU_1"]                 # 'OK'
status.get("ECU_9", "MISSING")  # 'MISSING', no crash
for ecu, st in status.items():
    print(ecu, st)


# exercises
#1. Strings

line = "2026-12-11 18:02:11 ERROR CAN timeout on ECU_3"

print(line[0:10])
print("ERROR" in line)
print(line.split()[-1])
print(line.lower())

#2. Lists

voltages = [12.1, 11.8, 12.4, 13.9, 11.2, 12.0]
above12 = 0

print(max(voltages), min(voltages), round(sum(voltages)/len(voltages), 2) )

for x in voltages:
    if x > 12.0:
        above12 += 1

print(above12)

#3. Dicts

results = {}

results["test_power"] = "PASS"
results["test_can"] = "FAIL"
results["test_lin"] = "PASS"

print(results.get("test_eth", "NOT RUN"))

for test, result in results.items():
    if result == "FAIL":
        print(test)

#4 Combined

logs = [
    "INFO boot ok",
    "ERROR CAN timeout",
    "WARNING voltage low",
    "ERROR LIN no response",
    "INFO test done",
]

counts = {}

for line in logs:
    level = line.split()[0]                    
    counts[level] = counts.get(level, 0) + 1   
print(counts)
