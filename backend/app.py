app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'uploads'
RULES_FILE = 'data/rules.json'
DB_FILE = 'database.db'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS trips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT,
            destination TEXT
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER,
            name TEXT,
            path TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# ---------------- HOME (TEST) ----------------
@app.route('/')
def home():
    return "Backend Working ✅"

# ---------------- LOAD RULES ----------------
def load_rules():
    with open(RULES_FILE) as f:
        return json.load(f)

# ---------------- CREATE TRIP ----------------
@app.route('/create-trip', methods=['POST'])
def create_trip():
    try:
        data = request.get_json()

        if not data:
            return {"error": "No data received"}

        source = data.get('source')
        destination = data.get('destination')

        if not source or not destination:
            return {"error": "Missing source or destination"}

        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()

        c.execute(
            "INSERT INTO trips (source, destination) VALUES (?, ?)",
            (source, destination)
        )

        trip_id = c.lastrowid

        conn.commit()
        conn.close()

        return {"trip_id": trip_id}

    except Exception as e:
        print("ERROR:", e)
        return {"error": str(e)}

# ---------------- UPLOAD FILE ----------------
@app.route('/upload/<int:trip_id>', methods=['POST'])
def upload_file(trip_id):
    try:
        if 'file' not in request.files:
            return {"error": "No file part"}

        file = request.files['file']

        if file.filename == '':
            return {"error": "No selected file"}

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        # IMPORTANT: remove .pdf for matching rules
        filename = file.filename.split('.')[0]

        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()

        c.execute(
            "INSERT INTO documents (trip_id, name, path) VALUES (?, ?, ?)",
            (trip_id, filename, filepath)
        )

        conn.commit()
        conn.close()

        return {"message": "File uploaded"}

    except Exception as e:
        print("UPLOAD ERROR:", e)
        return {"error": str(e)}

# ---------------- COMPLIANCE CHECK ----------------
@app.route('/check/<int:trip_id>', methods=['GET'])
def check_compliance(trip_id):
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()

        c.execute("SELECT source, destination FROM trips WHERE id=?", (trip_id,))
        trip = c.fetchone()

        if not trip:
            return {"error": "Trip not found"}

        c.execute("SELECT name FROM documents WHERE trip_id=?", (trip_id,))
        docs = [d[0] for d in c.fetchall()]

        conn.close()

        rules = load_rules()
        route = f"{trip[0]}-{trip[1]}"

        required_docs = rules.get(route, [])

        missing = [doc for doc in required_docs if doc not in docs]

        return {
            "route": route,
            "required": required_docs,
            "uploaded": docs,
            "missing": missing,
            "status": "COMPLIANT" if not missing else "NON-COMPLIANT"
        }

    except Exception as e:
        print("CHECK ERROR:", e)
        return {"error": str(e)}

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)