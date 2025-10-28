from tkinter import *
from deep_translator import GoogleTranslator

# Create main window
root = Tk()
root.title("Language Translator")
root.geometry("800x400")
root.config(bg="#f0f0f0")
root.resizable(False, False)

# Language dictionary
language = {
    "bangla": "Bangla",
    "english": "English",
    "korean": "Korean",
    "french": "French",
    "german": "German",
    "hebrew": "Hebrew",
    "hindi": "Hindi",
    "italian": "Italian",
    "japanese": "Japanese",
    "latin": "Latin",
    "malay": "Malay",
    "nepali": "Nepali",
    "russian": "Russian",
    "arabic": "Arabic",
    "chinese": "Chinese",
    "spanish": "Spanish",
    "bhojpuri":"Bhojpuri"
}

# Function to translate text
def translate_text():
    input_text = text_input.get("1.0", END).strip()
    dest_lang = language_code.get()

    if not input_text:
        result_label.config(text="Please enter text to translate!", fg="red")
        return

    try:
        translated_text = GoogleTranslator(source='auto', target=dest_lang).translate(input_text)
        text_output.delete("1.0", END)
        text_output.insert(END, translated_text)
        result_label.config(text=f"Translated to {language[dest_lang]}", fg="green")
        pronunciation_label.config(text="")
    except Exception as e:
        result_label.config(text="Error occurred during translation!", fg="red")
        pronunciation_label.config(text=str(e), fg="red")

# Heading
Label(root, text="🌐 Google Translator", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#333").pack(pady=10)

# Frame for input/output text boxes
frame = Frame(root, bg="#f0f0f0")
frame.pack(pady=10)

# Input text
Label(frame, text="Enter Text:", font=("Arial", 12, "bold"), bg="#f0f0f0").grid(row=0, column=0, sticky="w")
text_input = Text(frame, width=35, height=7, font=("Arial", 12))
text_input.grid(row=1, column=0, padx=10, pady=5)

# Output text
Label(frame, text="Translated Text:", font=("Arial", 12, "bold"), bg="#f0f0f0").grid(row=0, column=1, sticky="w")
text_output = Text(frame, width=35, height=7, font=("Arial", 12))
text_output.grid(row=1, column=1, padx=10, pady=5)

# Language selection dropdown
Label(root, text="Select Target Language:", font=("Arial", 12, "bold"), bg="#f0f0f0").pack()
language_code = StringVar()
language_code.set("en")  # default: English

lang_menu = OptionMenu(root, language_code, *language.keys())
lang_menu.config(font=("Arial", 12))
lang_menu.pack(pady=5)

# Translate button
Button(root, text="Translate", font=("Arial", 14, "bold"), bg="#0078D7", fg="white",
       width=15, command=translate_text).pack(pady=10)

# Result labels
result_label = Label(root, text="", font=("Arial", 12, "italic"), bg="#f0f0f0")
result_label.pack()

pronunciation_label = Label(root, text="", font=("Arial", 12), bg="#f0f0f0")
pronunciation_label.pack()

# Run app
root.mainloop()
