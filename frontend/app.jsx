const API = "http://localhost:8000";

function App() {
  const [tab, setTab] = React.useState("leads");
  const [leads, setLeads] = React.useState([]);
  const [bookings, setBookings] = React.useState([]);
  const [inventory, setInventory] = React.useState([]);

  React.useEffect(() => {
    fetch(API + "/leads").then(r => r.json()).then(setLeads);
    fetch(API + "/bookings").then(r => r.json()).then(setBookings);
    fetch(API + "/inventory").then(r => r.json()).then(setInventory);
  }, []);

  const addLead = async () => {
    await fetch(API + "/leads", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        name: document.getElementById("lname").value,
        email: document.getElementById("lemail").value,
        source: "Form"
      })
    });
    location.reload();
  };

  const addBooking = async (id) => {
    await fetch(API + "/bookings", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        lead_id: id,
        date: "2026-02-15",
        time: "10:00 AM",
        location: "Clinic Address"
      })
    });
    alert("Booking confirmed");
    location.reload();
  };

  const addInventory = async () => {
    await fetch(API + "/inventory", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({
        item: document.getElementById("item").value,
        quantity: Number(document.getElementById("qty").value),
        threshold: Number(document.getElementById("th").value)
      })
    });
    location.reload();
  };

  return (
    <div className="container">
      <aside>
        <h2>ServiceDesk</h2>
        <button onClick={()=>setTab("leads")}>Leads</button>
        <button onClick={()=>setTab("bookings")}>Bookings</button>
        <button onClick={()=>setTab("inventory")}>Inventory</button>
      </aside>

      <main>
        {tab === "leads" && (
          <>
            <h3>Leads</h3>
            <input id="lname" placeholder="Name"/>
            <input id="lemail" placeholder="Email"/>
            <button onClick={addLead}>Add Lead</button>
            <ul>
              {leads.map(l =>
                <li key={l[0]}>
                  {l[1]} ({l[2]})
                  <button onClick={()=>addBooking(l[0])}>Book</button>
                </li>
              )}
            </ul>
          </>
        )}

        {tab === "bookings" && (
          <>
            <h3>Bookings</h3>
            <ul>
              {bookings.map(b =>
                <li key={b[0]}>
                  Lead #{b[1]} – {b[2]} {b[3]} @ {b[4]}
                </li>
              )}
            </ul>
          </>
        )}

        {tab === "inventory" && (
          <>
            <h3>Inventory</h3>
            <input id="item" placeholder="Item"/>
            <input id="qty" placeholder="Qty"/>
            <input id="th" placeholder="Threshold"/>
            <button onClick={addInventory}>Add</button>
            <ul>
              {inventory.map(i =>
                <li key={i[0]}>
                  {i[1]} – {i[2]} (min {i[3]})
                </li>
              )}
            </ul>
          </>
        )}
      </main>
    </div>
  );
}

ReactDOM.render(<App />, document.getElementById("root"));
