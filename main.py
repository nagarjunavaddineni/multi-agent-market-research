from workflow import app

topic = input("Enter topic: ")

result = app.invoke({
    "topic": topic,
    "research": "",
    "plan": "",
    "report": "",
    "final_report": ""
})

print(result["final_report"])