class PassengerAccount:
    def __init__(self, name):
        self.name = name
        self.__wallet_balance = 0.0

    def get_balance(self):
        return self.__wallet_balance

    def show_balance(self):
        print("Passenger:", self.name)
        print("Wallet balance:", self.__wallet_balance)

    def top_up_wallet(self, amount):
        if amount < 0:
            raise ValueError("You cannot add negative money.")
        self.__wallet_balance = self.__wallet_balance + amount
        print("Top-up successful!")
        print("New balance:", self.__wallet_balance)

    def pay_for_ride(self, fare_amount):
        if fare_amount < 0:
            raise ValueError("The fare cannot be negative.")
        if self.__wallet_balance < fare_amount:
            raise ValueError("Insufficient funds! Please top up.")
        self.__wallet_balance = self.__wallet_balance - fare_amount
        print("Payment successful!")
        print("Remaining balance:", self.__wallet_balance)