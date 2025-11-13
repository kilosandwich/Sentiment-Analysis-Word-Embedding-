"""
Hello and Welcome To Dictionary Substitution.py 
created by Kilosandwich
The central concept of dictionary subsitution is syntacic evaluation of the words used by a user
and assigning a 'score' to them representing if the user views that word in a positive or negative way
#####################
UPDATE: Looks like this program merely approximated
sentiment specific word embeddings 
and PMI semantic orientation
WHICH HAS ALREADY BEEN DONE AND BEEN DONE BETTER
which means all of this is useless. Yay.

What does this mean?
1.) Time to see specific applications of sentiment word embeddings
2.) See if there have been any applications that can be used to determine
if a given message is optimized to its recipient based on their word-scores

#####################

This program requires:
1.) A CSV of the entire dictionary with default values assigned for some words whether they are good or bad
2.) A txt file containing a user's communications

This program outputs:
1.) An updated dictionary with the scores of the user's evaluation of those words

How this program works:
1.) A CSV of every word exists with a default score assigned to it, for example, "Good" has a score of 100,
"Bad" has a score of -100
2.) Each word in every sentence is considered, the score of a word is updated based on the scores of the words in
proximity of that word in the sentence.

What this program is useful for:
1.) Allows evaluation of a user's preffered language and non-preffered language, assessment of current sentiment
2.) Allows the alteration of a user's language through proximity placement of words to other words such as:
a.) Updating a web page dynamically to adjust word proximity for the user (especially useful in search engines)
b.) Altering recommended words in autocorrect to alter existing language
c.) Dynamic advertising maximizing language efficiacy tailored to the user

Future Features:
1.) Word frequency score - with score updated and reduced after a certain number of words passed with/without usage
2.) Syntactic detection - modification of score is increased if it is modified by another word based on its score
3.) Semantic detection - assigning word scores based on the exact definition, creation of new concepts
in the user dictionary and assigning scores to those concepts when used. Adjustment of meaning regardless of mispelling.
"""
#To Do List:
###Find a less clunky way rather than opening and closing the CSV every single time we want an update


#we need the CSV library to read the CSV file that contains the words and scores
import csv
import string
#define the filename you wish to open, this can be altered later
wordScore = "wordScore.csv"


def getWordScore(wordToGetScoreOf):
    #This function returns the score of a given word
    with open(wordScore, newline='') as csvfile:
        reader = csv.reader(csvfile)
        #convert the word into lowercase to make it possible to find it in csv format
        word = wordToGetScoreOf.lower()
        
            # Loop through each row
        for row in reader:
            # Check if the first column starts with "Good"
            if row and row[0] == word:
                #print(row)
                #check to see if a value is already there
                try:
                    return row[1]
                #if there is no value, return nothing
                except IndexError:
                    return 0
        #word doesn't exist, assume it was a mistake and count it for nothing
        return 0 

def updateWordScore(wordToUpdateScoreOf, scoreUpdate):
    #This function returns the score of a given word
    with open(wordScore, newline='') as csvfile:
        reader = csv.reader(csvfile)
        #convert the word into lowercase to make it possible to find it in csv format
        try:
            word = wordToUpdateScoreOf.lower()
        except:
            print("This guy fucked everything up: ", wordToUpdateScoreOf)
            # Loop through each row
        rows = []
        for row in reader:
            # Check if the first column starts with "Good"
            if row[0] == word:
                try:
                    row[1] = scoreUpdate
                except IndexError:
                    #no score exists? Simply make it exist
                    row.append(scoreUpdate)

            rows.append(row)
    #reopen the csv file, write to it
    with open(wordScore, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows(rows)
        print("I updated the csv file!")
def convertSentenceToScoreArray(sentence):
    #convertSentenceToScoreArray takes a sentence, separates each word into an array based on whitespace
    #then converts each word in the array into a new array entry with the word and score included
    #currently, this program ignores all puncutation and skips straight to the score

    #in the future, maybe create a new function that returns the entire row of wordscore.csv so comparisons can
    #be made dynamically if you wish to create additional entries.
    
    #Remove punctuation using translator
    translator = str.maketrans('','',string.punctuation)
    sentenceNoPunctuation = sentence.translate(translator)
    sentenceArray = sentenceNoPunctuation.split()
    for i in range(0,len(sentenceArray)):
        sentenceArray[i] = [sentenceArray[i],getWordScore(sentenceArray[i])]
    return sentenceArray

def littlePeakUpdate(sentenceArray):
    #the littlePeakupdate method uses the simple idea that if both neighbors are positive or negative
    #then the score update should be positive or negative
    change = 1
    for i in range(0,len(sentenceArray)):
        try: 
            forward1 = sentenceArray[i+1][1]
        except:
            forward1=0
        if i-1 < 0:
            backwards1 = 0
        else:
            backwards1 = sentenceArray[i-1][1]
        
        if forward1*backwards1 >0:
            updateWordScore(sentenceArray[i][0], sentenceArray[i][1]+change)
        elif forward1*backwards1 <0:
            updateWordScore(sentenceArray[i][0], sentenceArray[i][1]-change)
def oneLefty(sentenceArray):
    #onelefty is the simplist comparison tool,
    #if the guy before me is positive or negative, then surely I must be too!
    #look, the obvious will happen, if there are a predominance of positive or negative
    #words within a next, then inherently all the word scores will get skewed, especially 
    #if there are modifiers like 'the' or 'or'
    change = 1
    for i in range(0,len(sentenceArray)):
        if i-1 < 0:
            backwards1 = 0
        else:
            backwards1 = int(sentenceArray[i-1][1])

        if backwards1 > 0:
            print("Score update!: ", sentenceArray[i])
            updateWordScore(sentenceArray[i][0], int(sentenceArray[i][1])+change)
        elif backwards1 < 0:
            print("Score update!: ", sentenceArray[i])
            updateWordScore(sentenceArray[i][0], int(sentenceArray[i][1])-change)

def updateScoresBasedOnText(textToConvert):
    with open(textToConvert, 'r') as file:
        counter = 0
        for line in file:
            counter +=1
            #get rid of the periods
            sentence = line.strip()

            #convert the sentence into a score array
            scoreArray = convertSentenceToScoreArray(sentence)
            #apply method to updateScores
            oneLefty(scoreArray)
            if counter % 100 == 0:
                print(counter, "Lines counted so far")

updateScoresBasedOnText("frankenstein.txt")


print("I finished your code!")