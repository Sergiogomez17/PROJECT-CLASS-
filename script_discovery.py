class ScriptDiscovery:

    def __init__(self, dom):
        self.dom = dom
        self.scripts = []

    def descubrir(self):
        """
        Recorre el DOM y localiza todos los elementos
        <script> que tengan atributo src.
        """

        self.scripts = []

        self._recorrer(self.dom)

        return self.scripts

    def _recorrer(self, nodo):

        # Verificar si el nodo actual es un script
        if nodo.nombre == "script":

            src = nodo.atributos.get("src")

            if src:
                self.scripts.append(src)

        # Recorrer recursivamente los hijos
        for hijo in nodo.hijos:
            self._recorrer(hijo)