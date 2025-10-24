import re
from datetime import datetime


class UserValidation:

    @staticmethod
    def validate_email(email):
        """Check if an email address is valid."""
        if email is None or not isinstance(email, str) or email.strip() == "":
            return False

        # Regular expression for a valid email
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        match = re.fullmatch(email_regex, email.strip())
        return match is not None

    @staticmethod
    def validate_username(username):
        """Check if username is 3–20 chars and valid pattern."""
        if username is None or not isinstance(username, str) or username == "":
            return False

        username_pattern = r'^[a-zA-Z0-9_]{3,20}$'
        return re.fullmatch(username_pattern, username) is not None

    @staticmethod
    def validate_phone_number(phone):
        """Check if the Egyptian phone number format is valid."""
        if phone is None or not isinstance(phone, str) or phone == "":
            return False
        if not phone.isdigit():
            return False

        valid_prefixes = ('010', '011', '012', '015')
        valid_country_prefixes = ('2010', '2011', '2012', '2015')

        if phone.startswith(valid_prefixes) and len(phone) == 11:
            return True
        elif phone.startswith(valid_country_prefixes) and len(phone) == 12:
            return True
        else:
            return False

    @staticmethod
    def validate_national_id(national_id):
        """Check if Egyptian National ID is valid (14 digits, valid date & governorate)."""
        if national_id is None or not isinstance(national_id, str) or national_id == "":
            return False
        if not national_id.isdigit() or len(national_id) != 14:
            return False

        # Extract fields
        century = national_id[0]
        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])
        governorate = int(national_id[7:9])

        if century not in ('2', '3'):
            return False

        # Validate date (month/day)
        try:
            datetime(2000, month, day)
        except ValueError:
            return False

        # Governorate 1–88
        if governorate < 1 or governorate > 88:
            return False

        return True
