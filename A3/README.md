This is a guessing game that asks the user to guess a secret number by telling the player whether their guess is too high/low, looping until the player gets it right, 
and tells them how many attempts it took them to guess correctly once they do. You can run this program by downloading the python file in the folder, following the
prompts, or changing the secret number to whichever number you wish and playing the game by running the program in your compiler.

<img width="1840" height="937" alt="Screenshot 2026-12-09 150518" src="https://github.com/user-attachments/assets/9cec3172-6b67-4f5d-94cd-e7fcb11168cb" />

Q: How do systems used for logins use limits on attempts, after which point, the accounts are locked?
A: Your attempts are tracked by account, and/or IP address. There is typically time windows in which the failed attempts must occur, and only if the threshold of 
failed attempts within that timeframe is exceeded, the account is locked. However, if the failed attempts are spread out over a longer period outside of the 
time window, the account is typically not locked.
