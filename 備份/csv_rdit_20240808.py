import streamlit as st
import pandas as pd
import json

uploaded_file = st.file_uploader("Upload file...", type=['csv','json','txt'])

if uploaded_file is not None:
    
    file_name = uploaded_file.name

    # 检查文件扩展名
    if file_name.endswith('.csv'):
        # 处理CSV文件
        dataframe = pd.read_csv(uploaded_file)
        st.write("CSV file uploaded!")

    elif file_name.endswith('.json'):
        # 处理JSON文件
        dataframe = json.load(uploaded_file)
        st.write("JSON file uploaded!")

    elif file_name.endswith('.txt'):
        # 处理JSON文件
        dataframe = pd.read_csv(uploaded_file,delimiter=" ")
        st.write("TXT file uploaded!")
    
 
    edited_df = st.data_editor(dataframe, num_rows="dynamic")


    changetotxt=st.button('to TXT')
    changetojson=st.button('to JSON')
    changetotxt=st.button('to TXT')
    
    if changetojson:  
        df = pd.DataFrame(edited_df)       
        dict=df.to_dict('records')
        with open('data.json', 'w') as f:
            json.dump(dict, f)

    if changetotxt:   
        df = pd.DataFrame(edited_df)     
        df.to_csv("ouTXT.txt", sep=' ', index=False)


