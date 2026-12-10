def main():
    duration = input("Duration (HH:MM:SS): ")
    speed = float(input("Speed: "))
    print(f"{adjusted_minutes(duration, speed)} min")


def adjusted_minutes(duration: str, speed: float) -> float:
    hours, minutes, seconds = map(int, duration.split(":"))
    total_minutes = (hours * 60) + minutes + (seconds / 60)
    time = total_minutes / speed
    return round(time, 1)


if __name__ == "__main__":
    main()