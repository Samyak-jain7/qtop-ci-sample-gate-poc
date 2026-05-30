#!/usr/bin/env python3
"""Validate small sample directories and emit rendered artifacts."""

import argparse
import os
import sys


def iter_samples(samples_dir):
    for name in sorted(os.listdir(samples_dir)):
        path = os.path.join(samples_dir, name)
        if os.path.isdir(path):
            yield name, path


def validate_sample(name, path, output_dir):
    input_path = os.path.join(path, "input.txt")
    if not os.path.isfile(input_path):
        return "sample %s is missing input.txt" % name

    with open(input_path, "r", encoding="utf-8") as handle:
        text = handle.read().strip()

    if not text:
        return "sample %s has an empty input.txt" % name

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "%s.rendered.txt" % name)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("rendered:%s\n" % text)
    return None


def main():
    parser = argparse.ArgumentParser(description="Validate sample directories.")
    parser.add_argument("samples_dir")
    parser.add_argument("--output", default="build/sample-rendered")
    parser.add_argument("--max-failures", type=int, default=0)
    args = parser.parse_args()

    samples = list(iter_samples(args.samples_dir))
    if not samples:
        print("no samples found", file=sys.stderr)
        return 1

    failures = []
    for name, path in samples:
        failure = validate_sample(name, path, args.output)
        if failure:
            failures.append(failure)

    for failure in failures:
        print(failure, file=sys.stderr)

    passed = len(samples) - len(failures)
    print("Validated %s/%s samples" % (passed, len(samples)))
    return 0 if len(failures) <= args.max_failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
