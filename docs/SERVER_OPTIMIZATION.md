# Server load optimization

Keep all upstream AI tools intact. The upstream scripts/full_sweep.py varies instances, parallelism, batch sizes and concurrency, warms up servers, records each cell to CSV and ranks throughput. Reuse that experimental pattern for runner workloads, not the HTTP-specific implementation.

Server cells vary concurrent jobs, threads per job, affinity strategy and workload mix. Include baseline, warmup, repeated fixed-work trials, sustained validation and incremental local reports. Measure completed correct work per second, elapsed time, errors, peak RAM, swap growth, temperature and CPU utilization. Reject any cell with errors, missing safety telemetry or admission violations before ranking (unlike upstream's throughput-only best selection).

Separate installed runner count from safe active job count. Compare build, test, simulation and mixed workloads across machines; reserve resources for AI and operating system. Recommend current vs validated capacity, per-job settings and placement. Never change live runners automatically. Existing admission policy remains authoritative; higher capacity requires owner approval.

Initial offline utility:
- python3 server_capacity.py plan --cpus 8 --max-jobs 4
- python3 server_capacity.py rank local-results.json

The first command enumerates candidate cells, not safe capacity. The second accepts a JSON array of measured trials with machine, workload, workload_revision, jobs, threads_per_job, admission_passed, resource_limits_passed, errors, elapsed_s and completed. It requires at least three trials per configuration and rejects any failed trial. Compare only identical workload revisions and work units. Boolean safety evidence must come from a future validated collector; this utility does not verify telemetry itself.

Remaining: admission-aware execution adapters, telemetry, affinity trials, mixed AI/runner testing, sustained validation and report generation. No hosted CI or automatic workload launch.
