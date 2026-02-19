from random import choice

def create_password(length=12):
    if length < 8 :
        length = 8
    elif length > 255 :
        length = 255

    disp_length = length
    spec_count = choice([1, 2])
    disp_length -= spec_count
    min_count = int(length/2)
    disp_length -= min_count
    maj_count = int(disp_length/2)
    disp_length -= maj_count
    num_count = disp_length

    #print(min_count, maj_count, num_count, spec_count)

    min_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    maj_list = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    num_list = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    spec_list =['!', '?', '#', '@', '$', '&']

    comp_list = []

    for i in range(1,min_count+1):
        char = choice(min_list)
        comp_list.append(char)

    for i in range(1,maj_count+1):
        char = choice(maj_list)
        comp_list.append(char)

    for i in range(1,num_count+1):
        char = choice(num_list)
        comp_list.append(char)
        num_list.remove(char)
        if len(num_list) < 5 :
            num_list = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    for i in range(1,spec_count+1):
        char = choice(spec_list)
        comp_list.append(char)
        spec_list.remove(char)

    comp_list.append(choice(spec_list))

    password = ""
    while len(comp_list) > 0 :
        char = choice(comp_list)
        password += char
        comp_list.remove(char)

    return password




