# Design: pseudocode and flowcharts

One important function per student. GitHub draws the Mermaid flowcharts
automatically when you open this file on the website.

---

## Karim Abou Issa - `Product.sell(qty)`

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

## Mohamad Khanafer - `Inventory.add_product(product)` _(to do)_

### Pseudocode

```
(Mohamad)
```

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B([Mohamad: fill in])
```

---

## Ali Dirani - `load_data(path)` _(to do)_

### Pseudocode

```
(Ali)
```

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B([Ali: fill in])
```
