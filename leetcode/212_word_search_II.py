# !code: 212, !difficulty: hard, !from: https://leetcode.com/problems/word-search-ii

'''Problem:
Given an m x n board of characters and a list of strings words, return all words on the board.

Each word must be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring.
The same letter cell may not be used more than once in a word.

Constraints:
- m == board.length
- n == board[i].length
- 1 <= m, n <= 12
- board[i][j] is a lowercase English letter
- 1 <= words.length <= 3 * 104
- 1 <= words[i].length <= 10
- words[i] consists of lowercase English letters
- All the strings of words are unique

Input: board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]
Output: ["eat","oath"]

Input: board = [["a","b"],["c","d"]], words = ["abcb"]
Output: []
'''

'''Related problems:
This problem is a follow-up of the problem Word Search (LC79) and can be solved using the same approach alognside a trie data structure.
Also look at patterns/backtracking/word_search.py for the solution to the problem.
'''

# solution one with backtracking and trie
# Complexity:
# O(i*j*4^n) time, where n is the length of the longest word and i, j are the dimensions of the board
# O(k*n) space - where k is the number of words in words and n is the length of the longest word
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def add(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.is_end = True

class Solution:
    def findWords(self, board, words):
        trie = Trie()
        # add all the words into the trie so that we can search them later
        for w in words:
            trie.add(w)

        # a set because we don't want duplicates in the result
        res = set()
        for row in range(len(board)):
            for col in range(len(board[0])):
                self.backtrackExists(board, trie.root, '', row, col, res)

        return list(res)

    # word is used to keep track of the word formed so far
    # if the word is in the trie (meaning the node.is_end is True)
    # we add it to the result
    def backtrackExists(self, board, node, word, row, col, res):
        if row < 0 or row >= len(board) or col < 0 or col >= len(board[0]):
            return

        # if the node has no children with the current character,
        # so the current word is not in the trie (true also if the character is already visited)
        if board[row][col] not in node.children:
            return

        c = board[row][col]

        # move to the next node and add the character to the word
        node = node.children[c]
        word += c
        # if the current word is in the trie, add it to the result 
        if node.is_end:
            res.add(word)

        # mark the current cell as visited
        board[row][col] = '/'

        self.backtrackExists(board, node, word, row + 1, col, res)
        self.backtrackExists(board, node, word, row, col + 1, res)
        self.backtrackExists(board, node, word, row - 1, col, res)
        self.backtrackExists(board, node, word, row, col - 1, res)

        # backtrack by replacing the current cell with its original value
        board[row][col] = c

# solution two with backtracking only
# Complexity:
# O(m*(i*j)*4^n) time, where n is the length of the word where m is the number of words in words
# and i and j are the dimensions of the board
# O(m) space, where m is the number of words in words, because, in the worst case they are all present 
class Solution:
    def findWords(self, board, words):
        if not words:
            return True

        found = []
        # do the solution of the problem Word Search (LC79)
        # for each word in words
        for word in words:
            if self.findWord(board, word):
                found.append(word)

        return found

    def findWord(self, board, word):
        if len(word) < 1:
            return True

        for row in range(len(board)):
            for col in range(len(board[0])):
                if self.backtrackExists(board, word, row, col, 0):
                    return True

        return False

    def backtrackExists(self, board, word, row, col, ix):
        if row < 0 or row >= len(board) or col < 0 or col >= len(board[0]):
            return False

        if board[row][col] != word[ix]:
            return False

        if ix == len(word) - 1:
            return True

        current, board[row][col] = board[row][col], '/'

        exists = self.backtrackExists(board, word, row + 1, col, ix + 1) or \
            self.backtrackExists(board, word, row, col + 1, ix + 1) or \
            self.backtrackExists(board, word, row - 1, col, ix + 1) or \
            self.backtrackExists(board, word, row, col - 1, ix + 1)

        board[row][col] = current

        return exists