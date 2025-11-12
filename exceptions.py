class PhoneNumberFormatError(Exception):
    def __init__(
        self,
        message="Incorrect phone format. The phone should contain 10 digits",
    ):
        self.message = message
        super().__init__(self.message)


class NoSuchContactError(Exception):
    pass
