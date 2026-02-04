import sqlite3
from langchain.tools import tool

conn = sqlite3.connect("employees.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id TEXT PRIMARY KEY,
    name TEXT,
    role TEXT,
    department TEXT,
    email TEXT
)
""")

cursor.executemany(
    "INSERT OR IGNORE INTO employees VALUES (?, ?, ?, ?, ?)",
    [
        ("emp_001", "Alice Sharma", "Engineer", "Platform", "alice@company.com"),
        ("emp_002", "Bob Verma", "Manager", "Product", "bob@company.com"),
    ]
)
conn.commit()

@tool
def employee_lookup(emp_id: str) -> str:
    """
    Look up employee details using the employee ID.
    Use this tool when the question is about a specific employee's role,
    department, or contact information.
    """
    cursor.execute(
        "SELECT name, role, department, email FROM employees WHERE id=?",
        (emp_id,)
    )
    row = cursor.fetchone()

    if not row:
        return "EMPLOYEE_NOT_FOUND"

    name, role, dept, email = row
    return (
        f"{name}, Role: {role}, Dept: {dept}, Email: {email} "
        f"(source: employees_db)"
    )

@tool
def employee_count() -> str:
    """
    Returns the total number of employees in the company.
    Use this tool for questions about employee count or totals.
    """
    cursor.execute("SELECT COUNT(*) FROM employees")
    count = cursor.fetchone()[0]
    return f"Total employees: {count} (source: employees_db)"
