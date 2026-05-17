import streamlit as st
import numpy as np 
import pickle
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(page_title="student marks predictor",page_icon="💯",layout="centered")

st.title("👩‍💻👨‍💻student Marks Predictor")
st.write("Ente The Number Of Hours Studied🕖 (1-10) And **Click Predict** To See The  Predicted Mark")

#load the model
def load_model(model):
    with open(model,"rb") as f:
        slr = pickle.load(f)
    return slr

try:
    model=load_model("slr.pkl")
except Exception as e:
    st.error("your pickle file not found")
    st.eception("failed to load the model :",e)
    st.stop()

hours = st.number_input("hours studied",
                        min_value=1.0,
                        max_value=10.0,
                        value=4.0,
                        format="%.1f"
                        )

if st.button ("predict") :
    try:
        x=np.array([hours])
        predictions = model.predict(x)
        predictions = predictions[0]
        st.succes(f"predicted marks : {predictions:.1f}")
        st.write("note : this is ML model Prediction **result May Vary**")
    except Exception as e:
        st.error(f"prediction failed : {e}")


