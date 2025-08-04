
from expenses.models import User
from expenses.auth import hash_pw

def ensure(email, name, role):
    if not User.objects(email=email):
        User(email=email, name=name, role=role, password_hash=hash_pw("password123")).save()
        print("created:", email, role)
    else:
        print("exists:", email, role)

ensure("emp@example.com", "Employee One", "EMPLOYEE")
ensure("mgr@example.com", "Manager One", "MANAGER")
ensure("fin@example.com", "Finance One", "FINANCE")
