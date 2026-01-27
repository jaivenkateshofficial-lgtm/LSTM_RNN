import nltk
from nltk.corpus import gutenberg
import pandas as pd
import pickle
import streamlit as st
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import numpy as np


model=load_model('next_word_lstm.h5')
with open('tokenizer.pkl','rb') as file:
    tokenizer=pickle.load(file=file)

def predict_next_word(model,tokenizer,text,max_sequence_len):
    token_list=tokenizer.texts_to_sequences([text])[0]
    if len(token_list)>max_sequence_len:
        token_list=token_list[-(max_sequence_len-1):]
    token_list=pad_sequences([token_list],maxlen=max_sequence_len-1,padding='post')
    pridicted=model.predict(token_list)
    predicted_word_index=predicted_word_index = np.argmax(pridicted, axis=1)[0]
    for word,index in tokenizer.word_index.items():
        if index==predicted_word_index:
            return word
    return None

# strem-lit app
st.title("Next word pridiction with LSTM and Early stopping")
text=st.text_input("Enter the sequence of words or sentence")
if st.button("pridict next word"):
    max_sequence_lenght=model.input_shape[1]+1
    next_word=predict_next_word(model,tokenizer,text,max_sequence_lenght)
    st.write(f"The next word is {next_word}")