# GraamSaathi AI

## Publish on Streamlit Community Cloud
1. Extract the zip. Create a GitHub repository.
2. Upload app.py, index.html, requirements.txt and README.md to the top level of the repository.
   Optional theme: add a file named `.streamlit/config.toml` with the same content.
3. Go to share.streamlit.io, sign in with GitHub, choose Create app.
4. Select the repository and branch, set the main file to `app.py`, and Deploy.

## Run on your PC first
    py -m pip install -r requirements.txt
    py -m streamlit run app.py

## Windows without Python
Double-click Start_GraamSaathi.bat.

## Limits
- Stage 1 prototype: no Supabase, login, admin panel or live AI.
- The assistant matches keywords against 5 built-in schemes.
- Profiles are saved in each visitor's own browser. There is no password.
- Voice input needs microphone permission and may be blocked on the hosted site.
