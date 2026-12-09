import json
import math
import sys
from pathlib import Path

NUMBER_CHARS = set("0123456789+-.eE,")


def is_overflow(x):
    """
    Check if a float is infinity or the maximum float value.

    :param x: the float to check
    :return: True if the float is infinity or the maximum float value, False otherwise
    """
    return isinstance(x, float) and (math.isinf(x) or abs(x) == sys.float_info.max)


def equivalent(expected, actual):
    """
    Recursively check if two JSON objects (dict, list, number, string, object) are equivalent.

    :param expected: expected JSON object
    :param actual: actual JSON object
    :return: True if the objects are equivalent, False otherwise
    """
    if isinstance(expected, dict) and isinstance(actual, dict):
        return (expected.keys() == actual.keys()
                and all(equivalent(expected[k], actual[k]) for k in expected))
    if isinstance(expected, list) and isinstance(actual, list):
        return (len(expected) == len(actual)
                and all(equivalent(e, a) for e, a in zip(expected, actual)))
    if isinstance(expected, float) and isinstance(actual, float):
        if is_overflow(expected) and is_overflow(actual):
            return (expected > 0) == (actual > 0)
        return expected == actual
    return expected == actual


def get_corpus(corpus_path):
    """
    Get the JSON corpus from directory.

    :param corpus_path: corupus path
    :return: list of JSON seeds
    """
    if corpus_path is not None:
        return [path.read_text() for path in Path(corpus_path).glob("*.json")]
    return []


def save_bugs(path, bug_corpus):
    """
    Save bugs to a directory.

    :param path: directory to save bugs in
    :param bug_corpus: dictionary of bugs
    """
    bugs = Path(path)
    bugs.mkdir(exist_ok=True)

    for bug_id, fuzz in bug_corpus.items():
        bug_file = bugs / f"{bug_id}.json"

        bug_file.write_text(str(fuzz))

    print(f"{len(bug_corpus)} bug(s) saved")


def python_says_valid(text):
    """
    Check if a string is valid JSON using the Python JSON lib.

    :param text: JSON text to validate
    :return: True if the JSON text is valid, false otherwise
    """
    try:
        json.loads(text)
        return True
    except ValueError:
        return False


def is_number_related(char):
    """
    Check if a character is related to a number.

    :param char: character to check
    :return: True if the character is related to a number, False otherwise
    """
    return char != "" and all(c in NUMBER_CHARS for c in char)
