# 🛡️ Android Malware Detection - AI & CyberSecurity

This project combines **Machine Learning** and **Mobile Security** to identify malicious Android applications based on their requested permissions. By analyzing patterns in 80+ features, the AI can distinguish between legitimate software and potential threats like Spyware or Ransomware.

---

## 🚀 Overview

In the mobile security landscape, malware often hides behind common apps. This project uses a **Random Forest Classifier** to analyze permission requests. The goal is to provide a predictive layer of security that can flag suspicious apps before they are even executed.

### Key Achievements:
* **Accuracy:** 97% on unseen data.
* **False Negatives Reduction:** Optimized the model to minimize missed threats.
* **Explainable AI:** Uses Feature Importance to rank which permissions are most critical for security auditing.

---

## 🛠️ Tech Stack

* **Language:** Python
* **AI/ML:** Scikit-Learn, Pandas, NumPy
* **Visualization:** Matplotlib, Streamlit (Dashboard)
* **Security Focus:** Static Analysis (Permissions & API Calls)

---

## 📊 Security Analysis (Findings)

The AI identified that the most "dangerous" permissions used by Malwares in the dataset were:
1. `READ_PHONE_STATE`: Used for device fingerprinting.
2. `RECEIVE_BOOT_COMPLETED`: Used to ensure persistence after reboot.
3. `SEND_SMS`: Often used for premium-rate SMS fraud or data exfiltration.

---

## 🖥️ How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/android-malware-ai.git](https://github.com/your-username/android-malware-ai.git)

2. **Install dependencies:**
   ```bash
   pip install pandas scikit-learn streamlit joblib

3. **Run the Dashboard:**
   ```bash
   streamlit run app.py

## 📈 Model Performance

 **Model                Accuracy    False Negatives (Missed Threats)**
 Decision Tree          96%         124
 Random Forest          97%         102

## Future Work

* **Integration with Real-time APK parsing.** 
* **Detection of "Adversarial Attacks" (trying to trick the AI).** 
* **Applying similar logic to Game Security (Anti-Cheat systems).** 

--------------------------------------------------------------------
**Developed with 🛡️ for a safer digital world.**