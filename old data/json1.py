import streamlit as st
import pandas as pd
import uuid

df = pd.DataFrame([
    {"command": "st.selectbox", "rating": 4, "is_widget": True},
    {"command": "st.balloons", "rating": 5, "is_widget": False},
    {"command": "st.time_input", "rating": 3, "is_widget": True},
])


# Define a variable as a key of the data editor.
if 'dek' not in st.session_state:
    st.session_state.dek = str(uuid.uuid4())


def update(edf):
    # save_to_db(edf)
    st.session_state=edf.T
    # Change the key of the data editor to start over.
    st.session_state.dek = str(uuid.uuid4())



print(st.session_state)
edited_df = st.data_editor(st.session_state,num_rows="dynamic")  # An editable dataframe


st.button('Save', on_click=update, args=(edited_df,))
