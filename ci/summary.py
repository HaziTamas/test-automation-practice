import xml.etree.ElementTree as ET

root = ET.parse("report.xml").getroot()
suite = next(root.iter("testsuite"))

# 1. read the four numbers and convert them to int
tests = int(suite.get("tests"))
failures = int(suite.get("failures"))
errors = int(suite.get("errors"))
skipped = int(suite.get("skipped"))

# 2. calculate passed
passed = tests - failures - errors - skipped

# 3. print the heading and the table
print("### Test results")
print("| Total | Passed | Failed | Errors | Skipped |")
print("|---|---|---|---|---|")
print(f"| {tests} | {passed} | {failures} | {errors} | {skipped} |")

# 4. list the failed tests, only if there are any
if failures > 0 or errors > 0:
    print()                       # an empty line, so Markdown starts a new block
    print("**Failed tests:**")
    for case in suite.iter("testcase"):
        if case.find("failure") is not None or case.find("error") is not None:
            print(f"- {case.get('name')}")