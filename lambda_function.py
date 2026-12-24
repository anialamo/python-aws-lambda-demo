from tools import response
from tools.database import get_connection
from services.products import (
    get_products_list, 
    get_product, 
    add_product, 
    edit_product, 
    delete_product
)


# Lambda receives the event and decides which operation performs
def lambda_handler(event, context):
    
    action = event.get("action")
        
    connection = None
    
    try:
        connection = get_connection()
        
        match action:
            case "get_products_list":
                products = get_products_list(connection)
                return response(200, products)
            case "get_product":
                product = get_product(connection, event.get("product_id"))
                return response(200, product)        
            case "add_product":
                product = event.get("product")
                add_product(connection, product)
                return response(200, {
                    "message": "Product added successfully"
                })
            case "edit_product":
                product = event.get("product")
                edit_product(connection, product)
                return response(200, {
                    "message": "Product edited successfully"
                })
            case "delete_product":
                product_id = event.get("product_id")
                delete_product(connection, product_id)
                return response(200, {
                    "message": "Product deleted successfully"
                })
            case _:
                return response(400, {
                    "message": "Invalid action"
                })
    
    finally:
        if connection: 
            connection.close() 