import os
import json
from dotenv import load_dotenv
import gspread
from fastmcp import FastMCP

# Load environment variables
load_dotenv()

# Get settings from .env
CREDENTIALS_FILE = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")

# Initialize MCP Server
mcp = FastMCP("Google Sheets Expense Tracker")

def get_sheet():
    """Helper function to authenticate and get the worksheet."""
    if not CREDENTIALS_FILE:
        raise ValueError("GOOGLE_APPLICATION_CREDENTIALS is not set in .env")
    if not SPREADSHEET_ID:
        raise ValueError("SPREADSHEET_ID is not set in .env")
        
    try:
        # Authenticate using the service account file
        gc = gspread.service_account(filename=CREDENTIALS_FILE)
        # Open the spreadsheet by ID and get the first sheet
        sh = gc.open_by_key(SPREADSHEET_ID)
        return sh.sheet1
    except Exception as e:
        raise RuntimeError(f"Failed to connect to Google Sheets: {e}")

@mcp.tool()
async def add_expense(date: str, category: str, amount: float) -> str:
    """Adds a new expense entry to the Google Spreadsheet.
    
    Args:
        date: The date of the expense (e.g., '2023-10-27').
        category: The type of expense (e.g., 'grocery', 'fuel', 'leisure').
        amount: The cost of the expense.
    """
    try:
        sheet = get_sheet()
        # Get all values to find the first truly empty row
        all_values = sheet.get_all_values()
        
        next_row = len(all_values) + 1
        for i, row in enumerate(all_values):
            # If the row is entirely empty or only contains empty strings
            if not any(str(cell).strip() for cell in row):
                next_row = i + 1
                break
                
        # Update the specific row instead of appending to avoid formatting blank rows
        sheet.update(values=[[date, category, amount]], range_name=f"A{next_row}")
        return f"Successfully added expense at row {next_row}: {date} | {category} | ${amount}"
    except Exception as e:
        return f"Error adding expense: {e}"

@mcp.tool()
async def list_expenses() -> str:
    """Lists all expenses and shows the total amount."""
    try:
        sheet = get_sheet()
        
        # Get all values to easily track row numbers
        values = sheet.get_all_values()
        
        if not values:
            return "No expenses found."
            
        result = ["--- Expense List ---"]
        total_amount = 0.0
        
        for i, row in enumerate(values, start=1):
            if not any(str(cell).strip() for cell in row):
                continue # Skip empty rows
                
            if len(row) >= 3:
                date, category, amount_str = row[0], row[1], row[2]
                try:
                    # Clean up the amount string (remove currency symbols, commas if any)
                    clean_amount = amount_str.replace('$', '').replace(',', '').strip()
                    amount = float(clean_amount)
                    total_amount += amount
                except ValueError:
                    amount = 0.0 # Could not parse amount
                
                result.append(f"Row {i}: {date} - {category} - ${amount_str}")
        
        result.append("--------------------")
        result.append(f"Total Expenses: ${total_amount:.2f}")
        return "\n".join(result)
        
    except Exception as e:
        return f"Error listing expenses: {e}"

@mcp.tool()
async def summarize_expenses() -> str:
    """Summarizes the expenses grouped by category."""
    try:
        sheet = get_sheet()
        values = sheet.get_all_values()
        
        if not values:
            return "No expenses to summarize."
            
        summary = {}
        total_amount = 0.0
        
        for row in values:
            if not any(str(cell).strip() for cell in row):
                continue
                
            if len(row) >= 3:
                category = row[1]
                amount_str = row[2]
                try:
                    clean_amount = amount_str.replace('$', '').replace(',', '').strip()
                    amount = float(clean_amount)
                except ValueError:
                    amount = 0.0
                
                if category not in summary:
                    summary[category] = 0.0
                summary[category] += amount
                total_amount += amount
                
        result = ["--- Expense Summary by Category ---"]
        for cat, amt in sorted(summary.items(), key=lambda x: x[1], reverse=True):
            result.append(f"{cat}: ${amt:.2f}")
            
        result.append("-----------------------------------")
        result.append(f"Total Expenses: ${total_amount:.2f}")
        return "\n".join(result)
        
    except Exception as e:
        return f"Error summarizing expenses: {e}"

@mcp.tool()
async def delete_expense(row_number: int) -> str:
    """Deletes an expense at the specified row number (use list_expenses to find the row number).
    
    Args:
        row_number: The integer row number to delete in the spreadsheet (starts at 1).
    """
    if row_number < 1:
        return "Invalid row number. Expenses start at row 1."
        
    try:
        sheet = get_sheet()
        # Ensure row exists
        row_values = sheet.row_values(row_number)
        if not row_values:
             return f"Error: No expense found at row {row_number}."
             
        sheet.delete_rows(row_number)
        deleted_data = " - ".join(row_values)
        return f"Successfully deleted expense at row {row_number} ({deleted_data})."
    except Exception as e:
        return f"Error deleting expense: {e}"

if __name__ == "__main__":
    mcp.run()