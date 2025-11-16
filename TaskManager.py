import tkinter as tk

task = []

##functions here
def addTask(e = None): #set a default value for the event if no arg is passed in (like when the button is being clicked.)
	taskText = entry.get().strip()

	if taskText == "": 
		return
	
	#(anchor aligns text to left. by default all text is aligned centre)
	taskLabel = tk.Label(taskFrame, text=taskText, anchor='w')
	taskLabel.pack(fill='x', pady="2")

	taskInfo = {'label': taskLabel, "done": False}

	#'event' is a parameter for the lambda event that will be filed with the mouse click event info
	taskLabel.bind("<Button-1>", lambda event: toggleTask(taskInfo))

	entry.delete(0, tk.END)

	return

def toggleTask(taskInfo):
	taskLabel = taskInfo["label"]

	if taskInfo["done"]:
		taskLabel.config(fg="black", font=("TkDefaultFont", 10, "normal"))
		taskInfo["done"] = False
	else:
		taskLabel.config(fg="grey", font=("TkDefaultFont", 10, "overstrike"))
		taskInfo["done"] = True


##interface stuffs here
root = tk.Tk()
root.title("Simple Task List")
root.geometry("500x500+200+200")

#create frames
inputFrame = tk.Frame(root)
taskFrame = tk.Frame(root)

inputFrame.pack()
taskFrame.pack(padx=10, fill='x')

#create widgets
entry = tk.Entry(inputFrame, width=35)
addButton = tk.Button(inputFrame, text="Add Task", command=addTask)
entry.focus()

entry.grid(row=0, column=0)
addButton.grid(row=0, column=1, padx=5)

entry.bind("<Return>", addTask)


##END --- runs program
root.mainloop()