import nltk
nltk.download('punkt_tab')
import matplotlib.pyplot as plt
from nltk.tokenize import sent_tokenize as st
from nltk.tokenize import word_tokenize as wt
from nltk.corpus import stopwords as sw

data = """
Pappu is a boy. Pappu is a good boy.
Pappu is a very good boy
"""
print("Actual Data ", data)
words = wt(data)  # Break data in words
print("Words ", words)

sentences = st(data)
print("Sentences ", sentences)
wordswithfrequencies = nltk.FreqDist(words)
keyvaluepairs = wordswithfrequencies.items()
print("Words with frequencies ", keyvaluepairs)
n = len(wordswithfrequencies)
stops = sw.words('english')
print("English stop words ", stops)
pllt = wordswithfrequencies.plot(n, cumulative=False)
fig = plt.figure()
plt.show()
fig.savefig("Frequencygraph.png")
