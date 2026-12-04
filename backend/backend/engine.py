
import re
import ast
import operator

class ZavenEngine:
    def __init__(self):
        self.name = "ZAVEN AI"
        self.version = "0.1.0"

        self.operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
        }

    def calculate(self, expression):
        try:
            tree = ast.parse(expression, mode="eval")
            return self.evaluate(tree.body)
        except Exception:
            return None

    def evaluate(self, node):
        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value
            raise ValueError("Valor inválido")

        if isinstance(node, ast.BinOp):
            operation = self.operators.get(type(node.op))

            if operation is None:
                raise ValueError("Operação não permitida")

            left = self.evaluate(node.left)
            right = self.evaluate(node.right)

            if abs(right) > 1000000 or abs(left) > 1000000:
                raise ValueError("Número muito grande")

            return operation(left, right)

        raise ValueError("Expressão não permitida")

    def respond(self, message, history=None):
        original = message.strip()
        text = original.lower()

        if not original:
            return "Digite uma mensagem para começar."

        if len(original) > 4000:
            return "Sua mensagem é muito longa. Tente resumir."

        if any(word in text for word in ["oi", "olá", "ola", "eae"]):
            return (
                "Olá! Eu sou a ZAVEN AI, "
                "uma assistente experimental criada em Python."
            )

        if "seu nome" in text or "quem é você" in text:
            return (
                "Sou a ZAVEN AI, uma inteligência artificial "
                "experimental desenvolvida pela ZAVEN."
            )

        if "python" in text:
            return (
                "Python é uma linguagem de programação versátil. "
                "Posso ajudar com conceitos, exemplos e estruturação "
                "de programas Python."
            )

        if "html" in text:
            return (
                "HTML é utilizado para estruturar páginas web. "
                "Ele trabalha junto com CSS e JavaScript."
            )

        if "javascript" in text:
            return (
                "JavaScript permite adicionar interatividade "
                "a sites e aplicações web."
            )

        if "css" in text:
            return (
                "CSS controla a aparência das páginas, "
                "incluindo cores, tamanhos e posicionamento."
            )

        if "linguagem" in text:
            return (
                "Posso conversar sobre Python, JavaScript, "
                "HTML, CSS e outras linguagens. "
                "Meu conhecimento atual é limitado."
            )

        match = re.fullmatch(
            r"\s*(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)\s*",
            original
        )

        if match:
            result = self.calculate(original)

            if result is not None:
                return f"O resultado é {result}."

        if "ajuda" in text:
            return (
                "Posso responder perguntas básicas, explicar "
                "programação e realizar cálculos simples. "
                "Ainda estou em desenvolvimento."
            )

        return (
            "Recebi sua mensagem! Ainda não tenho capacidade "
            "de compreender perguntas gerais como um modelo "
            "de linguagem avançado. Meu núcleo está em "
            "desenvolvimento pela equipe ZAVEN."
        )
