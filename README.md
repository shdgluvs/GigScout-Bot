# GigScout Bot

Telegram-бот для отслеживания новых заказов на фриланс-бирже **[Kwork](https://kwork.ru)** с фильтрацией по ключевым и стоп-словам, с возможностью создать отклик с помощью встроенной нейросети, если в профиле заполнена информация о себе.

> **Статус:** В разработке.

## Стек технологий

- **Python** 3.12+
- **aiogram** 3
- **uv** — управление зависимостями и виртуальным окружением

## Быстрый запуск

1. **Установите менеджер пакетов uv** (если он ещё не установлен):
   * **macOS / Linux:**
     ```bash
     curl -LsSf https://astral.sh/uv/install.sh | sh
     ```
   * **Windows (PowerShell):**
     ```powershell
     powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
     ```
2. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/shdgluvs/GigScout-Bot.git
   cd GigScout-Bot
   ```
3. **Установите зависимости проекта:**
   ```bash
   uv sync
   ```
4. **Настройте переменные окружения:**
   * **macOS / Linux / Windows (PowerShell):**
     ```bash
     cp .env.example .env
     ```
   * **Windows (CMD):**
     ```cmd
     copy .env.example .env
     ```
   Откройте созданный файл `.env` и укажите токен бота ([@BotFather](https://t.me/BotFather)): без этого проект не запустится.
5. **Запустите бота**:
   ```bash
   uv run main.py
   ```