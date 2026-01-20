import os
import re
import requests
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()


class Calculator:
    @staticmethod
    def calculate(expression: str) -> float:
        clean_expr = re.sub(r'[^0-9+\-*/().\s]', '', expression)
        return eval(clean_expr)


class NumberSystemConverter:
    @staticmethod
    def decimal_to_roman(num: int) -> str:
        try:
            url = "https://romans.justyy.workers.dev/api/romans/"
            params = {"n": int(num)}
            data = requests.get(url, params=params, timeout=10).json()
            return data.get("result")
        except Exception as e:
            return f"Roman API error: {e}"

    @staticmethod
    def decimal_to_egyptian(num: int) -> str:
        if num <= 0 or num > 9999:
            return "Number out of range"
        symbols = {1000: "𓆼", 100: "𓍢", 10: "𓎆", 1: "𓏺"}
        result = ""
        for value in symbols:
            count = num // value
            result += symbols[value] * count
            num -= value * count
        return result

    @staticmethod
    def decimal_to_chinese(num: int) -> str:
        if num == 0:
            return "零"
        digits = ["零", "一", "二", "三", "四", "五", "六", "七", "八", "九"]
        units = ["", "十", "百", "千", "万"]
        result = ""
        s = str(num)
        for i, d in enumerate(s):
            n = int(d)
            pos = len(s) - i - 1
            if n:
                if pos == 1 and n == 1 and len(s) == 2:
                    result += units[pos]
                else:
                    result += digits[n] + units[pos]
            elif not result.endswith("零"):
                result += "零"
        return result.rstrip("零")

    @staticmethod
    def convert(number: str, target: str) -> str:
        num = int(number)
        target = target.lower()
        if target == "roman":
            return NumberSystemConverter.decimal_to_roman(num)
        if target == "egyptian":
            return NumberSystemConverter.decimal_to_egyptian(num)
        if target == "chinese":
            return NumberSystemConverter.decimal_to_chinese(num)
        return "Unknown system"


class QuestionClassifier:
    @staticmethod
    def parse_math(text: str):
        text = text.lower()
        for w, s in {
            "plus": "+",
            "minus": "-",
            "times": "*",
            "multiplied by": "*",
            "multiply": "*",
            "divided by": "/",
            "divide": "/"
        }.items():
            text = text.replace(w, s)

        if re.search(r"\d+\s*[\+\-\*/]\s*\d+", text):
            return text
        return None

    @staticmethod
    def parse_conversion(text: str):
        match = re.search(
            r"^convert\s+(\d+)\s+(to|into)\s+(roman|egyptian|chinese)$",
            text.lower()
        )
        if match:
            return match.group(1), match.group(3)
        return None


class AIAssistant:
    def __init__(self, api_key: str):
        self.client = InferenceClient(api_key=api_key)
        self.calculator = Calculator()
        self.converter = NumberSystemConverter()
        self.classifier = QuestionClassifier()

    def chat(self, user_message: str) -> str:
        math_expr = self.classifier.parse_math(user_message)
        if math_expr:
            print("[Decision] Using Calculator")
            return f"🧮 Result: {self.calculator.calculate(math_expr)}"

        conversion = self.classifier.parse_conversion(user_message)
        if conversion:
            print("[Decision] Using Number Converter")
            number, system = conversion
            return f"🔢 Conversion: {self.converter.convert(number, system)}"

        print("[Decision] Using LLM")
        response = self.client.chat.completions.create(
            model="meta-llama/Llama-3.3-70B-Instruct",
            messages=[{"role": "user", "content": user_message}],
            max_tokens=300
        )
        return response.choices[0].message.content


def main():
    print("=" * 40)
    print("AI Assistant")
    print("=" * 40)
    print("🧮 Calculator")
    print("🔢 Conversion: Roman | Egyptian | Chinese")
    print("💬 General questions\n")

    api_key = os.getenv("HUGGINGFACE_API_KEY")
    if not api_key:
        print("❌ Set the HUGGINGFACE_API_KEY environment variable")
        return

    assistant = AIAssistant(api_key)

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["exit", "quit"]:
            break
        print(f"Assistant: {assistant.chat(user_input)}\n")


if __name__ == "__main__":
    main()
