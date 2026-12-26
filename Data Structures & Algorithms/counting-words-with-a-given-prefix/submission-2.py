class TrieNode:
    def __init__(self):
        self.children= {}
        self.count = 0

    def insert(self, word, length):
        curr = self
        for i in range(length):
            if word[i] not in curr.children:
                curr.children[word[i]] = TrieNode()
            curr = curr.children[word[i]]
            curr.count += 1

    def count_fn (self, pref):
        curr = self
        for c in pref:
            if c not in curr.children:
                return 0
            curr = curr.children[c]
        return curr.count
class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        trie = TrieNode()
        for word in words:
            if len(word)>= len(pref):
                trie.insert(word, len(pref))

        return trie.count_fn(pref)
