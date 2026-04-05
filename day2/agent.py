from tools import calculator, weather, summarize

def decide_tool(query):
	if "calculate" in query:
		return "calc"
	elif "weather" in query:
		return "weather"
	elif " summarize" in query:
		return "summarize"
	return None

while True:
	q = input(">> ").lower()

	tool = decide_tool(q)

	if tool == "calc":
		print(calculator(q.replace("calculate", "")))
	elif tool == "weather":
		print(weather("NAGPUR"))
	elif tool == "summarize":
		print(summarize(q))
	else:
		print("DONT KNOW") 
