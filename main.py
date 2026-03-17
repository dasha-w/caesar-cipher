alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
            'v', 'w', 'x', 'y', 'z']

'''
while
action = input decode of encode
    als anders, dan error

message = type de message

shift = met welk shift number


enocde is naar recht

def encoding(shift, action, message)
new_message = ''
if action == encode:
for i in message
    index = alfabet.index(i)
    new_index = index + shift
    new_message.append(alfabet[new_index])
    return encoded = ''.join(new_message)
if action == decode:
else: coding error

decode is naar links

encoding(shift, message)

doorgaan?
ja continue
n break    
'''
# kan ook if decode, dan shift *= -1
# if char in alphabet: dan doen, anders gewoon char
# !!!! als new char < 26 anders, index -26

def encoding(shift, action, message):
    new_message = ''

    try:
        if action == "encode":
            for i in message:
                index = alphabet.index(i)
                new_ind = index + shift
                new_message += alphabet[new_ind] if new_ind < 26 else alphabet[new_ind - 26] # toevoeging

        if action == "decode":
            for i in message:
                index = alphabet.index(i)
                new_ind = index - shift
                new_message += alphabet[new_ind] if new_ind < 26 else alphabet[new_ind - 26]

    except ValueError:
        print('There was an error.')

    else: return new_message


while True:
    action = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
    message = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    shift = shift % 26

    result = encoding(shift, action, message)

    print(result)

    again = input("Would you like tp encrypt/decrypt again? (y/n)")

    if again == 'y':
        continue
    if again == 'n':
        break
    else:
        print("Input was incorrect")
        again = input("Would you like to encrypt/decrypt again? (y/n)")
