from bridge.sender import SMSSender, TelegramSender
from factory import ImageMessageFactory, TextMessageFactory


def main():
    sms_sender = SMSSender()
    telegram_sender = TelegramSender()

    text_via_sms_factory = TextMessageFactory(sms_sender)
    image_via_telegram_factory = ImageMessageFactory(telegram_sender)

    text_message = text_via_sms_factory.factory_method(text="Hello via SMS!")
    image_message = image_via_telegram_factory.factory_method(
        image_url="Hello via Telegram!"
    )

    text_message.send_to("+123456789")
    image_message.send_to("@telegram_user")


if __name__ == "__main__":
    main()
