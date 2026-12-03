from passenger import PassengerAccount
from driver import DriverAccount
from standard_ride import StandardRide
from premium_ride import PremiumRide
from dispatcher import RideDispatcher


def main():
    # ===== Practical 1 =====
    print("Practical 1: Data Integrity")
    passenger = PassengerAccount("Ana")
    driver = DriverAccount("Tung", "NEJ 9802")

    try:
        passenger.top_up_wallet(-100)
        print("FAIL: negative top up was accepted")
    except ValueError as e:
        print("Blocked negative top up:", e)

    try:
        passenger.pay_for_ride(150)
        print("FAIL: payment went through without funds")
    except ValueError as e:
        print("Blocked payment without funds:", e)

    try:
        driver.add_rating(10)
        print("FAIL: 10-star rating was accepted")
    except ValueError as e:
        print("Blocked 10-star rating:", e)

    passenger.top_up_wallet(1000)
    driver.add_rating(5.0)
    print(driver.get_rating_info())

    # ===== Practical 2 =====
    print("\n Practical 2: Friday Night Rush")
    friday_night_queue = [
        StandardRide(5),
        PremiumRide(12, "Chips Ahoy and Coke"),
        StandardRide(20),
        PremiumRide(8, "Patatas and Apple juice"),
        StandardRide(10),
        PremiumRide(15, "Malungay Pandesal and dihydrogen monoxide"),
    ]

    dispatcher = RideDispatcher()
    dispatcher.process_ride_queue(friday_night_queue)

    total_fare = sum(ride.calculate_fare() for ride in friday_night_queue)
    passenger.pay_for_ride(total_fare)


if __name__ == "__main__":
    main()
