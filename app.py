import streamlit as st
import joblib
import numpy as np

model = joblib.load('model/android_malware_model.pkl')
features_list = joblib.load('model/features_list.pkl')

st.title('Android Malware AI Detector')
st.markdown('This AI analyzes app permissions to identify potential threats.')

st.subheader('Select App Permissions')

top_10_features = ['android.permission.READ_PHONE_STATE', 
                   'com.google.android.c2dm.permission.RECEIVE',
                   'android.permission.INTERNET', 
                   'android.permission.RECEIVE_BOOT_COMPLETED',
                   'android.permission.READ_EXTERNAL_STORAGE',
                   'android.permission.SEND_SMS']

selected_permissions = []
for perm in top_10_features:
    if st.checkbox(perm):
        selected_permissions.append(perm)

if st.button('Analyze Application'):
    input_data = np.zeros(len(features_list))
    for perm in selected_permissions:
        idx = features_list.index(perm)
        input_data[idx] = 1


    prediction = model.predict([input_data])[0]
    probability = model.predict_proba([input_data])[0]

    if prediction == 1:
        st.error(f"⚠️ VERDICT: MALWARE DETECTED ({probability[1]*100:.2f}% confidence)")
    else:
        st.success(f"✅ VERDICT: APPLICATION IS SAFE ({probability[0]*100:.2f}% confidence)")

    st.progress(float(probability[1]))