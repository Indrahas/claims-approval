
from mongoengine import Document, EmbeddedDocument, fields
import datetime as dt

ROLES = ("EMPLOYEE","MANAGER","FINANCE")
STATES = ("DRAFT","SUBMITTED","APPROVED","REJECTED","REIMBURSED")

class User(Document):
    email = fields.StringField(required=True, unique=True)
    name = fields.StringField(required=True)
    role = fields.StringField(choices=ROLES, default="EMPLOYEE")
    password_hash = fields.StringField(required=True)

class ExpenseItem(EmbeddedDocument):
    category = fields.StringField(required=True)  # travel, meals, etc.
    amount = fields.DecimalField(required=True, precision=2)
    currency = fields.StringField(required=True, default="INR")
    description = fields.StringField()
    receipt_url = fields.StringField()

class Comment(EmbeddedDocument):
    author = fields.StringField(required=True)
    message = fields.StringField(required=True)
    at = fields.DateTimeField(default=dt.datetime.utcnow)

class ExpenseReport(Document):
    owner_email = fields.StringField(required=True)
    title = fields.StringField(required=True, max_length=140)
    items = fields.EmbeddedDocumentListField(ExpenseItem, default=list)
    total = fields.DecimalField(precision=2, default=0)
    state = fields.StringField(choices=STATES, default="DRAFT")
    policy_flags = fields.ListField(fields.StringField(), default=list)  # e.g., ["OVER_LIMIT","MISSING_RECEIPT"]
    comments = fields.EmbeddedDocumentListField(Comment, default=list)
    created_at = fields.DateTimeField(default=dt.datetime.utcnow)
    updated_at = fields.DateTimeField(default=dt.datetime.utcnow)

    meta = {"indexes": ["owner_email","state","created_at"]}
