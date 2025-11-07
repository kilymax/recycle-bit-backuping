import os
import shutil
import win32com.client
from sys import argv
from time import sleep

script_path, destination_path, sleep_time = argv # "C:/.My/Frontend/Lamkov 2/positivus/deleted" 5

def copy_recycle_bin_contents(destination_path):
    # Получаем доступ к объекту Recycle Bin
    shell = win32com.client.Dispatch("Shell.Application")
    recycle_bin = shell.NameSpace(10)  # 10 - это номер для корзины
    
    # Проверяем, что папка назначения существует, если нет - создаем ее
    if not os.path.exists(destination_path):
        os.makedirs(destination_path)

    # Перебираем все элементы в корзине
    for item in recycle_bin.Items():
        # Получаем полный путь к элементу
        item_path = item.Path
        
        try:
            # Проверяем, является ли элемент папкой
            if item.IsFolder:
                # Копируем папку
                dest_folder = os.path.join(destination_path, item.Name)
                if not os.path.exists(dest_folder):
                    shutil.copytree(item_path, dest_folder)
                    print(f"Копируем папку: {item.Name}")
            else:
                # Копируем файл
                shutil.copy2(item_path, destination_path)
                print(f"Копируем файл: {item.Name}")
        except Exception as e:
            print(f"Ошибка при копировании {item.Name}: {e}")

# перманентное копирование каждые sleep_time сек
while True:
    copy_recycle_bin_contents(destination_path)
    sleep(int(sleep_time))
