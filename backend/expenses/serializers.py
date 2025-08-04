
from rest_framework_mongoengine.serializers import DocumentSerializer, EmbeddedDocumentSerializer
from .models import ExpenseReport, ExpenseItem, Comment, User

class ExpenseItemSerializer(EmbeddedDocumentSerializer):
    class Meta:
        model = ExpenseItem
        fields = ("category","amount","currency","description","receipt_url")

class CommentSerializer(EmbeddedDocumentSerializer):
    class Meta:
        model = Comment
        fields = ("author","message","at")

class ExpenseReportSerializer(DocumentSerializer):
    items = ExpenseItemSerializer(many=True)
    comments = CommentSerializer(many=True, required=False)
    class Meta:
        model = ExpenseReport
        fields = ("id","owner_email","title","items","total","state","policy_flags","comments","created_at","updated_at")

class UserSerializer(DocumentSerializer):
    class Meta:
        model = User
        fields = ("email","name","role")
