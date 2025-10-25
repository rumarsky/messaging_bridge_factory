from abc import ABC, abstractmethod

from bridge.sender import Sender


class Message(ABC):
    def __init__(self, sender_impl: Sender):
        self.__sender_impl = sender_impl

    @abstractmethod
    def get_payload(self) -> str:
        pass

    def send_to(self, destination: str) -> bool:
        payload = self.get_payload()
        return self.__sender_impl.send(destination, payload)


class TextMessage(Message):
    def __init__(self, sender_impl: Sender, text: str):
        super().__init__(sender_impl)
        self.__text = text

    def get_payload(self) -> str:
        return self.__text


class ImageMessage(Message):
    def __init__(self, sender_impl: Sender, image_url: str):
        super().__init__(sender_impl)
        self.__image_url = image_url

    def get_payload(self) -> str:
        return self.__image_url
