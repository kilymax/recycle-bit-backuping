import os, winshell
import shutil
from time import sleep
import json

current_dir = os.getcwd()
print(current_dir)

# чтение файла с настройками
with open('settings.json') as f:
    settings = json.load(f)

user_name = settings['user_name']
destination_path = settings['destination_path']
sleep_time = settings['sleep_time']

recycle_bin = winshell.recycle_bin()

def copyFromBin():
    # пересоздание папки если была удалена
    if not os.path.exists(destination_path):
        os.mkdir(destination_path)

    # копируем из корзины
    for file in recycle_bin:
        filename = file.filename()
        if os.path.isdir(file.filename()):
            print('Не удалось восстановить, возможно папка: ', filename)
        else:
            print(file.filename())
            shutil.copy2(file.filename(), destination_path)

# перманентное копирование каждые sleep_time сек
while True:
    copyFromBin()
    sleep(sleep_time)


# pyinstaller -F -w -i 'ico.png' script.pyw