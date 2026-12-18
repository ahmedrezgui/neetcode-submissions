class PrefixTree:

    def __init__(self):
        self.children = {}
        self.end_of_word = False

    def insert(self, word: str) -> None:
        current_node = self
        for c in word:
            if c not in current_node.children:
                current_node.children[c] = PrefixTree()
            current_node = current_node.children[c]
        current_node.end_of_word = True

    def search(self, word: str) -> bool:
        current_node = self
        for c in word:
            if c not in current_node.children:
                return False
            current_node= current_node.children[c]
        return current_node.end_of_word

    def startsWith(self, prefix: str) -> bool:
        current_node = self
        for c in prefix:
            if c not in current_node.children:
                return False
            current_node = current_node.children[c]
        
        return True
        