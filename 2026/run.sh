#!/usr/bin/env bash

set -eo pipefail

this_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

docker_python="python:3.16-rc-slim"

days=(01 02 03 04 05 06 07 08 09 10 11 12)
if [ "$#" -gt 0 ]; then
    days=("$@")
fi

check() {
    local part="$1"
    local a="${answer_correct[part - 1]}"
    local b="${answer[part - 1]}"
    local line
    printf -v line 'day %s, part %s:%10s  ' "$day" "$part" "${answer[part - 1]}"
    if [ -z "$a" ] || [ -z "$b" ]; then
        line+=$'\x1b[33m?\x1b[0m'
    elif [ "$a" == "$b" ]; then
        line+=$'\x1b[32m✓\x1b[0m'
    else
        line+=$'\x1b[31m✗\x1b[0m'
    fi
    line+=$' \x1b[2m'"${times[part - 1]}"$'\x1b[0m'
    printf '%s\n' "$line"
}

pycode="
import time
import solve

def format_time(t):
    if (t >= 1):
        return f'{t:.3g}\u00A0s'
    elif t >= 1e-3:
        return f'{1e3 * t:.3g}\u00A0ms'
    elif t >= 1e-6:
        return f'{1e6 * t:.3g}\u00A0µs'
    else:
        return f'{1e9 * t:.0f}\u00A0ns'

def run(funcname):
    if func := getattr(solve, funcname, None):
        func(input_data)  # warm-up
        tic = time.perf_counter()
        answer = func(input_data)
        toc = time.perf_counter()
        print(answer, format_time(toc - tic), end=' ')

input_data = solve.read()
run('solve_one')
run('solve_two')
"

for day in "${days[@]}"; do
    dir="$this_dir/solution/$day"
    [ -f "$dir/input" ] || continue
    read -r -a output <<< "$(docker run --rm -i -v "$dir:/work" -w /work "$docker_python" \
        python -B -c "$pycode" < "$dir/input")"
    answer=("${output[0]}" "${output[2]}")
    times=("${output[1]}" "${output[3]}")
    answer_correct=()
    [ -f "$dir/answer" ] && read -r -a answer_correct < "$dir/answer"
    [ -n "${answer[0]}" ] && check 1
    [ -n "${answer[1]}" ] && check 2
done
