import os
import streamlit as st
import pickle
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(__file__)
MODEL_DIR = os.path.join(BASE_DIR, 'Notebook')

# importing the model
pipe = pickle.load(open(os.path.join(MODEL_DIR, 'pipe.pkl'), 'rb'))
df = pickle.load(open(os.path.join(MODEL_DIR, 'df.pkl'), 'rb'))

st.title("Laptop Price Predictor")

# brand
company = st.selectbox('Brand',df['Company'].unique())

# type of laptop
type = st.selectbox('Type',df['TypeName'].unique())

# Ram
ram = st.selectbox('RAM(in GB)',[2,4,6,8,12,16,24,32,64])

# weight
weight = st.number_input('Weight of the Laptop')

# touchscreen
touchscreen = st.selectbox('Touchscreen',['No','Yes'])

# ips
ips = st.selectbox('IPS',['No','Yes'])

# screen size
screen_size = st.number_input('Screen Size', min_value=1.0, value=15.6, format="%.1f")

# resolution
resolution = st.selectbox('Screen Resolution',['1920x1080','1366x768','1600x900','3840x2160','3200x1800','2880x1800','2560x1600','2560x1440','2304x1440'])

# cpu
cpu = st.selectbox('CPU',df['Cpu brand'].unique())

hdd = st.selectbox('HDD(in GB)',[0,128,256,512,1024,2048])

ssd = st.selectbox('SSD(in GB)',[0,128,256,512,1024])   

gpu = st.selectbox('GPU',df['Gpu brand'].unique())

os = st.selectbox('OS',df['os'].unique())


# # ppi
# ppi = st.number_input('PPI of the Laptop')

if st.button('Predict Price'):
    # query
    ppi = None
    if touchscreen == 'Yes':
        touchscreen = 1

    else:
        touchscreen = 0

    if ips == 'Yes':
        ips = 1

    else:
        ips = 0
    
    X_res, Y_res = map(int, resolution.split('x'))

    if screen_size <= 0:
        st.error('Screen size must be greater than zero.')
    else:
        ppi = (X_res**2 + Y_res**2)**0.5 / screen_size
        query = pd.DataFrame([
            [company, type, ram, weight, touchscreen, ips, ppi, cpu, hdd, ssd, gpu, os]
        ], columns=['Company', 'TypeName', 'Ram', 'Weight', 'Touchscreen', 'Ips', 'ppi', 'Cpu brand', 'HDD', 'SSD', 'Gpu brand', 'os'])

        st.title("The predicted price of this configuration is " + str(int(np.exp(pipe.predict(query)[0]))))

