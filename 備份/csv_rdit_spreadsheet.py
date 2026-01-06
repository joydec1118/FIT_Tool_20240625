import streamlit as st
import pandas as pd
import json
from mitosheet.streamlit.v1 import spreadsheet

uploaded_file = st.file_uploader("Upload yozxvzvzxvere...", type=['csv','json'])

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

    

    #edited_df = st.data_editor(dataframe, num_rows="dynamic")
    #edited_df, code=spreadsheet(import_folder='./csvfile')
    edited_df, code=spreadsheet(dataframe, df_names=['df'])
    st.code(code)
    
    changetojson=st.button('to JSON')
    changetotxt=st.button('to TXT')
    if changetojson:   
        for key in edited_df.keys():
            df = edited_df[key]
            dict=df.to_dict('records')
            filename = f"{key}_new.json"
            with open(filename, 'w') as f:
                json.dump(dict, f)

    if changetotxt:  
        df=pd.DataFrame.from_dict(edited_df)     
        df.to_csv("ouTXT.txt", sep='\t', index=False)


