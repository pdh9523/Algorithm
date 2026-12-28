class Node:
    def __init__(self):
        self.children = dict()


class Trie:
    def __init__(self):
        self.root = Node()

    def insert(self, word):
        now = self.root
        for char in word:
            now = now.children.setdefault(char, Node())

def dfs(now: Node, word=""):
    global ans
    if len(word)+1 >= len(ans): return
    
    for x in "ACGT":
        if x not in now.children:
            ans = word + x
            return
    
        dfs(now.children.get(x), word+x)

S = input()
length = len(S)
trie = Trie()

k = 1
while 4**k <= length:
    k += 1

for i in range(length):
    trie.insert(S[i:i+k])

ans = S+"A"
dfs(trie.root)
print(ans)
