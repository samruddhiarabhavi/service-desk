from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import sqlite3

app = FastAPI(title="ServiceDesk")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- DATABASE ----------------
conn = sqlite3.connect("servicedesk.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    source TEXT,
    created_at TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lead_id INTEGER,
    date TEXT,
    time TEXT,
    location TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS inventory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item TEXT,
    quantity INTEGER,
    threshold INTEGER
)
""")

conn.commit()

# ---------------- SCHEMAS ----------------
class Lead(BaseModel):
    name: str
    email: str
    source: str = "Website"

class Booking(BaseModel):
    lead_id: int
    date: str
    time: str
    location: str

class InventoryItem(BaseModel):
    item: str
    quantity: int
    threshold: int

# ---------------- HELPERS ----------------
def send_email(to, subject, body):
    print(f"\n📧 EMAIL TO {to}\n{subject}\n{body}\n")

# ---------------- API ROUTES ----------------

@app.get("/")
def home():
    return {"status": "ServiceDesk backend running"}

# LEADS
@app.post("/leads")
def create_lead(lead: Lead):
    cur.execute(
        "INSERT INTO leads VALUES (NULL,?,?,?,?)",
        (lead.name, lead.email, lead.source, datetime.now().isoformat())
    )
    conn.commit()

    send_email(
        lead.email,
        "Welcome to ServiceDesk",
        "Thanks for contacting us. We’ll get back shortly."
    )

    return {"message": "Lead created"}

@app.get("/leads")
def get_leads():
    rows = cur.execute("SELECT * FROM leads").fetchall()
    return rows

# BOOKINGS
@app.post("/bookings")
def create_booking(b: Booking):
    cur.execute(
        "INSERT INTO bookings VALUES (NULL,?,?,?,?)",
        (b.lead_id, b.date, b.time, b.location)
    )
    conn.commit()

    return {"message": "Booking confirmed"}

@app.get("/bookings")
def get_bookings():
    return cur.execute("SELECT * FROM bookings").fetchall()

# INVENTORY
@app.post("/inventory")
def add_inventory(item: InventoryItem):
    cur.execute(
        "INSERT INTO inventory VALUES (NULL,?,?,?)",
        (item.item, item.quantity, item.threshold)
    )
    conn.commit()

    if item.quantity < item.threshold:
        send_email(
            "owner@business.com",
            "Low Inventory Alert",
            f"{item.item} is running low."
        )

    return {"message": "Inventory added"}

@app.get("/inventory")
def get_inventory():
    return cur.execute("SELECT * FROM inventory").fetchall()
