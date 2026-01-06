import streamlit as st
import pandas as pd
import json
import csv
#from streamlit_tree_select import tree_select
from stanttree import st_ant_tree

uploaded_file = st.file_uploader("Upload yozxvzvzxvere...", type=['json'])

if uploaded_file is not None:
    json_data = json.load(uploaded_file)
    df=pd.json_normalize(json_data)
    st.write(json_data)
    jsonedit=st.button('Edit')
    changetocsv=st.button('to CSV')
    changetotxt=st.button('to TXT')
    if jsonedit:
        edited_df =st.data_editor(df, num_rows="dynamic")
    if changetocsv:        
        edited_df.to_csv("ouCSV.csv", index=False)
    if changetotxt:        
        df.to_csv("ouTXT.txt", sep='\t', index=False)
        


