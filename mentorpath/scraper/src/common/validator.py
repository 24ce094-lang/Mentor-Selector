def validate_mentor(obj: dict) -> (bool, list):
    """Validate minimal mentor fields. Returns (is_valid, errors list)"""
    errors = []
    if not obj.get("name"):
        errors.append("missing name")
    # email optional but if present must contain @
    email = obj.get("email", "")
    if email and "@" not in email:
        errors.append("invalid email")

    return (len(errors) == 0, errors)
