
def matchingStrings(stringList, queries):
    freq = {}

    for s in stringList:
        if s in freq:
            freq[s] += 1
        else:
            freq[s] = 1

    result = []

    for q in queries:
        result.append(freq.get(q, 0))

    return result


n = int(input())

stringList = []
for i in range(n):
    stringList.append(input())

q = int(input())

queries = []
for i in range(q):
    queries.append(input())

result = matchingStrings(stringList, queries)

for count in result:
    print(count)
