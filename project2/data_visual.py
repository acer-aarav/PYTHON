import pandas as pd
import matplotlib.pyplot as plt

ar = pd.read_csv("C:/Users/aarav/Downloads/python/project2/user.csv")
ar = ar.dropna(subset=['user_id', 'age', 'gender', 'country'])
country_counts = ar['country'].value_counts()
gender_counts = ar['gender'].value_counts()
plt.scatter(gender_counts.index, gender_counts.values, color='blue', label='gender')
plt.scatter(country_counts.index, country_counts.values, color='green', label='Country')
plt.xlabel('Country')
plt.ylabel('Number of users')
plt.title('User count by country')
plt.legend()
plt.show()





