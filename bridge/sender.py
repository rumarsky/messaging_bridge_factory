from abc import ABC, abstractmethod


class Sender(ABC):
    @abstractmethod
    def send(self, destination: str, payload: str) -> bool:
        pass


class SMSSender(Sender):
    def send(self, destination: str, payload: str) -> bool:
        print(f"Sending SMS to {destination} with payload: {payload}")
        return True


class TelegramSender(Sender):
    def send(self, destination: str, payload: str) -> bool:
        print(f"Sending Telegram message to {destination} with payload: {payload}")
        return True
