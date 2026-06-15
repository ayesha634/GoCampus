import os
from app import generate_secure_qr

# Create dummy student ID
student_id = "TEST_QR_FIX"

print(f"Generating QR for {student_id}...")
try:
    path = generate_secure_qr(student_id)
    print(f"QR generated successfully at: {path}")
except Exception as e:
    print(f"Error generating QR: {e}")
