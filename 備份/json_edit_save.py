import streamlit as st
import pandas as pd
import uuid
import json





def update(edf):
    # Change the key of the data editor to start over.
    st.session_state.dek = str(uuid.uuid4())
    # save_to_db(edf)
    st.session_state.df=pd.DataFrame(edf.values.T)   ###傳置被吃掉欄位需調整
    #st.session_state.df=edf.T
    st.session_state.count+=1


    print("update")


def reset():
    # save_to_db(edf)
    #df=pd.json_normalize(json_data)
    st.session_state.df=df
    st.session_state.count=0
    # Change the key of the data editor to start over.
    st.session_state.dek = str(uuid.uuid4())
    transpose_counts=0
    print("reset")

def savetoCSV(edf):
    edf = pd.DataFrame(edf)  
    edf.to_csv("outCSV.csv",index=False)
    print("savetoCSV")

def savetoTXT(edf):
    edf = pd.DataFrame(edf) 
    edf.to_csv("ouTXT.txt", sep='\t', index=False)
    print("savetoTXT")

def savetoJson(edf):
    edf = pd.DataFrame(edf) 
    with open('temp.json', 'w') as f:
        f.write(edf.to_json(orient='records', force_ascii=False))
    print("savetoJson")



uploaded_file = st.file_uploader("Upload yozxvzvzxvere...", type=['json'])

if uploaded_file is not None:
    json_data = json.load(uploaded_file)
    df=pd.json_normalize(json_data)
    edited_df=df
    
    if 'dek' not in st.session_state:
        st.session_state.dek = str(uuid.uuid4())
        st.session_state.df=df
        
    if 'count' not in st.session_state:
        st.session_state.count=0


    edited_df = st.data_editor(st.session_state.df,key=st.session_state["dek"],num_rows="dynamic")  # An editable dataframe
    print('test')
    #st.write(f"按鈕被按了 {st.session_state.count} 次")


    # 使用 beta_columns 將按鈕水平排列
    col1 ,col2 ,col3 ,col4 ,col5, col6 = st.columns(6)
    # 在第一列添加第一個按鈕
    with col5:
        button_Transpose = st.button('Transpose', on_click=update, args=(edited_df,))
    # 在第二列添加第二個按鈕
    with col6:
        button_Reset = st.button('Reset', on_click=reset)     

    # 使用 beta_columns 將按鈕水平排列
    col1, col2, col3, col4, col5 = st.columns(5)

    # 在第一列添加第一個按鈕
    with col3:
        button1 = st.button('save to CSV', on_click=savetoCSV,args=(edited_df,))
    # 在第二列添加第二個按鈕
    with col4:
        button2 = st.button('save to TXT', on_click=savetoTXT,args=(edited_df,))

    with col5:
        button2 = st.button('save to JSON', on_click=savetoJson,args=(edited_df,))



