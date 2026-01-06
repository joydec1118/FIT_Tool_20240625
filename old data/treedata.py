import pandas as pd
import streamlit as st
from st_aggrid import JsCode, AgGrid, GridOptionsBuilder

df=pd.DataFrame([{
        "CreateTime": "2023-10-18T14:17:27.9299032+08:00",
        "Max": 5.60222074,
        "Stable": 1845.7613710400012,
        "EccentricityX": -104.51471963955494,
        "StrainL": 0.8866249,
        "StrainR": -0.28440416
    },
    {
        "CreateTime": "2023-10-18T14:24:05.1132466+08:00",
        "Max": 2.67751839,
        "Stable": 665.69466062999993,
        "EccentricityX": -289.63637295503321,
        "StrainL": -0.38573409,
        "StrainR": -1.93674752
    },
        {
        "CreateTime": "2024-10-18T14:24:05.1132466+08:00",
        "Max": 2.67751839,
        "Stable": 665.69466062999993,
        "EccentricityX": -289.63637295503321,
        "StrainL": -0.38573409,
        "StrainR": -1.93674752
    },
])
st.write(df)

r = AgGrid(
    df,editable=True,rowDrag= True, rowDragManaged= True,
  use_checkbox=True,selection_mode="multiple"
)

