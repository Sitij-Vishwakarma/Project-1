import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from Head.Mouth import speak

# डाउनलोड करने वाले पैकेज (एक बार)
nltk.download('stopwords')
nltk.download('punkt')

# टेक्स्ट को बोलने के लिए
def speak(text):
    print("Edith:", text)

# Q&A डेटा लोड करने का फ़ंक्शन
def load_dataset(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            qna_pairs = [line.strip().split(':', 1) for line in lines if ':' in line]
            dataset = [{'question': q.strip(), 'answer': a.strip()} for q, a in qna_pairs]
        return dataset
    except FileNotFoundError:
        speak("Error: Dataset file not found.")
        return []

# टेक्स्ट को प्रोसेस करने का फ़ंक्शन
def preprocess_text(text):
    stop_words = set(stopwords.words('english'))
    ps = PorterStemmer()
    tokens = word_tokenize(text.lower())
    tokens = [ps.stem(token) for token in tokens if token.isalnum() and token not in stop_words]
    return ' '.join(tokens)

# TF-IDF वेक्टराइज़र ट्रेन करने का फ़ंक्शन
def train_tfidf_vectorizer(dataset):
    if not dataset:
        return None, None
    corpus = [preprocess_text(qa['question']) for qa in dataset]
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(corpus)
    return vectorizer, X

# सबसे अच्छा उत्तर प्राप्त करने का फ़ंक्शन
def get_answer(question, vectorizer, X, dataset):
    if vectorizer is None or X is None or not dataset:
        return "Sorry, I don't have enough data to answer that."

    question = preprocess_text(question)
    question_vec = vectorizer.transform([question])
    similarities = cosine_similarity(question_vec, X)
    best_match_index = similarities.argmax()
    return dataset[best_match_index]['answer']

# मुख्य `mind` फ़ंक्शन
def mind(text):
    dataset_path = r'C:\Users\Vishw\OneDrive\Desktop\Edith 1.2\Data\Brain_Data\Qna_Data'
    dataset = load_dataset(dataset_path)

    vectorizer, X = train_tfidf_vectorizer(dataset)
    answer = get_answer(text, vectorizer, X, dataset)
    return answer

# चैटबॉट लूप
if __name__ == "__main__":
    while True:
        x = input("You: ")
        if x.lower() in ["exit", "quit", "bye"]:
            speak("Goodbye! Have a great day.")
            break
        answer = mind(x)
        speak(answer)