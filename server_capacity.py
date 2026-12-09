"""Plan server load sweeps and rank measured results; never launch workloads."""
import argparse
import itertools
import json
import statistics
from collections import defaultdict

def plan(cpus, max_jobs):
    if cpus < 1 or max_jobs < 1:
        raise ValueError("positive CPU and job limits required")
    return [{"jobs": j, "threads_per_job": t}
            for j, t in itertools.product(range(1, min(cpus, max_jobs)+1), range(1, cpus+1))
            if j*t <= cpus]

def rank(rows, min_repeats=3):
    groups = defaultdict(list)
    for row in rows:
        key = (row["machine"], row["workload"], row["workload_revision"],
               row["jobs"], row["threads_per_job"])
        groups[key].append(row)
    results = []
    for key, samples in groups.items():
        if len(samples) < min_repeats or not all(
            s.get("admission_passed") is True and s.get("resource_limits_passed") is True
            and s.get("errors") == 0 and s.get("elapsed_s", 0) > 0
            and s.get("completed", 0) > 0 for s in samples):
            continue
        results.append(dict(zip(("machine", "workload", "workload_revision", "jobs", "threads_per_job"), key),
                            repeats=len(samples),
                            median_units_per_second=statistics.median(s["completed"]/s["elapsed_s"] for s in samples)))
    return sorted(results, key=lambda x: (x["workload"], x["workload_revision"], -x["median_units_per_second"]))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    a = sub.add_parser("plan")
    a.add_argument("--cpus", type=int, required=True, help="CPU budget after reservations")
    a.add_argument("--max-jobs", type=int, required=True)
    a = sub.add_parser("rank")
    a.add_argument("results", help="Local JSON array of measured trials")
    args = p.parse_args()
    if args.action == "plan":
        result = plan(args.cpus, args.max_jobs)
    else:
        with open(args.results) as f:
            result = rank(json.load(f))
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
