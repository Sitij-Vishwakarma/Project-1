import threading
import sys
import time
import webbrowser
from wikipedia import wikipedia
from Head.Mouth import speak
from Traning_Modal.Modal import mind

def load_qa_data(file_path):
    qa_dict = {}
    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(":", 1)  # Split only on first colon
            if len(parts) != 2:
                continue
            q, a = parts
            qa_dict[q.strip()] = a.strip()
    return qa_dict

qa_file_path = r"C:\Users\Vishw\OneDrive\Desktop\Edith 1.2\Data\Brain_Data\Qna_Data"
qa_dict = load_qa_data(qa_file_path)

def print_animated_message(message):
    for char in message:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.075)
    print()

def save_qa_data(file_path, qa_dict):
    with open(file_path, "w", encoding="utf-8") as f:
        for q, a in qa_dict.items():
            f.write(f"{q}:{a}\n")

def wiki_search(prompt):
    search_prompt = prompt.replace("jarvis", "").replace("wikipedia", "").strip()
    try:
        wiki_summary = wikipedia.summary(search_prompt, sentences=2)
        animate_thread = threading.Thread(target=print_animated_message, args=(wiki_summary,))
        speak_thread = threading.Thread(target=speak, args=(wiki_summary,))

        animate_thread.start()
        speak_thread.start()

        animate_thread.join()
        speak_thread.join()

        qa_dict[search_prompt] = wiki_summary
        save_qa_data(qa_file_path, qa_dict)

    except wikipedia.exceptions.DisambiguationError as e:
        first_option = e.options[0]
        speak(f"The search term is ambiguous. Searching for {first_option} instead.")
        print(f"Disambiguation error: {e}. Trying: {first_option}")
        wiki_search(first_option)

    except wikipedia.exceptions.PageError:
        speak(f"No Wikipedia page found for {search_prompt}. Searching on Google instead.")
        print(f"No Wikipedia page found. Searching Google for: {search_prompt}")
        google_search(search_prompt)

    except Exception as e:
        speak("An error occurred while searching Wikipedia.")
        print(f"Unexpected Wikipedia error: {e}")
        google_search(search_prompt)

def google_search(query):
    query = query.replace("who is ", "").strip()
    if query:
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        speak(f"Here are the search results for {query} on Google.")
        print(f"Opening Google search for: {query}")
    else:
        speak("I didn't catch what you said.")
        print("I didn't catch what you said.")

def brain(text):
    try:
        response = mind(text)

        if not response:
            wiki_search(text)
            return

        animate_thread = threading.Thread(target=print_animated_message, args=(response,))
        speak_thread = threading.Thread(target=speak, args=(response,))

        animate_thread.start()
        speak_thread.start()

        animate_thread.join()
        speak_thread.join()

        qa_dict[text] = response
        save_qa_data(qa_file_path, qa_dict)

    except Exception as e:
        print(f"An error occurred: {str(e)}")
        speak("I encountered an issue. Let me try Google search.")
        google_search(text)

