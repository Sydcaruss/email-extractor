import pyperclip, re

# Find email address on clipboard.

email_re = re.compile(r'''(
    [a-zA-Z0-9._%+-]+  # username
    @  # @ symbol
    [a-zA-Z0-9.-]+  # domain name
    (\.[a-zA-Z]{2,4}){1,2}  # dot-something
    )''', re.VERBOSE)

text = str(pyperclip.paste())

matches = []
for groups in email_re.findall(text):
    matches.append(groups[0])

if len(matches) > 0:
    pyperclip.copy('\n'.join(matches))
    print('Copied to clipboard:')
    print('\n'.join(matches))
else:
    print('No phone numbers or email addresses found.')