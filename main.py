from document_loader import DocumentLoader
from tokenizer import HTMLTokenizer
from lexer import HTMLLexer
from tree_builder import TreeBuilder
from dom_bridge import DOMBridge
from script_loader import ScriptLoader
from javascript_engine import JavaScriptEngine
from dom import Element
from tree_printer import print_tree
from browser import Browser


# =====================================
# 1. CARGAR DOCUMENTO HTML
# =====================================

loader = DocumentLoader()

html = loader.load(
    "resources/index.html"
)


# =====================================
# 2. TOKENIZAR HTML
# =====================================

tokenizer = HTMLTokenizer()

tokens = tokenizer.tokenize(
    html
)


# =====================================
# 3. ANALISIS LEXICO
# =====================================

lexer = HTMLLexer()

lexer_tokens = lexer.analyze(
    tokens
)


# =====================================
# 4. CONSTRUIR DOM
# =====================================

tree_builder = TreeBuilder()

dom = tree_builder.build(
    lexer_tokens
)


# =====================================
# 5. CREAR DOM BRIDGE
# =====================================

bridge = DOMBridge(
    dom
)


# =====================================
# 6. MOSTRAR DOM ORIGINAL
# =====================================

print(
    "=== DOM ANTES DE JAVASCRIPT ==="
)

print_tree(
    dom
)


# =====================================
# 7. BUSCAR <script src="">
# =====================================

script_src = None


def buscar_script(node):

    global script_src

    if isinstance(
        node,
        Element
    ):

        if node.tag == "script":

            script_src = (
                node.attributes.get(
                    "src"
                )
            )

            return

    for child in node.children:

        buscar_script(
            child
        )


buscar_script(
    dom
)


print(
    "\n=== SCRIPT ENCONTRADO ==="
)

print(
    script_src
)


# =====================================
# 8. CARGAR JAVASCRIPT
# =====================================

script_loader = ScriptLoader()

javascript = script_loader.load(
    "resources/" + script_src
)


# =====================================
# 9. CREAR MOTOR JAVASCRIPT
# =====================================

engine = JavaScriptEngine(
    bridge
)


# =====================================
# 10. EJECUTAR JAVASCRIPT
# =====================================

print(
    "\n=== EJECUTANDO JAVASCRIPT ==="
)

engine.execute(
    javascript.source
)


# =====================================
# 11. MOSTRAR DOM MODIFICADO
# =====================================

print(
    "\n=== DOM DESPUES DE JAVASCRIPT ==="
)

print_tree(
    dom
)


# =====================================
# 12. MOSTRAR MINIBROWSER
# =====================================

browser = Browser()

browser.display(
    dom
)