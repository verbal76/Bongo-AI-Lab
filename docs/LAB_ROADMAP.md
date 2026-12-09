# Bongo AI Lab expansion

Preserve upstream launcher, license and attribution. Two independent qualification tracks share a hardware inventory.

## Runner qualification
Measure single and multi-core CPU, memory bandwidth, scratch disk throughput and latency, representative compilation, test and simulation workloads. Report raw counts, elapsed time, peak RAM, thermal readings and errors. Rank by workload, not a single universal score. Compare repeated runs on identical inputs and versions. Network tests require an explicitly approved local endpoint.

## AI qualification
Inventory each GPU separately (model, VRAM, backend and topology). Do not assume pooled VRAM or compatible mixed GPUs. Compare CPU offload, single GPU and dual GPU configurations using locally installed llama.cpp and GGUF models. Candidate models include Qwen3-Coder 30B, Qwen3-Coder-Next and GPT-OSS 20B, subject to backend and memory compatibility. Measure prompt processing, generation, time to first token, peak memory, errors and task correctness. Sweep context progressively from 8K to 1M only where supported; test actual retrieval and coding accuracy, not allocation alone. Use public synthetic coding tasks in this public repository.

## Safety and operations
Local execution only; no hosted CI, paid services, automatic downloads or runner reconfiguration. Inventory is read-only. Stress tests must be explicitly admitted through the host's existing workload coordination policy and run with bounded time, memory and disk use. Stop on thermal or memory limits; missing telemetry must not be treated as a pass. Keep machine reports and proprietary tasks outside the public repository. Do not publish hostnames, credentials, device identifiers or internal paths. No automatic scheduling changes from benchmark results.

## Initial implementation
Run python3 lab_inventory.py on Linux to obtain local JSON inventory. GPU detection uses optional nvidia-smi and lspci; missing tools are not proof of missing hardware. Benchmark execution, admission integration, report comparison and model ranking remain to be implemented and validated.
