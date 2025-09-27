from modules import ledger

def main():
    dbpath = ledger.init_db()
    print("Initialized DB at:", dbpath)

    # Add a sample entry so you can see something in the DB immediately
    sample_id = ledger.add_entry(
        client_id="001",
        matter="Estate Planning",
        activity="Test entry: initial setup",
        duration_minutes=0.15,
        source_file="samples/sample_audio.wav",
        notes="seeded by main.py"
    )
    print("Added sample entry, id =", sample_id)

    rows = ledger.list_entries(limit=10)
    print("Current ledger entries (most recent first):")
    for r in rows:
        print(r)

if __name__ == "__main__":
    main()
