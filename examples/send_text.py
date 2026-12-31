from whatsappy import WhatsAppClient


def main():
    # initialize the WhatsAppClient with your access token
    recipient_phone_number = (
        "234810*******"  # Replace with the recipient's phone number
    )
    message_body = "Hello from Whatsappy SDK! 🚀"

    with WhatsAppClient() as client:
        response = client.messages.send_text(
            to=recipient_phone_number, body=message_body
        )

        print(f"Message sent: {response.message_id}")


if __name__ == "__main__":
    main()
