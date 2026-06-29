#anagram= character and count of word should be equal

word1="silent"

word2="listen"

anagram=True

for ch in word1:

    if word1.count(ch)!=word2.count(ch):

        anagram=False

        break

print(anagram)
