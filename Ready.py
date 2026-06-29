import sys
import time

def slide_print(text, delay=0.03):
    """Prints text with a typing/sliding effect character by character."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print() # New line at the end

def pause(seconds=1):
    """Creates a brief pause between steps for a smooth transition."""
    time.sleep(seconds)

# --- START OF THE APP ---

slide_print('Assalam o Alaikum')
slide_print('This app is made by Muhammad Ahmad')
pause(1)
print('-' * 40) # Visual separator

# Question 1: Parent Check
while True:
    slide_print('\nTo start things off, please tell me if you are the Father or the Mother of the child.')
    q1 = input('Are you the Father or the Mother of the child? ').strip().capitalize()
    
    if q1 == 'Father' or q1 == 'Mother':
        pause(0.5)
        slide_print(f'\nWelcome {q1}! 🎉')
        break
    else:
        slide_print('❌ Please enter a valid input (Father/Mother).')
        pause(1)

print('-' * 40)
pause(1)

# Question 2: The Satisfaction Check
while True:
    q2 = input('\nAre you happy with your son? (Yes/No): ').strip().capitalize()
    
    if q2 == 'Yes':
        pause(0.5)
        slide_print('\nThat is great to hear! He might not say it, but he loves you more than anything! ❤️')
        break
    else:
        pause(0.5)
        slide_print('Let\'s try that again... 😉')
        pause(1)

print('-' * 40)
pause(1.5)

# Question 3: The Climax 💰
slide_print('\nNow for the most important question...')
pause(1)
q3 = input('When is the pocket money going to increase? ')

pause(1)
slide_print('\n💡 Try to increase the pocket money as soon as possible.')
pause(1.5)
slide_print('✨ I love you Guys, I will always be your son and I will always love you. ✨')