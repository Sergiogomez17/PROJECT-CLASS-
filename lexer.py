class LexerToken:

    def __init__(
        self,
        token_type,
        tag=None,
        text=None,
        attributes=None
    ):

        self.token_type = token_type
        self.tag = tag
        self.text = text

        self.attributes = (
            attributes
            if attributes
            else {}
        )

    def __str__(self):

        if self.token_type == "TEXT":

            return f'TEXT("{self.text}")'

        return (
            f'{self.token_type}'
            f'({self.tag}, {self.attributes})'
        )


class HTMLLexer:

    def analyze(self, tokens):

        resultado = []

        for token in tokens:

            # -------------------------
            # OPEN TAG
            # -------------------------

            if token.startswith("OPEN_TAG("):

                contenido = token[9:-1]

                partes = contenido.split()

                etiqueta = partes[0]

                atributos = {}

                for atributo in partes[1:]:

                    if "=" in atributo:

                        clave, valor = atributo.split(
                            "=",
                            1
                        )

                        atributos[clave] = (
                            valor.strip('"')
                        )

                resultado.append(
                    LexerToken(
                        "OPEN_TAG",
                        etiqueta,
                        attributes=atributos
                    )
                )

            # -------------------------
            # CLOSE TAG
            # -------------------------

            elif token.startswith(
                "CLOSE_TAG("
            ):

                etiqueta = token[10:-1]

                resultado.append(
                    LexerToken(
                        "CLOSE_TAG",
                        etiqueta
                    )
                )

            # -------------------------
            # TEXT
            # -------------------------

            elif token.startswith("TEXT("):

                texto = token[5:-1]

                resultado.append(
                    LexerToken(
                        "TEXT",
                        text=texto
                    )
                )

        return resultado