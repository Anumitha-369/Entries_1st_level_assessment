word = "the cat and the dog and the bird"

count=0

for i in word:
    if len(word[i]) == word[count+1]:
      count+=1
      print(count)
