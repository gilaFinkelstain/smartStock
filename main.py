from dataclasses import dataclass
from datetime import datetime

# DTO for Users table
@dataclass
class UserDTO:
    id: int
    name: str
    email: str
    password_hash: str
    created_at: datetime

# DTO for Receipts table
@dataclass
class ReceiptDTO:
    id: int
    user_id: int
    receipt_date: datetime

# DTO for Range table
@dataclass
class RangeDTO:
    id: int
    range_name: str
    number_of_days: int

# DTO for Category table
@dataclass
class CategoryDTO:
    id: int
    name: str
    range_id: int

# DTO for Products table
@dataclass
class ProductDTO:
    id: int
    name: str
    category_id: int

# DTO for Reception_products table
@dataclass
class ReceptionProductDTO:
    id: int
    receipts_id: int
    products_id: int
    amount: int

# DTO for Product_range_for_the_user table
@dataclass
class ProductRangeForUserDTO:
    id: int
    user_id: int
    products_id: int
    range_id: int

# DTO for Shopping_list table
@dataclass
class ShoppingListDTO:
    id: int
    products_id: int
    amount: int
    range_enum: int

    # DTO for Users table


    # DTO for Receipts table


    # DTO for Range table
    class RangeDTO:
        def __init__(self, id, range_name, number_of_days):
            self.id = id
            self.range_name = range_name
            self.number_of_days = number_of_days

    # DTO for Category table


    # DTO for Products table


    # DTO for Reception_products table


    # DTO for Product_range_for_the_user table


    # DTO for Shopping_list table
