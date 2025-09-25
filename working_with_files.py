s"""
Analyst Name : Mandela Philip Thomas
Project Detail :  Working with Files and mail merge
Date : Sept 15, 2025
"""

#create the file and add guess names to it

with open('guess_list.txt', 'a') as guess_list:
  guess_data_enter = input(str(" Enter Guess Name: "))
  guess_names = guess_list.write(guess_data_enter)

  #Read guess file data
  with open('guess_list.txt', 'r') as guess_list:
    guess_name = guess_list.readlines()
    print(guess_name)


#letter

letter =    '''
Subject: A little note from me to you

Dear [Recipient's Name],

I was just thinking about you and wanted to drop a line to say hello. It feels like it's been a while since we last properly caught up.
How have things been on your end? I hope everything is going well with your new job, the family, and that project you were working on.

Life here has been pretty good.  I've been spending a lot of time in the garden, I finally finished writing that book I told you about, and work has been busy but in a good way.

I was reminiscing about that trip we took to the beach. It always makes me smile to think about the fun times we've had.

Let's try to get together soon. Maybe we could grab coffee next week, go for a hike, or have a video call one evening.

Thinking of you and sending my best.

Warmly,

Mandela Thomas

    '''

 #write mail merge message to docx file

with open('gess_letter.docx', 'w') as guess_letter:
  for name in guess_name:
    guess_letter.write(letter.replace('[Recipient\'s Name]', name))
    print(letter.replace('[Recipient\'s Name]', name))