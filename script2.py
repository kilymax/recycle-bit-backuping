#-*- coding: UTF-8 -*-
import os, winshell
import shutil
from time import sleep
from sys import argv

script_path, destination_path, sleep_time = argv # "C:/.My/Frontend/Lamkov 2/positivus/deleted" 5

current_dir = os.getcwd()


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
            print(file.Name)
            shutil.copy2(file.filename(), destination_path)

# перманентное копирование каждые sleep_time сек
while True:
    copyFromBin()
    sleep(int(sleep_time))

input('Нажмите Enter, чтобы выйти...')
# pyinstaller -F -w -i 'icon.png' script.py