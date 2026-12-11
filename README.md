# Fuzzer Project

Author: Hugo Raskin \
Year: Q1 2026-2027

---
## Description

This project is the implementation of fuzzing campaign for JSON parser tools.
The target parsers are [jq](https://jqlang.org/) and [jaq](https://gedenkt.at/jaq/manual/) (a reimplementation of jq in Rust).

Different experiments (see below) are defined to compare simple to complex parser filters. 
In those experiments, the parser are compared between themselves or using the standard Python JSON parser lib using a technique of **Differential Fuzzing**.
The fuzzing campaign uses the tools in **black box mode**.

For more information on the Fuzzing campaign, please refer to the [report](https://github.com/hraskin/UNamur-fuzzer/blob/main/hugo_raskin_report.pdf).

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

⚠️ Both jq and jaq **MUST BE** installed on the host machine and accessible through the terminal by the Python Fuzzer.
The installation procedure of both tools can be found here: [jq](https://jqlang.org/download/) and [jaq](https://github.com/01mf02/jaq#installation).

## Execution

The program can be run with different arguments:

```bash
python3 main.py [args..]
```

- **--grammar (-g):** Path to the grammar file. *Default: ./grammars/json_grammar.fan*
- **--experiment (-e):** Name of the experiment to be run. *Default: jq_baseline_exp*
- **--iterations (-n):** Number of iterations. *Default: 100*
- **--offspring (-s):** Number of offspring. *Default: 50*
- **--output (-o):** Output directory. *Default: ./bugs*
- **--corpus (-c):** Corpus directory.

## Experiments

All experiments (beside *alternation_compare_exp*) use *./grammars/json_grammar.fan*.

The list of available experiments is as follows:
- **jq_baseline_exp:** Fuzzing using the jq identity filter and compare the results with the Python JSON lib.
- **jaq_baseline_exp:** Fuzzing using the jaq identity filter and compare the results with the Python JSON lib.
- **compare_exp:** Fuzzing using the jq and jaq identity and compare the results between jq and jaq.
- **jq_invalid_exp:** Fuzzing the jq identity filter by mutating the fuzz to make it slightly invalid. Checking if the  parser is right / wrong to accept / reject the fuzz.
- **jaq_invalid_exp:** Fuzzing the jaq identity filter by mutating the fuzz to make it slightly invalid. Checking if the  parser is right / wrong to accept / reject the fuzz.
- **alternation_compare_exp:** Experiment for comparing alternation behavior between jq and jaq. The doc on the alternation filter can be found [here](https://jqlang.org/manual/#alternative-operator).  **⚠️ WARNING:** this experiments uses *./grammars/alternation_grammar.fan*
- **uri_compare_exp:** Fuzzing a pipeline filter and compare the actual results with the expected results using the Python JSON lib and tools' output. The pipeline is : `tojson | @uri | @urid | fromjson`, 1) parse a JSON to a string, 2) encode the string using URL representation, 3) decode the URL representation to a string, and 4) parse the string to a JSON object.
