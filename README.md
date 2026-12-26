# Sqweezy-PTT

A simple Python console walkie-talkie (Push-to-Talk) app.

## How to Run

To ensure everything works properly, start the scripts in this order:

1. **Start the server** (it must be up and running before any clients connect).
2. **Start User 1** and immediately enter their name.
3. **Start User 2** and enter their name.

## Difference Between User 1 and User 2

Their scripts/behavior differ slightly because the conversation always starts with the first user:

- **User 1 (Initiator):** begins by sending the first message right after starting.
- **User 2 (Receiver):** listens first (waits for input from User 1), then sends a reply.

## Notes

- Make sure both clients are connecting to the correct server address and port.
- Virtual environment folders (`.venv/`), cache (`__pycache__/`), and temporary files are ignored via `.gitignore`.
