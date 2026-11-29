# Design: pseudocode and flowcharts

One important function each. GitHub draws the Mermaid diagrams below by
itself when you open this file on the website, which is why they are diagrams
and not screenshots.

---

## Ali Mohamad Dirani - `Product.sell(qty)`

Called by menu option 2 after the product has been found by its ID.

### Pseudocode

```
FUNCTION sell(qty)
    IF qty <= 0 THEN
        RAISE error "quantity must be more than 0"
    END IF
    IF qty > self.quantity THEN
        RAISE error "only <self.quantity> in stock"
    END IF
    self.quantity <- self.quantity - qty
    sale_value <- self.price * qty
    RETURN sale_value
END FUNCTION
```

Both checks happen **before** the quantity is changed, so a rejected sale
leaves the product exactly as it was.

### Flowchart

```mermaid
flowchart TD
    A([Start: sell qty]) --> B{qty <= 0?}
    B -- Yes --> C[Raise ValueError:<br/>quantity must be more than 0]
    B -- No --> D{qty > quantity?}
    D -- Yes --> E[Raise ValueError:<br/>only N in stock]
    D -- No --> F[quantity = quantity - qty]
    F --> G[sale_value = price * qty]
    G --> H([Return sale_value])
    C --> Z([End - stock unchanged])
    E --> Z
```

---

## Karim Abou Issa - `Product.from_dict(data)`

Called by `load_data` for every record in the saved file, so it has to cope with
a file that was edited by hand.

### Pseudocode

```
FUNCTION from_dict(data)
    SET pid    <- data["id"], trimmed          WHEN key missing: KeyError
    SET name   <- data["name"], trimmed
    SET price  <- float(data["price"])
    SET quantity <- int(data["quantity"])
    SET min_stock  <- data.get("min_stock", 0)
    SET units_sold <- data.get("units_sold", 0)

    IF pid IS empty OR name IS empty THEN
        RAISE ValueError "a product is missing its ID or name"
    END IF
    IF price < 0 OR quantity < 0 OR min_stock < 0 OR units_sold < 0 THEN
        RAISE ValueError "product ... has a negative value"
    END IF
    RETURN a new Product built from those values
END FUNCTION
```

The required keys come from the file, so a damaged record raises instead of
loading something half-built; the two optional keys default to 0.

### Flowchart

```mermaid
flowchart TD
    A([Start: from_dict data]) --> B[Read id and name, trim them]
    B --> C[Read price, quantity; min_stock and units_sold default to 0]
    C --> D{id or name empty?}
    D -- Yes --> E([Raise ValueError - damaged record])
    D -- No --> F{any negative?}
    F -- Yes --> E
    F -- No --> G([Return a new Product])
```

## Mohamad Khanafer - `Inventory.add_product(product)`

Called by menu option 1, after the ID, name, category, price and quantity have
been read and checked.

### Pseudocode

```
FUNCTION add_product(product)
    IF product.id IS ALREADY a key of self.products THEN
        RETURN False
    END IF
    self.products[product.id] <- product
    RETURN True
END FUNCTION
```

The ID is used as the dictionary key, so an existing product is never
overwritten.

### Flowchart

```mermaid
flowchart TD
    A([Start: add_product product]) --> B{id already a key?}
    B -- Yes --> C([Return False - keep the old product])
    B -- No --> D[products id = product]
    D --> E([Return True - added])
```
