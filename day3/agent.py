def decide_tool(q):
    if "calculate" in q:
        return "calculator"
    elif "weather" in q:
        return "weather"
    else:
        return "summarize"

while True:
    q = input(">> ")
    tool = decide_tool(q)

    print("Selected tool:", tool)
