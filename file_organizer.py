import os
import shutil
files = os.listdir()
print('AVAILABLE FOLDERS')
for item in files:
    if os.path.isfile(item):
        continue
    else:
        print(item)
dir = input('enter the folder you want to organize : ')
musicpath = os.path.join(dir,'music')
imagepath = os.path.join(dir,'image')
docpath = os.path.join(dir,'documents')
folder = os.listdir(dir)
if not os.path.exists(musicpath):
    os.mkdir(musicpath)
if not os.path.exists(docpath):
    os.mkdir(docpath)
if not os.path.exists(imagepath):
    os.mkdir(imagepath)
for i in folder:
    fullpath = os.path.join(dir,i)
    if os.path.isfile(fullpath):
        name , ext = (os.path.splitext(i))
        if ext in ['.png','.jpg']:
            shutil.move(fullpath,imagepath)
        elif ext == '.mp3':
            shutil.move(fullpath,musicpath)
        elif ext in ['.pdf','.txt']:
            shutil.move(fullpath,docpath)
        else:
            continue
        
    else:
        continue





