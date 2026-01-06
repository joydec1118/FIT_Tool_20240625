import streamlit as st
import pandas as pd
import uuid
import json

uploaded_file = st.file_uploader("Upload yozxvzvzxvere...", type=['json'])



def update(edf):
    # save_to_db(edf)
    st.session_state.df=edf.T
    # Change the key of the data editor to start over.
    st.session_state.dek = str(uuid.uuid4())
    print("update")

def reset():
    # save_to_db(edf)
    #df=pd.json_normalize(json_data)
    st.session_state.df=df
    # Change the key of the data editor to start over.
    st.session_state.dek = str(uuid.uuid4())
    print("reset")


if uploaded_file is not None:
    json_data = json.load(uploaded_file)
    df=pd.json_normalize(json_data)
    if 'dek' not in st.session_state:
        st.session_state.dek = str(uuid.uuid4())
        st.session_state.df=df
    
    edited_df = st.data_editor(st.session_state.df,key=st.session_state["dek"],num_rows="dynamic")  # An editable dataframe
    print('test')

    st.button('Transpose', on_click=update, args=(edited_df,))
    st.button('Reset', on_click=reset)