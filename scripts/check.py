"""Build deterministic execution waves in input order. Defer conflicts on identical write keys. Declare read dependencies explicitly and normalize aliases before scheduling."""
import argparse
import json
import math
from pathlib import Path

EXAMPLE = json.loads(r'''{"work":[{"id":"brief","needs":[],"writes":["scope"]},{"id":"spec","needs":["brief"],"writes":["contract"]},{"id":"review","needs":["brief"],"writes":["contract"]}]}''')
EXPECTED = json.loads(r'''{"waves":[["brief"],["spec"],["review"]]}''')


def require(ok):
    if not ok:
        raise ValueError("Invalid or inconsistent input")


def label(value):
    require(type(value) is str and value.strip() and value.isprintable())
    return value


def ids(items):
    require(type(items) is list and all(label(x) for x in items))
    require(len(items) == len(set(items)))
    return items


def number(x):
    require(type(x) in (int, float) and math.isfinite(x) and x >= 0)
    return x


def records(d, key, empty=False):
    rows = d[key]
    require(type(rows) is list and len(rows) <= 2000 and (rows or empty))
    ids([x["id"] for x in rows])
    return rows


def evaluate(d):
    work = records(d,"work")
    done,waves = set(),[]
    while len(done)<len(work):
        wave,busy = [],set()
        for x in work:
            keys = set(ids(x["writes"]))
            if x["id"] not in done and set(ids(x["needs"]))<=done and not keys.intersection(busy):
                wave.append(x["id"])
                busy.update(keys)
        require(wave)
        waves.append(wave)
        done.update(wave)
    return {"waves":waves}


def decode(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def invalid(_):
    raise ValueError("Use finite numbers")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--example", action="store_true")
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.example:
            output = EXAMPLE
        elif args.self_test:
            require(evaluate(EXAMPLE) == EXPECTED)
            for bad in ({}, None, []):
                try:
                    evaluate(bad)
                except (TypeError, KeyError, ValueError):
                    continue
                raise ValueError("Unexpected acceptance")
            output = {"self_test":"pass"}
        else:
            path = args.input
            require(path.is_file() and not path.is_symlink())
            with path.open("rb") as f:
                raw = f.read(2_000_001)
            require(len(raw) <= 2_000_000)
            data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=decode, parse_constant=invalid)
            require(type(data) is dict)
            output = evaluate(data)
        print(json.dumps(output, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, KeyError, TypeError, AttributeError, OSError, OverflowError, RecursionError):
        parser.error("Invalid input. Compare your local JSON with --example and check IDs and units.")


if __name__ == "__main__":
    main()
