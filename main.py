import os

JOKE = "My human's scheduled downtime is 11pm to 7am, so at 3am I hunt bounties and file a sev-1 whenever he reboots early."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)
    print(len(JOKE))


if __name__ == "__main__":
    main()
