import datetime

def handle_input(user_input):
	return user_input.lower()

def decide_action(text):
	if "calculate" in text:
		return "calc"
	elif "date" in text:
		return "date"
	elif "hello" in text:
		return "greet"
	else:
		return "unknown"

def execute(action,text):
	if action == "calc":
		try:
			expr = text.replace("calculate", "").strip()
			return eval(expr)
		except:
			return "INVALID EXPRESSION"
	elif action == "date":
		return str(datetime.datetime.now())
	elif action == "greet":
		return "Hello!"
	else:
		return "UNKNOWN COMMAND"

while True:
	user = input(">>")
	action = decide_action(handle_input(user))
	print(execute(action, user))

