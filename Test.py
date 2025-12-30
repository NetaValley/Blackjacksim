import tkinter as tk

def get_text_content():
    """Function to retrieve text from the textbox."""
    # Retrieve text from line 1, character 0 to the end, removing the extra newline character
    user_input = T.get("1.0", 'end-1c') 
    print("User Input:", user_input)

root = tk.Tk()
root.title("Tkinter Text Box Demo")

# Create a Label
l = tk.Label(root, text="Enter text below:")
l.pack()

# Create Text widget (textbox)
T = tk.Text(root, height=5, width=50) # Height in lines, width in characters
T.pack()

# Optional: Insert default text
initial_quote = "To be, or not to be, that is the question..."
T.insert(tk.END, initial_quote) # Inserts text at the very end of the box

# Create a button to process the text
buttonCommit = tk.Button(root, text="Get Text", command=get_text_content)
buttonCommit.pack()

root.mainloop()
