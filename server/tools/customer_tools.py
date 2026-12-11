
from fastmcp import FastMCP

from server.database.connection import get_connection


def register_customer_tools(mcp: FastMCP):

    @mcp.tool   # this is tool 1
    def get_customer(customer_id: int) -> dict:
        """
        Retrieve customer details using customer ID.
        """
             # this above line is, tool's description
        with get_connection() as conn:

            customer = conn.execute(
                """
                SELECT id, name, email
                FROM customers
                WHERE id = ?
                """,
                (customer_id,)
            ).fetchone()    # fetchone() returns a single row or None if no row matches the query

        if customer is None:
            return {
                "success": False,
                "message": "Customer not found"
            }

        return {
            "success": True,
            "customer": dict(customer)  # convert sqlite3.Row to dictionary
        }

    @mcp.tool   # this is tool 2
    def add_customer(name: str, email: str) -> dict:
        """
        Add a new customer to the spa database.  
        """
                 # this above line is, tool's description
        try:
            with get_connection() as conn:

                cursor = conn.execute(
                    """
                    INSERT INTO customers (name, email)
                    VALUES (?, ?)
                    """,
                    (name, email)
                )

                customer_id = cursor.lastrowid  # it gives the ID of the newly inserted record.

            return {
                "success": True,
                "customer_id": customer_id,
                "message": "Customer added successfully"
            }

        except Exception as exc:  # to handle duplicate email or other database errors
            return {
                "success": False,
                "message": str(exc)
            }
