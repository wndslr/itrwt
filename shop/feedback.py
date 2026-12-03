"""Модуль с классом формы обратной связи."""

class FeedbackForm:
    """Форма обратной связи интернет-магазина."""

    def __init__(self):
        """Создаёт форму с собственным списком отправленных сообщений."""
        self._messages = []

    def send(self, user, message):
        """Отправляет сообщение от пользователя и сохраняет его в истории."""
        entry = f"{user}: {message}"
        self._messages.append(entry)
        print(f"Сообщение отправлено: {entry}")
        return entry
