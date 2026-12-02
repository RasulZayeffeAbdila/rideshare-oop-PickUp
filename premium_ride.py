from base_ride import Ride


class PremiumRide(Ride):
    def __init__(self, distance_km, snack):
        super().__init__(distance_km)
        self.__base_rate = 15.00
        self.__complimentary_snack = snack

    def calculate_fare(self):
        return self.__base_rate + (self.distance_km * 3.00)

    def start_ride(self):
        print("Starting VIP Premium Ride. Enjoy your snacks!")

    def complete_ride(self):
        print(f"=== VIP RECEIPT ===\nFare: Php{self.calculate_fare()}")
        print(f"Complimentary snack: {self.__complimentary_snack}")
