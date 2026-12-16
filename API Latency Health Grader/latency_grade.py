def main():
    ms = int(input("Latency (ms): "))
    print(classify_latency(ms))


def classify_latency(ms: int) -> str:
    if ms < 0:
        return "invalid"
    elif 0 <= ms <= 55:
        return "optimal"
    elif 56 <= ms <= 108:
        return "normal"
    elif 109 <= ms <= 170:
        return "degraded"
    elif ms > 170:
        return "critical"


if __name__ == "__main__":
    main()


'''
Site reliability dashboards classify HTTP response times (in milliseconds) into clear health buckets.
Implement a grader that maps latency readings to status labels.
'''