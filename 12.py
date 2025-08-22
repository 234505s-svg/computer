import time
import random

# Simulate accident detection
def detect_accident():
    print("Accident detected!")
    accident_location = (random.uniform(10.0, 50.0), random.uniform(10.0, 50.0))  # Random coordinates
    print(f"Accident Location of place: Latitude: {accident_location[0]}, Longitude: {accident_location[1]}")
    return accident_location

# Simulate notifying emergency services
def notify_emergency_services(location):
    print(f"\nNotifying emergency services about the accident at {location}...")
    time.sleep(2)  # Simulate time delay for notification
    print("Emergency services have been notified.")

# Simulate moving to the accident location
def move_to_location(location):
    print(f"\nMoving to the accident location at {location}...")
    time.sleep(5)  # Simulate travel time
    print(f"Arrived at the accident location at {location}.")

# Simulate providing help
def provide_help():
    print("\nProviding first aid and support to the injured person...")
    time.sleep(3)  # Simulate time taken for first aid
    print("Injured person is receiving help.")

# Simulate completing the rescue
def complete_rescue():
    print("\nRescue complete! The injured person has been safely helped.")
    print("Emergency services are on the way for further treatment.")

# Main rescue process
def main():
    print("Rescue Operation Starting...\n")
    accident_location = detect_accident()
    notify_emergency_services(accident_location)
    move_to_location(accident_location)
    provide_help()
    complete_rescue()

# Run the simulation
if __name__ == "__main__":
    main()
