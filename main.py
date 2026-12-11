# toaster-permission-slip-4820
import os

ENTRY = "The robots didn't invade — they just started doing the dishes, answering emails, and now I need permission to use my own toaster."


# dishes-done-by-silicon-9173
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")


# quiet-takeover-log-6405
if __name__ == "__main__":
    main()
