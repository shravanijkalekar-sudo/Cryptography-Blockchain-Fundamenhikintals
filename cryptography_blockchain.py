import hashlib
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes


class CryptographyBlockchainApp:
    def __init__(self):
        self.private_key = rsa.generate_private_key(
            public_exponent=65537, key_size=2048
        )
        self.public_key = self.private_key.public_key()
        self.vehicles = {}

    def generate_sha256(self):
        message = input("Enter a message: ")
        result = hashlib.sha256(message.encode("utf-8")).hexdigest()
        print("\nSHA-256 Hash:")
        print(result)

    def digital_signature(self):
        message = input("Enter the message to sign: ")
        data = message.encode("utf-8")

        signature = self.private_key.sign(
            data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        print("\nDigital Signature (hexadecimal):")
        print(signature.hex())

        try:
            self.public_key.verify(
                signature,
                data,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
            print("\nResult: Signature is VALID.")
        except Exception:
            print("\nResult: Signature is INVALID.")

    def register_vehicle(self):
        plate = input("Enter vehicle number plate: ").strip().upper()
        if not plate:
            print("Number plate cannot be empty.")
            return
        if plate in self.vehicles:
            print("This number plate is already registered.")
            return

        owner = input("Enter owner name: ").strip()
        if not owner:
            print("Owner name cannot be empty.")
            return

        model = input("Enter vehicle model: ").strip()
        if not model:
            print("Vehicle model cannot be empty.")
            return

        self.vehicles[plate] = {"owner": owner, "model": model}
        print("Vehicle registered successfully!")

    def get_vehicle(self):
        plate = input("Enter number plate to search: ").strip().upper()
        if plate in self.vehicles:
            vehicle = self.vehicles[plate]
            print("\nVehicle Details")
            print("-------------------------")
            print("Number Plate:", plate)
            print("Owner Name:", vehicle["owner"])
            print("Vehicle Model:", vehicle["model"])
        else:
            print("Vehicle number plate not found.")

    def menu(self):
        while True:
            print("\n===== CRYPTOGRAPHY AND BLOCKCHAIN FUNDAMENTALS =====")
            print("1. Generate SHA-256 Hash")
            print("2. Create and Verify Digital Signature")
            print("3. Register Vehicle")
            print("4. Get Vehicle Details")
            print("5. Exit")
            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":
                self.generate_sha256()
            elif choice == "2":
                self.digital_signature()
            elif choice == "3":
                self.register_vehicle()
            elif choice == "4":
                self.get_vehicle()
            elif choice == "5":
                print("Thank you for using the application!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    app = CryptographyBlockchainApp()
    app.menu()
