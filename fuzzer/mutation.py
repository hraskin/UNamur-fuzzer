MUTATION_CHARACTERS = '{}[]:'

def delete_char(original, random):
    """
    Mutate a string by deleting a char at a random position in the string.

    :param original: input string to mutate
    :param random: random number generator
    :return: mutated string and deleted character
    """
    if not original: return original
    i = random.randrange(len(original))
    return original[:i] + original[i + 1:], original[i]

def insert_char(original, random):
    """
    Mutate a string by adding a char at a random position in the string.
    The char is randomly chosen from a set of valid characters.

    :param original: input string to mutate
    :param random: random number generator
    :return: mutated string and inserted character
    """
    i = random.randrange(len(original) + 1)
    c = random.choice(MUTATION_CHARACTERS)
    return original[:i] + c + original[i:], c

MUTATIONS = [delete_char, insert_char]
