import os

text = open('answer.txt').read()
print(text, end='')
try:
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(text)
except OSError:
    pass
