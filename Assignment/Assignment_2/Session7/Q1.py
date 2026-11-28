"""
1.<p>Create 'fest_feedback.py' with a string `feedback` of at least 60 
lowercase words, made of 5 invented visitor comments about a fictional college fest. 
Build a dictionary `char_freq` that counts how many times each letter appears, 
ignoring spaces and punctuation, and print every letter and its count in 
alphabetical order. Hint: `ch.isalpha()` filters letters; check `if ch in 
char_freq` before adding one to a count. Constraint: Count with a for loop; 
do not use `count()`.</p>

2.<p>Extend 'fest_feedback.py' with a word count. Remove the characters . , 
! ? from `feedback` using `replace()`, split it into words with `split()`, 
and build a dictionary `word_freq` of word counts. Print only the words that 
appear 2 or more times, with their counts. Make sure your text repeats at 
least 3 words.</p>

3.<p>Add a 'Top word' line to 'fest_feedback.py' that loops through 
`word_freq.items()` and prints the most frequent word and its count, 
ignoring the stop words in your list `['the', 'and', 'was', 'a', 'is', 'to']`
. For a tie, keep the first word found. Constraint: Do not use `max()`; 
track the highest count with a variable.</p>

4.<p>Finish 'fest_feedback.py' by wrapping the word counting in a function 
`analyse(text)` that prints total words, unique words and the top word for 
any text the user types with `input()`. Print 'No words found' for empty text. 
Test with an empty text, 'Great food, great music, great crowd!' (top word: 
great, 3 times) and one comment of your own. Paste the outputs as a comment 
at the end of the file.</p>"""

feedback = (
    "the robotics showcase was amazing and the live music kept everyone dancing all evening. "
    "food stalls had great snacks and the crowd energy was super fun. "
    "lighting and sound in the main arena was awesome and the volunteers were helpful. "
    "great workshops and fun games made the fest memorable for all visitors. "
    "the evening concert was great and the overall event was fun from start to end."
)

char_freq = {}
for ch in feedback:
    if ch.isalpha():
        if ch in char_freq:
            char_freq[ch] += 1
        else:
            char_freq[ch] = 1

for letter in sorted(char_freq):
    print(f"{letter}: {char_freq[letter]}")

cleaned_feedback = (
    feedback.replace(".", "")
    .replace(",", "")
    .replace("!", "")
    .replace("?", "")
)

words = cleaned_feedback.split()

word_freq = {}
for word in words:
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

print("\nWords appearing 2 or more times:")
for word, count in word_freq.items():
    if count >= 2:
        print(f"{word}: {count}")

stop_words = ["the", "and", "was", "a", "is", "to"]
top_word = None
top_count = 0

for word, count in word_freq.items():
    if word not in stop_words:
        if count > top_count:
            top_count = count
            top_word = word

if top_word is not None:
    print(f"\nTop word: {top_word} ({top_count})")
else:
    print("\nTop word: none")


def analyse(text):
    cleaned = (
        text.lower()
        .replace(".", "")
        .replace(",", "")
        .replace("!", "")
        .replace("?", "")
    )
    text_words = cleaned.split()

    if len(text_words) == 0:
        print("No words found")
        return

    freq = {}
    for word in text_words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

    best_word = None
    best_count = 0
    for word, count in freq.items():
        if word not in stop_words:
            if count > best_count:
                best_count = count
                best_word = word

    print(f"Total words: {len(text_words)}")
    print(f"Unique words: {len(freq)}")
    if best_word is not None:
        print(f"Top word: {best_word} ({best_count})")
    else:
        print("Top word: none")


user_input = input("\nEnter feedback text: ")
analyse(user_input)