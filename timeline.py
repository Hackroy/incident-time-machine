with open("sample.log") as file:
    lines = file.read().splitlines()

for line in sorted(lines):
    if "ERROR" in line:        # line mein ERROR hai?
        print("🔴", line)
    elif "WARN" in line:       # nahi to WARN hai?
        print("🟡", line)
    else:                      # baaki sab normal
        print("  ", line)