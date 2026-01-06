import streamlit as st

text_contents = '''
Foo, Bar
123, 456
789, 000
'''
st.download_button('Download CSV', text_contents, 'aaa.csv', 'text/csv')