import streamlit  
import streamlit.web.cli as stcli  
import os, sys  
  
  
if __name__ == "__main__":  
    os.chdir(os.path.dirname(__file__))  
  
    sys.argv = [  
        "streamlit",  
        "run",  
        "./src/sildbar_20241112.py",  
        "--global.developmentMode=false",  
        "--server.enableXsrfProtection=false",
    ]  
    sys.exit(stcli.main())