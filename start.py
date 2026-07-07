import os
#!/usr/bin/env python3
"""
FoodBridge — Quick Start Script
Run:  python3 start.py
"""
import os, sys, subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(BASE, "instance"), exist_ok=True)
DB   = os.path.join(BASE, "instance", "foodbridge.db")

def main():
    print("\n" + "="*56)
    print("  🌱  FoodBridge — Community Food Bank Network")
    print("="*56)

    # Fresh DB if missing
    if not os.path.exists(DB):
        print("  ⚙️  Initialising database...")
        from app import app, init_db
        init_db()
        with app.app_context():
            from app import seed_database
            seed_database()
        print("  ✅  Database ready with seed data!")

    print("""
  ➜   Open browser at: http://localhost:5000

  Demo Credentials (Password format: Role@123)
  ┌──────────────┬───────────────────────────────┬──────────────┐
  │  Role        │  Email                        │  Password    │
  ├──────────────┼───────────────────────────────┼──────────────┤
  │  Admin       │  admin@foodbridge.org         │  Admin@123   │
  │  Staff       │  divya@foodbridge.org         │  Staff@123   │
  │  Donor       │  freshmart@store.com          │  Donor@123   │
  │  Donor       │  ramesh@bigbasket.com         │  Donor@123   │
  │  Donor       │  donate@hotelleela.com        │  Donor@123   │
  │  NGO         │  nisha@robinhoodarmy.com      │  Ngo@123     │
  │  NGO         │  pickup@akshayapatra.org      │  Ngo@123     │
  │  NGO         │  blr@feedingindia.org         │  Ngo@123     │
  └──────────────┴───────────────────────────────┴──────────────┘

  Register new accounts at: http://localhost:5000 → Register tab
""")

    # Start Flask
    from app import app, init_db
    init_db()
    with app.app_context():
        from app import seed_database
        seed_database()
    app.run(debug=False, port=5000, host="0.0.0.0")

if __name__ == "__main__":
    main()
