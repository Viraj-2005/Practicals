import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.DataFrame({
    'platform' : ["Twitter", "Instagram", "Youtube", "Twitter", "Instagram"],
    'likes' : [120, 250, 180, 90, 300]
})

plt.figure(figsize=(7, 4))
plt.bar(df['platform'], df['likes'])
plt.title("Social Media Likes")
plt.xlabel("Platform")
plt.ylabel("Likes")
plt.tight_layout()
plt.show()