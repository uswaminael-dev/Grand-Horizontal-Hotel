# Grand Horizon Hotel Management System

A Database Management System project developed using Oracle Database, MongoDB, Python and Streamlit.

## Project Overview

Grand Horizon is a Hotel Management System designed to manage hotel operations, guest information, reservations, rooms, service requests and reports.

The project demonstrates the use of both relational and NoSQL databases.

## Technologies Used

- Oracle Database
- MongoDB
- Python
- Streamlit
- PyMongo
- Pandas
- Plotly
- Git & GitHub

## Project Structure

```text
Grand-Horizon-Hotel/
│
├── GrandHorizonHotel_CSV/
├── Oracle/
├── MongoDB/
├── GUI/
│   ├── app.py
│   ├── db_connection.py
│   ├── requirements.txt
│   ├── assets/
│   └── pages/
│
├── Report/
├── Screenshots/
└── README.md
```

## Main Modules

1. Dashboard
2. Guest Management
3. Reservations
4. Room Management
5. Service Requests
6. Reports & Analytics

## Database Features

### Oracle Database
- Relational database design
- Tables and relationships
- SQL queries
- Views and indexes
- Transactions and user roles

### MongoDB
- Document-based data storage
- CRUD operations
- Embedded documents
- Aggregation pipelines
- Indexing and validation
- Query optimization

## GUI Setup

### 1. Clone the repository

```bash
git clone https://github.com/uswaminael-dev/Grand-Horizontal-Hotel.git
cd Grand-Horizontal-Hotel
```

### 2. Open the GUI directory

```bash
cd GUI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start MongoDB

Make sure the local MongoDB server is running and the `GrandHorizonHotel` database has been imported.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser at:

http://localhost:8501

## Team Members

- Uswa Minael
- Maheen Akbar

## Academic Information

Semester Project  
Database Management System

## License

MIT License