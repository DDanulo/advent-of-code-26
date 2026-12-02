from collections import Counter
from pathlib import Path
import numpy as np

data = np.loadtxt(Path(__file__).parent / "input.txt", dtype=int)

data_dict = dict(zip(data.tolist(), np.zeros(data.size).tolist()))

for i in data_dict:
    data_dict[i] = (data == i).sum()

top3 = Counter(data_dict).most_common(3)              
res = 1
for i in top3:
    res = res * i[0]

bot3 = Counter(data_dict).most_common()[:-4:-1]
print(bot3)
res2 = 1
for i in bot3:
    res2 = res2 * i[0]

print(res2)