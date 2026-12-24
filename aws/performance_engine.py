
import re


DURATION_PATTERN = re.compile(
    r"(?:response[_ ]?time|latency|took|after)\s*[=:]?\s*"
    r"(\d+(?:\.\d+)?)\s*(ms|milliseconds|s|sec|seconds)\b",
    re.IGNORECASE
)


def analyze_performance(logs, slow_threshold_ms=1000):

    lines = logs.splitlines() if isinstance(logs, str) else logs

    measured_times = []
    slow_requests = []
    qualitative_warnings = []

    for line in lines:

        match = DURATION_PATTERN.search(line)

        if match:
            value = float(match.group(1))
            unit = match.group(2).lower()

            duration_ms = (
                value * 1000
                if unit in ("s", "sec", "seconds")
                else value
            )

            measured_times.append(duration_ms)

            if duration_ms >= slow_threshold_ms:
                slow_requests.append({
                    "log": line,
                    "response_time_ms": round(duration_ms, 2)
                })

        elif "slow" in line.lower() or "response time" in line.lower():
            qualitative_warnings.append(line)

    if measured_times:

        average_time = round(
            sum(measured_times) / len(measured_times), 2
        )

        maximum_time = round(max(measured_times), 2)

        slow_count = len(slow_requests) + len(qualitative_warnings)

        if slow_count >= 3:
            status = "CRITICAL"
        elif slow_count > 0:
            status = "WARNING"
        else:
            status = "HEALTHY"

        data_quality = "DURATION_DATA_AVAILABLE"

    else:

        average_time = None
        maximum_time = None

        slow_count = len(qualitative_warnings)

        status = (
            "WARNING"
            if slow_count > 0
            else "INSUFFICIENT_DATA"
        )

        data_quality = "NO_NUMERIC_DURATION_FOUND"

    return {
        "measured_request_count": len(measured_times),
        "average_response_time_ms": average_time,
        "max_response_time_ms": maximum_time,
        "slow_request_count": slow_count,
        "slow_requests": slow_requests,
        "qualitative_performance_warnings": qualitative_warnings,
        "performance_status": status,
        "data_quality": data_quality
    }
