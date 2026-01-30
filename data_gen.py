import pandas as pd

data = [
    ["Ravi", "Python SQL Machine Learning Data Analysis Pandas NumPy"],
    ["Anu", "Java Spring Boot Microservices REST API MySQL"],
    ["Kiran", "Python Deep Learning NLP TensorFlow Keras"],
    ["Meena", "HTML CSS JavaScript React Node MongoDB"],
    ["Arjun", "Python Data Analysis Visualization Matplotlib Seaborn"],
    ["Divya", "C++ DSA Algorithms Problem Solving"],
    ["Rahul", "Python Flask Django APIs Machine Learning"],
    ["Sneha", "SQL PowerBI Excel Data Visualization"],
]

df = pd.DataFrame(data, columns=["Name", "Resume_Text"])
df.to_csv("resumes.csv", index=False)

print("resumes.csv created!")
