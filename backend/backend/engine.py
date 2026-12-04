
import ast
import operator


class ZavenEngine:

    def __init__(self):
        self.name = "ZAVEN AI"
        self.version = "0.1"

        self.operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.Mod: operator.mod
        }

    def calculate(self, expression):
        try:
            tree = ast.parse(expression, mode="eval")

            def evaluate(node):
                if isinstance(node, ast.Expression):
                    return evaluate(node.body)

                if isinstance(node, ast.Constant):
                    if type(node.value) in (int, float):
                        return node.value

                if isinstance(node, ast.BinOp):
                    operation = self.operators.get(type(node.op))

                    if operation is None:
                        raise ValueError("Operação não permitida")

                    left = evaluate(node.left)
                    right = evaluate(node.right)

                    if isinstance(node.op, ast.Pow) and abs(right) > 10:
                        raise ValueError("Expoente muito grande")

                    return operation(left, right)

                raise ValueError("Expressão inválida")

            result = evaluate(tree)
            return str(result)

        except Exception:
            return None

    def respond(self, message):
        text = message.lower().strip()

        if not text:
            return "Digite uma mensagem para começar."

        if any(word in text for word in ["oi", "olá", "ola", "eae"]):
            return "Olá! Eu sou a ZAVEN AI. Como posso ajudar?"

        if "quem é você" in text or "quem e voce" in text:
            return "Sou a ZAVEN AI, uma inteligência artificial experimental em desenvolvimento."

        if "python" in text:
            return "Python é uma linguagem de programação muito utilizada em automação, aplicações web e inteligência artificial."

        if "html" in text:
            return "HTML é usado para estruturar páginas da internet."

        if "css" in text:
            return "CSS é usado para estilizar páginas, definindo cores, tamanhos e layouts."

        if "javascript" in text:
            return "JavaScript permite adicionar interatividade às páginas e aplicações web."

        if "ajuda" in text:
            return "Posso responder algumas perguntas básicas e realizar cálculos matemáticos simples."

        result = self.calculate(text)

        if result is not None:
            return f"O resultado é {result}."

        return (
            "Ainda estou aprendendo! Minha versão atual é experimental "
            "e possui recursos limitados."
        )
