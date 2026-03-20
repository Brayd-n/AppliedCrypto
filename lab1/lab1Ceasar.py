# Et tu, Brute?
#
# Team Name: Zodiac Coderz  
# Members:Braydon Callender, Austin Hauge, Lane Aguillard, Samuel Cook, Eli St. Germain
# A program that attempts to solve cipher texts that are shifted by some number.

from sys import stdin
import re


# the alphabet
ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789`~!@#$%^&*()-_=+[{]}\\|;:'\",<.>/? "


# Load the dictionary of words from a file
def load_dictionary(filepath):
    words = set() #get a set of words from the file, and add them to the set
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            words.add(line.strip().lower())
    return words #return the set of words

def score_text(text, dictionary):
    words = re.findall(r'\b\w+\b', text.lower()) #get all the words from the text, and convert them to lowercase
    if not words: #if there are no words in the text, return a score of 0
        return 0
    
    score = sum(len(w) for w in words if w in dictionary) #score the text by summing the lengths of the words that are in the dictionary
    return score #return the score of the text


def Decrypt(ciphertext, shift): 
    result = []
    L = len(ALPHABET)
    for c in ciphertext:
        if c in ALPHABET: 
            idx = ALPHABET.index(c)
            result.append(ALPHABET[(idx - shift) % L]) #shift the character back by the shift amount, and add it to the result
        else:
            result.append(c) #if the character is not in the alphabet, add it to the result without shifting
    return ''.join(result) #return the decrypted text as a string

def solve(ciphertext, dictionary):
    best_score = 0
    best_shift = 0
    best_text = ""
    L = len(ALPHABET)
    
    for shift in range(L): #try all the possible shifts we can
        plaintext = Decrypt(ciphertext, shift) #decrypt the text with the current shift
        score = score_text(plaintext, dictionary) #score the decrypted text
        if score > best_score: #if the score of the decrypted text is better than the best score we have so far, update the best score, best shift, and best text
            best_score = score
            best_shift = shift
            best_text = plaintext
            
            
        return best_text, best_shift #return the best decrypted text and the shift that was used to decrypt it
    
    
    
