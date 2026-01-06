import streamlit  as st

from st_ant_tree  import st_ant_tree


st.title("Ant Design Tree Component for Streamlit")

st.caption("A Streamlit implementation of the Ant Design Tree Component (https://ant.design/components/tree-select/).")

tree_data = [

      {
        "value": "parent 1-0",
        "title": "parent 2-0",
        "1231":"parent 3-0",
      },
      {
        "value": "parent 1-1",
        "title": "parent 2-1",
        "1231":"parent 3-2",
      },
    ]


value = st_ant_tree(treeData=tree_data, allowClear= True, bordered= True, max_height= 400, filterTreeNode= True, 
multiple= True, placeholder= "Choose an option", showArrow= True, showSearch= True, treeCheckable= True,
width_dropdown= "35%", disabled= False, maxTagCount=5)

st.write(value)