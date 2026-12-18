
import streamlit as st
from collections import defaultdict, Counter
import re

st.set_page_config(page_title="Next Word Prediction")

st.title("Next Word Prediction System")
st.write("Predict the next word using NLP")

corpus = [
    "I am learning Python",
    "I am learning machine learning",
    "I am going to college",
    "I am going to school",
    "Machine learning is interesting",
    "Machine learning is useful",
    "Python is easy to learn",
    "Python is a programming language",
    "Natural language processing is amazing",
    "Artificial intelligence is the future",
    "I love programming",
    "Students are learning new technologies",
    "How are you doing",
    "How are you today"
]

bigram = defaultdict(Counter)
trigram = defaultdict(Counter)

for sentence in corpus:
    words = sentence.lower().split()

    for i in range(len(words)-1):
        bigram[words[i]][words[i+1]] += 1

    for i in range(len(words)-2):
        trigram[(words[i], words[i+1])][words[i+2]] += 1

def predict_next(sentence):
    words = re.findall(r"\b\w+\b", sentence.lower())

    if not words:
        return "Please enter a sentence"

    if len(words) >= 2:
        key = (words[-2], words[-1])
        if key in trigram:
            return trigram[key].most_common(1)[0][0]

    if words[-1] in bigram:
        return bigram[words[-1]].most_common(1)[0][0]

    return "No prediction found"

user_text = st.text_area(
    "Enter multiple sentences (one per line):"
)

if st.button("Predict Next Word"):
    if user_text.strip():
        st.subheader("Prediction Results")

        for sentence in user_text.split("\n"):
            if sentence.strip():
                prediction = predict_next(sentence)

                st.write("Input:", sentence)
                st.success("Predicted Next Word: " + prediction)
    else:
        st.warning("Please enter a sentence")
