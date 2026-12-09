import json

import random
from dataclasses import dataclass
from decimal import Decimal

from fuzzer.caller import call_cmd
from fuzzer.json_fuzzer import JsonFuzzer
from fuzzer.mutation import MUTATIONS
from fuzzer.utils import equivalent, get_corpus, save_bugs, python_says_valid, is_number_related


@dataclass
class ExpInfo:
    """Experiment settings."""
    def __init__(self, name, iterations, offspring, corpus, grammar, output):
        self.name = name
        self.iterations = iterations
        self.offspring = offspring
        self.corpus = corpus
        self.grammar = grammar
        self.output = output


def launch(exp_info, exp):
    """
    Launch an experiment.

    :param exp_info: experiment settings
    :param exp: experiment
    """
    seeds = get_corpus(exp_info.corpus)
    fuzzer = JsonFuzzer(exp_info.grammar)

    print("=" * 100)
    print(f"Launching Experiment: {exp_info.name} (iterations: {exp_info.iterations}, offspring: {exp_info.offspring})")

    bug_corpus, _ = fuzzer.fuzz(exp, exp_info.iterations, exp_info.offspring, seeds)
    save_bugs(exp_info.output, bug_corpus)

    print("End of Experiment")
    print("=" * 100)


#   ==================
#   ORACLE DEFINITIONS
#   ==================

def baseline_oracle(tree, cmd):
    """
    Oracle for baseline experiment.
    Send a fuzz to the JSON parser with a given cmd.
    Compare the output with the fuzz parsed with default JSON Python's lib.
    Raise exception when the JSON parser crashed or if the two parsed JSON did not match.

    :param tree: tree of the fuzz to test (input)
    :param cmd: JSON parser cmd to execute with input fuzz
    """
    out, code, err = call_cmd(tree, cmd)

    if code != 0:
        raise ValueError(f"Unexpected code {code}: {err}")

    expected = json.loads(str(tree))
    actual = json.loads(out)

    if not equivalent(expected, actual):
        raise ValueError(f"Expected {expected}, but got {actual}")


def compare_oracle(tree, cmds):
    """
    Oracle for the comparison of two JSON parser.
    Takes fuzz tree input, sends it to the parsers and compares the output or checks with one of the parsers crashed.
    Additionally, checks if the output match the expected output.

    :param tree: tree of the fuzz to test (input)
    :param cmds: commands to send to the parsers
    """
    out1, code1, err1 = call_cmd(tree, cmds[0])
    out2, code2, err2 = call_cmd(tree, cmds[1])

    expected = json.loads(str(tree))

    if code1 != code2 or code1 != 0:
        raise ValueError(f"Unexpected results: ({code1}) {err1} vs ({code2}) {err2}")

    if not equivalent(json.loads(out1), json.loads(out2)) or not equivalent(expected, json.loads(out1)):
        raise ValueError(f"Inconsistent outputs: {out1} vs {out2}")


def invalid_oracle(tree, cmd, logging=False):
    """
    Oracle for slightly invalid JSON experiment. Mutate a fuzz by randomly choosing a mutation.
    Raise an exception if the mutated JSON is accepted by the JSON parser when it should be rejected, or vice versa.

    :param tree: tree of the fuzz to test (input)
    :param cmd: JSON parser cmd to execute with input fuzz
    :param logging: logging mode
    """
    original = str(tree)
    rnd = random.Random(original)
    mutation = rnd.choice(MUTATIONS)
    mutated, deleted = mutation(original, rnd)

    out, code, err = call_cmd(mutated, cmd)

    if code not in [0, 5]:
        raise ValueError(f"Unexpected code {code}: {err}")

    # Experiment showed that the JSON parsers are more flexible regarding number definition than the Python JSON lib (accept 07 to be 7, while Python raise an exception)
    # For this reason this condition branch avoid false positive results
    if is_number_related(deleted):
        return

    valid = python_says_valid(mutated)
    if not valid and code == 0:
        raise ValueError(f"JSON parser should not accept: {original} -> {mutated} ({deleted})")
    if valid and code != 0:
        raise ValueError(f"JSON parser should not refuse: {original} -> {mutated} ({deleted})")

    if logging and valid:
        print("JSON parser was right to accept")
    elif logging:
        print("JSON parser was right to refuse")


def compare_alternation_oracle(tree, cmds):
    """
    Oracle for the alternation experiment.
    Takes a fuzz tree which is inserted inside the alternation JSON parser's cmd.
    It compares the output of the two parsers and checks if a parser crashed.

    :param tree: tree of the fuzz to test (input)
    :param cmds: commands to send to the parsers for the alternation cmd
    """
    flt = f"({tree}) // 1"
    out1, code1, err1 = call_cmd(tree, cmds[0] + [flt])
    out2, code2, err2 = call_cmd(tree, cmds[1] + [flt])

    if code1 != code2 or code1 != 0:
        raise ValueError(f"Unexpected results: ({code1}) {err1} vs ({code2}) {err2}")

    # Format the results for the comparison
    out1 = f"[{out1.rstrip('\n').replace('\n', ',')}]"
    out2 = f"[{out2.rstrip('\n').replace('\n', ',')}]"

    result1 = json.loads(out1, parse_float=Decimal, parse_int=Decimal)
    result2 = json.loads(out2, parse_float=Decimal, parse_int=Decimal)

    if result1 != result2:
        raise ValueError(f"Inconsistent values: {result1} vs {result2}")
