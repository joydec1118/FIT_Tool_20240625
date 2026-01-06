import streamlit as st
import pandas as pd
import uuid
import json
#from mitosheet.streamlit.v1 import spreadsheet

#dataframe=pd.DataFrame()
#edited_df=pd.DataFrame()

def transpose(edf):
    print('Transpose')
    st.session_state["key_df"] = edf.T
    print(st.session_state["key_df"])

def reset():
    #st.session_state.df=
    #Change the key of the data editor to start over.
    st.session_state["key_df"] = str(uuid.uuid4())
    print("reset")

def savetoCSV(edf):
    edf = pd.DataFrame(edf)  
    edf.to_csv("outCSV.csv",index=False)
    print("savetoCSV")

def savetoTXT(edf):
    edf = pd.DataFrame(edf) 
    edf.to_csv("ouTXT.txt", sep=' ', index=False)
    print("savetoTXT")

def savetoJson(edf):
    edf = pd.DataFrame(edf) 
    with open('temp.json', 'w') as f:
        f.write(edf.to_json(orient='records', force_ascii=False))
    print("savetoJson")

def data_transfer_upload():
    uploaded_file = st.file_uploader("Upload file...", type=['csv','json','txt'])
    if uploaded_file is not None:
        # 检查文件扩展名        
        print("load_dara")
        if uploaded_file.name.endswith('.csv'):
            # 处理CSV文件
            dataframe = pd.read_csv(uploaded_file)
            st.write("CSV file uploaded!")
            print("CSV file uploaded!")

        elif uploaded_file.name.endswith('.json'):
            # 处理JSON文件
            dataframe = json.load(uploaded_file)
            dataframe=pd.json_normalize(dataframe)
            st.write("JSON file uploaded!")
            print("JSON file uploaded!")

        elif uploaded_file.name.endswith('.txt'):
            # 处理JSON文件
            dataframe = pd.read_csv(uploaded_file,delimiter=" ")
            st.write("TXT file uploaded!")
            print("TXT file uploaded!")
        else:
            print('none')
        st.session_state.df=dataframe


def data_transfer():


        data_transfer_upload()
        print('upload finish')

            #st.session_state["key_df"]=str(uuid.uuid4())

        #st.session_state.df = dataframe
        if "df" in st.session_state:
            print('if "df" in st.session_state:')
            if "key_df" not in st.session_state:
                print('if "key_df" not in st.session_state:')
                st.session_state["key_df"]=str(uuid.uuid4())
            edited_df=st.data_editor(st.session_state.df,key=st.session_state["key_df"],num_rows="dynamic")  # An editable dataframe
            print(edited_df)
            #edited_df=spreadsheet(st.session_state.df, df_names=['df'])
        
        
            # 使用 beta_columns 將按鈕水平排列
            col1 ,col2 ,col3 ,col4 ,col5, col6 = st.columns(6)
            with col5:
                button_Transpose = st.button('Transpose', on_click=transpose,args=(edited_df,))  
            # 在第一列添加第一個按鈕
            with col6:
                button_Reset = st.button('Reset', on_click=reset)     
        
            # 使用 beta_columns 將按鈕水平排列
            col1, col2, col3, col4, col5 = st.columns(5)

            # 在第2列添加第一個按鈕
            with col3:
                button1 = st.button('save to CSV', on_click=savetoCSV,args=(edited_df,))
            # 在第2列添加第二個按鈕
            with col4:
                button2 = st.button('save to TXT', on_click=savetoTXT,args=(edited_df,))

            with col5:
                button2 = st.button('save to JSON', on_click=savetoJson,args=(edited_df,))
        


