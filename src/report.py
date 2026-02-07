def generate_report(idx, status, reasons):
    print("\n---------------------------")
    print(f"Geometry #{idx}")
    print(f"Status: {status}")
    for r in reasons:
        print(f"- {r}")
