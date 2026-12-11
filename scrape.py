import csv
from collections import Counter

wordlist = []

with open("lexicon.tex","r",encoding='utf-8-sig') as f:
    lexicon = f.read()
    countentries = lexicon.count('\\entry{')
    entry = lexicon.index('\\entry{')
    #print('Entry index: ' + str(entry)) #WATCH
    firstbracket = lexicon.index('}',entry)
    #print('First bracket index: ' + str(firstbracket)) #WATCH
    word = lexicon[entry+7:firstbracket]
    #print(word) #WATCH
    if len(word) == 5:
        wordlist.append(word.lower())
    #print(wordlist) #WATCH
    i = 1
    while i < countentries:
        entry = lexicon.index('\\entry{',firstbracket)
        firstbracket = lexicon.index('}',entry)
        word = lexicon[entry+7:firstbracket]
        if len(word) == 5 and word[0] != "-":
            wordlist.append(word.lower())
        i += 1
