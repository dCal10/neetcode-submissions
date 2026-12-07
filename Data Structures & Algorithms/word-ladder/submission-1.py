import string
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        #build adj list
        adj_list = defaultdict(list)
        word_set = set(wordList)
        if beginWord not in word_set:
            word_set.add(beginWord)
            wordList.append(beginWord)

        
        for word in wordList:
            for index, oddOneOut in enumerate(word):
                for char in string.ascii_lowercase:
                    if char == oddOneOut:
                        continue
                    newStr = word[:index] + char + word[index + 1:]
                    if newStr in word_set:
                        adj_list[word].append(newStr)
        #print(adj_list)


        #do bfs to find shortest path. q stores len

        #if q empty at end but havent found word then retun 0

        def bfs (start: string, target: string) -> int:
            q = deque()
            q.append((start, 1))
            visited = set()
            visited.add(start)

            while q:
                #print(q)
                word, time = q.popleft()
                if word == target:
                    #print(word, time)
                    return time
                visited.add(word)
                for nei in adj_list[word]:
                    if nei in visited:
                        continue
                    q.append((nei, time + 1))
            return 0
        return bfs(beginWord, endWord)



        