# ==========================================
# Step 1: Preloaded Feedbacks (Given Data)
# ==========================================
feedback_data = {
    'S_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Name': ['Ravi', 'Meera', 'Sam', 'Anu', 'Raj', 'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha'],
    'Feedback': [
        '  Very   GOOD  Service!!!',
        'poor support, not happy   ',
        'GREAT experience! will come again.',
        'okay   okay...',
        '  not   BAD',
        'Excellent care, excellent staff!',
        'good food and good ambience!',
        'Poor response and poor handling of issue',
        'Satisfied. But could be better.',
        'Good support... quick service.'
    ],
    'Rating': [5, 2, 5, 3, 2, 5, 4, 1, 3, 4]
}

# ==========================================
# Step 2: Add More Feedbacks
# ==========================================
print("--- Add New Feedbacks ---")
num_new = int(input("How many more feedbacks do you want to add? "))

for _ in range(num_new):
    # Automatically increment S_No based on the last entry
    next_sno = feedback_data['S_No'][-1] + 1
    
    print(f"\nEntering details for S_No {next_sno}:")
    name = input("Enter Name: ")
    feedback_text = input("Enter Written Feedback: ")
    
    # Validate rating is between 1 and 5
    while True:
        rating = int(input("Enter Rating (1-5): "))
        if 1 <= rating <= 5:
            break
        print("Invalid rating! Please enter a number between 1 and 5.")
        
    # Append new data to the dictionary lists
    feedback_data['S_No'].append(next_sno)
    feedback_data['Name'].append(name)
    feedback_data['Feedback'].append(feedback_text)
    feedback_data['Rating'].append(rating)

# ==========================================
# Step 3: Text Cleaning
# ==========================================
punctuations = ['.', ',', '!', '?']

for i in range(len(feedback_data['Feedback'])):
    text = feedback_data['Feedback'][i]
    
    # 1. Remove punctuation (., ! ?)
    for p in punctuations:
        text = text.replace(p, '')
        
    # 2. Convert to lowercase
    text = text.lower()
    
    # 3. Replace multiple spaces with a single space & remove leading/trailing spaces
    # .split() splits by any whitespace and removes leading/trailing spaces automatically
    cleaned_text = ' '.join(text.split())
    
    # Update the dictionary with cleaned text
    feedback_data['Feedback'][i] = cleaned_text

# ==========================================
# Step 4: Word Count Insights
# ==========================================
def count_word_in_feedbacks(word):
    target = word.lower()
    count = 0
    for fb in feedback_data['Feedback']:
        # Splitting into words ensures exact word matches (e.g., 'good' won't match 'goodness')
        words_in_fb = fb.split()
        if target in words_in_fb:
            count += 1
    return count

print("\n--- Word Count Insights ---")
print(f"Number of feedbacks containing 'good': {count_word_in_feedbacks('good')}")
print(f"Number of feedbacks containing 'poor': {count_word_in_feedbacks('poor')}")
print(f"Number of feedbacks containing 'excellent': {count_word_in_feedbacks('excellent')}")

# ==========================================
# Step 5: Final Summary & Insights
# ==========================================
print("\n--- Final Cleaned Feedback Data ---")
for key, value in feedback_data.items():
    print(f"{key}: {value}")

# 1. Average rating
avg_rating = sum(feedback_data['Rating']) / len(feedback_data['Rating'])
print(f"\nAverage Rating: {avg_rating:.2f}")

# 2. Longest comment (in terms of word count)
longest_fb = ""
longest_user = ""
max_words = 0

for i in range(len(feedback_data['Feedback'])):
    current_fb = feedback_data['Feedback'][i]
    word_count = len(current_fb.split())
    
    if word_count > max_words:
        max_words = word_count
        longest_fb = current_fb
        longest_user = feedback_data['Name'][i]

print(f"\nLongest Feedback ({max_words} words) by {longest_user}:")
print(f"'{longest_fb}'")

# 3. Unique words across all feedbacks
unique_words = set()
for fb in feedback_data['Feedback']:
    for word in fb.split():
        unique_words.add(word)

print(f"\nUnique Words Used ({len(unique_words)} total):")
print(sorted(list(unique_words)))

# ==========================================
# Optional: Sort Feedbacks by Rating
# ==========================================
print("\n--- Feedbacks Sorted by Rating (Highest to Lowest) ---")
# Combine lists using zip()
combined_data = list(zip(
    feedback_data['Rating'], 
    feedback_data['S_No'], 
    feedback_data['Name'], 
    feedback_data['Feedback']
))

# Sort by Rating (the first element in each tuple) in descending order
sorted_feedbacks = sorted(combined_data, key=lambda x: x[0], reverse=True)

for rating, sno, name, fb in sorted_feedbacks:
    print(f"Rating: {rating} | S_No: {sno} | Name: {name} | Feedback: {fb}")
