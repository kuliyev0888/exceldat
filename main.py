import pandas as pd

# Faylı oxu
df = pd.read_excel("yoxlama12.xlsx")

# Soldakı və sağdakı sütunları seç
left = df.iloc[:, 0].astype(str)
right = df.iloc[:, -1].astype(str)

# Eyni olanları tapmaq
matches = []
left_used = set()
right_used = set()

right_set = set(right)

for i, l in enumerate(left):
    if l in right_set:
        j = right[right == l].index[0]
        matches.append([l, l])
        left_used.add(i)
        right_used.add(j)

# Uyğun gəlməyənlər
unmatched_left = [l for i, l in enumerate(left) if i not in left_used]
unmatched_right = [r for i, r in enumerate(right) if i not in right_used]

# Uzunluqları bərabərləşdir
max_len = max(len(unmatched_left), len(unmatched_right))
unmatched_left += [""] * (max_len - len(unmatched_left))
unmatched_right += [""] * (max_len - len(unmatched_right))

# Final cədvəl
final = pd.DataFrame(
    matches + list(zip(unmatched_left, unmatched_right)),
    columns=["Left", "Right"]
)

# Nəticəni Excel formatında yaz
final.to_excel("yoxlamabitdi.xlsx", index=False)

print("Hazırdır! → Nəticə.xlsx yaradıldı.")
