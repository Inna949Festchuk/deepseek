from openai import OpenAI

client = OpenAI(
    base_url='http://localhost:11434/v1/', # Стандартный порт
    # base_url='http://localhost:11435/v1/', # Проброшенный в контейнер CPU
    # base_url='http://localhost:11436/v1/', # Проброшенный в контейнер GPU

    # required but ignored
    api_key='ollama',
)

response = client.chat.completions.create(
    messages=[
        {
            'role': 'user',
            'content': 'You are a programmer, write "Hello world" in Python',
        }
    ],
    # model='deepseek-r1:1.5b',
    model='llama3',
)

# print(response)

# Извлечение content
content = response.choices[0].message.content
print(content)

# Чтобы переключить OLLAMA (инструмент на основе Python для преобразования аудио в текст) с использования
# ЦП на использование вашего графического процессора NVIDIA GeForce GTX 1050 Ti, вам необходимо установить и
# настроить CUDA и cuDNN. Вот пошаговое руководство:

# **Предварительные условия:**

# 1. Вы установили OLLAMA в своей системе.

# 2. В вашей системе есть видеокарта NVIDIA (в вашем случае GeForce GTX 1050 Ti).

# **Шаг 1: Установка CUDA**

# 1. Перейдите на страницу загрузки NVIDIA CUDA Toolkit и выберите версию, соответствующую
# вашей операционной системе (Windows или Linux).

# 2. Загрузите установщик для вашей ОС.

# 3. Запустите установщик и следуйте инструкциям по установке.

# **Шаг 2: Установка cuDNN**

# 1. Перейдите на страницу загрузки NVIDIA cuDNN и выберите версию, соответствующую вашей версии CUDA
# Toolkit (например, если вы установили CUDA 11, выберите cuDNN 8).
# 2. Загрузите установщик для вашей ОС.
# 3. Запустите установщик и следуйте инструкциям по установке.

# **Шаг 3: Настройте OLLAMA для использования GPU**

# 1. Откройте терминал или командную строку и перейдите в каталог, где установлен OLLAMA (например, `cd /path/to/ollama`).
# 2. Выполните следующую команду, чтобы сгенерировать файл конфигурации:
# ```bash
# python -m ollama.configure --gpu True
# ```
# Это создаст файл `config.ini` в том же каталоге.

# **Шаг 4: Редактирование файла конфигурации**

# 1. Откройте файл `config.ini` в текстовом редакторе (например, Notepad++ или Sublime Text).

# 2. В разделе `[device]` установите параметр `device` на `gpu`:
# ```ini
# [device]
# device = gpu
# ```
# 3. Сохраните изменения.

# **Шаг 5: Запустите OLLAMA с использованием графического процессора**

# 1. Чтобы запустить OLLAMA с использованием графического процессора, используйте следующую команду:
# ```bash
# python -m ollama convert --input file.wav --output output.txt --gpu True
# ```
# Замените `file.wav` и `output.txt` на нужные вам имена входного аудиофайла и выходного текстового файла.

# Вот и все! Теперь вы сможете запустить OLLAMA с использованием графического процессора NVIDIA GeForce GTX 1050 Ti.