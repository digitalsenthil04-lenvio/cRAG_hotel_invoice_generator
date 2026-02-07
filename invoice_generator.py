# invoice_generator.py

import re


def extract_amount(pattern, text):
    match = re.search(pattern, text)
    if match:
        return float(match.group(1))
    return 0.0


def extract_guest(text):
    match = re.search(r"Guest:\s*(.*)", text)
    return match.group(1).strip() if match else "Unknown"


def extract_booking_id(text):
    match = re.search(r"Booking ID:\s*(.*)", text)
    return match.group(1).strip() if match else "Unknown"


def generate_invoice(context):
    guest = extract_guest(context)
    booking_id = extract_booking_id(context)

    room_charge = extract_amount(r"Room charge.*?:\s*(\d+)", context)
    restaurant = extract_amount(r"Restaurant:\s*(\d+)", context)
    minibar = extract_amount(r"Minibar:\s*(\d+)", context)
    advance = extract_amount(r"Advance paid:\s*(\d+)", context)

    subtotal = room_charge + restaurant + minibar
    tax = subtotal * 0.18  # 18% GST example
    total = subtotal + tax
    balance = total - advance

    invoice = f"""
=============================
        HOTEL INVOICE
=============================
Guest Name : {guest}
Booking ID : {booking_id}

Room Charges : {room_charge}
Restaurant   : {restaurant}
Minibar      : {minibar}

Subtotal     : {subtotal}
Tax (18%)    : {round(tax, 2)}
--------------------------------
Total        : {round(total, 2)}

Advance Paid : {advance}
--------------------------------
Balance Due  : {round(balance, 2)}
=============================
"""

    return invoice
