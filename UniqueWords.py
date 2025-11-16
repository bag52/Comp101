import tkinter as tk

unique_words = set()

def add_words():
	text = entry.get().strip().lower()
	words = text.split()

	for word in words:
		unique_words.add(word)

	result.config(text=f"Total unique words: {len(unique_words)}")
	entry.delete(0, tk.END)

	return

root = tk.Tk()
root.title("Unique Word Collector")

prompt = tk.Label(root, text="Paste a paragraph here")
entry = tk.Entry(root, width=50)

prompt.pack()
entry.pack()

enter_button = tk.Button(root, text="Add Words", command=add_words)
result = tk.Label(root, text="")

enter_button.pack()
result.pack()

root.mainloop()
