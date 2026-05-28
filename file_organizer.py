import os
files = os.listdir()
if not os.path.exists('music'):
    os.mkdir('music')
if not os.path.exists('documents'):
    os.mkdir('documents')
if not os.path.exists('image'):
    os.mkdir('image')
for i in files:
    if os.path.isfile(i):
        print(i)
    else:
        continue


