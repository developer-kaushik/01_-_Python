from datetime import date, datetime


def calculate_age(dob):

    today = date.today()

    if dob > today:
        raise ValueError("Date of birth cannot be in the future.")

    age = today.year - dob.year

    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1

    total_months = (today.year - dob.year) * 12 + today.month - dob.month

    if today.day < dob.day:
        total_months -= 1

    total_days = (today - dob).days
    total_hours = total_days * 24
    total_minutes = total_hours * 60
    total_seconds = total_minutes * 60

    return {
        "years": age,
        "months": total_months,
        "days": total_days,
        "hours": total_hours,
        "minutes": total_minutes,
        "seconds": total_seconds,
    }


def next_birthday(dob):

    today = date.today()

    def birthday_in_year(year):
        try:
            return dob.replace(year=year)
        except ValueError:
            return date(year, 2, 28)

    birthday = birthday_in_year(today.year)

    if birthday < today:
        birthday = birthday_in_year(today.year + 1)

    return (birthday - today).days


def main():
    print("🎂 Welcome to the Age Calculator!")
    print("================================")

    try:
        dob_input = input("Please enter your date of birth (DD-MM-YYYY): ")

        dob = datetime.strptime(dob_input, "%d-%m-%Y").date()

        age_info = calculate_age(dob)

        print(f"🎂 Age: {age_info['years']} years")
        print(f"📅 Months: {age_info['months']} months")
        print(f"🗓️ Days: {age_info['days']} days")
        print(f"⏰ Hours: {age_info['hours']} hours")
        print(f"⏱️ Minutes: {age_info['minutes']} minutes")
        print(f"⏳ Seconds: {age_info['seconds']} seconds")
        print(f"🎉 Days until next birthday: {next_birthday(dob)} days")

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
