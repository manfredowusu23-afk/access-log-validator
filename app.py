print("Access Log Validator")
print("Access log Validator is runnung")
def validate_access(is_active):
    if is_active:
        return "access granted"
    return "access denied"
print(validate_access(True))