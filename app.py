import streamlit as st
import pickle
import numpy as np
import pandas as pd
#from sklearn.tree import DecisionTreeClassifier


with open("Twitter_pipeline.pkl","rb") as f:
      pipeline=pickle.load(f)


st.title("Tweet Analyzer")




Tweet = st.text_area("Enter cleaned tweet")

if st.button("Analyze Tweet"):
    df = pd.DataFrame({'clean_tweet':[Tweet]})

    result = pipeline.predict(df)[0]
    if result==0:
         st.success("Non Toxic")
    else :
         st.success( "Toxic")


