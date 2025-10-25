from abc import ABC, abstractmethod

from bridge.sender import Sender
from bridge.message import ImageMessage, Message, TextMessage


class MessageFactory(ABC):
    def __init__(self, sender_impl: Sender):
        self.__sender_impl = sender_impl

    @property
    def _sender(self):
        return self.__sender_impl

    @abstractmethod
    def factory_method(self, **kwargs) -> Message:
        pass


class TextMessageFactory(MessageFactory):
    def factory_method(self, **kwargs) -> Message:
        text = kwargs.get("text", "")
        return TextMessage(self._sender, text)


class ImageMessageFactory(MessageFactory):
    def factory_method(self, **kwargs) -> Message:
        image_url = kwargs.get("image_url", "")
        return ImageMessage(self._sender, image_url)
