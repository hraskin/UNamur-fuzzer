import hashlib
import random
import traceback

from fandango import Fandango
from fandango.language.tree import DerivationTree

MAX_POP = 200


class JsonFuzzer:
    """
    Code source form TP7 (author: Lucas Berg)
    """
    def __init__(self, grammar_path):
        with open(grammar_path, "r") as f:
            self.fandango = Fandango(f.read())

    def _generate_offspring(self, initial_population, count):
        """
        Generate offspring from an initial population using Fandango evolutive algorithm.
        Bound the population to a limit to avoid memory issue.

        :param initial_population: list of initial individuals
        :param count: number of offspring to generate
        :return: list of generated offspring
        """
        if len(initial_population) > MAX_POP:
            initial_population = random.sample(initial_population, MAX_POP)

        return self.fandango.fuzz(
            desired_solutions=len(initial_population) + count,
            initial_population=initial_population,
        )[len(initial_population):]

    def fuzz(self, exp, iteration_number, offspring_count, seeds):
        """
        Fuzzer algorithm, loads the initial seeds, generates fuzz, tests them with a given oracle, and save unexpected results.

        :param exp: experiment settings
        :param iteration_number: number of iterations to run
        :param offspring_count: number of offspring to generate per iteration
        :param seeds: list of initial seeds
        :return: tuple of bug corpus and final corpus
        """
        bug_corpus: dict[str, DerivationTree] = {}
        corpus: set[DerivationTree] = set()
        cmd = exp["cmd"]
        test_function = exp["test"]

        if seeds is not None:
            for i, seed in enumerate(seeds):
                print(f"Loading seed {i}", flush=True)
                corpus.update(self.fandango.parse(seed))

        try:
            candidates = self._generate_offspring(list(corpus), offspring_count)

            for i in range(iteration_number):
                print(f"Iteration {i} : {len(corpus)}", flush=True)

                for derivation_tree in candidates:
                    try:
                        test_function(derivation_tree, cmd)
                    except KeyboardInterrupt:
                        raise
                    except:
                        print("=" * 100, flush=True)
                        traceback.print_exc()
                        print("-" * 100, flush=True)
                        print(str(derivation_tree), flush=True)
                        print("=" * 100, flush=True)
                        bug_id = hashlib.sha256(traceback.format_exc().encode()).hexdigest()
                        bug_corpus[bug_id] = derivation_tree
                    else:
                        corpus.add(derivation_tree)

                candidates = self._generate_offspring(
                    [*corpus, *bug_corpus.values()],
                    offspring_count,
                )
        except KeyboardInterrupt:
            print("Exiting...")

        return bug_corpus, corpus
