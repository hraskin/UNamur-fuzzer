import argparse

from fuzzer.experiment import baseline_oracle, launch, ExpInfo, invalid_oracle, compare_oracle, compare_alternation_oracle

# See README.md for more information on the experiments
EXPERIMENTS = {
    "jq_baseline_exp": {
        "test": baseline_oracle,
        "cmd": ["jq", "."]
    },
    "jaq_baseline_exp": {
        "test": baseline_oracle,
        "cmd": ["jaq", "."]
    },
    "compare_exp": {
        "test": compare_oracle,
        "cmd": [["jq", "."], ["jaq", "."]]
    },
    "jq_invalid_exp": {
        "test": invalid_oracle,
        "cmd": ["jq", "."]
    },
    "jaq_invalid_exp": {
        "test": invalid_oracle,
        "cmd": ["jaq", "."]
    },
    "alternation_compare_exp": {
        "test": compare_alternation_oracle,
        "cmd": [["jq", "-cn"], ["jaq", "-cn"]]
    },
    "uri_compare_exp": {
        "test": compare_oracle,
        "cmd": [["jq", "-c", "tojson | @uri | @urid | fromjson"], ["jaq", "-c", "tojson | @uri | @urid | fromjson"]]
    }
}


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("-g", "--grammar", default="./grammars/json_grammar.fan")
    parser.add_argument("-e", "--experiment", default="jq_baseline_exp")
    parser.add_argument("-n", "--iterations", type=int, default=100)
    parser.add_argument("-s", "--offspring", type=int, default=50)
    parser.add_argument("-o", "--output", default="./bugs")
    parser.add_argument("-c", "--corpus")

    args = parser.parse_args()
    name = args.experiment

    exp_info = ExpInfo(name, args.iterations, args.offspring, args.corpus, args.grammar, args.output)
    exp = EXPERIMENTS[name]

    launch(exp_info, exp)


if __name__ == "__main__":
    main()
