class Alphabet:
    ua_lang = "UA"
    ua_letters = [
        "а", "б", "в", "г", "ґ", "д", "е", "є", "ж", "з", "и", "і", "ї",
        "й", "к", "л", "м", "н", "о", "п", "р", "с", "т", "у", "ф",
        "х", "ц", "ч", "ш", "щ", "ь", "ю", "я"
    ]

    def __init__(self, lang: str = ua_lang, letters: list = ua_letters):
        self.lang = lang
        self.letters = letters

    def print_alphabet(self):
        print(" ".join(self.letters))

    def letters_num(self):
        return len(self.letters)

    def is_ua_lang(self, text: str) -> bool:
        text = text.lower()
        return all(char in self.letters or not char.isalpha() for char in text)


class EngAlphabet(Alphabet):
    __en_letters_num = 26

    def __init__(self):
        en_letters = [
            "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m",
            "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"
        ]
        super().__init__("EN", en_letters)

    def is_en_letter(self, text: str) -> bool:
        text = text.lower()
        return all(char in self.letters for char in text)

    def letters_num(self):
        return self.__en_letters_num

    @staticmethod
    def example():
        return "This is an example of English text."

if __name__ == "__main__":
    eng = EngAlphabet()

    print("English alphabet:")
    eng.print_alphabet()

    print("\nNumber of English letters:")
    print(eng.letters_num())

    print("\nIs 'J' an English letter?")
    print(eng.is_en_letter("J"))

    ua = Alphabet()
    print("\nIs 'Щ' a Ukrainian letter?")
    print(ua.is_ua_lang("Щ"))

    print("\nExample English text:")
    print(EngAlphabet.example())
