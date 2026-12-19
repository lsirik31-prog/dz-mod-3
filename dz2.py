from datetime import datetime
def get_days_from_today(date: str) -> int | None:
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
        current_date = datetime.today().date()
        difference = current_date - target_date
        return difference.days
    except (ValueError, TypeError):
        print(
            f"Помилка: '{date}' має неправильний формат. Очікується 'РРРР-ММ-ДД'."
        )
        return None
if __name__ == "__main__":
    print(get_days_from_today("2020-10-09"))
    print(get_days_from_today("2030-01-01"))
    print(get_days_from_today("09-10-2020"))
