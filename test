import os
import shutil
files = os.listdir()
if not os.path.exists('music'):
    os.mkdir('music')
if not os.path.exists('documents'):
    os.mkdir('documents')
if not os.path.exists('image'):
    os.mkdir('image')
for i in files:
    if os.path.isfile(i):
        name , ext = (os.path.splitext(i))
        if ext in ['.png','.jpg']:
            shutil.move(i,'image')
        elif ext == '.mp3':
            shutil.move(i,'music')
        elif ext in ['.png','.txt']:
            shutil.move(i,'documents')
        else:
            continue
        
    else:
        continue





