def get_products_list(connection):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT id, name, description,price, stock,
               created_at, updated_at 
            FROM products
            ORDER BY id DESC
            """
        )
        return cursor.fetchall()
    
def get_product(connection, product_id):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT id, name, description, price, stock, 
            created_at, updated_at 
            FROM products
            WHERE id = %s
            """, 
            (product_id,) # Tuple with the product_id
        )
        return cursor.fetchone()
    
    
def add_product(connection, product):
    validate_product(product)
    
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO products(name, description, price, stock) 
                VALUES (%s, %s, %s, %s)
                """,
                (
                product.get("name"), 
                product.get("description"),
                product.get("price"),
                product.get("stock"),
                )
            )
            connection.commit()
            return cursor.rowcount > 0
        
    except Exception:
        connection.rollback()
        raise 
       
        
def edit_product(connection, product):
    validate_product(product, True)
    
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE products
                SET name = %s, description = %s, price = %s, stock = %s
                WHERE id = %s
                """,
                (
                product.get("name"), 
                product.get("description"),
                product.get("price"),
                product.get("stock"),
                product.get("id"),
                )
            ) 
            connection.commit() 
            return True
        
    except Exception:
        connection.rollback()
        raise 
        
def delete_product(connection, product_id):
    invalid_id = not isinstance(product_id, int) or product_id <= 0
    
    if invalid_id:
        raise ValueError("Invalid product ID")
    
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM products 
                WHERE id = %s
                """,
                (product_id,)
            ) 
            connection.commit() 
            return cursor.rowcount > 0
        
    except Exception as e:
        connection.rollback()
        raise 
    
def validate_product(product, is_update=False):
    
    if not isinstance(product, dict):
        raise ValueError("Invalid product data")
    
    product_id = product.get("id")
    product_name = product.get("name")
    product_description = product.get("description")
    product_price = product.get("price")
    product_stock = product.get("stock")
    
    # required id only in update
    invalid_id = is_update and (
        product_id is None
        or not isinstance(product_id, int)
        or product_id <= 0
    )
    
    # required name
    invalid_name = not isinstance(product_name, str) or product_name.strip() == ""
    
    # optional description
    invalid_description = (
        product_description is not None 
        and not isinstance(product_description, str)
    )
    
    # required price
    invalid_price = (
        isinstance(product_price, bool) 
        or not isinstance(product_price, (int, float))
        or product_price < 0
    )
    
    # required stock
    invalid_stock = (
        isinstance(product_stock, bool)
        or not isinstance(product_stock, int)
        or product_stock < 0
    )
    
    if invalid_id:
        raise ValueError("Invalid product ID")
    elif invalid_name:
        raise ValueError("Invalid product name")
    elif invalid_description:
        raise ValueError("Invalid product description")
    elif invalid_price:
        raise ValueError("Invalid product price")
    elif invalid_stock:
        raise ValueError("Invalid product stock")
    
    return True 
